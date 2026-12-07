// enum_all.cpp -- audit helper: enumerate all models of a CNF projected on a set of
// variables, with blocking clauses, using the CaDiCaL library.
// usage: enum_all file.cnf nproj [limit]      (projection = variables 1..nproj)
// output: one line per model: the true projection variables, space separated;
//         last line "c exhausted <count>" or "c limit <count>".
#include <cadical.hpp>
#include <cstdio>
#include <cstdlib>
#include <vector>
int main(int argc, char **argv) {
  if (argc < 3) return 2;
  CaDiCaL::Solver s;
  FILE *f = fopen(argv[1], "r");
  if (!f) return 2;
  int nproj = atoi(argv[2]);
  long limit = argc > 3 ? atol(argv[3]) : -1;
  char line[1 << 16];
  int c;
  while ((c = fgetc(f)) != EOF) {
    if (c == 'c' || c == 'p') { if (!fgets(line, sizeof line, f)) break; continue; }
    ungetc(c, f);
    int lit;
    if (fscanf(f, "%d", &lit) != 1) break;
    s.add(lit);
  }
  fclose(f);
  long count = 0;
  while (limit < 0 || count < limit) {
    int res = s.solve();
    if (res != 10) { printf("c exhausted %ld\n", count); return 0; }
    count++;
    std::vector<int> block;
    for (int v = 1; v <= nproj; v++) {
      int val = s.val(v);
      if (val > 0) { printf("%d ", v); block.push_back(-v); } else block.push_back(v);
    }
    printf("\n");
    for (int l : block) s.add(l);
    s.add(0);
  }
  printf("c limit %ld\n", count);
  return 0;
}
