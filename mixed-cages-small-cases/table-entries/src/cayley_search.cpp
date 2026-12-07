// Fast CEGAR Cayley mixed-graph finder using libcadical.
// Reads a group specification from stdin:
//   n r z g max_iters
//   <n lines of n ints: mul[x][y] for x,y in 0..n-1, identity = 0>
// Searches for symmetric S_E (|S_E|=r) and asymmetric S_A (|S_A|=z), disjoint,
// avoiding identity 0, such that the Cayley mixed graph has girth >= g (and
// reports exact girth). Prints either:
//   SAT girth=<g_actual> SE=<...> SA=<...>
//   UNSAT iters=<k>
//   LIMIT iters=<k>

#include <cadical.hpp>

#include <algorithm>
#include <deque>
#include <iostream>
#include <set>
#include <utility>
#include <vector>

struct SeqCounter {
    CaDiCaL::Solver& s;
    int& nv;
    int new_var() { return ++nv; }
    void cl(const std::vector<int>& c) {
        for (int l : c) s.add(l);
        s.add(0);
    }
    void at_most_k(const std::vector<int>& x, int k) {
        int m = (int)x.size();
        if (k < 0) { cl({}); return; }
        if (k == 0) { for (int v : x) cl({-v}); return; }
        if (k >= m) return;
        std::vector<std::vector<int>> reg(m - 1, std::vector<int>(k));
        for (int i = 0; i < m - 1; ++i)
            for (int j = 0; j < k; ++j)
                reg[i][j] = new_var();
        cl({-x[0], reg[0][0]});
        for (int j = 1; j < k; ++j) cl({-reg[0][j]});
        for (int i = 1; i < m - 1; ++i) {
            cl({-x[i], reg[i][0]});
            cl({-reg[i - 1][0], reg[i][0]});
            for (int j = 1; j < k; ++j) {
                cl({-x[i], -reg[i - 1][j - 1], reg[i][j]});
                cl({-reg[i - 1][j], reg[i][j]});
            }
            cl({-x[i], -reg[i - 1][k - 1]});
        }
        cl({-x[m - 1], -reg[m - 2][k - 1]});
    }
    void exact_k(const std::vector<int>& x, int k) {
        at_most_k(x, k);
        std::vector<int> nx;
        nx.reserve(x.size());
        for (int v : x) nx.push_back(-v);
        at_most_k(nx, (int)x.size() - k);
    }
};

int main() {
    int n, r, z, g, max_iters;
    if (!(std::cin >> n >> r >> z >> g >> max_iters)) return 2;
    std::vector<std::vector<int>> mul(n, std::vector<int>(n));
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            std::cin >> mul[i][j];

    std::vector<int> inv(n, -1);
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            if (mul[i][j] == 0) inv[i] = j;

    CaDiCaL::Solver solver;
    solver.set("quiet", 1);
    int nv = 0;
    SeqCounter sc{solver, nv};

    std::vector<int> E(n, 0), A(n, 0), S(n, 0);
    for (int x = 1; x < n; ++x) E[x] = sc.new_var();
    for (int x = 1; x < n; ++x) A[x] = sc.new_var();
    for (int x = 1; x < n; ++x) S[x] = sc.new_var();

    for (int x = 1; x < n; ++x) {
        int ix = inv[x];
        // E symmetric: E[x] <=> E[inv[x]]
        if (x < ix) {
            sc.cl({-E[x], E[ix]});
            sc.cl({-E[ix], E[x]});
        }
        // A asymmetric: no antiparallel arcs, no involution arcs
        if (x == ix) {
            sc.cl({-A[x]});
        } else if (x < ix) {
            sc.cl({-A[x], -A[ix]});
        }
        // Disjointness & step definition
        sc.cl({-E[x], -A[x]});
        sc.cl({-E[x], S[x]});
        sc.cl({-A[x], S[x]});
        sc.cl({-S[x], E[x], A[x]});
    }

    std::vector<int> e_lits, a_lits, s_lits;
    for (int x = 1; x < n; ++x) {
        e_lits.push_back(E[x]);
        a_lits.push_back(A[x]);
        s_lits.push_back(S[x]);
    }
    sc.exact_k(e_lits, r);
    sc.exact_k(a_lits, z);
    sc.exact_k(s_lits, r + z);

    // Pre-encode all 3-cycles: a * b * c = 0 (a, b, c != 0).
    if (g >= 4) {
        for (int a = 1; a < n; ++a) {
            for (int b = 1; b < n; ++b) {
                int ab = mul[a][b];
                if (ab == 0) continue; // a * b = 0 means b = inv[a]
                int c = inv[ab];
                if (c != 0) {
                    sc.cl({-S[a], -S[b], -S[c]});
                }
            }
        }
    }

    // Pre-encode all 4-cycles when g >= 5 and n <= 45 (fast and cuts CEGAR iterations).
    if (g >= 5 && n <= 45) {
        for (int a = 1; a < n; ++a) {
            for (int b = 1; b < n; ++b) {
                int ab = mul[a][b];
                if (ab == 0) continue;
                for (int c = 1; c < n; ++c) {
                    if (mul[b][c] == 0) continue;
                    int abc = mul[ab][c];
                    if (abc == 0) continue;
                    int d = inv[abc];
                    if (d == 0) continue;
                    if (mul[c][d] == 0 || mul[d][a] == 0) continue;
                    sc.cl({-S[a], -S[b], -S[c], -S[d]});
                }
            }
        }
    }

    // CEGAR loop for exact non-backtracking cycles of length 3..g-1.
    for (int iter = 1; iter <= max_iters; ++iter) {
        int res = solver.solve();
        if (res == 20) {
            std::cout << "UNSAT iters=" << iter << "\n";
            return 0;
        }
        if (res != 10) {
            std::cout << "ERR code=" << res << "\n";
            return 3;
        }
        std::vector<int> se, sa, steps;
        for (int x = 1; x < n; ++x) {
            if (solver.val(E[x]) > 0) { se.push_back(x); steps.push_back(x); }
            else if (solver.val(A[x]) > 0) { sa.push_back(x); steps.push_back(x); }
        }

        // Exact non-backtracking BFS from identity 0 over states (node, last_step).
        // Start with each first_step s0 in steps -> state (s0, s0) at dist 1.
        // We forbid returning via inv[s0] at the end, and forbid step == inv[last_step].
        int best_girth = 1000000;
        std::vector<std::vector<int>> bad_cycles;

        for (int s0 : steps) {
            // dist[u][step_idx] not needed; state id = u * n + last_step.
            // Better: track parent per state visited.
            std::vector<int> dist(n * n, -1);
            std::vector<int> parent(n * n, -1);
            std::deque<int> q;
            int init = s0 * n + s0;
            dist[init] = 1;
            q.push_back(init);

            while (!q.empty()) {
                int st = q.front(); q.pop_front();
                int u = st / n;
                int last = st % n;
                int d = dist[st];
                if (d + 1 >= best_girth && d + 1 >= g) break;
                for (int s : steps) {
                    if (s == inv[last]) continue; // immediate backtrack
                    int v = mul[u][s];
                    if (v == 0) {
                        if (s == inv[s0]) continue; // backtracks at identity
                        int cyc_len = d + 1;
                        if (cyc_len < best_girth) best_girth = cyc_len;
                        if (cyc_len < g && (int)bad_cycles.size() < 32) {
                            std::vector<int> used;
                            used.push_back(s);
                            int cur = st;
                            while (cur != -1) {
                                used.push_back(cur % n);
                                cur = parent[cur];
                            }
                            bad_cycles.push_back(std::move(used));
                        }
                        continue;
                    }
                    if (d + 1 < g || (best_girth == 1000000 && d + 1 < 25)) {
                        int nst = v * n + s;
                        if (dist[nst] == -1) {
                            dist[nst] = d + 1;
                            parent[nst] = st;
                            q.push_back(nst);
                        }
                    }
                }
            }
        }

        if (bad_cycles.empty()) {
            std::cout << "SAT girth=" << best_girth << " SE=";
            for (size_t i = 0; i < se.size(); ++i) std::cout << (i ? "," : "") << se[i];
            std::cout << " SA=";
            for (size_t i = 0; i < sa.size(); ++i) std::cout << (i ? "," : "") << sa[i];
            std::cout << "\n";
            return 0;
        }

        // Add deduplicated blocking clauses for all discovered short cycles.
        std::set<std::vector<int>> uniq_clauses;
        for (auto& cyc : bad_cycles) {
            std::sort(cyc.begin(), cyc.end());
            cyc.erase(std::unique(cyc.begin(), cyc.end()), cyc.end());
            uniq_clauses.insert(cyc);
        }
        for (const auto& c : uniq_clauses) {
            std::vector<int> lits;
            lits.reserve(c.size());
            for (int x : c) lits.push_back(-S[x]);
            sc.cl(lits);
        }
    }

    std::cout << "LIMIT iters=" << max_iters << "\n";
    return 0;
}
