/* z7pattern.c -- row-quotient ("pattern") level of the exact cover problem
 * "7 pairwise edge-disjoint Hoffman-Singleton copies, all invariant under the
 * same order-7 permutation alpha (type 7^7 1^1)".
 *
 * Coordinates: vertex 7r+x (row r, x in Z_7), 49 = infinity, alpha: x -> x+1.
 * Every alpha-invariant copy is g(H0), g:(r,x)->(s(r), x+t_r).  The pair-orbits
 * of alpha are: (inf,r) [7], within-row (r,+-d) d=1,2,3 [21], between rows
 * (u,v,d) [147].  A copy covers 25 of the 175.  A 7-decomposition is 7 copies
 * covering each pair-orbit exactly once.
 *
 * Pattern level (necessary condition, shifts t ignored):
 *   - the 7 copies have 7 distinct infinity-rows s_i(0)       -> index copies by it
 *   - for d=1,2,3 the rows s_i(rho_d) carrying the heptagon of difference d are
 *     all distinct over i
 *   - for every pair of rows {u,v}: sum_i M0[s_i^-1 u][s_i^-1 v] = 7
 * where M0[r][r'] = number of H0 pair-orbits between rows r and r'.
 * WLOG copy 0 = H0 (the normaliser is transitive on copies).
 *
 * usage: z7pattern hosi_z7.edges [outfile]
 * prints the number of pattern-level solutions; writes them (one per line:
 * 7 permutations) to outfile.  Patterns are counted with s(1)<s(2) when
 * rows 1,2 of H0 are interchangeable at pattern level (checked at run time).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int M0[7][7], W0[7];          /* W0[r] = heptagon difference in row r of H0 (0 = none) */
static int ncand[7];
static int cand[7][720][7];          /* cand[i][k][r] = s(r), s(0)=i */
static int contrib[7][720][21];
static int hrow[7][720][4];
static int pidx[7][7];
static int S[21], hused[4][7], chosen[7];
static long long nsol = 0, nodes[8];
static FILE *fo = NULL;
static int pu[21], pv[21];

static void dfs(int i) {
    if (i == 7) {
        for (int p = 0; p < 21; p++) if (S[p] != 7) return;
        nsol++;
        if (fo) {
            for (int c = 0; c < 7; c++) {
                for (int r = 0; r < 7; r++) fprintf(fo, "%d", cand[c][chosen[c]][r]);
                fputc(c == 6 ? '\n' : ' ', fo);
            }
        }
        return;
    }
    for (int k = 0; k < ncand[i]; k++) {
        int ok = 1;
        for (int d = 1; d <= 3 && ok; d++) if (hused[d][hrow[i][k][d]]) ok = 0;
        if (!ok) continue;
        const int *c = contrib[i][k];
        for (int p = 0; p < 21; p++) {
            int s = S[p] + c[p];
            if (s > 7) { ok = 0; break; }
            /* lower bound: future copies j>i contribute exactly 1 if j in {u,v}, else at most 3 */
            int fut = 0;
            for (int j = i + 1; j < 7; j++) fut += (j == pu[p] || j == pv[p]) ? 1 : 3;
            if (s + fut < 7) { ok = 0; break; }
        }
        if (!ok) continue;
        nodes[i]++;
        for (int p = 0; p < 21; p++) S[p] += c[p];
        for (int d = 1; d <= 3; d++) hused[d][hrow[i][k][d]] = 1;
        chosen[i] = k;
        dfs(i + 1);
        for (int d = 1; d <= 3; d++) hused[d][hrow[i][k][d]] = 0;
        for (int p = 0; p < 21; p++) S[p] -= c[p];
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage\n"); return 2; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("edges"); return 2; }
    int u, v, ne = 0;
    static int seen[7][7][7];
    int rho[4] = {-1, -1, -1, -1};
    while (fscanf(f, "%d %d", &u, &v) == 2) {
        ne++;
        if (u == 49 || v == 49) { int w = (u == 49) ? v : u; if (w / 7 != 0) { fprintf(stderr, "inf row != 0\n"); return 2; } continue; }
        int r = u / 7, x = u % 7, s = v / 7, y = v % 7;
        if (r == s) { int d = ((y - x) % 7 + 7) % 7; if (d > 3) d = 7 - d; W0[r] = d; rho[d] = r; }
        else { if (r > s) { int t = r; r = s; s = t; t = x; x = y; y = t; } int d = ((y - x) % 7 + 7) % 7; if (!seen[r][s][d]) { seen[r][s][d] = 1; M0[r][s]++; M0[s][r]++; } }
    }
    fclose(f);
    if (ne != 175) { fprintf(stderr, "expected 175 edges\n"); return 2; }
    printf("M0 (pair-orbits between rows):\n");
    for (int r = 0; r < 7; r++) { for (int s = 0; s < 7; s++) printf("%d ", M0[r][s]); printf("  heptagon diff %d\n", W0[r]); }
    printf("rho: d=1 row %d, d=2 row %d, d=3 row %d\n", rho[1], rho[2], rho[3]);
    if (rho[1] < 0 || rho[2] < 0 || rho[3] < 0) { fprintf(stderr, "missing heptagon\n"); return 2; }
    int np = 0;
    for (int a = 0; a < 7; a++) for (int b = a + 1; b < 7; b++) { pu[np] = a; pv[np] = b; pidx[a][b] = pidx[b][a] = np++; }
    /* is the transposition (1 2) a pattern automorphism?  then keep s(1)<s(2) only */
    int sym12 = 1;
    { int tr[7] = {0, 2, 1, 3, 4, 5, 6};
      for (int a = 0; a < 7; a++) { if (W0[tr[a]] != W0[a]) sym12 = 0; for (int b = 0; b < 7; b++) if (M0[tr[a]][tr[b]] != M0[a][b]) sym12 = 0; } }
    printf("rows 1,2 interchangeable at pattern level: %d\n", sym12);
    int perm[7];
    for (int i = 0; i < 7; i++) {
        ncand[i] = 0;
        int rest[6], nr = 0;
        for (int r = 0; r < 7; r++) if (r != i) rest[nr++] = r;
        int idx[6] = {0, 1, 2, 3, 4, 5};
        /* all permutations of rest via simple recursion-free enumeration */
        for (int code = 0; code < 46656; code++) {
            int c = code, used = 0, ok = 1;
            for (int j = 0; j < 6; j++) { idx[j] = c % 6; c /= 6; if (used & (1 << idx[j])) ok = 0; used |= 1 << idx[j]; }
            if (!ok) continue;
            perm[0] = i;
            for (int j = 0; j < 6; j++) perm[j + 1] = rest[idx[j]];
            if (sym12 && perm[1] > perm[2]) continue;
            if (i == 0) { int id = 1; for (int r = 0; r < 7; r++) if (perm[r] != r) id = 0; if (!id) continue; }
            int k = ncand[i]++;
            memcpy(cand[i][k], perm, sizeof perm);
            memset(contrib[i][k], 0, sizeof contrib[i][k]);
            for (int a = 0; a < 7; a++) for (int b = a + 1; b < 7; b++) contrib[i][k][pidx[perm[a]][perm[b]]] += M0[a][b];
            for (int d = 1; d <= 3; d++) hrow[i][k][d] = perm[rho[d]];
        }
    }
    printf("candidates per copy:"); for (int i = 0; i < 7; i++) printf(" %d", ncand[i]); printf("\n");
    if (argc > 2) fo = fopen(argv[2], "w");
    dfs(0);
    if (fo) fclose(fo);
    printf("nodes per level:"); for (int i = 0; i < 7; i++) printf(" %lld", nodes[i]); printf("\n");
    printf("PATTERN-LEVEL SOLUTIONS (copy 0 = H0%s): %lld\n", sym12 ? ", s(1)<s(2)" : "", nsol);
    return 0;
}
