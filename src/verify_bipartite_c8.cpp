// Independent exhaustive verification of Lemma 2.4 (Bipartite C_8 Lemma on (4, 10)):
// For every bipartite graph F = (R, V) with |R| = 4, |V| = 10, and |B_i| >= 5
// for every i in {0, 1, 2, 3}, if F contains no C_8, then either:
//   (A) there is a nontrivial bipartition R = R_1 u R_2 with |N_F(R_1) n N_F(R_2)| <= 1, or
//   (B) there is a 5-subset X c V such that (up to relabeling R) B_1 = B_2 = X and B_3 = V \ X.
//
// Runs three exhaustive checks:
//   [CHECK 0] Full domain of Lemma 2.4: ALL S_10-equivalence classes of bipartite graphs
//             on (4, 10) with |B_i| >= 5 (incidence multiplicity profiles on 2^4 = 16 masks).
//   [CHECK 1] All unordered triples of 5-subsets of [10] with B_0 fixed by S_10 symmetry.
//   [CHECK 2] All unordered 4-tuples of complements of independent sets of C_10.

#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

static bool has_bipartite_c8(int b0, int b1, int b2, int b3) {
    const int b[4] = {b0, b1, b2, b3};
    static constexpr int ord[3][4] = {{0, 1, 2, 3}, {0, 1, 3, 2}, {0, 2, 1, 3}};
    for (int o = 0; o < 3; ++o) {
        const int s0 = b[ord[o][0]] & b[ord[o][1]];
        const int s1 = b[ord[o][1]] & b[ord[o][2]];
        const int s2 = b[ord[o][2]] & b[ord[o][3]];
        const int s3 = b[ord[o][3]] & b[ord[o][0]];
        if (!s0 || !s1 || !s2 || !s3) continue;
        // Hall's condition for 4 subsets (necessary and sufficient for an SDR = C_8).
        if (__builtin_popcount(s0 | s1) < 2) continue;
        if (__builtin_popcount(s0 | s2) < 2) continue;
        if (__builtin_popcount(s0 | s3) < 2) continue;
        if (__builtin_popcount(s1 | s2) < 2) continue;
        if (__builtin_popcount(s1 | s3) < 2) continue;
        if (__builtin_popcount(s2 | s3) < 2) continue;
        if (__builtin_popcount(s0 | s1 | s2) < 3) continue;
        if (__builtin_popcount(s0 | s1 | s3) < 3) continue;
        if (__builtin_popcount(s0 | s2 | s3) < 3) continue;
        if (__builtin_popcount(s1 | s2 | s3) < 3) continue;
        if (__builtin_popcount(s0 | s1 | s2 | s3) < 4) continue;
        return true;
    }
    return false;
}

static bool satisfies_A_or_B(int b0, int b1, int b2, int b3) {
    const int bs[4] = {b0, b1, b2, b3};
    const int FULL = (1 << 10) - 1;
    // Condition (A): nontrivial bipartition R = R1 u R2 with |N_F(R1) n N_F(R2)| <= 1
    for (int m = 1; m < 8; ++m) {
        int u1 = 0, u2 = 0;
        for (int k = 0; k < 4; ++k) {
            if ((m >> k) & 1) u1 |= bs[k];
            else u2 |= bs[k];
        }
        if (__builtin_popcount(u1 & u2) <= 1) return true;
    }
    // Condition (B): 5-subset X with B_p = B_q = X and B_r = V \ X for distinct p, q, r
    for (int r = 0; r < 4; ++r) {
        if (__builtin_popcount(bs[r]) != 5) continue;
        const int comp = FULL ^ bs[r];
        int eq_comp = 0;
        for (int p = 0; p < 4; ++p) {
            if (p != r && bs[p] == comp) ++eq_comp;
        }
        if (eq_comp >= 2) return true;
    }
    return false;
}

// Recursive enumeration of all S_10-equivalence classes of bipartite graphs on (4, 10)
// with |B_i| >= 5 for all i in {0, 1, 2, 3}. Each vertex v in [10] has a 4-bit mask in [0..15]
// recording its neighborhood in R. Up to S_10 permutation of V, the graph is uniquely
// determined by the non-decreasing 10-tuple of masks (equivalently, multiplicity profile).
static long long full_checked = 0, full_no_c8 = 0, full_fail = 0;

static void dfs_full(int pos, int min_mask, int b0, int b1, int b2, int b3) {
    const int rem = 10 - pos;
    if (__builtin_popcount(b0) + rem < 5) return;
    if (__builtin_popcount(b1) + rem < 5) return;
    if (__builtin_popcount(b2) + rem < 5) return;
    if (__builtin_popcount(b3) + rem < 5) return;
    if (pos == 10) {
        ++full_checked;
        if (!has_bipartite_c8(b0, b1, b2, b3)) {
            ++full_no_c8;
            if (!satisfies_A_or_B(b0, b1, b2, b3)) ++full_fail;
        }
        return;
    }
    const int bit = 1 << pos;
    for (int m = min_mask; m < 16; ++m) {
        dfs_full(
            pos + 1,
            m,
            b0 | ((m & 1) ? bit : 0),
            b1 | ((m & 2) ? bit : 0),
            b2 | ((m & 4) ? bit : 0),
            b3 | ((m & 8) ? bit : 0)
        );
    }
}

int main() {
    // 0. Full domain of Lemma 2.4 (all |B_i| >= 5 up to S_10 symmetry)
    dfs_full(0, 0, 0, 0, 0, 0);
    std::cout << "[CHECK 0] Full Lemma 2.4 domain (all |B_i| >= 5, S_10 orbits): checked="
              << full_checked << ", no_C8=" << full_no_c8 << ", failures=" << full_fail << "\n";

    // 1. General 5-subset check (by S_10 symmetry, fix B_0 = {0,1,2,3,4})
    std::vector<int> s5;
    for (int m = 0; m < (1 << 10); ++m) {
        if (__builtin_popcount(m) == 5) s5.push_back(m);
    }
    const int b0 = 0b0000011111;
    const int N5 = static_cast<int>(s5.size());
    long long checked5 = 0, no_c8_5 = 0, fail5 = 0;
    for (int i1 = 0; i1 < N5; ++i1) {
        const int b1 = s5[i1];
        for (int i2 = i1; i2 < N5; ++i2) {
            const int b2 = s5[i2];
            for (int i3 = i2; i3 < N5; ++i3) {
                const int b3 = s5[i3];
                ++checked5;
                if (!has_bipartite_c8(b0, b1, b2, b3)) {
                    ++no_c8_5;
                    if (!satisfies_A_or_B(b0, b1, b2, b3)) ++fail5;
                }
            }
        }
    }
    std::cout << "[CHECK 1] General 5-subsets of [10] (B_0 fixed): checked=" << checked5
              << ", no_C8=" << no_c8_5 << ", failures=" << fail5 << "\n";

    // 2. All unordered 4-tuples of complements of independent sets of C_10
    std::vector<int> ind;
    const int FULL = (1 << 10) - 1;
    for (int m = 0; m < (1 << 10); ++m) {
        bool ok = true;
        for (int i = 0; i < 10; ++i) {
            if (((m >> i) & 1) && ((m >> ((i + 1) % 10)) & 1)) {
                ok = false;
                break;
            }
        }
        if (ok) ind.push_back(m);
    }
    const int NI = static_cast<int>(ind.size());
    long long checkedI = 0, no_c8_I = 0, failI = 0;
    for (int i0 = 0; i0 < NI; ++i0) {
        const int c0 = FULL ^ ind[i0];
        for (int i1 = i0; i1 < NI; ++i1) {
            const int c1 = FULL ^ ind[i1];
            for (int i2 = i1; i2 < NI; ++i2) {
                const int c2 = FULL ^ ind[i2];
                for (int i3 = i2; i3 < NI; ++i3) {
                    const int c3 = FULL ^ ind[i3];
                    ++checkedI;
                    if (!has_bipartite_c8(c0, c1, c2, c3)) {
                        ++no_c8_I;
                        if (!satisfies_A_or_B(c0, c1, c2, c3)) ++failI;
                    }
                }
            }
        }
    }
    std::cout << "[CHECK 2] All C_10 independent-set complements: checked=" << checkedI
              << ", no_C8=" << no_c8_I << ", failures=" << failI << "\n";

    if (full_fail != 0 || fail5 != 0 || failI != 0) {
        std::cerr << "VERIFICATION FAILED\n";
        return 1;
    }
    std::cout << "PASS: Bipartite C_8 Lemma verified across full domain with 0 failures.\n";
    return 0;
}
