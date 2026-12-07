/* Exhaustive search for the balanced Z_2-signings of a symmetric 2-(25,16,10) design inside the solution space
 * of the parity system: the same search as rowsearch.c (same input format, same tree, same survivors per level),
 * with one change in how the candidates of a level are generated.
 *
 * In rowsearch.c every one of the 2^delta combinations of the level-p vectors is tested against all earlier rows.
 * Here the rows r_0 and r_1 are fixed in an outer loop (one 'outer node' per survivor of level 1).  Inside an
 * outer node the test of a candidate for row r_p against r_0 and r_1 depends only on the value of the row before
 * the level-p vectors are added (the 'base' of the row, a 16-bit pattern on its support).  For every base that
 * occurs, the list of combinations that pass the tests against r_0 and r_1 is computed once and reused; the
 * candidates of a node are then the entries of that list, tested against the rows r_2 .. r_(p-1).
 * A candidate is dropped only if it fails the test against some earlier row, as before.
 *
 * usage: rowsearch2 INPUT [MAXSEC [FIRST LAST]]     FIRST/LAST: range of outer nodes (default all)
 * Output: 'SOL name w_0 ... w_24'   minus signs of row i as a column mask (original row order)
 *         'PROG name outer=i/n seconds=.. solutions=..'   after every outer node
 *         'DONE name solutions=.. complete=0|1 outer_nodes=.. range=a-b done=.. seconds=.. threads=.. lists=..
 *               cand=.. surv=..'   cand = candidates tested per level (after the list filter), surv = survivors
 */
#define _POSIX_C_SOURCE 200809L
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define V 25
#define MAXD 16
#define KEYS 65536

static char name[64];
static int order[V];
static uint32_t supp[V], x0v[V], cm[V][V];
static int delta[V];
static uint32_t vec[V][MAXD][V];
static uint32_t *tab[V];  /* tab[p][mask * (V - p) + (q - p)] */
static uint32_t *tab0[V]; /* tab0[p][mask]: the word of row r_p */
static int scol[V][16];   /* the 16 support columns of row r_p */
static double t_start, maxsec = 1e18;
static volatile int stop_flag = 0;

static uint16_t **lptr[V]; /* lptr[p][key] */
static int *llen[V];
static unsigned char *lready[V];
static omp_lock_t llock[V];
static long long nlists = 0;
static uint32_t X0g, X1g; /* the rows r_0, r_1 of the current outer node */
static long nsol = 0;

static double now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + 1e-9 * ts.tv_nsec;
}

static inline uint32_t compress(int p, uint32_t r) {
    uint32_t k = 0;
    for (int t = 0; t < 16; t++) k |= ((r >> scol[p][t]) & 1u) << t;
    return k;
}

static inline uint32_t expand(int p, uint32_t k) {
    uint32_t r = 0;
    for (int t = 0; t < 16; t++) r |= ((k >> t) & 1u) << scol[p][t];
    return r;
}

static void build_tables(void) {
    for (int p = 0; p < V; p++) {
        int d = delta[p], w = V - p;
        size_t n = (size_t)1 << d;
        tab[p] = malloc(n * w * sizeof(uint32_t));
        for (int q = 0; q < w; q++) tab[p][q] = 0;
        for (size_t m = 1; m < n; m++) {
            int b = __builtin_ctzll(m);
            size_t prev = m & (m - 1);
            for (int q = 0; q < w; q++) tab[p][m * w + q] = tab[p][prev * w + q] ^ vec[p][b][p + q];
        }
        tab0[p] = malloc(n * sizeof(uint32_t));
        for (size_t m = 0; m < n; m++) tab0[p][m] = tab[p][m * w];
        int t = 0;
        for (int c = 0; c < V; c++)
            if ((supp[p] >> c) & 1) scol[p][t++] = c;
        if (t != 16) {
            fprintf(stderr, "support of size %d\n", t);
            exit(3);
        }
        lptr[p] = calloc(KEYS, sizeof(uint16_t *));
        llen[p] = calloc(KEYS, sizeof(int));
        lready[p] = calloc(KEYS, 1);
        omp_init_lock(&llock[p]);
    }
}

static void free_lists(void) {
    for (int p = 0; p < V; p++)
        for (int k = 0; k < KEYS; k++)
            if (lready[p][k]) {
                free(lptr[p][k]);
                lptr[p][k] = NULL;
                llen[p][k] = 0;
                lready[p][k] = 0;
            }
}

/* list of the combinations m of the level-p vectors for which base ^ tab0[p][m] passes the tests against the rows
 * r_0 and r_1 of the current outer node (p >= 2) */
static inline const uint16_t *get_list(int p, uint32_t base, int *len) {
    uint32_t key = compress(p, base);
    if (!__atomic_load_n(&lready[p][key], __ATOMIC_ACQUIRE)) {
        omp_set_lock(&llock[p]);
        if (!lready[p][key]) {
            size_t n = (size_t)1 << delta[p];
            uint16_t *buf = malloc((n ? n : 1) * sizeof(uint16_t));
            int cnt = 0;
            const uint32_t *t0 = tab0[p];
            const uint32_t c0 = cm[0][p], c1 = cm[1][p];
            for (size_t m = 0; m < n; m++) {
                uint32_t r = base ^ t0[m];
                if (__builtin_popcount((r ^ X0g) & c0) == 5 && __builtin_popcount((r ^ X1g) & c1) == 5)
                    buf[cnt++] = (uint16_t)m;
            }
            uint16_t *fin = realloc(buf, (cnt ? cnt : 1) * sizeof(uint16_t));
            lptr[p][key] = fin ? fin : buf;
            llen[p][key] = cnt;
#pragma omp atomic
            nlists++;
            __atomic_store_n(&lready[p][key], 1, __ATOMIC_RELEASE);
        }
        omp_unset_lock(&llock[p]);
    }
    *len = llen[p][key];
    return lptr[p][key];
}

static void search(int p, uint32_t *X, const uint32_t *base, long long *cand, long long *surv) {
    if (p == V) {
#pragma omp critical
        {
            nsol++;
            uint32_t out[V];
            for (int q = 0; q < V; q++) out[order[q]] = X[q];
            printf("SOL %s", name);
            for (int i = 0; i < V; i++) printf(" %u", out[i]);
            printf("\n");
            fflush(stdout);
        }
        return;
    }
    int w = V - p, len;
    const uint32_t bp = base[p];
    if ((bp & ~supp[p]) != 0) return; /* cannot happen: the space lives on the support */
    const uint16_t *L = get_list(p, bp, &len);
    const uint32_t *tp = tab[p];
    const uint32_t *t0 = tab0[p];
    uint32_t nb[V];
    cand[p] += len;
    for (int a = 0; a < len; a++) {
        size_t m = L[a];
        uint32_t r = bp ^ t0[m];
        int ok = 1;
        for (int s = 2; s < p; s++)
            if (__builtin_popcount((r ^ X[s]) & cm[s][p]) != 5) {
                ok = 0;
                break;
            }
        if (!ok) continue;
        surv[p]++;
        X[p] = r;
        const uint32_t *t = tp + m * w;
        for (int q = p + 1; q < V; q++) nb[q] = base[q] ^ t[q - p];
        search(p + 1, X, nb, cand, surv);
    }
}

static int read_design(FILE *f) {
    char key[64];
    if (fscanf(f, "%63s", key) != 1) return 0;
    if (strcmp(key, "DESIGN")) return 0;
    if (fscanf(f, "%63s", name) != 1) return 0;
    if (fscanf(f, "%63s", key) != 1 || strcmp(key, "ORDER")) return 0;
    for (int p = 0; p < V; p++)
        if (fscanf(f, "%d", &order[p]) != 1) return 0;
    if (fscanf(f, "%63s", key) != 1 || strcmp(key, "SUPP")) return 0;
    for (int p = 0; p < V; p++)
        if (fscanf(f, "%u", &supp[p]) != 1) return 0;
    if (fscanf(f, "%63s", key) != 1 || strcmp(key, "X0")) return 0;
    for (int p = 0; p < V; p++)
        if (fscanf(f, "%u", &x0v[p]) != 1) return 0;
    memset(vec, 0, sizeof vec);
    for (int p = 0; p < V; p++) {
        int pp;
        if (fscanf(f, "%63s %d %d", key, &pp, &delta[p]) != 3 || strcmp(key, "LEVEL") || pp != p) return 0;
        if (delta[p] > MAXD) {
            fprintf(stderr, "delta too large\n");
            exit(3);
        }
        for (int k = 0; k < delta[p]; k++) {
            if (fscanf(f, "%63s", key) != 1 || strcmp(key, "VEC")) return 0;
            for (int q = p; q < V; q++)
                if (fscanf(f, "%u", &vec[p][k][q]) != 1) return 0;
        }
    }
    if (fscanf(f, "%63s", key) != 1 || strcmp(key, "END")) return 0;
    for (int p = 0; p < V; p++)
        for (int q = 0; q < V; q++) cm[p][q] = supp[p] & supp[q];
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    FILE *f = fopen(argv[1], "r");
    if (!f) return 2;
    if (argc > 2) maxsec = atof(argv[2]);
    long first = 0, last = -1;
    if (argc > 4) {
        first = atol(argv[3]);
        last = atol(argv[4]);
    }
    t_start = now();
    while (read_design(f)) {
        double t0 = now();
        build_tables();
        nsol = 0;
        nlists = 0;
        long long g_cand[V], g_surv[V];
        memset(g_cand, 0, sizeof g_cand);
        memset(g_surv, 0, sizeof g_surv);
        if (delta[0] != 0) {
            fprintf(stderr, "level 0 must have no free vector\n");
            exit(3);
        }
        /* level 0 (root row, fixed) and level 1: the outer nodes */
        uint32_t r0 = x0v[0];
        g_cand[0] = g_surv[0] = 1;
        size_t n1 = (size_t)1 << delta[1];
        uint32_t *outer_row = malloc(n1 * sizeof(uint32_t));
        size_t *outer_mask = malloc(n1 * sizeof(size_t));
        long nouter = 0;
        for (size_t m = 0; m < n1; m++) {
            uint32_t r = x0v[1] ^ tab0[1][m];
            g_cand[1]++;
            if (__builtin_popcount((r ^ r0) & cm[0][1]) != 5) continue;
            g_surv[1]++;
            outer_row[nouter] = r;
            outer_mask[nouter] = m;
            nouter++;
        }
        long a = first, b = (last < 0 || last > nouter) ? nouter : last;
        if (a > b) a = b;
        long done = 0;
        stop_flag = 0;
        for (long o = a; o < b && !stop_flag; o++) {
            uint32_t base2[V];
            const uint32_t *t = tab[1] + outer_mask[o] * (V - 1);
            base2[0] = r0;
            base2[1] = outer_row[o];
            for (int q = 2; q < V; q++) base2[q] = x0v[q] ^ t[q - 1];
            X0g = r0;
            X1g = outer_row[o];
            /* level 2: the list for its base is the set of survivors; one task per survivor */
            int len2;
            const uint16_t *L2 = get_list(2, base2[2], &len2);
            g_cand[2] += len2;
            g_surv[2] += len2;
            int interrupted = 0;
#pragma omp parallel
            {
                long long cand[V], surv[V];
                memset(cand, 0, sizeof cand);
                memset(surv, 0, sizeof surv);
#pragma omp for schedule(dynamic, 1) nowait
                for (int e = 0; e < len2; e++) {
                    if (stop_flag) continue;
                    if (now() - t_start > maxsec) {
                        stop_flag = 1;
                        continue;
                    }
                    uint32_t Xl[V], nb[V];
                    size_t m = L2[e];
                    Xl[0] = r0;
                    Xl[1] = outer_row[o];
                    Xl[2] = base2[2] ^ tab0[2][m];
                    const uint32_t *t2 = tab[2] + m * (V - 2);
                    for (int q = 3; q < V; q++) nb[q] = base2[q] ^ t2[q - 2];
                    search(3, Xl, nb, cand, surv);
                }
#pragma omp critical
                for (int p = 0; p < V; p++) {
                    g_cand[p] += cand[p];
                    g_surv[p] += surv[p];
                }
            }
            if (stop_flag) interrupted = 1;
            free_lists();
            if (!interrupted) {
                done++;
                printf("PROG %s outer=%ld/%ld seconds=%.1f solutions=%ld\n", name, o + 1, nouter, now() - t0, nsol);
                fflush(stdout);
            }
        }
        printf("DONE %s solutions=%ld complete=%d outer_nodes=%ld range=%ld-%ld done=%ld seconds=%.1f threads=%d lists=%lld cand=",
               name, nsol, (done == b - a && a == 0 && b == nouter) ? 1 : 0, nouter, a, b, done, now() - t0,
               omp_get_max_threads(), nlists);
        for (int p = 0; p < V; p++) printf("%lld%c", g_cand[p], p == V - 1 ? ' ' : ',');
        printf("surv=");
        for (int p = 0; p < V; p++) printf("%lld%c", g_surv[p], p == V - 1 ? '\n' : ',');
        fflush(stdout);
        free(outer_row);
        free(outer_mask);
        for (int p = 0; p < V; p++) {
            free(tab[p]);
            free(tab0[p]);
            free(lptr[p]);
            free(llen[p]);
            free(lready[p]);
            omp_destroy_lock(&llock[p]);
        }
    }
    fclose(f);
    return 0;
}
