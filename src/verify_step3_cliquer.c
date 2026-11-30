/*
 * Independent plain-C second-method verification of Step 3A and Step 3B for n = 19:
 *   1. Generates ALL +10-cliques K_1 .. K_14 WITHOUT conjugation (monomial equivalence only)
 *      and verifies K_14 == 0.
 *   2. For every a in {13, 12, 11, 10, 9, 8} and every K_a seed S (without conjugation),
 *      generates R_-(S) and invokes Ostergard's Cliquer algorithm (clique_unweighted_find_all
 *      from nauty/nautycliquer.h) to find ALL (19 - a)-cliques in Gamma_-(S).
 *   3. Deduplicates all resulting 19 x 19 projection matrices both WITHOUT conjugation and
 *      WITH conjugation, and verifies exact agreement with the 6 projection classes from
 *      out/n19_projections.txt.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#include <nauty/nauty.h>
#include <nauty/nautycliquer.h>

#define N19 19

typedef struct {
    int nrows;
    uint8_t data[N19][N19];
} Mat19;

typedef struct {
    uint8_t bytes[MAXN * MAXM * sizeof(setword)];
    size_t len;
} CanonKey;

/* Simple open-addressing hash table for CanonKey */
typedef struct {
    CanonKey *keys;
    uint8_t *used;
    size_t cap;
    size_t count;
} KeySet;

static uint64_t hash_key(const CanonKey *k) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < k->len; i++) {
        h ^= (uint64_t)k->bytes[i];
        h *= 1099511628211ULL;
    }
    return h;
}

static void ks_init(KeySet *ks, size_t cap) {
    ks->cap = cap;
    ks->count = 0;
    ks->keys = (CanonKey *)calloc(cap, sizeof(CanonKey));
    ks->used = (uint8_t *)calloc(cap, sizeof(uint8_t));
}

static void ks_free(KeySet *ks) {
    free(ks->keys);
    free(ks->used);
}

static void ks_grow(KeySet *ks) {
    KeySet nks;
    ks_init(&nks, ks->cap * 2);
    for (size_t i = 0; i < ks->cap; i++) {
        if (ks->used[i]) {
            uint64_t h = hash_key(&ks->keys[i]) & (nks.cap - 1);
            while (nks.used[h]) h = (h + 1) & (nks.cap - 1);
            nks.used[h] = 1;
            nks.keys[h] = ks->keys[i];
            nks.count++;
        }
    }
    ks_free(ks);
    *ks = nks;
}

static int ks_insert(KeySet *ks, const CanonKey *k) {
    if ((ks->count + 1) * 2 > ks->cap) ks_grow(ks);
    uint64_t h = hash_key(k) & (ks->cap - 1);
    while (ks->used[h]) {
        if (ks->keys[h].len == k->len &&
            memcmp(ks->keys[h].bytes, k->bytes, k->len) == 0) {
            return 0; /* already present */
        }
        h = (h + 1) & (ks->cap - 1);
    }
    ks->used[h] = 1;
    ks->keys[h] = *k;
    ks->count++;
    return 1;
}

static int ks_contains(const KeySet *ks, const CanonKey *k) {
    uint64_t h = hash_key(k) & (ks->cap - 1);
    while (ks->used[h]) {
        if (ks->keys[h].len == k->len &&
            memcmp(ks->keys[h].bytes, k->bytes, k->len) == 0) {
            return 1;
        }
        h = (h + 1) & (ks->cap - 1);
    }
    return 0;
}

static inline int row_ip19(const uint8_t *a, const uint8_t *b) {
    int c0 = 0, c1 = 0, c2 = 0;
    for (int k = 0; k < N19; k++) {
        int d = (int)a[k] - (int)b[k];
        if (d < 0) d += 3;
        if (d == 0) c0++;
        else if (d == 1) c1++;
        else c2++;
    }
    if (c0 == 13 && c1 == 3 && c2 == 3) return 10;
    if (c0 == 3 && c1 == 8 && c2 == 8) return -5;
    return 0;
}

static void canon_single(const Mat19 *M, int base_row, int do_conj, CanonKey *out) {
    int r = M->nrows;
    int nv = 2 * r + N19;
    graph g[MAXN * MAXM];
    graph cg[MAXN * MAXM];
    int lab[MAXN], ptn[MAXN], orbits[MAXN];
    DEFAULTOPTIONS_GRAPH(options);
    statsblk stats;
    options.getcanon = TRUE;
    options.defaultptn = FALSE;

    int m = SETWORDSNEEDED(nv);
    EMPTYGRAPH(g, m, nv);
    for (int i = 0; i < r; i++) {
        ADDONEEDGE(g, i, r + i, m);
    }
    for (int i = 0; i < r; i++) {
        for (int k = 0; k < N19; k++) {
            int v = ((int)M->data[i][k] + 3 - (int)M->data[base_row][k]) % 3;
            if (do_conj && v != 0) v = 3 - v;
            if (v == 1) {
                ADDONEEDGE(g, i, 2 * r + k, m);
            } else if (v == 2) {
                ADDONEEDGE(g, r + i, 2 * r + k, m);
            }
        }
    }
    for (int i = 0; i < nv; i++) {
        lab[i] = i;
        ptn[i] = 1;
    }
    ptn[r - 1] = 0;
    ptn[2 * r - 1] = 0;
    ptn[nv - 1] = 0;

    densenauty(g, lab, ptn, orbits, &options, &stats, m, nv, cg);
    out->len = (size_t)nv * (size_t)m * sizeof(setword);
    memcpy(out->bytes, cg, out->len);
}

/* Exact canonical key(s) using smallest-cardinality +10-degree class of row Gram graph */
static void canonical_mat_both(const Mat19 *M, CanonKey *best_noc, CanonKey *best_conj) {
    int r = M->nrows;
    int deg[N19];
    memset(deg, 0, sizeof(deg));
    for (int i = 0; i < r; i++) {
        for (int j = i + 1; j < r; j++) {
            if (row_ip19(M->data[i], M->data[j]) == 10) {
                deg[i]++;
                deg[j]++;
            }
        }
    }
    int mult[N19];
    memset(mult, 0, sizeof(mult));
    for (int i = 0; i < r; i++) mult[deg[i]]++;
    int best_deg = -1, best_mult = r + 1;
    for (int d = 0; d < r; d++) {
        if (mult[d] > 0 && (mult[d] < best_mult || (mult[d] == best_mult && d < best_deg))) {
            best_mult = mult[d];
            best_deg = d;
        }
    }
    int have_noc = 0, have_conj = 0;
    CanonKey cur;
    for (int i0 = 0; i0 < r; i0++) {
        if (deg[i0] != best_deg) continue;
        canon_single(M, i0, 0, &cur);
        if (best_noc && (!have_noc || memcmp(cur.bytes, best_noc->bytes, cur.len) < 0)) {
            *best_noc = cur;
            have_noc = 1;
        }
        if (best_conj) {
            if (!have_conj || memcmp(cur.bytes, best_conj->bytes, cur.len) < 0) {
                *best_conj = cur;
                have_conj = 1;
            }
            canon_single(M, i0, 1, &cur);
            if (memcmp(cur.bytes, best_conj->bytes, cur.len) < 0) {
                *best_conj = cur;
            }
        }
    }
}

static void canonical_mat(const Mat19 *M, int allow_conj, CanonKey *best) {
    if (allow_conj) canonical_mat_both(M, NULL, best);
    else canonical_mat_both(M, best, NULL);
}

/* Dynamic array of rows */
typedef struct {
    uint8_t (*rows)[N19];
    int count;
    int cap;
} RowList;

static void rl_init(RowList *rl) {
    rl->count = 0;
    rl->cap = 256;
    rl->rows = (uint8_t (*)[N19])malloc((size_t)rl->cap * N19);
}

static void rl_push(RowList *rl, const uint8_t row[N19]) {
    if (rl->count == rl->cap) {
        rl->cap *= 2;
        rl->rows = (uint8_t (*)[N19])realloc(rl->rows, (size_t)rl->cap * N19);
    }
    memcpy(rl->rows[rl->count], row, N19);
    rl->count++;
}

static void rl_free(RowList *rl) {
    free(rl->rows);
}

/* Independent recursive row generator for target profile (t0, t1, t2) vs all rows of M */
typedef struct {
    const Mat19 *M;
    int targ[3];
    int curc[N19][3];
    uint8_t row[N19];
    RowList *out;
} GenCtx;

static void dfs_rows(GenCtx *ctx, int col, int rem0, int rem1, int rem2) {
    if (col == N19) {
        rl_push(ctx->out, ctx->row);
        return;
    }
    int r = ctx->M->nrows;
    int rem_after = N19 - col - 1;
    int rems[3] = {rem0, rem1, rem2};
    for (int v = 0; v < 3; v++) {
        if (rems[v] == 0) continue;
        int ok = 1;
        for (int i = 1; i < r; i++) {
            int d = v - (int)ctx->M->data[i][col];
            if (d < 0) d += 3;
            if (ctx->curc[i][d] + 1 > ctx->targ[d]) {
                ok = 0;
                break;
            }
            for (int u = 0; u < 3; u++) {
                int nu = ctx->curc[i][u] + (u == d);
                if (nu + rem_after < ctx->targ[u]) {
                    ok = 0;
                    break;
                }
            }
            if (!ok) break;
        }
        if (!ok) continue;
        ctx->row[col] = (uint8_t)v;
        for (int i = 1; i < r; i++) {
            int d = v - (int)ctx->M->data[i][col];
            if (d < 0) d += 3;
            ctx->curc[i][d]++;
        }
        dfs_rows(ctx, col + 1, rem0 - (v == 0), rem1 - (v == 1), rem2 - (v == 2));
        for (int i = 1; i < r; i++) {
            int d = v - (int)ctx->M->data[i][col];
            if (d < 0) d += 3;
            ctx->curc[i][d]--;
        }
    }
}

static void generate_rows(const Mat19 *M, int t0, int t1, int t2, RowList *out) {
    rl_init(out);
    if (M->nrows == 1 && t0 == 13 && t1 == 3 && t2 == 3) {
        uint8_t r[N19];
        memset(r, 0, N19);
        for (int k = 13; k < 16; k++) r[k] = 1;
        for (int k = 16; k < 19; k++) r[k] = 2;
        rl_push(out, r);
        return;
    }
    GenCtx ctx;
    ctx.M = M;
    ctx.targ[0] = t0;
    ctx.targ[1] = t1;
    ctx.targ[2] = t2;
    memset(ctx.curc, 0, sizeof(ctx.curc));
    ctx.out = out;
    dfs_rows(&ctx, 0, t0, t1, t2);
}

/* Callback context for cliquer */
typedef struct {
    const Mat19 *seed;
    const RowList *R;
    KeySet *seen_noc;
    KeySet *seen_conj;
    KeySet *ref_conj;
    long long clique_count;
    long long matched_ref;
    long long unmatched_ref;
} CliqueCbCtx;

static boolean on_clique(set_t s, graph_t *g, clique_options *opts) {
    (void)g;
    CliqueCbCtx *cb = (CliqueCbCtx *)opts->user_data;
    cb->clique_count++;
    Mat19 F = *(cb->seed);
    int v = -1;
    while ((v = set_return_next(s, v)) >= 0) {
        memcpy(F.data[F.nrows], cb->R->rows[v], N19);
        F.nrows++;
    }
    /* Verify every pairwise inner product is in {-5, +10} */
    for (int i = 0; i < N19; i++) {
        for (int j = i + 1; j < N19; j++) {
            if (row_ip19(F.data[i], F.data[j]) == 0) {
                fprintf(stderr, "FATAL: Invalid clique returned!\n");
                exit(2);
            }
        }
    }
    CanonKey kn, kc;
    canonical_mat_both(&F, &kn, &kc);
    if (ks_contains(cb->ref_conj, &kc)) {
        cb->matched_ref++;
    } else {
        cb->unmatched_ref++;
        fprintf(stderr, "ALERT: Found projection NOT in reference 6 classes!\n");
    }
    ks_insert(cb->seen_conj, &kc);
    ks_insert(cb->seen_noc, &kn);
    return TRUE;
}

static int load_ref_classes(const char *path, KeySet *ref_conj) {
    FILE *fp = fopen(path, "r");
    if (!fp) {
        fprintf(stderr, "Cannot open reference file %s\n", path);
        exit(1);
    }
    char line[256];
    int loaded = 0;
    while (fgets(line, sizeof(line), fp)) {
        if (strncmp(line, "CLASS ", 6) == 0) {
            Mat19 M;
            M.nrows = N19;
            for (int i = 0; i < N19; i++) {
                if (!fgets(line, sizeof(line), fp)) {
                    fprintf(stderr, "Truncated matrix in %s\n", path);
                    exit(1);
                }
                for (int k = 0; k < N19; k++) {
                    M.data[i][k] = (uint8_t)(line[k] - '0');
                }
            }
            CanonKey kc;
            canonical_mat(&M, 1, &kc);
            ks_insert(ref_conj, &kc);
            loaded++;
        }
    }
    fclose(fp);
    return loaded;
}

int main(int argc, char **argv) {
    const char *ref_path = (argc > 1) ? argv[1] : "n19_projections.txt";
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);

    KeySet ref_conj;
    ks_init(&ref_conj, 64);
    int nref = load_ref_classes(ref_path, &ref_conj);
    printf("Loaded %d reference projection classes from %s\n", nref, ref_path);

    /* Step 3A WITHOUT conjugation */
    Mat19 *cliques[15];
    int ccount[15];
    int ccap[15];
    memset(cliques, 0, sizeof(cliques));
    memset(ccount, 0, sizeof(ccount));
    memset(ccap, 0, sizeof(ccap));

    cliques[1] = (Mat19 *)calloc(1, sizeof(Mat19));
    cliques[1][0].nrows = 1;
    ccount[1] = 1;
    ccap[1] = 1;

    printf("Step 3A (WITHOUT conjugation, plain C + nauty):\n");
    printf("  K1 = 1\n");
    for (int k = 2; k <= 14; k++) {
        KeySet seen;
        ks_init(&seen, 1024);
        ccap[k] = 64;
        cliques[k] = (Mat19 *)malloc((size_t)ccap[k] * sizeof(Mat19));
        ccount[k] = 0;
        for (int si = 0; si < ccount[k - 1]; si++) {
            RowList exts;
            generate_rows(&cliques[k - 1][si], 13, 3, 3, &exts);
            for (int ei = 0; ei < exts.count; ei++) {
                Mat19 M2 = cliques[k - 1][si];
                memcpy(M2.data[M2.nrows], exts.rows[ei], N19);
                M2.nrows++;
                CanonKey key;
                canonical_mat(&M2, 0, &key);
                if (ks_insert(&seen, &key)) {
                    if (ccount[k] == ccap[k]) {
                        ccap[k] *= 2;
                        cliques[k] = (Mat19 *)realloc(cliques[k], (size_t)ccap[k] * sizeof(Mat19));
                    }
                    cliques[k][ccount[k]++] = M2;
                }
            }
            rl_free(&exts);
        }
        ks_free(&seen);
        printf("  K%d = %d\n", k, ccount[k]);
        fflush(stdout);
    }
    if (ccount[14] != 0) {
        fprintf(stderr, "ERROR: K14 != 0!\n");
        return 2;
    }

    /* Step 3B using Ostergard's Cliquer across ALL non-conjugation K_a seeds (a = 13..8) */
    KeySet seen_noc, seen_conj;
    ks_init(&seen_noc, 64);
    ks_init(&seen_conj, 64);

    long long grand_cliques = 0;
    long long grand_unmatched = 0;

    printf("\nStep 3B (Ostergard Cliquer on ALL non-conjugation K_a seeds, a=13..8):\n");
    for (int a = 13; a >= 8; a--) {
        int need_k = N19 - a;
        struct timespec ta0, ta1;
        clock_gettime(CLOCK_MONOTONIC, &ta0);
        long long total_R = 0, total_hits = 0;
        int max_R = 0, hit_seeds = 0;

        for (int si = 0; si < ccount[a]; si++) {
            RowList R;
            generate_rows(&cliques[a][si], 3, 8, 8, &R);
            int nr = R.count;
            total_R += nr;
            if (nr > max_R) max_R = nr;
            if (nr < need_k) {
                rl_free(&R);
                continue;
            }
            graph_t *g = graph_new(nr);
            for (int i = 0; i < nr; i++) {
                for (int j = i + 1; j < nr; j++) {
                    if (row_ip19(R.rows[i], R.rows[j]) != 0) {
                        GRAPH_ADD_EDGE(g, i, j);
                    }
                }
            }
            CliqueCbCtx cb;
            cb.seed = &cliques[a][si];
            cb.R = &R;
            cb.seen_noc = &seen_noc;
            cb.seen_conj = &seen_conj;
            cb.ref_conj = &ref_conj;
            cb.clique_count = 0;
            cb.matched_ref = 0;
            cb.unmatched_ref = 0;

            clique_options opts;
            memset(&opts, 0, sizeof(opts));
            opts.reorder_function = reorder_by_default;
            opts.user_function = on_clique;
            opts.user_data = &cb;

            clique_unweighted_find_all(g, need_k, need_k, FALSE, &opts);
            if (cb.clique_count > 0) {
                hit_seeds++;
                total_hits += cb.clique_count;
                grand_cliques += cb.clique_count;
                grand_unmatched += cb.unmatched_ref;
                printf("  HIT a=%d seed=%d/%d |R|=%d cliques=%lld matched_ref=%lld unmatched=%lld\n",
                       a, si, ccount[a], nr, cb.clique_count, cb.matched_ref, cb.unmatched_ref);
                fflush(stdout);
            }
            graph_free(g);
            rl_free(&R);
        }
        clock_gettime(CLOCK_MONOTONIC, &ta1);
        double dt = (ta1.tv_sec - ta0.tv_sec) + 1e-9 * (ta1.tv_nsec - ta0.tv_nsec);
        printf("Summary a=%d (no-conj): seeds=%d sum|R|=%lld max|R|=%d hit_seeds=%d hits=%lld (%.2f s)\n",
               a, ccount[a], total_R, max_R, hit_seeds, total_hits, dt);
        fflush(stdout);
    }

    clock_gettime(CLOCK_MONOTONIC, &t1);
    double dt_all = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
    printf("\n=== INDEPENDENT CLIQUER VERIFICATION COMPLETE ===\n");
    printf("Total raw cliques checked: %lld\n", grand_cliques);
    printf("Unique 19x19 classes (WITHOUT conjugation): %zu\n", seen_noc.count);
    printf("Unique 19x19 classes (WITH conjugation):    %zu (expected %d)\n", seen_conj.count, nref);
    printf("Unmatched against reference 6 classes:      %lld\n", grand_unmatched);
    printf("Total wall time: %.2f s\n", dt_all);

    if (grand_unmatched != 0 || (int)seen_conj.count != nref) {
        fprintf(stderr, "VERIFICATION FAILED!\n");
        return 2;
    }
    printf("STATUS: PASS (100%% EXACT MATCH)\n");
    return 0;
}
