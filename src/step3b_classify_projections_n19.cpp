// Step 3B + Step 4: Exhaustive classification of ALL 19 x 19 cube-root projection matrices A
// for ALL 13 remaining admissible Gram types (a, b, c) with 8 <= a <= 13,
// PLUS exact GF(5) lifting rank check (Lemma 2.7 derived for n = 19) on every projection found!
//
// Remember: for each admissible (a, b, c) (with 8 <= a <= 13, a+b+c=19, b >= c >= 0):
//   - Row block 1 is a K_a (+10-clique) up to monomial equivalence + conjugation.
//     (Wait: we run WITHOUT conjugation on K_a, or WITH conjugation? With conjugation on the
//      final 19x19 matrix A, taking K_a up to equiv+conj is 100% lossless! For extra certainty
//      we can also cross-check without conjugation.)
//   - Every remaining row in blocks 2 and 3 (b + c = 19 - a rows) MUST lie in R_-(S), the set of
//     all normal-form rows in Omega_3^19 having inner product -5 (profile (3, 8, 8)) with EVERY
//     one of the a rows of S!
//   - The remaining 19 - a rows form a (19 - a)-clique in the compatibility graph Gamma_-(S)
//     where r1 ~ r2 iff ip(r1, r2) in {-5, +10} (in fact, even stronger: their Gram graph must
//     be K_b + K_c, so every vertex in the clique has degree b-1 or c-1 in the +10 subgraph!).

#include <iostream>
#include <fstream>
#include <vector>
#include <array>
#include <unordered_set>
#include <map>
#include <string>
#include <algorithm>
#include <numeric>
#include <chrono>
#include <iomanip>
#include <cstdint>
#include <cstring>

extern "C" {
#include <nauty/nauty.h>
}

using std::cout;
using std::endl;
using std::vector;
using std::array;
using std::unordered_set;
using std::map;
using std::string;
using std::pair;
using std::fixed;
using std::setprecision;
using std::setw;
using std::iota;
using std::max;
using std::min;
using std::swap;

static const int N19 = 19;

string canon_single19(const vector<array<uint8_t, N19>>& M, int base_row, bool conj) {
    int r = (int)M.size();
    int nv = 2 * r + N19;
    graph g[MAXN * MAXM];
    graph cg[MAXN * MAXM];
    int lab[MAXN], ptn[MAXN], orbits[MAXN];
    static DEFAULTOPTIONS_GRAPH(options);
    statsblk stats;
    options.getcanon = TRUE;
    options.defaultptn = FALSE;

    int m = SETWORDSNEEDED(nv);
    EMPTYGRAPH(g, m, nv);
    for (int i = 0; i < r; i++) { ADDONEEDGE(g, i, r + i, m); }
    for (int i = 0; i < r; i++) {
        for (int k = 0; k < N19; k++) {
            int v = (M[i][k] + 3 - M[base_row][k]) % 3;
            if (conj && v != 0) v = 3 - v;
            if (v == 1) { ADDONEEDGE(g, i, 2 * r + k, m); }
            else if (v == 2) { ADDONEEDGE(g, r + i, 2 * r + k, m); }
        }
    }
    for (int i = 0; i < nv; i++) { lab[i] = i; ptn[i] = 1; }
    ptn[r - 1] = 0;
    ptn[2 * r - 1] = 0;
    ptn[nv - 1] = 0;

    densenauty(g, lab, ptn, orbits, &options, &stats, m, nv, cg);
    string res(nv * m * sizeof(setword), '\0');
    memcpy(&res[0], cg, res.size());
    return res;
}

string canonical_matrix19(const vector<array<uint8_t, N19>>& M, bool allow_conj) {
    int r = (int)M.size();
    string best;
    for (int i0 = 0; i0 < r; i0++) {
        string c1 = canon_single19(M, i0, false);
        if (best.empty() || c1 < best) best = c1;
        if (allow_conj) {
            string c2 = canon_single19(M, i0, true);
            if (c2 < best) best = c2;
        }
    }
    return best;
}

inline int row_ip19(const array<uint8_t, N19>& a, const array<uint8_t, N19>& b) {
    int c0 = 0, c1 = 0, c2 = 0;
    for (int k = 0; k < N19; k++) {
        int d = a[k] - b[k];
        if (d < 0) d += 3;
        if (d == 0) c0++;
        else if (d == 1) c1++;
        else c2++;
    }
    if (c0 == 13 && c1 == 3 && c2 == 3) return 10;
    if (c0 == 3 && c1 == 8 && c2 == 8) return -5;
    return 0;
}

// Check column profile condition: for every pair of columns (c1, c2), the counts of
// (A[i][c1] - A[i][c2]) mod 3 must be a cyclic permutation of (13, 3, 3) or (3, 8, 8)!
bool check_col_profiles19(const vector<array<uint8_t, N19>>& A) {
    for (int c1 = 0; c1 < N19; c1++) {
        for (int c2 = c1 + 1; c2 < N19; c2++) {
            int cnt[3] = {0, 0, 0};
            for (int i = 0; i < N19; i++) {
                int d = A[i][c1] - A[i][c2];
                if (d < 0) d += 3;
                cnt[d]++;
            }
            array<int, 3> s = {cnt[0], cnt[1], cnt[2]};
            std::sort(s.begin(), s.end());
            if (!(s == array<int,3>{3, 3, 13} || s == array<int,3>{3, 8, 8})) return false;
        }
    }
    return true;
}

// Generate all rows with ip = +10 vs all rows of M
vector<array<uint8_t, N19>> gen_plus10_ext(const vector<array<uint8_t, N19>>& M) {
    int r = (int)M.size();
    vector<array<uint8_t, N19>> out;
    if (r == 1) {
        array<uint8_t, N19> row{};
        for (int k = 13; k < 16; k++) row[k] = 1;
        for (int k = 16; k < 19; k++) row[k] = 2;
        out.push_back(row);
        return out;
    }
    int curc[24][3];
    memset(curc, 0, sizeof(curc));
    array<uint8_t, N19> row{};
    auto dfs = [&](auto& self, int col, int rem0, int rem1, int rem2) -> void {
        if (col == N19) { out.push_back(row); return; }
        int rems[3] = {rem0, rem1, rem2};
        for (int v = 0; v < 3; v++) {
            if (rems[v] == 0) continue;
            bool ok = true;
            for (int i = 1; i < r; i++) {
                int d = v - M[i][col]; if (d < 0) d += 3;
                if (curc[i][d] + 1 > (d == 0 ? 13 : 3)) { ok = false; break; }
            }
            if (!ok) continue;
            row[col] = (uint8_t)v;
            for (int i = 1; i < r; i++) {
                int d = v - M[i][col]; if (d < 0) d += 3;
                curc[i][d]++;
            }
            self(self, col + 1, rem0 - (v == 0), rem1 - (v == 1), rem2 - (v == 2));
            for (int i = 1; i < r; i++) {
                int d = v - M[i][col]; if (d < 0) d += 3;
                curc[i][d]--;
            }
        }
    };
    dfs(dfs, 0, 13, 3, 3);
    return out;
}

// Generate all rows in R_-(S): profile (3, 8, 8) vs EVERY row of S!
// Fast pruning: also enforce remaining columns >= needed counts (curc[i][d] + rem_cols >= target[d])!
vector<array<uint8_t, N19>> gen_minus5_rows(const vector<array<uint8_t, N19>>& S) {
    int r = (int)S.size();
    vector<array<uint8_t, N19>> out;
    int curc[24][3];
    memset(curc, 0, sizeof(curc));
    array<uint8_t, N19> row{};
    const int targ[3] = {3, 8, 8};

    auto dfs = [&](auto& self, int col, int rem0, int rem1, int rem2) -> void {
        if (col == N19) { out.push_back(row); return; }
        int rem_after = N19 - col - 1;
        int rems[3] = {rem0, rem1, rem2};
        for (int v = 0; v < 3; v++) {
            if (rems[v] == 0) continue;
            bool ok = true;
            for (int i = 1; i < r; i++) {
                int d = v - S[i][col]; if (d < 0) d += 3;
                if (curc[i][d] + 1 > targ[d]) { ok = false; break; }
                // Check lower bound on the other two symbols
                for (int u = 0; u < 3; u++) {
                    int nu = curc[i][u] + (u == d);
                    if (nu + rem_after < targ[u]) { ok = false; break; }
                }
                if (!ok) break;
            }
            if (!ok) continue;
            row[col] = (uint8_t)v;
            for (int i = 1; i < r; i++) {
                int d = v - S[i][col]; if (d < 0) d += 3;
                curc[i][d]++;
            }
            self(self, col + 1, rem0 - (v == 0), rem1 - (v == 1), rem2 - (v == 2));
            for (int i = 1; i < r; i++) {
                int d = v - S[i][col]; if (d < 0) d += 3;
                curc[i][d]--;
            }
        }
    };
    dfs(dfs, 0, 3, 8, 8);
    return out;
}

// Exact GF(5) Gaussian elimination for n = 19 (342 vars, 531 non-trivial equations)
pair<int, int> gf5_rank_n19(const vector<array<uint8_t, N19>>& A) {
    int n = N19;
    int nvars = (n - 1) * n; // 342 vars: b_{i,k} for i=1..18, k=0..18 (b_{0,k}=0)
    vector<vector<int>> rows;
    for (int i = 1; i < n; i++) {
        vector<int> r(nvars, 0);
        for (int k = 0; k < n; k++) r[(i - 1) * n + k] = 1;
        rows.push_back(std::move(r));
    }
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            for (int rem = 0; rem < 3; rem++) {
                vector<int> r(nvars, 0);
                for (int k = 0; k < n; k++) {
                    int diff = (A[j][k] - A[i][k] + 3) % 3;
                    if (diff == rem) {
                        if (i > 0) r[(i - 1) * n + k] = (r[(i - 1) * n + k] + 1) % 5;
                        if (j > 0) r[(j - 1) * n + k] = (r[(j - 1) * n + k] + 4) % 5;
                    }
                }
                rows.push_back(std::move(r));
            }
        }
    }
    int inv5[5] = {0, 1, 3, 2, 4};
    int rank = 0;
    for (int col = 0; col < nvars; col++) {
        int piv = -1;
        for (int r = rank; r < (int)rows.size(); r++) if (rows[r][col] != 0) { piv = r; break; }
        if (piv == -1) continue;
        swap(rows[rank], rows[piv]);
        int inv = inv5[rows[rank][col]];
        if (inv != 1) for (int c = col; c < nvars; c++) rows[rank][c] = (rows[rank][c] * inv) % 5;
        for (int r = rank + 1; r < (int)rows.size(); r++) {
            int f = rows[r][col];
            if (f != 0) {
                for (int c = col; c < nvars; c++)
                    rows[r][c] = (rows[r][c] + 5 - (f * rows[rank][c]) % 5) % 5;
            }
        }
        rank++;
    }
    return {rank, (int)rows.size()};
}

// Fast bitset-based exact clique finder in Gamma_-(S) for cliques of size need_k (and max clique size)
// Wait: nr can be up to several thousand! Use degree-ordered greedy coloring upper bound (Tomita/Cliquer style)!
struct CliqueFinder {
    int n, need_k;
    int W; // number of 64-bit words
    vector<vector<uint64_t>> adj; // bitset adjacency
    int best_w = 0;
    vector<vector<int>> found_cliques;
    vector<int> cur_q;
    long long nodes = 0;

    CliqueFinder(const vector<vector<int>>& adj_list, int need_k_) : n((int)adj_list.size()), need_k(need_k_) {
        W = (n + 63) / 64;
        adj.assign(n, vector<uint64_t>(W, 0));
        for (int i = 0; i < n; i++)
            for (int u : adj_list[i])
                adj[i][u >> 6] |= (1ULL << (u & 63));
    }

    // Greedy sequential coloring of P to get vertices sorted by color + color upper bounds (Tomita MCQ!)
    void color_sort(const vector<int>& P, vector<int>& order, vector<int>& bounds) {
        int m = (int)P.size();
        order.clear(); order.reserve(m);
        bounds.clear(); bounds.reserve(m);
        vector<vector<int>> cols;
        for (int v : P) {
            int c = 0;
            while (c < (int)cols.size()) {
                bool conflict = false;
                for (int u : cols[c]) {
                    if ((adj[v][u >> 6] >> (u & 63)) & 1ULL) { conflict = true; break; }
                }
                if (!conflict) break;
                c++;
            }
            if (c == (int)cols.size()) cols.emplace_back();
            cols[c].push_back(v);
        }
        for (int c = 0; c < (int)cols.size(); c++) {
            for (int v : cols[c]) {
                order.push_back(v);
                bounds.push_back(c + 1);
            }
        }
    }

    void expand(const vector<int>& P) {
        nodes++;
        if (P.empty()) {
            if ((int)cur_q.size() > best_w) best_w = (int)cur_q.size();
            return;
        }
        vector<int> order, bounds;
        color_sort(P, order, bounds);
        for (int i = (int)order.size() - 1; i >= 0; i--) {
            int sz = (int)cur_q.size();
            // Prune only if we can neither reach need_k nor beat best_w
            if (sz + bounds[i] < need_k && sz + bounds[i] <= best_w) return;
            int v = order[i];
            cur_q.push_back(v);
            if ((int)cur_q.size() > best_w) best_w = (int)cur_q.size();
            if ((int)cur_q.size() == need_k) {
                found_cliques.push_back(cur_q);
                // Keep exploring if we only need exact need_k (cannot exceed need_k if need_k is target,
                // wait: we DO want all cliques of size need_k, and also check if > need_k exists? No, 19 rows max!)
            } else {
                vector<int> nxt;
                nxt.reserve(i);
                for (int j = 0; j < i; j++) {
                    int u = order[j];
                    if ((adj[v][u >> 6] >> (u & 63)) & 1ULL) nxt.push_back(u);
                }
                if (!nxt.empty()) expand(nxt);
            }
            cur_q.pop_back();
        }
    }

    void run() {
        if (n == 0) return;
        vector<int> P(n);
        iota(P.begin(), P.end(), 0);
        // Sort initial P by descending degree
        vector<int> deg(n, 0);
        for (int i = 0; i < n; i++)
            for (int w = 0; w < W; w++) deg[i] += __builtin_popcountll(adj[i][w]);
        std::sort(P.begin(), P.end(), [&](int a, int b) { return deg[a] > deg[b]; });
        expand(P);
    }
};

int main(int argc, char** argv) {
    // Optional arg: specific clique size a to run (default: all a from 13 down to 8)
    int only_a = (argc > 1) ? std::stoi(argv[1]) : -1;
    auto t_all = std::chrono::steady_clock::now();

    using Mat = vector<array<uint8_t, N19>>;
    array<uint8_t, N19> zero_row{};
    vector<vector<Mat>> cliques(15);
    cliques[1] = { {zero_row} };
    for (int k = 2; k <= 14; k++) {
        unordered_set<string> seen;
        for (const auto& M : cliques[k - 1]) {
            for (const auto& row : gen_plus10_ext(M)) {
                Mat M2 = M; M2.push_back(row);
                string key = canonical_matrix19(M2, true);
                if (seen.insert(key).second) cliques[k].push_back(std::move(M2));
            }
        }
    }
    cout << "Built all K_a seeds (a=8..13): "
         << "K8=" << cliques[8].size() << " K9=" << cliques[9].size()
         << " K10=" << cliques[10].size() << " K11=" << cliques[11].size()
         << " K12=" << cliques[12].size() << " K13=" << cliques[13].size()
         << " K14=" << cliques[14].size() << endl;

    vector<Mat> all_projections;
    for (int a = 13; a >= 8; a--) {
        if (only_a != -1 && a != only_a) continue;
        auto ta = std::chrono::steady_clock::now();
        int need_k = 19 - a;
        cout << "\n=== Testing a = " << a << " (" << cliques[a].size()
             << " seeds, need " << need_k << "-clique in R_-(S)) ===" << endl;
        int max_R = 0, max_omega = 0, total_hits = 0;
        long long total_R = 0, total_nodes = 0;
        for (size_t si = 0; si < cliques[a].size(); si++) {
            const auto& S = cliques[a][si];
            auto R = gen_minus5_rows(S);
            int nr = (int)R.size();
            total_R += nr;
            if (nr > max_R) max_R = nr;
            if (nr < need_k) continue;
            // Build compatibility graph Gamma_-(S) (edge iff ip in {-5, +10})
            vector<vector<int>> adj(nr);
            for (int i = 0; i < nr; i++)
                for (int j = i + 1; j < nr; j++)
                    if (row_ip19(R[i], R[j]) != 0) {
                        adj[i].push_back(j);
                        adj[j].push_back(i);
                    }
            CliqueFinder cf(adj, need_k);
            cf.run();
            total_nodes += cf.nodes;
            if (cf.best_w > max_omega) max_omega = cf.best_w;
            if (!cf.found_cliques.empty()) {
                total_hits += (int)cf.found_cliques.size();
                cout << "   *** HIT on a=" << a << " seed " << si << ": |R|=" << nr
                     << " found " << cf.found_cliques.size() << " cliques of size " << need_k << "!" << endl;
                for (const auto& clq : cf.found_cliques) {
                    Mat F = S;
                    for (int idx : clq) F.push_back(R[idx]);
                    all_projections.push_back(std::move(F));
                }
            }
            if (a <= 9 && (si % 10 == 0 || nr > 300)) {
                cout << "   [a=" << a << " seed " << si << "/" << cliques[a].size()
                     << "] |R|=" << nr << " omega=" << cf.best_w
                     << " nodes=" << cf.nodes << endl;
            }
        }
        double dta = std::chrono::duration<double>(std::chrono::steady_clock::now() - ta).count();
        cout << "Summary a=" << a << ": seeds=" << cliques[a].size()
             << " sum|R|=" << total_R << " max|R|=" << max_R
             << " max_omega=" << max_omega << "/" << need_k
             << " hits=" << total_hits << " nodes=" << total_nodes
             << " (" << fixed << setprecision(2) << dta << " s)" << endl;
    }

    cout << "\n=== TOTAL 19x19 PROJECTIONS FOUND: " << all_projections.size() << " ===" << endl;
    unordered_set<string> uniq;
    vector<Mat> reps;
    for (const auto& F : all_projections) {
        string key = canonical_matrix19(F, true);
        if (uniq.insert(key).second) reps.push_back(F);
    }
    cout << "Unique projection classes (up to equiv+conj): " << reps.size() << endl;
    for (size_t ri = 0; ri < reps.size(); ri++) {
        bool col_ok = check_col_profiles19(reps[ri]);
        // Gram type
        vector<int> deg(19, 0);
        for (int i = 0; i < 19; i++)
            for (int j = 0; j < 19; j++)
                if (i != j && row_ip19(reps[ri][i], reps[ri][j]) == 10) deg[i]++;
        map<int, int> hist;
        for (int d : deg) hist[d + 1]++;
        auto [rk, neq] = gf5_rank_n19(reps[ri]);
        cout << "  Class " << (ri + 1) << ": col_profiles_ok=" << col_ok << " blocks=";
        for (auto [bs, cnt] : hist) cout << bs << "(x" << cnt/bs << ") ";
        cout << "| GF(5) rank=" << rk << "/342 (" << neq << " eqs)" << endl;
        // Print matrix if col_ok or rk < 342
        if (col_ok || rk < 342) {
            for (int i = 0; i < 19; i++) {
                cout << "    ";
                for (int k = 0; k < 19; k++) cout << (int)reps[ri][i][k];
                cout << "\n";
            }
        }
    }
    double dt_all = std::chrono::duration<double>(std::chrono::steady_clock::now() - t_all).count();
    cout << "Total wall time: " << fixed << setprecision(2) << dt_all << " s." << endl;
    return 0;
}
