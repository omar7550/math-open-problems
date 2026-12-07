// z7fam.c -- exact computations in the family F of Hoffman-Singleton copies on
// V = Z_7 x Z_7 (rows r, columns x; vertex 7r+x) u {inf=49} that are invariant under
//   alpha : (r,x) -> (r,x+1),  inf -> inf.
// Every such copy is g(H0) for g in N_{S_50}(<alpha>) fixing inf,
//   g = (s,t,m): (r,x) -> (s(r), m*x + t_r),  s in S_7, t in Z_7^7, m in Z_7^*,
// and, because N_Aut(H0)(<alpha>) = <alpha>:Z_6 contains every multiplier, each copy
// has exactly one representative with m = 1 and t_0 = 0   (5040 * 7^6 = 592,950,960).
//
// A copy is a set of 25 alpha-orbits of pairs (175 orbits in total):
//   rows a<b, difference d = x_b - x_a : index pb[a][b]+d      (147)
//   within row a, class c in {1,2,3}    : index 147+3a+(c-1)    (21)
//   {inf} x row a                       : index 168+a           (7)
//
// modes:
//   z7fam <edges> <zeta> count           : |D|, D = copies disjoint from H0
//   z7fam <edges> <zeta> cyclic          : for all beta in N with beta(H0) disjoint from H0,
//                                          longest L with beta^k(H0) disjoint from H0 for k=1..L
//   z7fam <edges> <zeta> anneal K seed iters T0 T1 nruns : anneal K copies (H0 fixed)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>

#define NR 7
typedef struct { uint64_t w[3]; } mask_t;
typedef struct { int8_t s[7], t[7], m; } gel;

static int A[50][50];
static int S[NR][NR], W[NR], p0;
static int pb[NR][NR];
static int mulmask[7][128], mulW[7][8];
static mask_t H0;

static inline int rot(int msk, int k) { k %= 7; if (k < 0) k += 7; return ((msk << k) | (msk >> (7 - k))) & 127; }
static inline void setbit(mask_t *M, int i) { M->w[i >> 6] |= 1ULL << (i & 63); }
static inline int disjoint(const mask_t *a, const mask_t *b) { return !((a->w[0] & b->w[0]) | (a->w[1] & b->w[1]) | (a->w[2] & b->w[2])); }
static inline int inter(const mask_t *a, const mask_t *b) { return __builtin_popcountll(a->w[0] & b->w[0]) + __builtin_popcountll(a->w[1] & b->w[1]) + __builtin_popcountll(a->w[2] & b->w[2]); }
static inline int cls(int d) { d %= 7; if (d < 0) d += 7; return d <= 3 ? d : 7 - d; }

static gel compose(const gel *g, const gel *h) { // g o h (h first)
  gel r; r.m = (int8_t)((g->m * h->m) % 7);
  for (int a = 0; a < 7; a++) { r.s[a] = g->s[h->s[a]]; r.t[a] = (int8_t)((g->m * h->t[a] + g->t[h->s[a]]) % 7); }
  return r;
}

static int gdisj(const gel *g) { // g(H0) and H0 share no pair-orbit?
  if (g->s[p0] == p0) return 0;
  for (int a = 0; a < 7; a++) if (mulW[g->m][W[a]] & W[g->s[a]]) return 0;
  for (int a = 0; a < 7; a++) for (int b = a + 1; b < 7; b++) {
    if (!S[a][b]) continue;
    if (rot(mulmask[g->m][S[a][b]], g->t[b] - g->t[a]) & S[g->s[a]][g->s[b]]) return 0;
  }
  return 1;
}

static mask_t gmask(const gel *g) {
  mask_t M = {{0, 0, 0}};
  setbit(&M, 168 + g->s[p0]);
  for (int a = 0; a < 7; a++) { int w = mulW[g->m][W[a]]; for (int c = 1; c <= 3; c++) if ((w >> (c - 1)) & 1) setbit(&M, 147 + 3 * g->s[a] + (c - 1)); }
  for (int a = 0; a < 7; a++) for (int b = a + 1; b < 7; b++) {
    int mm = rot(mulmask[g->m][S[a][b]], g->t[b] - g->t[a]); int sa = g->s[a], sb = g->s[b];
    for (int d = 0; d < 7; d++) if ((mm >> d) & 1) { if (sa < sb) setbit(&M, pb[sa][sb] + d); else setbit(&M, pb[sb][sa] + (7 - d) % 7); }
  }
  return M;
}

static int popc(const mask_t *a) { return __builtin_popcountll(a->w[0]) + __builtin_popcountll(a->w[1]) + __builtin_popcountll(a->w[2]); }

static void die(const char *m) { fprintf(stderr, "FATAL: %s\n", m); exit(1); }

static gel NA[42]; static int nNA = 0;

static void setup(const char *fe, const char *fz) {
  FILE *f = fopen(fe, "r"); if (!f) die("edges file");
  int u, v, ne = 0;
  while (fscanf(f, "%d %d", &u, &v) == 2) { A[u][v] = A[v][u] = 1; ne++; }
  fclose(f);
  if (ne != 175) die("edge count");
  int idx = 0;
  for (int a = 0; a < 7; a++) for (int b = a + 1; b < 7; b++) { pb[a][b] = idx; idx += 7; }
  if (idx != 147) die("pb");
  p0 = -1;
  for (int a = 0; a < 7; a++) {
    int c = 0; for (int x = 0; x < 7; x++) c += A[49][7 * a + x];
    if (c == 7) { if (p0 >= 0) die("two inf rows"); p0 = a; } else if (c != 0) die("inf row not alpha-invariant");
  }
  if (p0 < 0) die("no inf row");
  for (int a = 0; a < 7; a++) {
    W[a] = 0;
    for (int c = 1; c <= 3; c++) {
      int k = 0; for (int x = 0; x < 7; x++) k += A[7 * a + x][7 * a + (x + c) % 7];
      if (k == 7) W[a] |= 1 << (c - 1); else if (k != 0) die("loop not invariant");
    }
    for (int b = 0; b < 7; b++) {
      if (a == b) continue;
      S[a][b] = 0;
      for (int d = 0; d < 7; d++) {
        int k = 0; for (int x = 0; x < 7; x++) k += A[7 * a + x][7 * b + (x + d) % 7];
        if (k == 7) S[a][b] |= 1 << d; else if (k != 0) die("pair not invariant");
      }
    }
  }
  for (int m = 1; m < 7; m++) {
    for (int msk = 0; msk < 128; msk++) { int r = 0; for (int d = 0; d < 7; d++) if ((msk >> d) & 1) r |= 1 << ((m * d) % 7); mulmask[m][msk] = r; }
    for (int w = 0; w < 8; w++) { int r = 0; for (int c = 1; c <= 3; c++) if ((w >> (c - 1)) & 1) r |= 1 << (cls(m * c) - 1); mulW[m][w] = r; }
  }
  gel id; id.m = 1; for (int a = 0; a < 7; a++) { id.s[a] = (int8_t)a; id.t[a] = 0; }
  H0 = gmask(&id);
  if (popc(&H0) != 25) die("H0 does not have 25 orbits");
  // zeta
  int z[50];
  f = fopen(fz, "r"); if (!f) die("zeta file");
  for (int i = 0; i < 50; i++) if (fscanf(f, "%d", &z[i]) != 1) die("zeta read");
  fclose(f);
  if (z[49] != 49) die("zeta moves inf");
  gel ze;
  ze.m = (int8_t)(((z[1] % 7) - (z[0] % 7) + 7) % 7);
  for (int a = 0; a < 7; a++) { ze.s[a] = (int8_t)(z[7 * a] / 7); ze.t[a] = (int8_t)(z[7 * a] % 7); }
  for (int a = 0; a < 7; a++) for (int x = 0; x < 7; x++) if (z[7 * a + x] != 7 * ze.s[a] + (ze.m * x + ze.t[a]) % 7) die("zeta not affine");
  gel al = id; for (int a = 0; a < 7; a++) al.t[a] = 1;
  gel zp = id;
  for (int e = 0; e < 6; e++) {
    gel cur = zp;
    for (int j = 0; j < 7; j++) { NA[nNA++] = cur; cur = compose(&al, &cur); }
    zp = compose(&ze, &zp);
  }
  if (zp.m != 1) die("zeta^6 multiplier");
  for (int i = 0; i < nNA; i++) { mask_t M = gmask(&NA[i]); if (M.w[0] != H0.w[0] || M.w[1] != H0.w[1] || M.w[2] != H0.w[2]) die("N_A element does not fix H0"); }
  fprintf(stderr, "setup ok: p0=%d, zeta multiplier=%d, W=", p0, ze.m);
  for (int a = 0; a < 7; a++) fprintf(stderr, "%d ", W[a]);
  fprintf(stderr, "\nquotient |S[a][b]|:\n");
  for (int a = 0; a < 7; a++) { for (int b = 0; b < 7; b++) fprintf(stderr, "%d ", a == b ? 2 * __builtin_popcount(W[a]) : __builtin_popcount(S[a][b])); fprintf(stderr, "\n"); }
}

// ---- enumeration of D (m=1, t_0=0) ----
static int ss[7], tt[7], usedrow[7];
static long nD = 0, nStab = 0;
static gel *Dg = 0; static long capD = 0; static int storeD = 0;

static void dfs(int r) {
  if (r == 7) {
    if (storeD) {
      if (nD == capD) { capD = capD ? capD * 2 : (1 << 20); Dg = realloc(Dg, capD * sizeof(gel)); if (!Dg) die("oom"); }
      gel g; g.m = 1; for (int a = 0; a < 7; a++) { g.s[a] = (int8_t)ss[a]; g.t[a] = (int8_t)tt[a]; }
      Dg[nD] = g;
    }
    nD++;
    return;
  }
  for (int a = 0; a < 7; a++) {
    if (usedrow[a]) continue;
    if (r == p0 && a == p0) continue;
    if (W[r] & W[a]) continue;
    for (int t = 0; t < 7; t++) {
      if (r == 0 && t != 0) break;
      int ok = 1;
      for (int q = 0; q < r; q++) if (rot(S[q][r], t - tt[q]) & S[ss[q]][a]) { ok = 0; break; }
      if (!ok) continue;
      ss[r] = a; tt[r] = t; usedrow[a] = 1;
      dfs(r + 1);
      usedrow[a] = 0;
    }
  }
}

static uint64_t rs[2];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnd(void) { uint64_t s0 = rs[0], s1 = rs[1], r = s0 + s1; s1 ^= s0; rs[0] = rotl(s0, 24) ^ s1 ^ (s1 << 16); rs[1] = rotl(s1, 37); return r; }
static inline uint32_t rndn(uint32_t n) { return (uint32_t)(((rnd() >> 32) * (uint64_t)n) >> 32); }
static inline double rndu(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static void print_gel(FILE *f, const gel *g) {
  fprintf(f, "m=%d s=", g->m); for (int a = 0; a < 7; a++) fprintf(f, "%d", g->s[a]);
  fprintf(f, " t="); for (int a = 0; a < 7; a++) fprintf(f, "%d", g->t[a]);
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage\n"); return 1; }
  setup(argv[1], argv[2]);
  const char *mode = argv[3];
  if (!strcmp(mode, "count") || !strcmp(mode, "cyclic")) {
    storeD = !strcmp(mode, "cyclic");
    // sanity: number of m=1,t0=0 elements fixing H0 must be 1
    clock_t c0 = clock();
    dfs(0);
    printf("|D| = %ld copies of the family disjoint from H0 (family size 592950960), %.1fs\n", nD, (double)(clock() - c0) / CLOCKS_PER_SEC);
    fflush(stdout);
    if (!storeD) return 0;
    long hist[8] = {0};
    long tested = 0;
    for (long i = 0; i < nD; i++) {
      for (int a = 0; a < nNA; a++) {
        gel be = compose(&Dg[i], &NA[a]);
        gel cur = be; int L = 1;
        while (L < 7) { cur = compose(&cur, &be); if (cur.m == 1) { int idn = 1; for (int r = 0; r < 7; r++) if (cur.s[r] != r || cur.t[r] != cur.t[0]) idn = 0; if (idn) break; } if (!gdisj(&cur)) break; L++; }
        hist[L]++; tested++;
        if (L >= 4) { printf("CHAIN L=%d (=> %d pairwise disjoint copies) beta: ", L, L + 1); print_gel(stdout, &be); printf("\n"); fflush(stdout); }
      }
    }
    printf("cyclic test: %ld beta tested; histogram of L (L+1 copies H0,beta H0,..,beta^L H0 pairwise disjoint):\n", tested);
    for (int L = 1; L < 8; L++) printf("  L=%d : %ld\n", L, hist[L]);
    return 0;
  }
  if (!strcmp(mode, "extend")) {
    // z7fam <edges> <zeta> extend minL [stride [offset]]   (elements off, off+stride, ... of D)
    // For every chain H0, beta H0, .., beta^minL H0 (beta in N, pairwise disjoint; beta taken modulo
    // right multiplication by powers of alpha, which does not change the chain), list ALL copies X of
    // the family disjoint from every chain member, and compute the largest set of pairwise disjoint
    // such X.  total = (minL+1) + clique.   stride > 1 samples every stride-th element of D.
    int minL = atoi(argv[4]); long stride = argc > 5 ? atol(argv[5]) : 1; long off = argc > 6 ? atol(argv[6]) : 0;
    storeD = 1; dfs(0);
    mask_t *DM = malloc(nD * sizeof(mask_t)); if (!DM) die("oom");
    for (long i = 0; i < nD; i++) DM[i] = gmask(&Dg[i]);
    uint64_t *W0 = malloc(nD * sizeof(uint64_t)); if (!W0) die("oom");
    for (long i = 0; i < nD; i++) W0[i] = DM[i].w[0];
    printf("|D| = %ld; extend with minL=%d stride=%ld offset=%ld\n", nD, minL, stride, off); fflush(stdout);
    enum { MAXE = 20000 };
    static long E[MAXE];
    long nchains = 0, histTotal[16] = {0}, histE[8] = {0}; int bestTotal = 0;
    for (long i = off; i < nD; i += stride) for (int e = 0; e < 6; e++) {
      if (e == 0 && ((i - off) / stride) % 50000 == 0) { printf("progress i=%ld of %ld chains=%ld t4=%ld t5=%ld t6=%ld t7=%ld\n", i, nD, nchains, histTotal[4], histTotal[5], histTotal[6], histTotal[7]); fflush(stdout); }
      gel be = compose(&Dg[i], &NA[e * 7]);
      gel pw[8]; pw[1] = be; int L = 1;
      while (L < 6) {
        gel nx = compose(&pw[L], &be);
        if (nx.m == 1) { int idn = 1; for (int r = 0; r < 7; r++) if (nx.s[r] != r || nx.t[r] != nx.t[0]) idn = 0; if (idn) break; }
        if (!gdisj(&nx)) break;
        L++; pw[L] = nx;
      }
      if (L < minL) continue;
      nchains++;
      mask_t M[8]; for (int k = 1; k <= minL; k++) M[k] = gmask(&pw[k]);
      int nE = 0;
      mask_t U = {{0, 0, 0}};   // union of the chain members: X avoids all of them iff X avoids U
      for (int k = 1; k <= minL; k++) { U.w[0] |= M[k].w[0]; U.w[1] |= M[k].w[1]; U.w[2] |= M[k].w[2]; }
      const uint64_t u0 = U.w[0];
      for (long x = 0; x < nD; x++) {
        if (W0[x] & u0) continue;
        if ((DM[x].w[1] & U.w[1]) | (DM[x].w[2] & U.w[2])) continue;
        if (nE < MAXE) E[nE++] = x;
      }
      // largest pairwise-disjoint subset of E (sizes up to 7-(minL+1)); simple exhaustive search
      int need = 7 - (minL + 1); int cl = nE > 0 ? 1 : 0; long w[4] = {-1, -1, -1, -1};
      if (nE > 0) w[0] = E[0];
      for (int a = 0; a < nE && cl < need; a++) for (int b = a + 1; b < nE && cl < need; b++) {
        if (!disjoint(&DM[E[a]], &DM[E[b]])) continue;
        if (cl < 2) { cl = 2; w[0] = E[a]; w[1] = E[b]; }
        if (need < 3) continue;
        for (int c = b + 1; c < nE && cl < need; c++) {
          if (!disjoint(&DM[E[a]], &DM[E[c]]) || !disjoint(&DM[E[b]], &DM[E[c]])) continue;
          if (cl < 3) { cl = 3; w[0] = E[a]; w[1] = E[b]; w[2] = E[c]; }
          if (need < 4) continue;
          for (int d = c + 1; d < nE && cl < need; d++) {
            if (!disjoint(&DM[E[a]], &DM[E[d]]) || !disjoint(&DM[E[b]], &DM[E[d]]) || !disjoint(&DM[E[c]], &DM[E[d]])) continue;
            cl = 4; w[0] = E[a]; w[1] = E[b]; w[2] = E[c]; w[3] = E[d];
          }
        }
      }
      int total = minL + 1 + cl;
      histTotal[total]++; histE[nE > 6 ? 7 : nE]++;
      if (total > bestTotal) bestTotal = total;
      if (total >= 6 && L < 5) {   // 6 or 7 copies that are not simply a 6-chain
        printf("EXT total=%d chainL=%d nE=%d beta: ", total, L, nE); print_gel(stdout, &be);
        for (int q = 0; q < cl; q++) { printf(" | extra: "); print_gel(stdout, &Dg[w[q]]); }
        printf("\n"); fflush(stdout);
      }
      if (total >= 7) { printf("SEVEN beta: "); print_gel(stdout, &be); for (int q = 0; q < cl; q++) { printf(" | extra: "); print_gel(stdout, &Dg[w[q]]); } printf("\n"); fflush(stdout); }
    }
    printf("extend done: chains examined %ld, best total %d\n", nchains, bestTotal);
    for (int t2 = 0; t2 < 16; t2++) if (histTotal[t2]) printf("  total copies %d : %ld chains\n", t2, histTotal[t2]);
    for (int q = 0; q < 8; q++) if (histE[q]) printf("  |E| %s%d : %ld chains\n", q == 7 ? ">=" : "=", q, histE[q]);
    return 0;
  }
  if (!strcmp(mode, "anneal")) {
    int K = atoi(argv[4]); uint64_t seed = strtoull(argv[5], 0, 10); long iters = atol(argv[6]);
    double T0 = atof(argv[7]), T1 = atof(argv[8]); int nruns = atoi(argv[9]);
    rs[0] = seed * 0x9E3779B97F4A7C15ULL + 77; rs[1] = seed ^ 0xABCDEF0123456789ULL; for (int i = 0; i < 20; i++) rnd();
    gel g[8]; mask_t M[8];
    int gbest = 1 << 30; time_t t0 = time(0);
    for (int run = 0; run < nruns; run++) {
      g[0].m = 1; for (int a = 0; a < 7; a++) { g[0].s[a] = (int8_t)a; g[0].t[a] = 0; }
      M[0] = H0;
      for (int i = 1; i < K; i++) {
        g[i].m = 1; int perm[7]; for (int a = 0; a < 7; a++) perm[a] = a;
        for (int a = 6; a > 0; a--) { int b = rndn(a + 1); int x = perm[a]; perm[a] = perm[b]; perm[b] = x; }
        for (int a = 0; a < 7; a++) { g[i].s[a] = (int8_t)perm[a]; g[i].t[a] = (int8_t)rndn(7); }
        M[i] = gmask(&g[i]);
      }
      int E = 0; for (int i = 0; i < K; i++) for (int j = i + 1; j < K; j++) E += inter(&M[i], &M[j]);
      int best = E; double T = T0;
      for (long it = 0; it < iters && E > 0; it++) {
        if ((it & 8191) == 0) T = T0 * pow(T1 / T0, (double)it / (double)iters);
        int i = 1 + rndn(K - 1);
        gel ng = g[i];
        uint32_t mv = rndn(10);
        if (mv < 5) { int r = rndn(7); ng.t[r] = (int8_t)((ng.t[r] + 1 + rndn(6)) % 7); }
        else if (mv < 9) { int r1 = rndn(7), r2; do { r2 = rndn(7); } while (r2 == r1); int8_t x = ng.s[r1]; ng.s[r1] = ng.s[r2]; ng.s[r2] = x; if (rnd() & 1) { ng.t[r1] = (int8_t)rndn(7); ng.t[r2] = (int8_t)rndn(7); } }
        else { int r1 = rndn(7), r2, r3; do { r2 = rndn(7); } while (r2 == r1); do { r3 = rndn(7); } while (r3 == r1 || r3 == r2); int8_t x = ng.s[r1]; ng.s[r1] = ng.s[r2]; ng.s[r2] = ng.s[r3]; ng.s[r3] = x; }
        mask_t nm = gmask(&ng);
        int d = 0; for (int j = 0; j < K; j++) if (j != i) d += inter(&nm, &M[j]) - inter(&M[i], &M[j]);
        if (d <= 0 || rndu() < exp(-(double)d / T)) { g[i] = ng; M[i] = nm; E += d; if (E < best) best = E; }
      }
      int chk = 0; for (int i = 0; i < K; i++) for (int j = i + 1; j < K; j++) chk += inter(&M[i], &M[j]);
      if (chk != E) die("energy mismatch");
      if (best < gbest) gbest = best;
      if (run % 20 == 0 || E == 0) { printf("run %d final %d best %d gbest %d t=%lds\n", run, E, best, gbest, (long)(time(0) - t0)); fflush(stdout); }
      if (E == 0) {
        printf("SOLUTION K=%d\n", K);
        for (int i = 0; i < K; i++) { printf("  copy %d: ", i); print_gel(stdout, &g[i]); printf("\n"); }
        fflush(stdout);
        return 0;
      }
    }
    printf("anneal done: K=%d gbest=%d\n", K, gbest);
    return 0;
  }
  return 1;
}
