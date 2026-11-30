/*
 * recount_comp.c
 *
 * Independent, nauty-free clique counter to recount |R_-(X)| and comp(X)
 * (number of (19-a)-cliques in the compatibility graph Gamma_-(X)) for
 * seed representatives X of sizes a passed on the command line.
 *
 * Usage: recount_comp <step3_seeds.txt> <output.txt> <a1> [a2 ...]
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 19
#define ALL_MASK ((1u << N) - 1u)
#define N_MINUS_BASE 12471030
#define N_CHOOSE_16_8 12870
#define MAX_SEEDS 450

typedef struct {
    uint32_t b0, b1, b2;
} Vec3;

typedef struct {
    int size;
    int idx;
    Vec3 rows[19];
    Vec3 *rminus;
    int rlen;
    int rcap;
} Seed;

static Seed seeds[MAX_SEEDS];
static int nseeds = 0;

static inline int plus_compat(Vec3 u, Vec3 v) {
    uint32_t eq = (u.b0 & v.b0) | (u.b1 & v.b1) | (u.b2 & v.b2);
    if (__builtin_popcount(eq) != 13) return 0;
    uint32_t d1 = (u.b0 & v.b1) | (u.b1 & v.b2) | (u.b2 & v.b0);
    return __builtin_popcount(d1) == 3;
}

static inline int minus_compat(Vec3 u, Vec3 v) {
    uint32_t eq = (u.b0 & v.b0) | (u.b1 & v.b1) | (u.b2 & v.b2);
    if (__builtin_popcount(eq) != 3) return 0;
    uint32_t d1 = (u.b0 & v.b1) | (u.b1 & v.b2) | (u.b2 & v.b0);
    return __builtin_popcount(d1) == 8;
}

static inline int either_compat(Vec3 u, Vec3 v) {
    uint32_t eq = (u.b0 & v.b0) | (u.b1 & v.b1) | (u.b2 & v.b2);
    int c0 = __builtin_popcount(eq);
    if (c0 == 13) {
        uint32_t d1 = (u.b0 & v.b1) | (u.b1 & v.b2) | (u.b2 & v.b0);
        return __builtin_popcount(d1) == 3;
    } else if (c0 == 3) {
        uint32_t d1 = (u.b0 & v.b1) | (u.b1 & v.b2) | (u.b2 & v.b0);
        return __builtin_popcount(d1) == 8;
    }
    return 0;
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

static void seed_push(Seed *s, Vec3 v) {
    if (s->rlen == s->rcap) {
        s->rcap = s->rcap ? s->rcap * 2 : 256;
        s->rminus = (Vec3 *)realloc(s->rminus, (size_t)s->rcap * sizeof(Vec3));
        if (!s->rminus) {
            fprintf(stderr, "OOM in seed_push\n");
            exit(1);
        }
    }
    s->rminus[s->rlen++] = v;
}

/* ---------------- Bitset exact q-clique counter ---------------- */

typedef struct {
    int n;
    int W;
    uint64_t *adj; /* n * W */
} BitGraph;

static inline int bs_popcount(const uint64_t *a, int W) {
    int s = 0;
    for (int w = 0; w < W; w++) s += __builtin_popcountll(a[w]);
    return s;
}

static long long count_cliques_rec(const BitGraph *g, const uint64_t *cand, int need) {
    int W = g->W;
    if (need == 0) return 1;
    int sz = bs_popcount(cand, W);
    if (sz < need) return 0;
    if (need == 1) return sz;
    if (need == 2) {
        long long edges = 0;
        for (int w = 0; w < W; w++) {
            uint64_t word = cand[w];
            while (word) {
                int b = __builtin_ctzll(word);
                int v = (w << 6) + b;
                const uint64_t *av = g->adj + (size_t)v * W;
                /* Count neighbors strictly after v to avoid double-counting */
                uint64_t mask_after = (~0ULL << b) ^ (1ULL << b);
                edges += __builtin_popcountll(av[w] & cand[w] & mask_after);
                for (int w2 = w + 1; w2 < W; w2++) {
                    edges += __builtin_popcountll(av[w2] & cand[w2]);
                }
                word &= word - 1;
            }
        }
        return edges;
    }

    /* Greedy sequential coloring into independent sets */
    uint64_t uncolored[64];
    uint64_t avail[64];
    uint64_t rem[64];
    uint64_t next_cand[64];
    int order[4096];
    int color[4096];

    memcpy(uncolored, cand, (size_t)W * sizeof(uint64_t));
    memcpy(rem, cand, (size_t)W * sizeof(uint64_t));

    int ord_len = 0;
    int cur_color = 0;
    while (ord_len < sz) {
        cur_color++;
        memcpy(avail, uncolored, (size_t)W * sizeof(uint64_t));
        for (int w = 0; w < W; w++) {
            while (avail[w]) {
                int b = __builtin_ctzll(avail[w]);
                int v = (w << 6) + b;
                order[ord_len] = v;
                color[ord_len] = cur_color;
                ord_len++;
                uncolored[w] &= ~(1ULL << b);
                avail[w] &= ~(1ULL << b);
                const uint64_t *av = g->adj + (size_t)v * W;
                for (int w2 = w; w2 < W; w2++) {
                    avail[w2] &= ~av[w2];
                }
            }
        }
    }

    if (cur_color < need) return 0;

    long long total = 0;
    for (int i = ord_len - 1; i >= 0; i--) {
        if (color[i] < need) break;
        int v = order[i];
        rem[v >> 6] &= ~(1ULL << (v & 63));
        const uint64_t *av = g->adj + (size_t)v * W;
        int nsz = 0;
        for (int w = 0; w < W; w++) {
            next_cand[w] = rem[w] & av[w];
            nsz += __builtin_popcountll(next_cand[w]);
        }
        if (nsz >= need - 1) {
            total += count_cliques_rec(g, next_cand, need - 1);
        }
    }
    return total;
}

static long long count_q_cliques(const Vec3 *vecs, int m, int q) {
    if (m < q) return 0;
    if (m > 4096) {
        fprintf(stderr, "ERROR: |R-|=%d exceeds buffer 4096\n", m);
        exit(1);
    }
    /* Compute degrees to sort vertices descending by degree */
    int *deg = (int *)calloc((size_t)m, sizeof(int));
    int *perm = (int *)malloc((size_t)m * sizeof(int));
    for (int i = 0; i < m; i++) perm[i] = i;
    for (int i = 0; i < m; i++) {
        for (int j = i + 1; j < m; j++) {
            if (either_compat(vecs[i], vecs[j])) {
                deg[i]++;
                deg[j]++;
            }
        }
    }
    /* Simple selection/insertion sort descending by degree */
    for (int i = 1; i < m; i++) {
        int key = perm[i];
        int dkey = deg[key];
        int j = i - 1;
        while (j >= 0 && deg[perm[j]] < dkey) {
            perm[j + 1] = perm[j];
            j--;
        }
        perm[j + 1] = key;
    }

    int W = (m + 63) / 64;
    BitGraph g;
    g.n = m;
    g.W = W;
    g.adj = (uint64_t *)calloc((size_t)m * W, sizeof(uint64_t));
    for (int i = 0; i < m; i++) {
        Vec3 vi = vecs[perm[i]];
        for (int j = i + 1; j < m; j++) {
            if (either_compat(vi, vecs[perm[j]])) {
                g.adj[(size_t)i * W + (j >> 6)] |= (1ULL << (j & 63));
                g.adj[(size_t)j * W + (i >> 6)] |= (1ULL << (i & 63));
            }
        }
    }

    uint64_t init_cand[64];
    memset(init_cand, 0, sizeof(init_cand));
    for (int i = 0; i < m; i++) {
        init_cand[i >> 6] |= (1ULL << (i & 63));
    }

    long long ans = count_cliques_rec(&g, init_cand, q);
    free(g.adj);
    free(deg);
    free(perm);
    return ans;
}

/* Self-test of count_cliques_rec against brute-force on random graphs */
static void self_test_clique_counter(void) {
    uint64_t rng = 0x123456789ABCDEFULL;
    for (int trial = 0; trial < 40; trial++) {
        int n = 16;
        uint64_t adj[16];
        memset(adj, 0, sizeof(adj));
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17;
                if (rng & 1) {
                    adj[i] |= 1ULL << j;
                    adj[j] |= 1ULL << i;
                }
            }
        }
        BitGraph g = {n, 1, adj};
        uint64_t all = (1ULL << n) - 1ULL;
        for (int q = 3; q <= 5; q++) {
            long long fast = count_cliques_rec(&g, &all, q);
            long long bf = 0;
            if (q == 3) {
                for (int a = 0; a < n; a++)
                  for (int b = a + 1; b < n; b++) if (adj[a] & (1ULL << b))
                    for (int c = b + 1; c < n; c++)
                      if ((adj[a] & (1ULL << c)) && (adj[b] & (1ULL << c))) bf++;
            } else if (q == 4) {
                for (int a = 0; a < n; a++)
                  for (int b = a + 1; b < n; b++) if (adj[a] & (1ULL << b))
                    for (int c = b + 1; c < n; c++) if ((adj[a] & (1ULL << c)) && (adj[b] & (1ULL << c)))
                      for (int d = c + 1; d < n; d++)
                        if ((adj[a] & (1ULL << d)) && (adj[b] & (1ULL << d)) && (adj[c] & (1ULL << d))) bf++;
            } else if (q == 5) {
                for (int a = 0; a < n; a++)
                  for (int b = a + 1; b < n; b++) if (adj[a] & (1ULL << b))
                    for (int c = b + 1; c < n; c++) if ((adj[a] & (1ULL << c)) && (adj[b] & (1ULL << c)))
                      for (int d = c + 1; d < n; d++) if ((adj[a] & (1ULL << d)) && (adj[b] & (1ULL << d)) && (adj[c] & (1ULL << d)))
                        for (int e = d + 1; e < n; e++)
                          if ((adj[a] & (1ULL << e)) && (adj[b] & (1ULL << e)) && (adj[c] & (1ULL << e)) && (adj[d] & (1ULL << e))) bf++;
            }
            if (fast != bf) {
                fprintf(stderr, "SELF-TEST FAILED trial=%d q=%d fast=%lld bf=%lld\n", trial, q, fast, bf);
                exit(1);
            }
        }
    }
    fprintf(stderr, "Clique counter self-test passed (40 random graphs, q=3..5).\n");
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "Usage: %s <step3_seeds.txt> <output.txt> <a1> [a2 ...]\n", argv[0]);
        return 1;
    }
    self_test_clique_counter();

    int want_a[20];
    memset(want_a, 0, sizeof(want_a));
    for (int i = 3; i < argc; i++) {
        int a = atoi(argv[i]);
        if (a < 2 || a > 18) {
            fprintf(stderr, "Invalid size %d\n", a);
            return 1;
        }
        want_a[a] = 1;
    }

    FILE *fin = fopen(argv[1], "r");
    if (!fin) { perror("fopen seeds"); return 1; }
    char line[256];
    while (fgets(line, sizeof(line), fin)) {
        int size = 0, idx = 0;
        if (sscanf(line, "CODE size=%d idx=%d", &size, &idx) != 2) continue;
        uint8_t raw[19][N];
        for (int i = 0; i < size; i++) {
            if (!fgets(line, sizeof(line), fin)) { fprintf(stderr, "EOF\n"); return 1; }
            for (int j = 0; j < N; j++) raw[i][j] = (uint8_t)(line[j] - '0');
        }
        if (!want_a[size]) continue;
        if (nseeds >= MAX_SEEDS) { fprintf(stderr, "Too many seeds\n"); return 1; }
        Seed *s = &seeds[nseeds++];
        s->size = size;
        s->idx = idx;
        s->rminus = NULL;
        s->rlen = 0;
        s->rcap = 0;
        for (int i = 0; i < size; i++) {
            uint8_t sh[N];
            for (int j = 0; j < N; j++) sh[j] = (uint8_t)((raw[i][j] + 3 - raw[0][j]) % 3);
            s->rows[i] = encode_row(sh);
        }
    }
    fclose(fin);
    fprintf(stderr, "Loaded %d target seeds. Generating R_-(X) in a single pass over 12,471,030 vectors...\n", nseeds);

    /* Group seeds by unique rows[1] to avoid repeating row-1 checks */
    Vec3 grp_r1[MAX_SEEDS];
    int grp_head[MAX_SEEDS];
    int seed_next[MAX_SEEDS];
    int ngrp = 0;
    for (int i = 0; i < nseeds; i++) {
        Vec3 r1 = seeds[i].rows[1];
        int g = -1;
        for (int j = 0; j < ngrp; j++) {
            if (grp_r1[j].b0 == r1.b0 && grp_r1[j].b1 == r1.b1 && grp_r1[j].b2 == r1.b2) {
                g = j;
                break;
            }
        }
        if (g < 0) {
            g = ngrp++;
            grp_r1[g] = r1;
            grp_head[g] = -1;
        }
        seed_next[i] = grp_head[g];
        grp_head[g] = i;
    }
    fprintf(stderr, "Distinct row-1 groups: %d\n", ngrp);

    /* Precompute all 12,870 16-bit masks with popcount 8 */
    static uint16_t masks16_8[N_CHOOSE_16_8];
    int nm = 0;
    for (uint32_t m = 0; m < (1u << 16); m++) {
        if (__builtin_popcount(m) == 8) masks16_8[nm++] = (uint16_t)m;
    }
    if (nm != N_CHOOSE_16_8) { fprintf(stderr, "Mask count error\n"); return 1; }

    long long generated = 0;
    for (int z0 = 0; z0 < N; z0++) {
        for (int z1 = z0 + 1; z1 < N; z1++) {
            for (int z2 = z1 + 1; z2 < N; z2++) {
                uint32_t m0 = (1u << z0) | (1u << z1) | (1u << z2);
                uint32_t nonz = ALL_MASK ^ m0;
                int rem[16], rp = 0;
                for (int j = 0; j < N; j++) {
                    if (nonz & (1u << j)) rem[rp++] = j;
                }
                uint32_t lo_tbl[256], hi_tbl[256];
                for (int x = 0; x < 256; x++) {
                    uint32_t lo = 0, hi = 0;
                    for (int b = 0; b < 8; b++) {
                        if (x & (1 << b)) {
                            lo |= 1u << rem[b];
                            hi |= 1u << rem[8 + b];
                        }
                    }
                    lo_tbl[x] = lo;
                    hi_tbl[x] = hi;
                }
                for (int mi = 0; mi < N_CHOOSE_16_8; mi++) {
                    uint16_t mm = masks16_8[mi];
                    uint32_t m1 = lo_tbl[mm & 255] | hi_tbl[mm >> 8];
                    uint32_t m2 = nonz ^ m1;
                    Vec3 v = {m0, m1, m2};
                    generated++;
                    for (int g = 0; g < ngrp; g++) {
                        if (!minus_compat(grp_r1[g], v)) continue;
                        for (int si = grp_head[g]; si >= 0; si = seed_next[si]) {
                            Seed *s = &seeds[si];
                            int ok = 1;
                            for (int r = 2; r < s->size; r++) {
                                if (!minus_compat(s->rows[r], v)) {
                                    ok = 0;
                                    break;
                                }
                            }
                            if (ok) seed_push(s, v);
                        }
                    }
                }
            }
        }
    }
    if (generated != N_MINUS_BASE) {
        fprintf(stderr, "ERROR: generated %lld != %d\n", generated, N_MINUS_BASE);
        return 1;
    }
    fprintf(stderr, "R_-(X) generation complete (checked %lld base vectors). Counting cliques...\n", generated);

    FILE *fout = fopen(argv[2], "w");
    if (!fout) { perror("fopen out"); return 1; }
    for (int i = 0; i < nseeds; i++) {
        Seed *s = &seeds[i];
        int need = N - s->size;
        long long comps = count_q_cliques(s->rminus, s->rlen, need);
        fprintf(fout, "%d %d %d %lld\n", s->size, s->idx, s->rlen, comps);
        fflush(fout);
        free(s->rminus);
        s->rminus = NULL;
    }
    fclose(fout);
    fprintf(stderr, "Done recounting %d seeds.\n", nseeds);
    return 0;
}
