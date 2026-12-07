// Step 1 Control: Exact reproduction of arXiv:2611.24322 (Bruzda, Czifra, Nagy, Szollosi 2026)
// for BH(16, 15):
//   1. Lemma 2.4: exact integer PSD + Eisenstein norm filter -> 9 admissible (a, b, c) types
//   2. Table 1 & Prop 2.6: orderly generation of seed submatrices (1,0,0)..(9,0,0), (6,1,0), (6,1,1),
//      then clique completion via nautycliquer -> exact 14 matrices / 1 class of type (8, 7, 1)
//   3. Prop 2.8: exact GF(5) Gaussian elimination of Lemma 2.7 linear system -> rank 240/240.

#include <iostream>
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
using std::min;
using std::max;
using std::swap;
using std::setw;
using std::fixed;
using std::setprecision;
using std::iota;
using std::binary_search;

static const int N16 = 16;

// Exact integer Bareiss determinant
long long det_int(vector<vector<long long>> A) {
    int m = (int)A.size();
    if (m == 0) return 1;
    long long prev = 1;
    int sign = 1;
    for (int k = 0; k < m - 1; k++) {
        if (A[k][k] == 0) {
            int sw = -1;
            for (int i = k + 1; i < m; i++) if (A[i][k] != 0) { sw = i; break; }
            if (sw == -1) return 0;
            swap(A[k], A[sw]);
            sign = -sign;
        }
        for (int i = k + 1; i < m; i++) {
            for (int j = k + 1; j < m; j++) {
                A[i][j] = (A[k][k] * A[i][j] - A[i][k] * A[k][j]) / prev;
            }
        }
        prev = A[k][k];
    }
    return sign * A[m - 1][m - 1];
}

bool is_eisenstein_norm(long long val) {
    if (val < 0) return false;
    if (val == 0) return true;
    long long x = val;
    for (long long d = 2; d * d <= x; d += (d == 2 ? 1 : 2)) {
        int cnt = 0;
        while (x % d == 0) { x /= d; cnt++; }
        if ((cnt & 1) && (d % 3 == 2)) return false;
    }
    if (x > 1 && (x % 3 == 2)) return false;
    return true;
}

// Canonical form of an r x n matrix over Z_3 (normal form: each row sum == 0 mod 3)
// under row permutations, column permutations, and normal-form-preserving column shifts.
// Optionally also includes complex conjugation (x -> -x mod 3).
// Graph encoding (2r + n vertices <= 64):
//   0..r-1:       row layer 1 (color 0)
//   r..2r-1:      row layer 2 (color 1), matched 1-to-1 with layer 1
//   2r..2r+n-1:   columns     (color 2)
//   val==1 -> edge(i, 2r+k); val==2 -> edge(r+i, 2r+k)
string canon_single(const vector<array<uint8_t, N16>>& M, int base_row, bool conj) {
    int r = (int)M.size();
    int nv = 2 * r + N16;
    graph g[MAXN * MAXM];
    graph cg[MAXN * MAXM];
    int lab[MAXN], ptn[MAXN], orbits[MAXN];
    static DEFAULTOPTIONS_GRAPH(options);
    statsblk stats;
    options.getcanon = TRUE;
    options.defaultptn = FALSE;

    int m = SETWORDSNEEDED(nv);
    EMPTYGRAPH(g, m, nv);
    for (int i = 0; i < r; i++) {
        ADDONEEDGE(g, i, r + i, m);
    }
    for (int i = 0; i < r; i++) {
        for (int k = 0; k < N16; k++) {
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

string canonical_matrix(const vector<array<uint8_t, N16>>& M, bool allow_conj) {
    int r = (int)M.size();
    string best;
    for (int i0 = 0; i0 < r; i0++) {
        string c1 = canon_single(M, i0, false);
        if (best.empty() || c1 < best) best = c1;
        if (allow_conj) {
            string c2 = canon_single(M, i0, true);
            if (c2 < best) best = c2;
        }
    }
    return best;
}

// Check inner product between two Z_3 rows of length 16 (assuming normal form sum==0 mod 3)
// Returns +10 if profile (12, 2, 2), -5 if profile (2, 7, 7), 0 otherwise.
inline int row_ip16(const array<uint8_t, N16>& a, const array<uint8_t, N16>& b) {
    int c0 = 0, c1 = 0, c2 = 0;
    for (int k = 0; k < N16; k++) {
        int d = a[k] - b[k];
        if (d < 0) d += 3;
        if (d == 0) c0++;
        else if (d == 1) c1++;
        else c2++;
    }
    if (c0 == 12 && c1 == 2 && c2 == 2) return 10;
    if (c0 == 2 && c1 == 7 && c2 == 7) return -5;
    return 0;
}

// Generate all rows of profile (12, 2, 2) (target_ip=+10 vs all-zero) or (2, 7, 7) (target_ip=-5 vs all-zero)
// compatible with all existing rows in M with prescribed target inner products!
vector<array<uint8_t, N16>> generate_compatible_rows(
    const vector<array<uint8_t, N16>>& M,
    const vector<int>& req_ips // size == M.size(), each +10 or -5
) {
    // Wait: M[0] is always all-0! So req_ips[0] determines the counts of (0, 1, 2) in the new row!
    // If req_ips[0] == +10: counts are (12, 2, 2) -> only C(16,4)*C(4,2) = 1820 * 6 = 10,920 total rows!!
    // If req_ips[0] == -5:  counts are (2, 7, 7) -> C(16,2)*C(14,7) = 120 * 3432 = 411,840 total rows!
    // Generating via simple recursive backtracking on the column-type partition of M is even faster,
    // and for 10,920 or 411,840 rows direct enumeration takes milliseconds!
    vector<array<uint8_t, N16>> out;
    int r = (int)M.size();
    int need0 = (req_ips[0] == 10) ? 12 : 2;
    int need1 = (req_ips[0] == 10) ? 2 : 7;
    int need2 = (req_ips[0] == 10) ? 2 : 7;

    // Track partial difference counts c[i][0..2] vs each row i in 1..r-1
    // Upper bounds on c[i][d]: if req_ips[i]==10, max is (12, 2, 2); if -5, max is (2, 7, 7).
    int maxc[16][3];
    for (int i = 1; i < r; i++) {
        if (req_ips[i] == 10) { maxc[i][0] = 12; maxc[i][1] = 2; maxc[i][2] = 2; }
        else                  { maxc[i][0] = 2;  maxc[i][1] = 7; maxc[i][2] = 7; }
    }
    int curc[16][3];
    memset(curc, 0, sizeof(curc));
    array<uint8_t, N16> row{};

    auto dfs = [&](auto& self, int col, int rem0, int rem1, int rem2) -> void {
        if (col == N16) {
            out.push_back(row);
            return;
        }
        int rems[3] = {rem0, rem1, rem2};
        for (int v = 0; v < 3; v++) {
            if (rems[v] == 0) continue;
            bool ok = true;
            for (int i = 1; i < r; i++) {
                int d = v - M[i][col];
                if (d < 0) d += 3;
                if (curc[i][d] + 1 > maxc[i][d]) { ok = false; break; }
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
    dfs(dfs, 0, need0, need1, need2);
    return out;
}

// Also generate ALL rows compatible with M having ANY valid ip (+10 or -5) with each row of M
// (for R(S) in Proposition 2.6!)
vector<array<uint8_t, N16>> generate_R_of_S(const vector<array<uint8_t, N16>>& S) {
    int r = (int)S.size();
    vector<array<uint8_t, N16>> out;
    // Two choices for ip with S[0] (all-0): +10 (12,2,2) or -5 (2,7,7)
    for (int mode0 = 0; mode0 < 2; mode0++) {
        int need0 = (mode0 == 0) ? 12 : 2;
        int need1 = (mode0 == 0) ? 2 : 7;
        int need2 = (mode0 == 0) ? 2 : 7;
        int curc[16][3];
        memset(curc, 0, sizeof(curc));
        array<uint8_t, N16> row{};
        auto dfs = [&](auto& self, int col, int r0, int r1, int r2) -> void {
            if (col == N16) {
                for (int i = 1; i < r; i++) {
                    bool ok10 = (curc[i][0] == 12 && curc[i][1] == 2 && curc[i][2] == 2);
                    bool okm5 = (curc[i][0] == 2 && curc[i][1] == 7 && curc[i][2] == 7);
                    if (!ok10 && !okm5) return;
                }
                out.push_back(row);
                return;
            }
            int rems[3] = {r0, r1, r2};
            for (int v = 0; v < 3; v++) {
                if (rems[v] == 0) continue;
                bool ok = true;
                for (int i = 1; i < r; i++) {
                    int d = v - S[i][col]; if (d < 0) d += 3;
                    int nc0 = curc[i][0] + (d == 0);
                    int nc1 = curc[i][1] + (d == 1);
                    int nc2 = curc[i][2] + (d == 2);
                    // Must still be compatible with (12,2,2) OR (2,7,7)
                    bool can10 = (nc0 <= 12 && nc1 <= 2 && nc2 <= 2);
                    bool canm5 = (nc0 <= 2  && nc1 <= 7 && nc2 <= 7);
                    if (!can10 && !canm5) { ok = false; break; }
                }
                if (!ok) continue;
                row[col] = (uint8_t)v;
                for (int i = 1; i < r; i++) {
                    int d = v - S[i][col]; if (d < 0) d += 3;
                    curc[i][d]++;
                }
                self(self, col + 1, r0 - (v == 0), r1 - (v == 1), r2 - (v == 2));
                for (int i = 1; i < r; i++) {
                    int d = v - S[i][col]; if (d < 0) d += 3;
                    curc[i][d]--;
                }
            }
        };
        dfs(dfs, 0, need0, need1, need2);
    }
    return out;
}

// Exact GF(5) Gaussian elimination of Lemma 2.7 linear system for an n x n projection A
pair<int, int> gf5_rank_n16(const vector<array<uint8_t, N16>>& A) {
    int n = N16;
    int nvars = (n - 1) * n; // b_{i,j} for i=1..n-1, j=0..n-1 (b_{0,j} = 0)
    vector<vector<int>> rows;
    // Eq (3): sum_k b_{i,k} = 0 mod 5 for i=1..n-1 (15 equations; i=0 is 0=0)
    for (int i = 1; i < n; i++) {
        vector<int> r(nvars, 0);
        for (int k = 0; k < n; k++) r[(i - 1) * n + k] = 1;
        rows.push_back(std::move(r));
    }
    // Eq (4): for 0 <= i < j < n and rem in {0, 1, 2}: sum_{k in I(i,j,rem)} (b_{i,k} - b_{j,k}) = 0 mod 5
    // (3 * C(16, 2) = 360 equations; total 376 including i=0 row sum)
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            for (int rem = 0; rem < 3; rem++) {
                vector<int> r(nvars, 0);
                for (int k = 0; k < n; k++) {
                    int diff = (A[j][k] - A[i][k] + 3) % 3; // -(a_ik - a_jk) mod 3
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

int main() {
    auto t_start = std::chrono::steady_clock::now();
    cout << "=== STEP 1 CONTROL: BH(16, 15) (arXiv:2611.24322) ===" << endl;

    // 1. Lemma 2.4: Check all partitions of 16 into <= 3 parts
    cout << "\n[1] Lemma 2.4 admissible (a, b, c) types:" << endl;
    vector<array<int,3>> adm;
    for (int a = 16; a >= 1; a--) {
        for (int b = min(a, 16 - a); b >= 0; b--) {
            int c = 16 - a - b;
            if (c > b) continue;
            // det(AA*) = 3 * 6^14 * (332 + 25*(ab + ac + bc))
            // Verify by exact 3x3 matrix determinant of 6I + 5*(3I - J)*diag(a,b,c)
            vector<int> nz;
            if (a > 0) nz.push_back(a);
            if (b > 0) nz.push_back(b);
            if (c > 0) nz.push_back(c);
            int k = (int)nz.size();
            vector<vector<long long>> M(k, vector<long long>(k));
            for (int i = 0; i < k; i++)
                for (int j = 0; j < k; j++)
                    M[i][j] = (i == j ? 6 + 10 * nz[j] : -5 * nz[j]);
            long long d = det_int(M);
            // Full det = 6^(16-k) * d; since 6^(16-k) = 2^(16-k) * 3^(16-k), square-free parity of 2 is (16-k)%2!
            // Multiply d by 2^((16-k)%2) to preserve exact square-free 2-adic part (3 is ramified so 3^m is always Eisenstein norm!)
            long long d_adj = ((16 - k) % 2 == 1) ? 2 * d : d;
            if (d >= 0 && is_eisenstein_norm(d_adj)) {
                adm.push_back({a, b, c});
                cout << "   (" << a << ", " << b << ", " << c << ")  det_factor=" << d << endl;
            }
        }
    }
    cout << "Total admissible (a,b,c) = " << adm.size() << " (paper Lemma 2.4: 9)" << endl;

    // 2. Table 1: Orderly generation of (k, 0, 0) for k=1..9, plus (6, 1, 0) and (6, 1, 1)
    cout << "\n[2] Table 1 seed generation (up to monomial equivalence, without conjugation):" << endl;
    using Mat = vector<array<uint8_t, N16>>;
    array<uint8_t, N16> zero_row{};
    vector<Mat> cur_cls = { {zero_row} };
    cout << "   Type (1, 0, 0): " << cur_cls.size() << " (paper: 1)" << endl;

    vector<Mat> cls_600;
    for (int k = 2; k <= 9; k++) {
        unordered_set<string> seen;
        vector<Mat> nxt_cls;
        vector<int> req(k - 1, 10);
        for (const auto& M : cur_cls) {
            auto cands = generate_compatible_rows(M, req);
            for (const auto& row : cands) {
                Mat M2 = M;
                M2.push_back(row);
                string key = canonical_matrix(M2, false);
                if (seen.insert(key).second) nxt_cls.push_back(std::move(M2));
            }
        }
        cout << "   Type (" << k << ", 0, 0): " << nxt_cls.size()
             << " (paper: " << vector<int>{0,1,1,6,10,10,13,7,3,0}[k] << ")" << endl;
        if (k == 6) cls_600 = nxt_cls;
        cur_cls = std::move(nxt_cls);
    }

    // (6, 1, 0): add 1 row with ip = -5 to all 6 rows of (6, 0, 0)
    vector<Mat> cls_610;
    {
        unordered_set<string> seen;
        vector<int> req(6, -5);
        for (const auto& M : cls_600) {
            auto cands = generate_compatible_rows(M, req);
            for (const auto& row : cands) {
                Mat M2 = M; M2.push_back(row);
                string key = canonical_matrix(M2, false);
                if (seen.insert(key).second) cls_610.push_back(std::move(M2));
            }
        }
    }
    cout << "   Type (6, 1, 0): " << cls_610.size() << " (paper: 24)" << endl;

    // (6, 1, 1): add 1 row with ip = -5 to all 7 rows of (6, 1, 0)
    vector<Mat> cls_611;
    {
        unordered_set<string> seen;
        vector<int> req(7, -5);
        for (const auto& M : cls_610) {
            auto cands = generate_compatible_rows(M, req);
            for (const auto& row : cands) {
                Mat M2 = M; M2.push_back(row);
                string key = canonical_matrix(M2, false);
                if (seen.insert(key).second) cls_611.push_back(std::move(M2));
            }
        }
    }
    cout << "   Type (6, 1, 1): " << cls_611.size() << " (paper: 18)" << endl;

    // Collapse (6, 1, 1) modulo complex conjugation -> should be 10 seeds!
    vector<Mat> seeds;
    {
        unordered_set<string> seen;
        for (const auto& M : cls_611) {
            string key = canonical_matrix(M, true);
            if (seen.insert(key).second) seeds.push_back(M);
        }
    }
    cout << "   Seeds (6, 1, 1) up to conjugation: " << seeds.size() << " (paper: 10)" << endl;

    // 3. Proposition 2.6: For each seed S, compute R(S), Gamma(S), omega(Gamma(S)), and enumerate all 8-cliques!
    cout << "\n[3] Proposition 2.6 clique completion over the " << seeds.size() << " seeds:" << endl;
    vector<Mat> full_mats;
    int total_cliques = 0;
    for (size_t si = 0; si < seeds.size(); si++) {
        auto R = generate_R_of_S(seeds[si]);
        int nr = (int)R.size();
        // Build adjacency matrix for Gamma(S) and find max clique & enumerate all 8-cliques!
        vector<vector<int>> adj(nr);
        for (int i = 0; i < nr; i++)
            for (int j = i + 1; j < nr; j++)
                if (row_ip16(R[i], R[j]) != 0) {
                    adj[i].push_back(j);
                    adj[j].push_back(i);
                }
        // Exact Bron-Kerbosch / branch-and-bound clique finder (nr <= 24 so instant!)
        int best_w = 0;
        vector<vector<int>> cliques8;
        vector<int> cur_q;
        auto bk = [&](auto& self, vector<int>& cand) -> void {
            if ((int)cur_q.size() + (int)cand.size() < max(best_w, 0) && (int)cur_q.size() + (int)cand.size() < 8) return;
            if (cand.empty()) {
                if ((int)cur_q.size() > best_w) best_w = (int)cur_q.size();
                if ((int)cur_q.size() == 8) cliques8.push_back(cur_q);
                return;
            }
            if ((int)cur_q.size() > best_w) best_w = (int)cur_q.size();
            while (!cand.empty()) {
                if ((int)cur_q.size() + (int)cand.size() < best_w && (int)cur_q.size() + (int)cand.size() < 8) return;
                int v = cand.back(); cand.pop_back();
                cur_q.push_back(v);
                vector<int> nxt;
                for (int u : cand) {
                    if (binary_search(adj[v].begin(), adj[v].end(), u)) nxt.push_back(u);
                }
                self(self, nxt);
                cur_q.pop_back();
            }
        };
        vector<int> all_v(nr); iota(all_v.begin(), all_v.end(), 0);
        bk(bk, all_v);
        cout << "   Seed " << (si + 1) << ": |R(S)|=" << setw(2) << nr
             << "  omega=" << best_w << "  #8-cliques=" << cliques8.size() << endl;
        total_cliques += (int)cliques8.size();
        for (const auto& clq : cliques8) {
            Mat F = seeds[si];
            for (int idx : clq) F.push_back(R[idx]);
            full_mats.push_back(std::move(F));
        }
    }
    cout << "Total 16x16 projection matrices found = " << total_cliques << " (paper: 14)" << endl;

    // Classify full_mats up to equivalence + conjugation and check GF(5) rank!
    unordered_set<string> uniq_full;
    vector<Mat> reps;
    for (const auto& F : full_mats) {
        string key = canonical_matrix(F, true);
        if (uniq_full.insert(key).second) reps.push_back(F);
    }
    cout << "Unique classes (up to equivalence + conjugation) = " << reps.size() << " (paper: 1)" << endl;

    for (size_t ri = 0; ri < reps.size(); ri++) {
        // Compute block sizes of Gram matrix
        vector<int> deg(16, 0);
        for (int i = 0; i < 16; i++)
            for (int j = 0; j < 16; j++)
                if (i != j && row_ip16(reps[ri][i], reps[ri][j]) == 10) deg[i]++;
        map<int, int> blk_hist;
        for (int d : deg) blk_hist[d + 1]++;
        cout << "   Rep " << (ri + 1) << " block sizes: ";
        for (auto [bs, cnt] : blk_hist) cout << bs << "(x" << cnt/bs << ") ";
        auto [rk, neq] = gf5_rank_n16(reps[ri]);
        cout << "| GF(5) rank = " << rk << "/240 (" << neq << " non-trivial eqs; +1 trivial = " << (neq + 1) << ")" << endl;
    }

    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t_start).count();
    cout << "\nControl finished in " << fixed << setprecision(2) << dt << " s." << endl;
    return 0;
}
