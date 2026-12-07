/* z7assign_anneal.c -- annealing for "one edge from each sigma-orbit".
 *
 * sigma : (r,x) -> (r,x+1), inf fixed (type 7^7 1^1) has 175 orbits on the edges of K_50, each of
 * size 7.  A graph H0 containing exactly one edge of every orbit has 175 edges and its seven
 * translates sigma^k(H0) partition E(K_50).  They are Hoffman-Singleton graphs iff H0 is 7-regular
 * with no triangle and no 4-cycle.
 * State: residue c[O] in Z_7 for each orbit O.  Energy = wdeg * sum_v (deg(v)-7)^2 + #C3 + #C4.
 * A move changes one residue (removes one edge, adds one edge); deltas via 64-bit adjacency masks.
 *
 * usage: z7assign_anneal seed iters T0 T1 wdeg nruns outprefix
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

#define N 50
#define NO 175
static int ou[NO][7], ov[NO][7], cur[NO];
static uint64_t adj[N];
static int deg[N];
static uint64_t rs[2];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnd(void) { uint64_t s0 = rs[0], s1 = rs[1], r = s0 + s1; s1 ^= s0; rs[0] = rotl(s0, 24) ^ s1 ^ (s1 << 16); rs[1] = rotl(s1, 37); return r; }
static inline uint32_t rndn(uint32_t n) { return (uint32_t)(((rnd() >> 32) * (uint64_t)n) >> 32); }
static inline double rndu(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static inline long cyc_through(int u, int v) {      /* #C3 + #C4 through the (absent) edge uv */
    long c = __builtin_popcountll(adj[u] & adj[v]);
    uint64_t m = adj[u], nu = ~(1ULL << u);
    while (m) { int a = __builtin_ctzll(m); m &= m - 1; c += __builtin_popcountll(adj[a] & adj[v] & nu); }
    return c;
}
static void full(long *pd, long *pc3, long *pc4) {
    long d = 0, c3 = 0, c4 = 0;
    for (int v = 0; v < N; v++) d += (long)(deg[v] - 7) * (deg[v] - 7);
    for (int u = 0; u < N; u++) for (int v = u + 1; v < N; v++) {
        int c = __builtin_popcountll(adj[u] & adj[v]);
        if ((adj[u] >> v) & 1) c3 += c;
        c4 += (long)c * (c - 1) / 2;
    }
    *pd = d; *pc3 = c3 / 3; *pc4 = c4 / 2;
}

int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage: %s seed iters T0 T1 wdeg nruns outprefix\n", argv[0]); return 1; }
    uint64_t seed = strtoull(argv[1], 0, 10);
    long iters = atol(argv[2]);
    double T0 = atof(argv[3]), T1 = atof(argv[4]);
    long wdeg = atol(argv[5]);
    int nruns = atoi(argv[6]);
    const char *pref = argv[7];
    rs[0] = seed * 0x9E3779B97F4A7C15ULL + 1; rs[1] = seed ^ 0xD1B54A32D192ED03ULL;
    for (int i = 0; i < 20; i++) rnd();
    int no = 0;
    for (int r = 0; r < 7; r++) { for (int k = 0; k < 7; k++) { ou[no][k] = 49; ov[no][k] = 7 * r + k; } no++; }
    for (int r = 0; r < 7; r++) for (int d = 1; d <= 3; d++) { for (int k = 0; k < 7; k++) { ou[no][k] = 7 * r + k; ov[no][k] = 7 * r + (k + d) % 7; } no++; }
    for (int r = 0; r < 7; r++) for (int s = r + 1; s < 7; s++) for (int d = 0; d < 7; d++) { for (int k = 0; k < 7; k++) { ou[no][k] = 7 * r + k; ov[no][k] = 7 * s + (k + d) % 7; } no++; }
    if (no != NO) { fprintf(stderr, "orbit count %d\n", no); return 1; }
    long gbest = 1L << 60;
    for (int run = 0; run < nruns; run++) {
        memset(adj, 0, sizeof adj); memset(deg, 0, sizeof deg);
        for (int o = 0; o < NO; o++) { cur[o] = rndn(7); int u = ou[o][cur[o]], v = ov[o][cur[o]]; adj[u] |= 1ULL << v; adj[v] |= 1ULL << u; deg[u]++; deg[v]++; }
        long d, c3, c4; full(&d, &c3, &c4);
        long E = wdeg * d + c3 + c4, best = E;
        double lr = log(T1 / T0);
        double T = T0;
        for (long it = 0; it < iters; it++) {
            if ((it & 0xFFFF) == 0) T = T0 * exp(lr * (double)it / (double)iters);
            int o = rndn(NO), nc = (cur[o] + 1 + rndn(6)) % 7;
            int u = ou[o][cur[o]], v = ov[o][cur[o]], a = ou[o][nc], b = ov[o][nc];
            long dE = 0;
            adj[u] &= ~(1ULL << v); adj[v] &= ~(1ULL << u);
            dE -= cyc_through(u, v);
            dE += wdeg * (2 * (7 - deg[u]) + 1 + 2 * (7 - deg[v]) + 1);   /* (d-1-7)^2-(d-7)^2 = 2(7-d)+1 */
            deg[u]--; deg[v]--;
            dE += cyc_through(a, b);
            dE += wdeg * (2 * (deg[a] - 7) + 1 + 2 * (deg[b] - 7) + 1);   /* (d+1-7)^2-(d-7)^2 = 2(d-7)+1 */
            if (dE <= 0 || rndu() < exp(-(double)dE / T)) {
                adj[a] |= 1ULL << b; adj[b] |= 1ULL << a; deg[a]++; deg[b]++; cur[o] = nc; E += dE;
                if (E < best) {
                    best = E;
                    if (E == 0) break;
                }
            } else {
                deg[u]++; deg[v]++; adj[u] |= 1ULL << v; adj[v] |= 1ULL << u;
            }
        }
        full(&d, &c3, &c4);
        long Echk = wdeg * d + c3 + c4;
        printf("run %d: final E=%ld (recomputed %ld: degpen=%ld C3=%ld C4=%ld) best=%ld\n", run, E, Echk, d, c3, c4, best);
        fflush(stdout);
        if (E != Echk) { printf("ENERGY MISMATCH\n"); return 1; }
        if (best < gbest) gbest = best;
        if (Echk == 0) {
            char fn[512]; snprintf(fn, sizeof fn, "%s_seed%llu_run%d.edges", pref, (unsigned long long)seed, run);
            FILE *f = fopen(fn, "w");
            for (int o = 0; o < NO; o++) fprintf(f, "%d %d\n", ou[o][cur[o]], ov[o][cur[o]]);
            fclose(f);
            printf("SOLUTION written to %s\n", fn);
            return 0;
        }
    }
    printf("BEST over %d runs: %ld\n", nruns, gbest);
    return 0;
}
