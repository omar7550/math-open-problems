/* Independent column-oriented exhaustive solver for balanced Z_2-signings of symmetric 2-(25,16,10) designs.
 *
 * Algorithmic differences from the bundle's rowsearch.c / rowsearch2.c:
 *   1. Standalone C program reading d25.jsonl directly (no shared prep code or file format).
 *   2. Column-by-column orientation: assigns columns c_0..c_24 and checks M^T M = 16 I directly.
 *   3. Star-DFS spanning tree rooted at a block (column) c_0 (all 16 incidences of c_0, then
 *      reverse-order DFS to span the remaining 33 vertices), verified acyclic and spanning.
 *   4. Independent 400-bit GF(2) RREF solver + internal verification of all 649 equations and
 *      echelon basis before search begins.
 *   5. POSIX pthreads parallelism with ARM64 NEON 4-wide vectorized filtering against the first
 *      three fixed columns (no 65536-entry base cache).
 *   6. Full integer verification of M M^T = 16 I, M^T M = 16 I, and support(M) = D for every solution.
 */
#define _POSIX_C_SOURCE 200809L
#include <math.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#ifdef __ARM_NEON
#include <arm_neon.h>
#endif

#define V 25
#define NV 400
#define NW 7 /* 7 * 64 = 448 >= 400 */
#define MAXD 20

typedef struct {
    char name[64];
    uint8_t D[V][V];
} Design;

typedef struct {
    uint64_t w[NW];
    uint8_t rhs;
} Eq;

typedef struct {
    int root_col;
    int order[V];         /* order[p] = original column index at level p */
    uint32_t csupp[V];    /* csupp[p] = 25-bit row support mask of column order[p] */
    uint32_t cm[V][V];    /* cm[p][q] = csupp[p] & csupp[q] */
    uint32_t x0[V];       /* particular solution in column-order words */
    int delta[V];
    uint32_t vec[V][MAXD][V];
    int dim;
    double log2_total_cand;
} Problem;

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + 1e-9 * ts.tv_nsec;
}

static inline void bit_set(uint64_t *w, int b) { w[b >> 6] |= (uint64_t)1 << (b & 63); }
static inline int bit_get(const uint64_t *w, int b) { return (int)((w[b >> 6] >> (b & 63)) & 1); }
static inline void vec_xor(uint64_t *dst, const uint64_t *src) {
    for (int k = 0; k < NW; k++) dst[k] ^= src[k];
}
static inline int dot_mod2(const uint64_t *a, const uint64_t *b) {
    int s = 0;
    for (int k = 0; k < NW; k++) s ^= __builtin_popcountll(a[k] & b[k]);
    return s & 1;
}

/* Verify D is a symmetric 2-(25,16,10) design. */
static void verify_design(const Design *des) {
    for (int i = 0; i < V; i++) {
        int rs = 0, cs = 0;
        for (int j = 0; j < V; j++) {
            rs += des->D[i][j];
            cs += des->D[j][i];
        }
        if (rs != 16 || cs != 16) {
            fprintf(stderr, "ERROR: %s weight mismatch (%d, %d)\n", des->name, rs, cs);
            exit(2);
        }
    }
    for (int i = 0; i < V; i++) {
        for (int j = i + 1; j < V; j++) {
            int rm = 0, cm = 0;
            for (int k = 0; k < V; k++) {
                rm += des->D[i][k] & des->D[j][k];
                cm += des->D[k][i] & des->D[k][j];
            }
            if (rm != 10 || cm != 10) {
                fprintf(stderr, "ERROR: %s meet mismatch (%d, %d)\n", des->name, rm, cm);
                exit(2);
            }
        }
    }
}

/* Build star-DFS spanning tree rooted at column c0 (vertices 0..24 = rows, 25..49 = cols). */
static void build_star_dfs_tree(const uint8_t D[V][V], int c0, int tree_r[2 * V - 1], int tree_c[2 * V - 1]) {
    uint8_t vis[2 * V];
    memset(vis, 0, sizeof vis);
    int stack[2 * V], sp = 0;
    int te = 0;

    vis[V + c0] = 1;
    /* Star around column c0 in reverse row order */
    for (int i = V - 1; i >= 0; i--) {
        if (D[i][c0]) {
            vis[i] = 1;
            tree_r[te] = i;
            tree_c[te] = c0;
            te++;
            stack[sp++] = i;
        }
    }
    /* Reverse-order DFS for the remaining 33 vertices */
    while (sp > 0) {
        int u = stack[--sp];
        if (u < V) {
            for (int c = V - 1; c >= 0; c--) {
                if (D[u][c] && !vis[V + c]) {
                    vis[V + c] = 1;
                    tree_r[te] = u;
                    tree_c[te] = c;
                    te++;
                    stack[sp++] = V + c;
                }
            }
        } else {
            int c = u - V;
            for (int i = V - 1; i >= 0; i--) {
                if (D[i][c] && !vis[i]) {
                    vis[i] = 1;
                    tree_r[te] = i;
                    tree_c[te] = c;
                    te++;
                    stack[sp++] = i;
                }
            }
        }
    }
    if (te != 2 * V - 1) {
        fprintf(stderr, "ERROR: spanning tree has %d edges (expected 49)\n", te);
        exit(2);
    }
    /* Independent union-find check: acyclic + single connected component */
    int parent[2 * V];
    for (int u = 0; u < 2 * V; u++) parent[u] = u;
    for (int e = 0; e < te; e++) {
        int r = tree_r[e], c = tree_c[e];
        if (!D[r][c]) {
            fprintf(stderr, "ERROR: non-incidence in tree\n");
            exit(2);
        }
        int a = r, b = V + c;
        while (parent[a] != a) a = parent[a];
        while (parent[b] != b) b = parent[b];
        if (a == b) {
            fprintf(stderr, "ERROR: cycle in spanning tree\n");
            exit(2);
        }
        parent[a] = b;
    }
    int root0 = 0;
    while (parent[root0] != root0) root0 = parent[root0];
    for (int u = 1; u < 2 * V; u++) {
        int a = u;
        while (parent[a] != a) a = parent[a];
        if (a != root0) {
            fprintf(stderr, "ERROR: tree does not span all vertices\n");
            exit(2);
        }
    }
}

/* Compute GF(2) rank of `n` vectors, each masked to columns in `col_used[25]`. */
static int col_proj_rank(const uint32_t (*bcols)[V], int n, const uint8_t col_used[V]) {
    uint32_t piv[V * V]; /* wait: 25*25 = 625 bits -> use uint32_t[25] per pivot */
    (void)piv;
    /* Simpler: at most 75 vectors, each is 25 uint32_t words masked by col_used */
    uint32_t mat[128][V];
    int n_piv = 0;
    int piv_c[128], piv_b[128];
    for (int i = 0; i < n; i++) {
        uint32_t v[V];
        for (int c = 0; c < V; c++) v[c] = col_used[c] ? bcols[i][c] : 0;
        for (int p = 0; p < n_piv; p++) {
            if ((v[piv_c[p]] >> piv_b[p]) & 1u) {
                for (int c = 0; c < V; c++) v[c] ^= mat[p][c];
            }
        }
        int fc = -1, fb = -1;
        for (int c = 0; c < V; c++) {
            if (v[c]) {
                fc = c;
                fb = __builtin_ctz(v[c]);
                break;
            }
        }
        if (fc >= 0) {
            memcpy(mat[n_piv], v, sizeof v);
            piv_c[n_piv] = fc;
            piv_b[n_piv] = fb;
            n_piv++;
        }
    }
    return n_piv;
}

/* Prepare the column-echelonized parity problem for design `des` and root column `c0`.
 * Returns 1 if parity system is consistent, 0 if inconsistent. */
static int prepare_problem(const Design *des, int c0, Problem *prob) {
    memset(prob, 0, sizeof *prob);
    prob->root_col = c0;

    int var_id[V][V], var_r[NV], var_c[NV];
    int nv = 0;
    for (int i = 0; i < V; i++) {
        for (int c = 0; c < V; c++) {
            if (des->D[i][c]) {
                var_id[i][c] = nv;
                var_r[nv] = i;
                var_c[nv] = c;
                nv++;
            } else {
                var_id[i][c] = -1;
            }
        }
    }
    if (nv != NV) {
        fprintf(stderr, "ERROR: expected 400 incidences, got %d\n", nv);
        exit(2);
    }

    int tree_r[2 * V - 1], tree_c[2 * V - 1];
    build_star_dfs_tree(des->D, c0, tree_r, tree_c);

    const int NEQ = 300 + 300 + 49;
    Eq orig_eqs[649];
    memset(orig_eqs, 0, sizeof orig_eqs);
    int ne = 0;
    /* 300 row-pair parity equations */
    for (int i = 0; i < V; i++) {
        for (int j = i + 1; j < V; j++) {
            for (int c = 0; c < V; c++) {
                if (des->D[i][c] && des->D[j][c]) {
                    bit_set(orig_eqs[ne].w, var_id[i][c]);
                    bit_set(orig_eqs[ne].w, var_id[j][c]);
                }
            }
            orig_eqs[ne].rhs = 1;
            ne++;
        }
    }
    /* 300 column-pair parity equations */
    for (int c1 = 0; c1 < V; c1++) {
        for (int c2 = c1 + 1; c2 < V; c2++) {
            for (int i = 0; i < V; i++) {
                if (des->D[i][c1] && des->D[i][c2]) {
                    bit_set(orig_eqs[ne].w, var_id[i][c1]);
                    bit_set(orig_eqs[ne].w, var_id[i][c2]);
                }
            }
            orig_eqs[ne].rhs = 1;
            ne++;
        }
    }
    /* 49 star-DFS tree gauge equations */
    for (int e = 0; e < 2 * V - 1; e++) {
        bit_set(orig_eqs[ne].w, var_id[tree_r[e]][tree_c[e]]);
        orig_eqs[ne].rhs = 0;
        ne++;
    }
    if (ne != NEQ) exit(2);

    /* RREF over GF(2) */
    Eq rref[649];
    memcpy(rref, orig_eqs, sizeof rref);
    int piv_row_for_col[NV];
    for (int j = 0; j < NV; j++) piv_row_for_col[j] = -1;
    int row = 0;
    for (int col = 0; col < NV && row < NEQ; col++) {
        int sel = -1;
        for (int r = row; r < NEQ; r++) {
            if (bit_get(rref[r].w, col)) {
                sel = r;
                break;
            }
        }
        if (sel < 0) continue;
        if (sel != row) {
            Eq tmp = rref[sel];
            rref[sel] = rref[row];
            rref[row] = tmp;
        }
        for (int r = 0; r < NEQ; r++) {
            if (r != row && bit_get(rref[r].w, col)) {
                vec_xor(rref[r].w, rref[row].w);
                rref[r].rhs ^= rref[row].rhs;
            }
        }
        piv_row_for_col[col] = row;
        row++;
    }
    /* Check consistency */
    for (int r = row; r < NEQ; r++) {
        if (rref[r].rhs) return 0;
    }

    int dim = NV - row;
    if (dim > 120) {
        fprintf(stderr, "ERROR: unexpected dim %d\n", dim);
        exit(2);
    }
    prob->dim = dim;

    /* Extract particular solution x0 and basis vectors (in 400-bit form) */
    uint64_t x0_bits[NW];
    memset(x0_bits, 0, sizeof x0_bits);
    for (int col = 0; col < NV; col++) {
        int pr = piv_row_for_col[col];
        if (pr >= 0 && rref[pr].rhs) bit_set(x0_bits, col);
    }

    uint64_t basis_bits[128][NW];
    memset(basis_bits, 0, sizeof basis_bits);
    int nb = 0;
    for (int fr = 0; fr < NV; fr++) {
        if (piv_row_for_col[fr] >= 0) continue;
        bit_set(basis_bits[nb], fr);
        for (int col = 0; col < NV; col++) {
            int pr = piv_row_for_col[col];
            if (pr >= 0 && bit_get(rref[pr].w, fr)) {
                bit_set(basis_bits[nb], col);
            }
        }
        nb++;
    }
    if (nb != dim) exit(2);

    /* Verify x0_bits and every basis vector against ALL 649 original equations */
    for (int e = 0; e < NEQ; e++) {
        if (dot_mod2(orig_eqs[e].w, x0_bits) != orig_eqs[e].rhs) {
            fprintf(stderr, "ERROR: x0 fails eq %d\n", e);
            exit(2);
        }
        for (int b = 0; b < dim; b++) {
            if (dot_mod2(orig_eqs[e].w, basis_bits[b]) != 0) {
                fprintf(stderr, "ERROR: basis %d fails eq %d\n", b, e);
                exit(2);
            }
        }
    }

    /* Convert x0 and basis into 25 column-words (indexed by original column c) */
    uint32_t x0_col[V];
    memset(x0_col, 0, sizeof x0_col);
    uint32_t b_col[128][V];
    memset(b_col, 0, sizeof b_col);
    for (int v = 0; v < NV; v++) {
        int r = var_r[v], c = var_c[v];
        if (bit_get(x0_bits, v)) x0_col[c] |= (1u << r);
        for (int b = 0; b < dim; b++) {
            if (bit_get(basis_bits[b], v)) b_col[b][c] |= (1u << r);
        }
    }

    /* Greedy column order starting at c0 (minimize cumulative rank, tie-break reverse index) */
    uint8_t used[V];
    memset(used, 0, sizeof used);
    prob->order[0] = c0;
    used[c0] = 1;
    int dims[V];
    dims[0] = col_proj_rank((const uint32_t(*)[V])b_col, dim, used);
    for (int t = 1; t < V; t++) {
        int best_c = -1, best_d = 9999;
        for (int c = V - 1; c >= 0; c--) {
            if (used[c]) continue;
            used[c] = 1;
            int d = col_proj_rank((const uint32_t(*)[V])b_col, dim, used);
            used[c] = 0;
            if (d < best_d) {
                best_d = d;
                best_c = c;
            }
        }
        prob->order[t] = best_c;
        used[best_c] = 1;
        dims[t] = best_d;
    }

    /* Estimate log2 total candidates */
    const double P = log2(252.0 / 512.0);
    double sum_cand = 0.0;
    for (int t = 0; t < V; t++) {
        double g = dims[t] + P * (t * (t - 1) / 2.0);
        sum_cand += pow(2.0, g);
    }
    prob->log2_total_cand = log2(sum_cand);

    /* Reorder words into prob->order and echelonize basis by level p = 0..24 */
    for (int p = 0; p < V; p++) {
        int c = prob->order[p];
        uint32_t s = 0;
        for (int i = 0; i < V; i++)
            if (des->D[i][c]) s |= (1u << i);
        prob->csupp[p] = s;
        prob->x0[p] = x0_col[c];
    }
    for (int p = 0; p < V; p++)
        for (int q = 0; q < V; q++) prob->cm[p][q] = prob->csupp[p] & prob->csupp[q];

    uint32_t ech[128][V];
    for (int b = 0; b < dim; b++)
        for (int p = 0; p < V; p++) ech[b][p] = b_col[b][prob->order[p]];

    int cur = 0;
    for (int p = 0; p < V; p++) {
        prob->delta[p] = 0;
        for (int bit = 0; bit < V; bit++) {
            int sel = -1;
            for (int b = cur; b < dim; b++) {
                if ((ech[b][p] >> bit) & 1u) {
                    sel = b;
                    break;
                }
            }
            if (sel < 0) continue;
            if (sel != cur) {
                uint32_t tmp[V];
                memcpy(tmp, ech[sel], sizeof tmp);
                memcpy(ech[sel], ech[cur], sizeof tmp);
                memcpy(ech[cur], tmp, sizeof tmp);
            }
            for (int b = cur + 1; b < dim; b++) {
                if ((ech[b][p] >> bit) & 1u) {
                    for (int q = p; q < V; q++) ech[b][q] ^= ech[cur][q];
                }
            }
            int k = prob->delta[p];
            if (k >= MAXD) {
                fprintf(stderr, "ERROR: delta[%d] exceeds MAXD\n", p);
                exit(2);
            }
            for (int q = 0; q < p; q++) {
                if (ech[cur][q] != 0) {
                    fprintf(stderr, "ERROR: echelonization non-zero before level %d\n", p);
                    exit(2);
                }
            }
            memcpy(prob->vec[p][k], ech[cur], sizeof(uint32_t) * V);
            prob->delta[p]++;
            cur++;
        }
    }
    if (cur != dim) {
        fprintf(stderr, "ERROR: echelon rank %d != dim %d\n", cur, dim);
        exit(2);
    }
    /* Re-verify echelonized basis vectors against all 649 original equations */
    for (int p = 0; p < V; p++) {
        for (int k = 0; k < prob->delta[p]; k++) {
            uint64_t vb[NW];
            memset(vb, 0, sizeof vb);
            for (int q = p; q < V; q++) {
                int c = prob->order[q];
                uint32_t w = prob->vec[p][k][q];
                if (w & ~prob->csupp[q]) {
                    fprintf(stderr, "ERROR: echelon vector outside support\n");
                    exit(2);
                }
                for (int i = 0; i < V; i++)
                    if ((w >> i) & 1u) bit_set(vb, var_id[i][c]);
            }
            for (int e = 0; e < NEQ; e++) {
                if (dot_mod2(orig_eqs[e].w, vb) != 0) {
                    fprintf(stderr, "ERROR: echelon vector (%d,%d) fails eq %d\n", p, k, e);
                    exit(2);
                }
            }
        }
    }
    return 1;
}

/* ======================== Search Engine ======================== */

typedef struct {
    uint32_t X[V];
    uint32_t base[V];
} TaskNode;

typedef struct {
    const Design *des;
    const Problem *prob;
    uint32_t *tab[V];  /* tab[p][m * (V - p) + (q - p)] */
    uint32_t *tab0[V]; /* tab0[p][m], padded to multiple of 4 */
    TaskNode *tasks;
    long ntasks;
    long cap_tasks;
    int split_level;
    atomic_long next_task;
    pthread_mutex_t sol_mu;
    long nsol;
    int print_sols;
    long long total_cand[V];
    long long total_surv[V];
} SolverCtx;

static void build_level_tables(SolverCtx *ctx) {
    const Problem *P = ctx->prob;
    for (int p = 0; p < V; p++) {
        int d = P->delta[p], w = V - p;
        size_t n = (size_t)1 << d;
        size_t npad = (n + 3) & ~(size_t)3;
        ctx->tab[p] = calloc(n * w, sizeof(uint32_t));
        ctx->tab0[p] = calloc(npad, sizeof(uint32_t));
        for (size_t m = 1; m < n; m++) {
            int b = __builtin_ctzll(m);
            size_t prev = m & (m - 1);
            for (int q = 0; q < w; q++) {
                ctx->tab[p][m * w + q] = ctx->tab[p][prev * w + q] ^ P->vec[p][b][p + q];
            }
        }
        for (size_t m = 0; m < n; m++) ctx->tab0[p][m] = ctx->tab[p][m * w];
    }
}

static void free_level_tables(SolverCtx *ctx) {
    for (int p = 0; p < V; p++) {
        free(ctx->tab[p]);
        free(ctx->tab0[p]);
    }
    free(ctx->tasks);
}

/* Full integer verification of M M^T = 16 I, M^T M = 16 I, and support(M) = D */
static void record_and_verify_solution(SolverCtx *ctx, const uint32_t X[V]) {
    const Design *des = ctx->des;
    const Problem *P = ctx->prob;
    int M[V][V];
    uint32_t row_neg[V];
    memset(row_neg, 0, sizeof row_neg);
    for (int p = 0; p < V; p++) {
        int c = P->order[p];
        uint32_t w = X[p];
        if (w & ~P->csupp[p]) {
            fprintf(stderr, "FATAL: solution outside support\n");
            exit(99);
        }
        for (int i = 0; i < V; i++) {
            if (!des->D[i][c]) {
                M[i][c] = 0;
            } else if ((w >> i) & 1u) {
                M[i][c] = -1;
                row_neg[i] |= (1u << c);
            } else {
                M[i][c] = 1;
            }
        }
    }
    for (int i = 0; i < V; i++) {
        for (int j = 0; j < V; j++) {
            int rdot = 0, cdot = 0;
            for (int k = 0; k < V; k++) {
                rdot += M[i][k] * M[j][k];
                cdot += M[k][i] * M[k][j];
            }
            int want = (i == j) ? 16 : 0;
            if (rdot != want || cdot != want) {
                fprintf(stderr, "FATAL: integer check failed at (%d,%d): rdot=%d cdot=%d\n", i, j, rdot, cdot);
                exit(99);
            }
        }
    }
    pthread_mutex_lock(&ctx->sol_mu);
    ctx->nsol++;
    if (ctx->print_sols) {
        printf("SOL %s", des->name);
        for (int i = 0; i < V; i++) printf(" %u", row_neg[i]);
        printf("\n");
        fflush(stdout);
    }
    pthread_mutex_unlock(&ctx->sol_mu);
}

static void collect_tasks(SolverCtx *ctx, int p, uint32_t X[V], const uint32_t base[V]) {
    if (p == ctx->split_level) {
        if (ctx->ntasks == ctx->cap_tasks) {
            ctx->cap_tasks = ctx->cap_tasks ? 2 * ctx->cap_tasks : 4096;
            ctx->tasks = realloc(ctx->tasks, (size_t)ctx->cap_tasks * sizeof(TaskNode));
        }
        memcpy(ctx->tasks[ctx->ntasks].X, X, sizeof(uint32_t) * V);
        memcpy(ctx->tasks[ctx->ntasks].base, base, sizeof(uint32_t) * V);
        ctx->ntasks++;
        return;
    }
    const Problem *P = ctx->prob;
    int w = V - p;
    size_t n = (size_t)1 << P->delta[p];
    uint32_t nb[V];
    ctx->total_cand[p] += (long long)n;
    for (size_t m = 0; m < n; m++) {
        const uint32_t *t = ctx->tab[p] + m * w;
        uint32_t r = base[p] ^ t[0];
        int ok = 1;
        for (int s = 0; s < p; s++) {
            if (__builtin_popcount((r ^ X[s]) & P->cm[s][p]) != 5) {
                ok = 0;
                break;
            }
        }
        if (!ok) continue;
        ctx->total_surv[p]++;
        X[p] = r;
        for (int q = p + 1; q < V; q++) nb[q] = base[q] ^ t[q - p];
        collect_tasks(ctx, p + 1, X, nb);
    }
}

#ifdef __ARM_NEON
static inline uint32x4_t popcnt4_u32(uint32x4_t x) {
    uint8x16_t c8 = vcntq_u8(vreinterpretq_u8_u32(x));
    uint16x8_t c16 = vpaddlq_u8(c8);
    return vpaddlq_u16(c16);
}
#endif

static void dfs_search(SolverCtx *ctx, int p, uint32_t X[V], const uint32_t base[V],
                       long long cand[V], long long surv[V]) {
    if (p == V) {
        record_and_verify_solution(ctx, X);
        return;
    }
    const Problem *P = ctx->prob;
    const int d = P->delta[p];
    const int w = V - p;
    const size_t n = (size_t)1 << d;
    const uint32_t bp = base[p];
    const uint32_t *tp = ctx->tab[p];
    const uint32_t *t0 = ctx->tab0[p];
    uint32_t nb[V];
    cand[p] += (long long)n;

#ifdef __ARM_NEON
    if (p >= 3 && d >= 2) {
        const uint32x4_t vbp = vdupq_n_u32(bp);
        const uint32x4_t v5 = vdupq_n_u32(5);
        const uint32x4_t vx0 = vdupq_n_u32(X[0]);
        const uint32x4_t vx1 = vdupq_n_u32(X[1]);
        const uint32x4_t vx2 = vdupq_n_u32(X[2]);
        const uint32x4_t vc0 = vdupq_n_u32(P->cm[0][p]);
        const uint32x4_t vc1 = vdupq_n_u32(P->cm[1][p]);
        const uint32x4_t vc2 = vdupq_n_u32(P->cm[2][p]);
        for (size_t m = 0; m < n; m += 4) {
            uint32x4_t v = veorq_u32(vbp, vld1q_u32(t0 + m));
            uint32x4_t eq = vceqq_u32(popcnt4_u32(vandq_u32(veorq_u32(v, vx0), vc0)), v5);
            if (vmaxvq_u32(eq) == 0) continue;
            eq = vandq_u32(eq, vceqq_u32(popcnt4_u32(vandq_u32(veorq_u32(v, vx1), vc1)), v5));
            if (vmaxvq_u32(eq) == 0) continue;
            eq = vandq_u32(eq, vceqq_u32(popcnt4_u32(vandq_u32(veorq_u32(v, vx2), vc2)), v5));
            if (vmaxvq_u32(eq) == 0) continue;
            if (p >= 4) {
                const uint32x4_t vx3 = vdupq_n_u32(X[3]);
                const uint32x4_t vc3 = vdupq_n_u32(P->cm[3][p]);
                eq = vandq_u32(eq, vceqq_u32(popcnt4_u32(vandq_u32(veorq_u32(v, vx3), vc3)), v5));
                if (vmaxvq_u32(eq) == 0) continue;
            }

            uint32_t lanes[4], vals[4];
            vst1q_u32(lanes, eq);
            vst1q_u32(vals, v);
            int s0 = (p >= 4) ? 4 : 3;
            for (int lane = 0; lane < 4; lane++) {
                if (!lanes[lane]) continue;
                uint32_t r = vals[lane];
                int ok = 1;
                for (int s = s0; s < p; s++) {
                    if (__builtin_popcount((r ^ X[s]) & P->cm[s][p]) != 5) {
                        ok = 0;
                        break;
                    }
                }
                if (!ok) continue;
                surv[p]++;
                X[p] = r;
                const uint32_t *t = tp + (m + (size_t)lane) * w;
                for (int q = p + 1; q < V; q++) nb[q] = base[q] ^ t[q - p];
                dfs_search(ctx, p + 1, X, nb, cand, surv);
            }
        }
        return;
    }
#endif

    for (size_t m = 0; m < n; m++) {
        uint32_t r = bp ^ t0[m];
        int ok = 1;
        for (int s = 0; s < p; s++) {
            if (__builtin_popcount((r ^ X[s]) & P->cm[s][p]) != 5) {
                ok = 0;
                break;
            }
        }
        if (!ok) continue;
        surv[p]++;
        X[p] = r;
        const uint32_t *t = tp + m * w;
        for (int q = p + 1; q < V; q++) nb[q] = base[q] ^ t[q - p];
        dfs_search(ctx, p + 1, X, nb, cand, surv);
    }
}

static void *worker_fn(void *arg) {
    SolverCtx *ctx = (SolverCtx *)arg;
    long long cand[V], surv[V];
    memset(cand, 0, sizeof cand);
    memset(surv, 0, sizeof surv);
    for (;;) {
        long idx = atomic_fetch_add(&ctx->next_task, 1);
        if (idx >= ctx->ntasks) break;
        uint32_t Xl[V];
        memcpy(Xl, ctx->tasks[idx].X, sizeof Xl);
        dfs_search(ctx, ctx->split_level, Xl, ctx->tasks[idx].base, cand, surv);
    }
    pthread_mutex_lock(&ctx->sol_mu);
    for (int p = 0; p < V; p++) {
        ctx->total_cand[p] += cand[p];
        ctx->total_surv[p] += surv[p];
    }
    pthread_mutex_unlock(&ctx->sol_mu);
    return NULL;
}

/* Parse a JSONL line containing "name": "..." and "rows": ["...", ...] */
static int parse_jsonl_line(const char *line, Design *des) {
    const char *np = strstr(line, "\"name\"");
    if (!np) return 0;
    np = strchr(np + 6, '"');
    if (!np) return 0;
    np++;
    const char *ne = strchr(np, '"');
    if (!ne) return 0;
    size_t nlen = (size_t)(ne - np);
    if (nlen >= sizeof(des->name)) nlen = sizeof(des->name) - 1;
    memcpy(des->name, np, nlen);
    des->name[nlen] = '\0';

    const char *rp = strstr(line, "\"rows\"");
    if (!rp) return 0;
    rp = strchr(rp + 6, '[');
    if (!rp) return 0;
    for (int i = 0; i < V; i++) {
        rp = strchr(rp, '"');
        if (!rp) return 0;
        rp++;
        for (int c = 0; c < V; c++) {
            if (rp[c] == '0') des->D[i][c] = 0;
            else if (rp[c] == '1') des->D[i][c] = 1;
            else return 0;
        }
        rp += V;
        if (*rp != '"') return 0;
        rp++;
    }
    return 1;
}

static int name_wanted(const char *name, char **only, int nonly) {
    if (nonly == 0) return 1;
    for (int i = 0; i < nonly; i++)
        if (strcmp(name, only[i]) == 0) return 1;
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: %s DESIGNS.jsonl [--threads N] [--root C | --best-root] [--print-sols] [NAME ...]\n",
                argv[0]);
        return 2;
    }
    const char *path = argv[1];
    int nthreads = 4;
    int fixed_root = -1; /* -1 => best-root over all 25 columns */
    int print_sols = 0;
    int prep_only = 0;
    char *only[256];
    int nonly = 0;

    for (int i = 2; i < argc; i++) {
        if (strcmp(argv[i], "--threads") == 0 && i + 1 < argc) {
            nthreads = atoi(argv[++i]);
        } else if (strcmp(argv[i], "--root") == 0 && i + 1 < argc) {
            fixed_root = atoi(argv[++i]);
        } else if (strcmp(argv[i], "--best-root") == 0) {
            fixed_root = -1;
        } else if (strcmp(argv[i], "--print-sols") == 0) {
            print_sols = 1;
        } else if (strcmp(argv[i], "--prep-only") == 0) {
            prep_only = 1;
        } else {
            only[nonly++] = argv[i];
        }
    }
    if (nthreads < 1) nthreads = 1;
    if (nthreads > 6) nthreads = 6;

    FILE *f = fopen(path, "r");
    if (!f) {
        perror("fopen");
        return 2;
    }

    char line[16384];
    Design des;
    while (fgets(line, sizeof line, f)) {
        if (!parse_jsonl_line(line, &des)) continue;
        if (!name_wanted(des.name, only, nonly)) continue;
        verify_design(&des);

        double t0 = now_sec();
        Problem best_prob;
        int consistent = 0;
        if (fixed_root >= 0) {
            consistent = prepare_problem(&des, fixed_root, &best_prob);
        } else {
            double best_est = 1e99;
            for (int c0 = 0; c0 < V; c0++) {
                Problem cand_p;
                int ok = prepare_problem(&des, c0, &cand_p);
                if (!ok) {
                    consistent = 0;
                    break;
                }
                if (!consistent || cand_p.log2_total_cand < best_est) {
                    best_prob = cand_p;
                    best_est = cand_p.log2_total_cand;
                    consistent = 1;
                }
            }
        }
        double t_prep = now_sec() - t0;

        if (!consistent) {
            printf("RESULT %s verdict=UNSAT solutions=0 root_col=%d dim=0 est_log2=0.0 prep_s=%.2f solve_s=0.00 threads=%d\n",
                   des.name, fixed_root, t_prep, nthreads);
            fflush(stdout);
            continue;
        }
        if (prep_only) {
            printf("PREP %s root_col=%d dim=%d est_log2=%.2f prep_s=%.2f\n",
                   des.name, best_prob.root_col, best_prob.dim, best_prob.log2_total_cand, t_prep);
            fflush(stdout);
            continue;
        }

        SolverCtx ctx;
        memset(&ctx, 0, sizeof ctx);
        ctx.des = &des;
        ctx.prob = &best_prob;
        ctx.split_level = 3;
        ctx.print_sols = print_sols;
        pthread_mutex_init(&ctx.sol_mu, NULL);
        build_level_tables(&ctx);

        uint32_t X0[V];
        memset(X0, 0, sizeof X0);
        double t1 = now_sec();
        collect_tasks(&ctx, 0, X0, best_prob.x0);
        atomic_init(&ctx.next_task, 0);

        pthread_t th[6];
        for (int t = 0; t < nthreads; t++) pthread_create(&th[t], NULL, worker_fn, &ctx);
        for (int t = 0; t < nthreads; t++) pthread_join(th[t], NULL);
        double t_solve = now_sec() - t1;

        long long tot_cand = 0;
        for (int p = 0; p < V; p++) tot_cand += ctx.total_cand[p];
        printf("RESULT %s verdict=%s solutions=%ld root_col=%d dim=%d est_log2=%.1f tasks=%ld prep_s=%.2f solve_s=%.2f total_cand=%lld threads=%d\n",
               des.name, ctx.nsol > 0 ? "SAT" : "UNSAT", ctx.nsol, best_prob.root_col, best_prob.dim,
               best_prob.log2_total_cand, ctx.ntasks, t_prep, t_solve, tot_cand, nthreads);
        fflush(stdout);

        pthread_mutex_destroy(&ctx.sol_mu);
        free_level_tables(&ctx);
    }
    fclose(f);
    return 0;
}
