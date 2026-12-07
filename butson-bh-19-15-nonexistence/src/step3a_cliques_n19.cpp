// Step 3A: Exact orderly generation of k-cliques (rows of profile (13, 3, 3) mutually having
// inner product +10) in Omega_3^19, to determine the EXACT maximum clique size a_max for BH(19, 15)!
// Also cross-checks the forbidden-clique bound (analogous to Remark 2.5's a_max = 8 for n = 16).

#include <iostream>
#include <vector>
#include <array>
#include <unordered_set>
#include <string>
#include <algorithm>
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
using std::string;
using std::fixed;
using std::setprecision;

static const int N19 = 19;

// Canonicalize r x 19 matrix over Z_3 (normal form) under row perm, col perm, normal-form-preserving col shifts,
// and optional conjugation. Graph has 2r + 19 vertices (<= 64 for r <= 22!).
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

// Generate all rows of profile (13, 3, 3) (ip = +10 vs M[0]=0) having ip = +10 with all rows of M
vector<array<uint8_t, N19>> gen_clique_ext19(const vector<array<uint8_t, N19>>& M) {
    int r = (int)M.size();
    vector<array<uint8_t, N19>> out;
    int curc[24][3];
    memset(curc, 0, sizeof(curc));
    array<uint8_t, N19> row{};

    // Note: if M[i][col] == 0 for all i=0..r-1, columns with identical signature in M are equivalent;
    // to avoid huge blowup at k=2..3, break symmetry ONLY at k=2 (where we know all (13,3,3) rows are equivalent!).
    if (r == 1) {
        // Unique up to col permutation: 13 zeros, 3 ones, 3 twos
        for (int k = 0; k < 13; k++) row[k] = 0;
        for (int k = 13; k < 16; k++) row[k] = 1;
        for (int k = 16; k < 19; k++) row[k] = 2;
        out.push_back(row);
        return out;
    }

    auto dfs = [&](auto& self, int col, int rem0, int rem1, int rem2) -> void {
        if (col == N19) {
            out.push_back(row);
            return;
        }
        int rems[3] = {rem0, rem1, rem2};
        for (int v = 0; v < 3; v++) {
            if (rems[v] == 0) continue;
            bool ok = true;
            for (int i = 1; i < r; i++) {
                int d = v - M[i][col]; if (d < 0) d += 3;
                int lim = (d == 0) ? 13 : 3;
                if (curc[i][d] + 1 > lim) { ok = false; break; }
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

int main() {
    auto t0 = std::chrono::steady_clock::now();
    cout << "=== STEP 3A: EXACT +10-CLIQUE CLASSIFICATION IN Omega_3^19 ===" << endl;
    using Mat = vector<array<uint8_t, N19>>;
    array<uint8_t, N19> zero_row{};
    vector<Mat> cur = { {zero_row} };
    cout << "   K_1: 1 class (up to equiv+conj)" << endl;

    for (int k = 2; k <= 19; k++) {
        auto tk = std::chrono::steady_clock::now();
        unordered_set<string> seen;
        vector<Mat> nxt;
        long long raw_exts = 0;
        for (const auto& M : cur) {
            auto cands = gen_clique_ext19(M);
            raw_exts += (long long)cands.size();
            for (const auto& row : cands) {
                Mat M2 = M;
                M2.push_back(row);
                string key = canonical_matrix19(M2, true);
                if (seen.insert(key).second) nxt.push_back(std::move(M2));
            }
        }
        double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - tk).count();
        cout << "   K_" << k << ": " << nxt.size() << " classes (up to equiv+conj), raw_exts=" << raw_exts
             << " (" << fixed << setprecision(2) << dt << " s)" << endl;
        cur = std::move(nxt);
        if (cur.empty()) {
            cout << "\n==> EXACT MAXIMUM +10-CLIQUE SIZE IN Omega_3^19 IS a_max = " << (k - 1) << "!" << endl;
            break;
        }
        // Safety cap if count explodes > 20000
        if (cur.size() > 20000) {
            cout << "   (Pausing at k=" << k << " due to >20000 classes; need column-signature symmetry breaking)" << endl;
            break;
        }
    }
    double tot = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    cout << "Elapsed: " << fixed << setprecision(2) << tot << " s." << endl;
    return 0;
}
