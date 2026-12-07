/*
 * count_ext.c
 *
 * Computes ext(X) = |{ r in V \ X : r plus-compatible with all x in X }|
 * for every representative X in step3_seeds.txt, without nauty.
 *
 * Usage: count_ext <path/to/step3_seeds.txt> <path/to/ext_counts.txt>
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 19
#define ALL_MASK ((1u << N) - 1u)
#define N_PLUS 542640

typedef struct {
    uint32_t b0, b1, b2;
} Vec3;

static Vec3 plus_vecs[N_PLUS];

static inline int plus_compat(Vec3 u, Vec3 v) {
    uint32_t eq = (u.b0 & v.b0) | (u.b1 & v.b1) | (u.b2 & v.b2);
    if (__builtin_popcount(eq) != 13) return 0;
    uint32_t d1 = (u.b0 & v.b1) | (u.b1 & v.b2) | (u.b2 & v.b0);
    return __builtin_popcount(d1) == 3;
}

static Vec3 encode_row(const uint8_t row[N]) {
    Vec3 v = {0, 0, 0};
    for (int j = 0; j < N; j++) {
        uint32_t bit = 1u << j;
        if (row[j] == 0) v.b0 |= bit;
        else if (row[j] == 1) v.b1 |= bit;
        else v.b2 |= bit;
    }
    return v;
}

static int generate_plus_vecs(void) {
    int count = 0;
    for (int a = 0; a < N; a++) {
        for (int b = a + 1; b < N; b++) {
            for (int c = b + 1; c < N; c++) {
                uint32_t m1 = (1u << a) | (1u << b) | (1u << c);
                for (int d = 0; d < N; d++) {
                    if (m1 & (1u << d)) continue;
                    for (int e = d + 1; e < N; e++) {
                        if (m1 & (1u << e)) continue;
                        for (int f = e + 1; f < N; f++) {
                            if (m1 & (1u << f)) continue;
                            uint32_t m2 = (1u << d) | (1u << e) | (1u << f);
                            uint32_t m0 = ALL_MASK ^ m1 ^ m2;
                            plus_vecs[count].b0 = m0;
                            plus_vecs[count].b1 = m1;
                            plus_vecs[count].b2 = m2;
                            count++;
                        }
                    }
                }
            }
        }
    }
    return count;
}

int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "Usage: %s <step3_seeds.txt> <ext_counts.txt>\n", argv[0]);
        return 1;
    }
    int gen = generate_plus_vecs();
    if (gen != N_PLUS) {
        fprintf(stderr, "ERROR: expected %d plus-vectors, got %d\n", N_PLUS, gen);
        return 1;
    }

    FILE *fin = fopen(argv[1], "r");
    if (!fin) {
        perror("fopen input");
        return 1;
    }
    FILE *fout = fopen(argv[2], "w");
    if (!fout) {
        perror("fopen output");
        fclose(fin);
        return 1;
    }

    char line[256];
    int total_codes = 0;
    while (fgets(line, sizeof(line), fin)) {
        int size = 0, idx = 0;
        if (sscanf(line, "CODE size=%d idx=%d", &size, &idx) != 2) {
            continue;
        }
        if (size < 1 || size > 19) {
            fprintf(stderr, "ERROR: invalid size %d\n", size);
            return 1;
        }
        uint8_t raw[19][N];
        for (int i = 0; i < size; i++) {
            if (!fgets(line, sizeof(line), fin)) {
                fprintf(stderr, "ERROR: unexpected EOF\n");
                return 1;
            }
            int sum = 0;
            for (int j = 0; j < N; j++) {
                if (line[j] < '0' || line[j] > '2') {
                    fprintf(stderr, "ERROR: invalid digit '%c'\n", line[j]);
                    return 1;
                }
                raw[i][j] = (uint8_t)(line[j] - '0');
                sum += raw[i][j];
            }
            if (sum % 3 != 0) {
                fprintf(stderr, "ERROR: row sum != 0 mod 3 at size=%d idx=%d row=%d\n",
                        size, idx, i);
                return 1;
            }
        }

        /* Translate by -raw[0] so row 0 is 0 */
        Vec3 rows[19];
        for (int i = 0; i < size; i++) {
            uint8_t shifted[N];
            for (int j = 0; j < N; j++) {
                shifted[j] = (uint8_t)((raw[i][j] + 3 - raw[0][j]) % 3);
            }
            rows[i] = encode_row(shifted);
        }

        /* Verify pairwise plus-compatibility */
        for (int i = 0; i < size; i++) {
            for (int j = i + 1; j < size; j++) {
                if (!plus_compat(rows[i], rows[j])) {
                    fprintf(stderr, "ERROR: pair (%d,%d) not plus-compatible at size=%d idx=%d\n",
                            i, j, size, idx);
                    return 1;
                }
            }
        }

        long long ext = 0;
        if (size == 1) {
            ext = N_PLUS;
        } else {
            Vec3 r1 = rows[1];
            for (int p = 0; p < N_PLUS; p++) {
                Vec3 v = plus_vecs[p];
                if (!plus_compat(r1, v)) continue;
                int ok = 1;
                for (int i = 2; i < size; i++) {
                    if (!plus_compat(rows[i], v)) {
                        ok = 0;
                        break;
                    }
                }
                if (ok) ext++;
            }
        }

        fprintf(fout, "%d %d %lld\n", size, idx, ext);
        total_codes++;
    }

    fclose(fin);
    fclose(fout);
    fprintf(stderr, "Processed %d codes successfully.\n", total_codes);
    return 0;
}
