/* Exhaustive search for the balanced Z_2-signings of a symmetric 2-(25,16,10) design inside the solution space
 * of the parity system (no SAT solver).
 *
 * Input (file argv[1], written by rowsearch_prep.py), one or more designs:
 *   DESIGN name
 *   ORDER r_0 ... r_24          rows in search order (r_0 = root of the gauge tree)
 *   SUPP s_0 ... s_24           support of row r_p as a 25-bit column mask
 *   X0 x_0 ... x_24             a particular solution n0 of the parity system (gauge fixed), row r_p as a column mask
 *   LEVEL p delta               then delta lines 'VEC w_p ... w_24': basis vectors of the solution space that vanish
 *                               on the rows r_0 .. r_(p-1) (words for the rows r_p .. r_24)
 *   END
 * The vectors of all levels form a basis in echelon form with respect to the row order, so that the restriction
 * of the affine space to the rows r_0 .. r_p is n0 + span(levels 0 .. p).
 *
 * Search: level by level; at level p all 2^delta combinations of the level-p vectors are tried; the row r_p is
 * then final and is tested against every earlier row r_s: the two rows must differ in exactly 5 of their 10
 * common columns.  A node that passes is extended.  Every element of the affine space that satisfies all row-pair
 * conditions is printed, i.e. every balanced signing in the normal form of the gauge (M M^T = 16 I for all pairs
 * of rows; the column conditions follow).  Nothing else is pruned.
 *
 * Parallel (OpenMP): the nodes that survive the levels below SPLIT are collected first and distributed.
 * usage: rowsearch INPUT [MAXSEC [FIRST LAST]]     FIRST/LAST: range of split nodes (default all), for resuming
 * Output: 'SOL name w_0 ... w_24' (row i of the design as a column mask of the minus signs, original row order);
 *         'DONE name solutions=.. complete=0|1 split_nodes=.. range=a-b done=.. seconds=.. cand=.. surv=..'
 */
#define _POSIX_C_SOURCE 200809L
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define V 25
#define MAXD 20

static char name[64];
static int order[V];
static uint32_t supp[V], x0v[V], cm[V][V];
static int delta[V];
static uint32_t vec[V][MAXD][V];
static uint32_t *tab[V]; /* tab[p][mask * (V - p) + (q - p)] */
static uint32_t *tab0[V]; /* tab0[p][mask] = tab[p][mask * (V - p)]: the words of row r_p, contiguous */
static int SPLIT = 3;
static double t_start, maxsec = 1e18;
static volatile int stop_flag = 0;

typedef struct {
    uint32_t X[V];
    uint32_t base[V];
} node_t;

static node_t *nodes;
static long nnodes = 0, capnodes = 0;
static long long g_cand[V], g_surv[V];
static long nsol = 0;

static double now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + 1e-9 * ts.tv_nsec;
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
    }
}

static void collect(int p, uint32_t *X, uint32_t *base) {
    if (p == SPLIT) {
        if (nnodes == capnodes) {
            capnodes = capnodes ? 2 * capnodes : 1024;
            nodes = realloc(nodes, capnodes * sizeof(node_t));
        }
        memcpy(nodes[nnodes].X, X, sizeof(uint32_t) * V);
        memcpy(nodes[nnodes].base, base, sizeof(uint32_t) * V);
        nnodes++;
        return;
    }
    int w = V - p;
    size_t n = (size_t)1 << delta[p];
    uint32_t nb[V];
    for (size_t m = 0; m < n; m++) {
        const uint32_t *t = tab[p] + m * w;
        uint32_t r = base[p] ^ t[0];
        int ok = 1;
        g_cand[p]++;
        for (int s = 0; s < p && ok; s++)
            if (__builtin_popcount((r ^ X[s]) & cm[s][p]) != 5) ok = 0;
        if (!ok) continue;
        g_surv[p]++;
        X[p] = r;
        for (int q = p + 1; q < V; q++) nb[q] = base[q] ^ t[q - p];
        collect(p + 1, X, nb);
    }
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
    int w = V - p;
    size_t n = (size_t)1 << delta[p];
    uint32_t nb[V];
    const uint32_t bp = base[p];
    const uint32_t *tp = tab[p];
    const uint32_t *t0 = tab0[p];
    cand[p] += (long long)n;
    for (size_t m = 0; m < n; m++) {
        uint32_t r = bp ^ t0[m];
        int ok = 1;
        for (int s = 0; s < p; s++)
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
        nnodes = 0;
        nsol = 0;
        memset(g_cand, 0, sizeof g_cand);
        memset(g_surv, 0, sizeof g_surv);
        uint32_t X[V], base[V];
        memcpy(base, x0v, sizeof base);
        collect(0, X, base);
        long a = first, b = (last < 0 || last > nnodes) ? nnodes : last;
        if (a > b) a = b;
        long done = 0;
        stop_flag = 0;
#pragma omp parallel
        {
            long long cand[V], surv[V];
            memset(cand, 0, sizeof cand);
            memset(surv, 0, sizeof surv);
#pragma omp for schedule(dynamic, 1) nowait
            for (long t = a; t < b; t++) {
                if (stop_flag) continue;
                if (now() - t_start > maxsec) {
                    stop_flag = 1;
                    continue;
                }
                uint32_t Xl[V];
                memcpy(Xl, nodes[t].X, sizeof Xl);
                search(SPLIT, Xl, nodes[t].base, cand, surv);
#pragma omp atomic
                done++;
            }
#pragma omp critical
            for (int p = 0; p < V; p++) {
                g_cand[p] += cand[p];
                g_surv[p] += surv[p];
            }
        }
        printf("DONE %s solutions=%ld complete=%d split_nodes=%ld range=%ld-%ld done=%ld seconds=%.1f threads=%d cand=",
               name, nsol, (done == b - a && a == 0 && b == nnodes) ? 1 : 0, nnodes, a, b, done, now() - t0,
               omp_get_max_threads());
        for (int p = 0; p < V; p++) printf("%lld%c", g_cand[p], p == V - 1 ? ' ' : ',');
        printf("surv=");
        for (int p = 0; p < V; p++) printf("%lld%c", g_surv[p], p == V - 1 ? '\n' : ',');
        fflush(stdout);
        for (int p = 0; p < V; p++) {
            free(tab[p]);
            free(tab0[p]);
        }
    }
    fclose(f);
    return 0;
}
