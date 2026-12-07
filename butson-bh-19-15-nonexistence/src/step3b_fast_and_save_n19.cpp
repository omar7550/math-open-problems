// Step 3B (fast multi-threaded + exact save): Exhaustive classification of ALL 19 x 19
// cube-root projection matrices A across all K_a seeds (a = 8..13), saving every unique
// representative (up to monomial equivalence + conjugation) to a clean file for Step 4.
// Also verifies K_a counts WITHOUT conjugation (allow_conj = false) vs WITH conjugation.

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
#include <thread>
#include <mutex>
#include <cstdint>
#include <cstring>

extern "C" {
#include <nauty/nauty.h>
}

using std::cout;
using std::endl;
using std::ofstream;
using std::vector;
using std::array;
using std::unordered_set;
using std::map;
using std::string;
using std::pair;
using std::fixed;
using std::setprecision;
using std::iota;
using std::swap;

static const int N19 = 19;
using Mat = vector<array<uint8_t, N19>>;

string canon_single19(const Mat& M, int base_row, bool conj) {
    int r = (int)M.size();
    int nv = 2 * r + N19;
    graph g[MAXN * MAXM];
    graph cg[MAXN * MAXM];
    int lab[MAXN], ptn[MAXN], orbits[MAXN];
    DEFAULTOPTIONS_GRAPH(options); // thread-local!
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

// Exact canonical form: restricts base_row to the smallest-cardinality +10-degree class
// of the row Gram graph (which is 100% invariant under monomial equivalence + conjugation).
string canonical_matrix19_exact(const Mat& M, bool allow_conj) {
    int r = (int)M.size();
    vector<int> deg(r, 0);
    for (int i = 0; i < r; i++)
        for (int j = i + 1; j < r; j++)
            if (row_ip19(M[i], M[j]) == 10) { deg[i]++; deg[j]++; }
    map<int, int> cnt;
    for (int d : deg) cnt[d]++;
    int best_deg = -1, best_mult = r + 1;
    for (auto [d, c] : cnt) {
        if (c < best_mult || (c == best_mult && d < best_deg)) {
            best_mult = c; best_deg = d;
        }
    }
    string best;
    for (int i0 = 0; i0 < r; i0++) {
        if (deg[i0] != best_deg) continue;
        string c1 = canon_single19(M, i0, false);
        if (best.empty() || c1 < best) best = c1;
        if (allow_conj) {
            string c2 = canon_single19(M, i0, true);
            if (c2 < best) best = c2;
        }
    }
    return best;
}

bool check_col_profiles19(const Mat& A) {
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

vector<array<uint8_t, N19>> gen_plus10_ext(const Mat& M) {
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

vector<array<uint8_t, N19>> gen_minus5_rows(const Mat& S) {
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

struct CliqueFinder {
    int n, need_k, W;
    vector<vector<uint64_t>> adj;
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
            if (sz + bounds[i] < need_k && sz + bounds[i] <= best_w) return;
            int v = order[i];
            cur_q.push_back(v);
            if ((int)cur_q.size() > best_w) best_w = (int)cur_q.size();
            if ((int)cur_q.size() == need_k) {
                found_cliques.push_back(cur_q);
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
        vector<int> deg(n, 0);
        for (int i = 0; i < n; i++)
            for (int w = 0; w < W; w++) deg[i] += __builtin_popcountll(adj[i][w]);
        std::sort(P.begin(), P.end(), [&](int a, int b) { return deg[a] > deg[b]; });
        expand(P);
    }
};

int main(int argc, char** argv) {
    string out_path = (argc > 1) ? argv[1] : "n19_projections.txt";
    int nthreads = (argc > 2) ? std::stoi(argv[2]) : 4;
    auto t_all = std::chrono::steady_clock::now();

    array<uint8_t, N19> zero_row{};
    vector<vector<Mat>> cliques(15);
    cliques[1] = { {zero_row} };
    for (int k = 2; k <= 14; k++) {
        unordered_set<string> seen;
        for (const auto& M : cliques[k - 1]) {
            for (const auto& row : gen_plus10_ext(M)) {
                Mat M2 = M; M2.push_back(row);
                string key = canonical_matrix19_exact(M2, true);
                if (seen.insert(key).second) cliques[k].push_back(std::move(M2));
            }
        }
    }
    cout << "K_a counts (equiv+conj):";
    for (int k = 1; k <= 14; k++) cout << " K" << k << "=" << cliques[k].size();
    cout << endl;

    vector<Mat> all_projections;
    for (int a = 13; a >= 8; a--) {
        int need_k = 19 - a;
        auto ta = std::chrono::steady_clock::now();
        int max_R = 0, max_omega = 0, total_hits = 0;
        long long total_R = 0, total_nodes = 0;
        for (size_t si = 0; si < cliques[a].size(); si++) {
            const auto& S = cliques[a][si];
            auto R = gen_minus5_rows(S);
            int nr = (int)R.size();
            total_R += nr;
            if (nr > max_R) max_R = nr;
            if (nr < need_k) continue;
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
                cout << "  HIT a=" << a << " seed=" << si << " |R|=" << nr
                     << " cliques=" << cf.found_cliques.size() << endl;
                for (const auto& clq : cf.found_cliques) {
                    Mat F = S;
                    for (int idx : clq) F.push_back(R[idx]);
                    all_projections.push_back(std::move(F));
                }
            }
        }
        double dta = std::chrono::duration<double>(std::chrono::steady_clock::now() - ta).count();
        cout << "a=" << a << ": seeds=" << cliques[a].size()
             << " sum|R|=" << total_R << " max|R|=" << max_R
             << " max_omega=" << max_omega << "/" << need_k
             << " hits=" << total_hits << " nodes=" << total_nodes
             << " (" << fixed << setprecision(2) << dta << " s)" << endl;
    }

    size_t M = all_projections.size();
    cout << "Total raw 19x19 projections: " << M << ". Deduplicating on " << nthreads << " threads..." << endl;
    auto td = std::chrono::steady_clock::now();

    // Per-thread local deduplication first (minimizes lock contention)
    vector<unordered_set<string>> local_keys(nthreads);
    vector<vector<pair<string, Mat>>> local_reps(nthreads);
    vector<std::thread> threads;
    for (int t = 0; t < nthreads; t++) {
        threads.emplace_back([&, t]() {
            size_t lo = (M * t) / nthreads;
            size_t hi = (M * (t + 1)) / nthreads;
            for (size_t i = lo; i < hi; i++) {
                string key = canonical_matrix19_exact(all_projections[i], true);
                if (local_keys[t].insert(key).second) {
                    local_reps[t].push_back({std::move(key), all_projections[i]});
                }
            }
        });
    }
    for (auto& th : threads) th.join();

    unordered_set<string> global_keys;
    vector<Mat> reps;
    for (int t = 0; t < nthreads; t++) {
        for (auto& [k, mat] : local_reps[t]) {
            if (global_keys.insert(k).second) reps.push_back(std::move(mat));
        }
    }
    double dtd = std::chrono::duration<double>(std::chrono::steady_clock::now() - td).count();
    cout << "Unique projection classes (equiv+conj): " << reps.size()
         << " (dedup took " << fixed << setprecision(2) << dtd << " s)" << endl;

    ofstream ofs(out_path);
    for (size_t ri = 0; ri < reps.size(); ri++) {
        bool col_ok = check_col_profiles19(reps[ri]);
        // Exact Gram block components
        vector<int> deg(19, 0);
        for (int i = 0; i < 19; i++)
            for (int j = 0; j < 19; j++)
                if (i != j && row_ip19(reps[ri][i], reps[ri][j]) == 10) deg[i]++;
        map<int, int> hist;
        for (int d : deg) hist[d + 1]++;
        // Verify every +10 component is a clique (block-diagonal check)
        bool is_block_diag = true;
        for (int i = 0; i < 19; i++)
            for (int j = i + 1; j < 19; j++)
                if (row_ip19(reps[ri][i], reps[ri][j]) == 10)
                    for (int k = j + 1; k < 19; k++) {
                        int e1 = (row_ip19(reps[ri][i], reps[ri][k]) == 10);
                        int e2 = (row_ip19(reps[ri][j], reps[ri][k]) == 10);
                        if (e1 != e2) is_block_diag = false;
                    }
        cout << "Class " << (ri + 1) << ": col_ok=" << col_ok
             << " block_diag=" << is_block_diag << " blocks=";
        ofs << "CLASS " << (ri + 1) << " col_ok=" << col_ok
            << " block_diag=" << is_block_diag << " blocks=";
        for (auto it = hist.rbegin(); it != hist.rend(); ++it) {
            for (int q = 0; q < it->second / it->first; q++) {
                cout << it->first << ",";
                ofs << it->first << ",";
            }
        }
        cout << endl;
        ofs << "\n";
        for (int i = 0; i < 19; i++) {
            for (int k = 0; k < 19; k++) ofs << (int)reps[ri][i][k];
            ofs << "\n";
        }
    }
    ofs.close();
    double dt_all = std::chrono::duration<double>(std::chrono::steady_clock::now() - t_all).count();
    cout << "Saved " << reps.size() << " unique classes to " << out_path
         << " (total wall: " << fixed << setprecision(2) << dt_all << " s)." << endl;
    return 0;
}
