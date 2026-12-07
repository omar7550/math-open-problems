/* All symmetric 2-(25,9,3) designs with a given derived design at a block.
 *
 * Input (stdin): 24 triples on the points 0..8 (72 integers), a 2-(9,3,2) design T (the traces of the other 24
 * blocks on a fixed block B).  A symmetric 2-(25,9,3) design with this derived design is the same as a set of 16
 * "columns" (one per point outside B), each a set of 9 of the 24 blocks that covers every point of B exactly three
 * times, any two columns having exactly three blocks in common.  (Then N N^T = 6I + 3J for the 25 x 25 point-block
 * matrix N, so N is a symmetric design.)
 *
 * Search: candidates = all such 9-sets; a block must lie in exactly 6 of the 16 columns and two blocks i, j in
 * exactly 3 - |T_i n T_j| common columns (implied; used for pruning).  Branching: take the block with the fewest
 * available candidate columns among the blocks still needing columns, and branch on the least-numbered column
 * through it that belongs to the solution (all smaller ones through that block are then excluded), so that every
 * solution (a set of 16 columns) is found exactly once.
 *
 * Repeated triples: if T_i = T_j (i < j) the two blocks are interchangeable, and exchanging them maps a solution
 * to a solution giving an isomorphic design.  With fold(m) = m with bit j moved to bit i for every repeated pair,
 * let A_i (A_j) be the sorted list of fold(m) over the six columns m through i (through j).  These lists do not
 * change when other repeated pairs are exchanged, and exchanging i and j exchanges A_i and A_j.  Only solutions
 * with A_i <= A_j for every repeated pair are printed; every orbit of the exchange group contains one.
 *
 * Output: one line per printed solution, 16 column masks (24-bit integers).  Last line on stderr: counts.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t u64;

static int T[24], mu[24][24];
static uint32_t *cand;
static int N = 0, cap = 0, W;
static int cov[9];
static u64 *compat, *contains[24];
static int (*mem)[9];
static int cnt[24], pc[24][24];
static uint32_t chosen[16];
static long nsol = 0, nodes = 0, nprint = 0;
static int npairs = 0, pa[12], pb[12];

static uint32_t fold(uint32_t m) {
    for (int t = 0; t < npairs; t++)
        if ((m >> pb[t]) & 1) m = (m & ~(1u << pb[t])) | (1u << pa[t]);
    return m;
}

static int cmp32(const void *x, const void *y) {
    uint32_t a = *(const uint32_t *)x, b = *(const uint32_t *)y;
    return a < b ? -1 : a > b;
}

static int keep(void) {
    for (int t = 0; t < npairs; t++) {
        uint32_t A[16], B[16];
        int na = 0, nb = 0;
        for (int c = 0; c < 16; c++) {
            uint32_t m = chosen[c];
            if ((m >> pa[t]) & 1) A[na++] = fold(m);
            else if ((m >> pb[t]) & 1) B[nb++] = fold(m);
        }
        qsort(A, na, sizeof(uint32_t), cmp32);
        qsort(B, nb, sizeof(uint32_t), cmp32);
        for (int x = 0; x < na && x < nb; x++) {
            if (A[x] < B[x]) break;
            if (A[x] > B[x]) return 0;
        }
    }
    return 1;
}

static void addcand(uint32_t m) {
    if (N == cap) {
        cap = cap ? 2 * cap : 4096;
        cand = realloc(cand, cap * sizeof(uint32_t));
    }
    cand[N++] = m;
}

static void gen(int start, int k, uint32_t mask) {
    if (k == 9) {
        for (int p = 0; p < 9; p++)
            if (cov[p] != 3) return;
        addcand(mask);
        return;
    }
    if (24 - start < 9 - k) return;
    for (int i = start; i < 24; i++) {
        int ok = 1;
        for (int j = 0; j < i && ok; j++)
            if (((mask >> j) & 1) && mu[i][j] == 0) ok = 0;
        for (int p = 0; p < 9 && ok; p++)
            if (((T[i] >> p) & 1) && cov[p] == 3) ok = 0;
        if (!ok) continue;
        for (int p = 0; p < 9; p++)
            if ((T[i] >> p) & 1) cov[p]++;
        gen(i + 1, k + 1, mask | (1u << i));
        for (int p = 0; p < 9; p++)
            if ((T[i] >> p) & 1) cov[p]--;
    }
}

static void search(int k, const u64 *avail) {
    nodes++;
    if (k == 16) {
        nsol++;
        if (!keep()) return;
        nprint++;
        for (int t = 0; t < 16; t++) printf("%u%c", chosen[t], t == 15 ? '\n' : ' ');
        return;
    }
    int best = -1, bestc = 1 << 30;
    for (int i = 0; i < 24; i++)
        if (cnt[i] < 6) {
            int c = 0;
            const u64 *ci = contains[i];
            for (int w = 0; w < W; w++) c += __builtin_popcountll(avail[w] & ci[w]);
            if (c < 6 - cnt[i]) return;
            if (c < bestc) { bestc = c; best = i; }
        }
    if (best < 0) return;
    u64 *loc = malloc(2 * W * sizeof(u64));
    u64 *nw = loc + W;
    memcpy(loc, avail, W * sizeof(u64));
    int remaining = bestc;
    const u64 *cb = contains[best];
    for (int w = 0; w < W; w++) {
        u64 bits = loc[w] & cb[w];
        while (bits) {
            int b = __builtin_ctzll(bits);
            bits &= bits - 1;
            int c = w * 64 + b;
            if (remaining < 6 - cnt[best]) goto done;
            remaining--;
            loc[w] &= ~(1ULL << b);
            const u64 *cc = compat + (size_t)c * W;
            for (int x = 0; x < W; x++) nw[x] = loc[x] & cc[x];
            const int *m = mem[c];
            int bad = 0;
            for (int a = 0; a < 9; a++) {
                int i = m[a];
                cnt[i]++;
                if (cnt[i] == 6) {
                    const u64 *ci = contains[i];
                    for (int x = 0; x < W; x++) nw[x] &= ~ci[x];
                }
            }
            for (int a = 0; a < 9; a++)
                for (int a2 = a + 1; a2 < 9; a2++) {
                    int i = m[a], j = m[a2];
                    pc[i][j]++;
                    if (pc[i][j] > mu[i][j]) bad = 1;
                    else if (pc[i][j] == mu[i][j]) {
                        const u64 *ci = contains[i], *cj = contains[j];
                        for (int x = 0; x < W; x++) nw[x] &= ~(ci[x] & cj[x]);
                    }
                }
            chosen[k] = cand[c];
            if (!bad) search(k + 1, nw);
            for (int a = 0; a < 9; a++) {
                cnt[m[a]]--;
                for (int a2 = a + 1; a2 < 9; a2++) pc[m[a]][m[a2]]--;
            }
        }
    }
done:
    free(loc);
}

int main(void) {
    for (int i = 0; i < 24; i++) {
        int a, b, c;
        if (scanf("%d %d %d", &a, &b, &c) != 3) return 2;
        T[i] = (1 << a) | (1 << b) | (1 << c);
    }
    for (int i = 0; i < 24; i++)
        for (int j = 0; j < 24; j++) mu[i][j] = 3 - __builtin_popcount(T[i] & T[j]);
    for (int i = 0; i < 24; i++)
        for (int j = i + 1; j < 24; j++)
            if (T[i] == T[j]) { pa[npairs] = i; pb[npairs] = j; npairs++; }
    gen(0, 0, 0);
    W = (N + 63) / 64;
    compat = calloc((size_t)N * W, sizeof(u64));
    for (int i = 0; i < 24; i++) contains[i] = calloc(W, sizeof(u64));
    mem = malloc((size_t)N * sizeof(*mem));
    for (int c = 0; c < N; c++) {
        int t = 0;
        for (int i = 0; i < 24; i++)
            if ((cand[c] >> i) & 1) {
                mem[c][t++] = i;
                contains[i][c / 64] |= 1ULL << (c % 64);
            }
        for (int d = 0; d < N; d++)
            if (d != c && __builtin_popcount(cand[c] & cand[d]) == 3) compat[(size_t)c * W + d / 64] |= 1ULL << (d % 64);
    }
    u64 *all = calloc(W, sizeof(u64));
    for (int c = 0; c < N; c++) all[c / 64] |= 1ULL << (c % 64);
    search(0, all);
    fprintf(stderr, "candidates %d solutions %ld printed %ld nodes %ld\n", N, nsol, nprint, nodes);
    return 0;
}
