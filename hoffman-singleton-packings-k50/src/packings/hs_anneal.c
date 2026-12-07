// hs_anneal.c -- simulated annealing for edge-disjoint packings of Hoffman-Singleton
// copies in K_50, with an optional prescribed cyclic symmetry.
//
// State: B "base" copies, each a bijection p_j : V(HoSi) -> positions {0..49}.
// A fixed permutation sigma of the positions of order G generates the copies
//   sigma^k(p_j(HoSi)),  j < B, k < G          (M = B*G copies in total).
// Energy = sum over position pairs of C(cnt,2), cnt = number of copies using it.
// Energy 0  <=>  the M copies are pairwise edge-disjoint.
//
// usage: hs_anneal B G cycles seed iters T0 T1 nruns outprefix
//   cycles e.g. "6x8,1x2" (eight 6-cycles, two fixed points); "1x50" for no symmetry
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>

#define N 50
#define DEG 7
#define NE 175
#define MAXB 8
#define MAXG 8

static int adj[N][DEG];
static int eu[NE], ev[NE];
static int B, G;
static int sp[MAXG][N];
static int p[MAXB][N];
static int cnt[N][N];
static long E;

static uint64_t rs[2];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnd(void) {
  uint64_t s0 = rs[0], s1 = rs[1], r = s0 + s1;
  s1 ^= s0;
  rs[0] = rotl(s0, 24) ^ s1 ^ (s1 << 16);
  rs[1] = rotl(s1, 37);
  return r;
}
static inline uint32_t rndn(uint32_t n) { return (uint32_t)(((rnd() >> 32) * (uint64_t)n) >> 32); }
static inline double rndu(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static void build_hosi(void) {
  int deg[N];
  int ne = 0;
  memset(deg, 0, sizeof deg);
#define ADDE(a, b) do { int a_ = (a), b_ = (b); adj[a_][deg[a_]++] = b_; adj[b_][deg[b_]++] = a_; eu[ne] = a_; ev[ne] = b_; ne++; } while (0)
  for (int i = 0; i < 5; i++) for (int x = 0; x < 5; x++) ADDE(5 * i + x, 5 * i + (x + 1) % 5);
  for (int j = 0; j < 5; j++) for (int y = 0; y < 5; y++) ADDE(25 + 5 * j + y, 25 + 5 * j + (y + 2) % 5);
  for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) for (int x = 0; x < 5; x++) ADDE(5 * i + x, 25 + 5 * j + (x + i * j) % 5);
  if (ne != NE) { fprintf(stderr, "bad edge count\n"); exit(1); }
  for (int v = 0; v < N; v++) if (deg[v] != DEG) { fprintf(stderr, "bad degree\n"); exit(1); }
}

static inline void add_edge(int x, int y, long *dE) { *dE += cnt[x][y]; cnt[x][y]++; cnt[y][x] = cnt[x][y]; }
static inline void rem_edge(int x, int y, long *dE) { cnt[x][y]--; cnt[y][x] = cnt[x][y]; *dE -= cnt[x][y]; }

static long do_swap(int j, int u, int v) {
  long dE = 0;
  int *pj = p[j];
  int pu = pj[u], pv = pj[v];
  for (int a = 0; a < DEG; a++) { int w = adj[u][a]; if (w == v) continue; int pw = pj[w]; for (int k = 0; k < G; k++) rem_edge(sp[k][pu], sp[k][pw], &dE); }
  for (int a = 0; a < DEG; a++) { int w = adj[v][a]; if (w == u) continue; int pw = pj[w]; for (int k = 0; k < G; k++) rem_edge(sp[k][pv], sp[k][pw], &dE); }
  pj[u] = pv; pj[v] = pu;
  for (int a = 0; a < DEG; a++) { int w = adj[u][a]; if (w == v) continue; int pw = pj[w]; for (int k = 0; k < G; k++) add_edge(sp[k][pv], sp[k][pw], &dE); }
  for (int a = 0; a < DEG; a++) { int w = adj[v][a]; if (w == u) continue; int pw = pj[w]; for (int k = 0; k < G; k++) add_edge(sp[k][pu], sp[k][pw], &dE); }
  return dE;
}

static long full_energy(void) {
  long e = 0;
  memset(cnt, 0, sizeof cnt);
  for (int j = 0; j < B; j++)
    for (int i = 0; i < NE; i++)
      for (int k = 0; k < G; k++) {
        int x = sp[k][p[j][eu[i]]], y = sp[k][p[j][ev[i]]];
        e += cnt[x][y]; cnt[x][y]++; cnt[y][x] = cnt[x][y];
      }
  return e;
}

static void dump(const char *fn) {
  FILE *f = fopen(fn, "w");
  if (!f) { perror(fn); return; }
  fprintf(f, "%d\n", B * G);
  for (int j = 0; j < B; j++)
    for (int k = 0; k < G; k++) {
      for (int i = 0; i < NE; i++) fprintf(f, "%d %d ", sp[k][p[j][eu[i]]], sp[k][p[j][ev[i]]]);
      fprintf(f, "\n");
    }
  fprintf(f, "# B=%d G=%d sigma:", B, G);
  for (int x = 0; x < N; x++) fprintf(f, " %d", sp[1 % G][x]);
  fprintf(f, "\n");
  for (int j = 0; j < B; j++) { fprintf(f, "# p%d:", j); for (int v = 0; v < N; v++) fprintf(f, " %d", p[j][v]); fprintf(f, "\n"); }
  fclose(f);
}

int main(int argc, char **argv) {
  if (argc < 10) { fprintf(stderr, "usage: %s B G cycles seed iters T0 T1 nruns outprefix\n", argv[0]); return 1; }
  B = atoi(argv[1]); G = atoi(argv[2]);
  const char *cyc = argv[3];
  uint64_t seed = strtoull(argv[4], 0, 10);
  long iters = atol(argv[5]);
  double T0 = atof(argv[6]), T1 = atof(argv[7]);
  int nruns = atoi(argv[8]);
  const char *pref = argv[9];
  if (B < 1 || B > MAXB || G < 1 || G > MAXG) { fprintf(stderr, "bad B/G\n"); return 1; }
  build_hosi();
  // sigma from cycle type
  int sig[N], pos = 0;
  {
    char buf[256]; strncpy(buf, cyc, 255); buf[255] = 0;
    for (char *tok = strtok(buf, ","); tok; tok = strtok(0, ",")) {
      int len, c;
      if (sscanf(tok, "%dx%d", &len, &c) != 2) { fprintf(stderr, "bad cycle spec\n"); return 1; }
      for (int i = 0; i < c; i++) { for (int q = 0; q < len; q++) sig[pos + q] = pos + (q + 1) % len; pos += len; }
    }
    if (pos != N) { fprintf(stderr, "cycle type does not sum to 50 (%d)\n", pos); return 1; }
  }
  for (int x = 0; x < N; x++) sp[0][x] = x;
  for (int k = 1; k < G; k++) for (int x = 0; x < N; x++) sp[k][x] = sig[sp[k - 1][x]];
  for (int x = 0; x < N; x++) if (sig[sp[G - 1][x]] != x) { fprintf(stderr, "sigma^G != id\n"); return 1; }
  rs[0] = seed * 0x9E3779B97F4A7C15ULL + 0x1234567; rs[1] = seed ^ 0xDEADBEEFCAFEBABEULL;
  for (int i = 0; i < 20; i++) rnd();
  long gbest = 1L << 60;
  time_t t0 = time(0);
  for (int run = 0; run < nruns; run++) {
    for (int j = 0; j < B; j++) {
      for (int v = 0; v < N; v++) p[j][v] = v;
      for (int v = N - 1; v > 0; v--) { int w = rndn(v + 1); int t = p[j][v]; p[j][v] = p[j][w]; p[j][w] = t; }
    }
    E = full_energy();
    long best = E;
    static double acc[256];
    double T = T0;
    for (long it = 0; it < iters; it++) {
      if ((it & 16383) == 0) {
        T = T0 * pow(T1 / T0, (double)it / (double)iters);
        for (int d = 0; d < 256; d++) acc[d] = exp(-(double)d / (T * G));
      }
      int j = B > 1 ? (int)rndn(B) : 0;
      int u, v;
      if (rnd() & 1) {
        // focused: endpoint of a conflicting edge
        u = -1;
        for (int tries = 0; tries < 24; tries++) {
          int jj = B > 1 ? (int)rndn(B) : 0; int e = rndn(NE);
          if (cnt[p[jj][eu[e]]][p[jj][ev[e]]] >= 2) { j = jj; u = (rnd() & 1) ? eu[e] : ev[e]; break; }
        }
        if (u < 0) u = rndn(N);
      } else u = rndn(N);
      do { v = rndn(N); } while (v == u);
      long dE = do_swap(j, u, v);
      if (dE <= 0 || (dE < 256 && rndu() < acc[dE])) {
        E += dE;
        if (E < best) {
          best = E;
          if (E == 0) break;
        }
      } else {
        do_swap(j, u, v);
      }
    }
    long chk = full_energy();
    if (chk != E) { fprintf(stderr, "energy mismatch %ld vs %ld\n", chk, E); return 2; }
    if (best < gbest) gbest = best;
    printf("run %d final %ld best %ld gbest %ld (units of G=%d: %.1f) t=%lds\n", run, E, best, gbest, G, (double)best / G, (long)(time(0) - t0));
    fflush(stdout);
    if (E == 0) {
      char fn[512];
      snprintf(fn, sizeof fn, "%s_B%d_G%d_seed%llu_run%d.sol", pref, B, G, (unsigned long long)seed, run);
      dump(fn);
      printf("SOLUTION %s\n", fn);
      fflush(stdout);
      return 0;
    }
  }
  return 0;
}
