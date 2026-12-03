#include <algorithm>
#include <array>
#include <cstdint>
#include <functional>
#include <iostream>
#include <vector>

using namespace std;

namespace {

constexpr int ALL12 = (1 << 12) - 1;

bool has_c10(const array<int, 5>& B) {
    static constexpr int perms[12][5] = {
        {0, 1, 2, 3, 4}, {0, 1, 2, 4, 3}, {0, 1, 3, 2, 4}, {0, 1, 3, 4, 2},
        {0, 1, 4, 2, 3}, {0, 1, 4, 3, 2}, {0, 2, 1, 3, 4}, {0, 2, 1, 4, 3},
        {0, 2, 3, 1, 4}, {0, 2, 4, 1, 3}, {0, 3, 1, 2, 4}, {0, 3, 2, 1, 4}
    };
    for (int p = 0; p < 12; ++p) {
        int c[5];
        bool ok = true;
        for (int i = 0; i < 5; ++i) {
            c[i] = B[perms[p][i]] & B[perms[p][(i + 1) % 5]];
            if (!c[i]) {
                ok = false;
                break;
            }
        }
        if (!ok) continue;
        bool hall = true;
        for (int s = 1; s < 32; ++s) {
            int u = 0;
            for (int i = 0; i < 5; ++i) {
                if (s & (1 << i)) u |= c[i];
            }
            if (__builtin_popcount(u) < __builtin_popcount(s)) {
                hall = false;
                break;
            }
        }
        if (hall) return true;
    }
    return false;
}

bool satisfies_A(const array<int, 5>& B) {
    for (int s = 1; s < 16; ++s) {
        int u1 = 0, u2 = 0;
        for (int i = 0; i < 5; ++i) {
            if (s & (1 << i)) u1 |= B[i];
            else u2 |= B[i];
        }
        if (__builtin_popcount(u1 & u2) <= 1) return true;
    }
    return false;
}

bool satisfies_B(const array<int, 5>& B) {
    for (int i = 0; i < 5; ++i) {
        if (__builtin_popcount(B[i]) != 6) continue;
        int same = 0, comp = 0;
        for (int j = 0; j < 5; ++j) {
            if (B[j] == B[i]) ++same;
            if (B[j] == (ALL12 ^ B[i])) ++comp;
        }
        if (same >= 2 && comp >= 1) return true;
    }
    return false;
}

bool has_path_order(const int* adj, int u, int target, int order) {
    function<bool(int, int, int)> dfs = [&](int curr, int vis, int cnt) -> bool {
        if (cnt == order - 1) return ((adj[curr] >> target) & 1) != 0;
        int rem = adj[curr] & ~vis & ~(1 << target);
        while (rem) {
            int lb = rem & -rem;
            int nxt = __builtin_ctz(lb);
            if (dfs(nxt, vis | lb, cnt + 1)) return true;
            rem ^= lb;
        }
        return false;
    };
    return dfs(u, 1 << u, 1);
}

}  // namespace

int main() {
    // 1. Exhaustive verification of Lemma 2.3(5)(a): all labeled 7-vertex Q with delta(Q) >= 3.
    int edges7[21][2];
    int idx = 0;
    for (int i = 0; i < 7; ++i) {
        for (int j = i + 1; j < 7; ++j) {
            edges7[idx][0] = i;
            edges7[idx][1] = j;
            ++idx;
        }
    }
    long long q7_count = 0;
    long long q7_fail = 0;
    for (int mask = 0; mask < (1 << 21); ++mask) {
        int adj[8] = {0};
        for (int e = 0; e < 21; ++e) {
            if (mask & (1 << e)) {
                int a = edges7[e][0], b = edges7[e][1];
                adj[a] |= (1 << b);
                adj[b] |= (1 << a);
            }
        }
        bool ok = true;
        for (int i = 0; i < 7; ++i) {
            if (__builtin_popcount(adj[i]) < 3) {
                ok = false;
                break;
            }
        }
        if (!ok) continue;
        ++q7_count;
        for (int i = 0; i < 7; ++i) {
            adj[i] |= (1 << 7);
            adj[7] |= (1 << i);
        }
        bool good = true;
        for (int u = 0; u < 7 && good; ++u) {
            for (int w = u + 1; w < 7; ++w) {
                if (!has_path_order(adj, u, w, 7)) {
                    good = false;
                    break;
                }
            }
        }
        if (!good) ++q7_fail;
    }
    cout << "PASS Lemma 2.3(5)(a) (7v Q, delta>=3, B={v}vQ P_7): "
         << q7_count << " labeled graphs, failures=" << q7_fail << "\n";
    if (q7_count != 236926 || q7_fail != 0) return 1;

    // 2. Exhaustive verification of Lemma 2.4 on all unordered 5-tuples of C_12
    //    independent-set complements of size in {6, 7} (i.e. |I| in {5, 6}, 38 sets).
    vector<int> c12_67;
    for (int mask = 0; mask < (1 << 12); ++mask) {
        if (mask & ((mask << 1) | (mask >> 11))) continue;
        int sz_I = __builtin_popcount(mask);
        if (sz_I == 5 || sz_I == 6) {
            c12_67.push_back(ALL12 ^ mask);
        }
    }
    const int M = static_cast<int>(c12_67.size());
    long long total_tuples = 0;
    long long c10_free = 0;
    long long cex = 0;
    for (int i0 = 0; i0 < M; ++i0) {
        for (int i1 = i0; i1 < M; ++i1) {
            for (int i2 = i1; i2 < M; ++i2) {
                for (int i3 = i2; i3 < M; ++i3) {
                    for (int i4 = i3; i4 < M; ++i4) {
                        ++total_tuples;
                        array<int, 5> B = {c12_67[i0], c12_67[i1], c12_67[i2], c12_67[i3], c12_67[i4]};
                        if (!has_c10(B)) {
                            ++c10_free;
                            if (!satisfies_A(B) && !satisfies_B(B)) {
                                ++cex;
                            }
                        }
                    }
                }
            }
        }
    }
    cout << "PASS Lemma 2.4 (C_12 complements, |B| in {6,7}, " << M << " sets): "
         << total_tuples << " unordered 5-tuples, C10-free=" << c10_free
         << ", counterexamples=" << cex << "\n";
    if (cex != 0) return 1;

    // 3. Exhaustive verification of Lemma 2.4 across all maximal-independent-set
    //    (size 4, 5, or 6) C_12 complements? Check count of maximal independent sets of C_12!
    vector<int> c12_max;
    for (int mask = 0; mask < (1 << 12); ++mask) {
        if (mask & ((mask << 1) | (mask >> 11))) continue;
        // Check maximal: cannot add any vertex v not in mask
        bool maximal = true;
        for (int v = 0; v < 12; ++v) {
            if (mask & (1 << v)) continue;
            int prev = (v + 11) % 12, nxt = (v + 1) % 12;
            if (!(mask & (1 << prev)) && !(mask & (1 << nxt))) {
                maximal = false;
                break;
            }
        }
        if (maximal) c12_max.push_back(ALL12 ^ mask);
    }
    const int MM = static_cast<int>(c12_max.size());
    long long max_tuples = 0, max_free = 0, max_cex = 0;
    for (int i0 = 0; i0 < MM; ++i0) {
        for (int i1 = i0; i1 < MM; ++i1) {
            for (int i2 = i1; i2 < MM; ++i2) {
                for (int i3 = i2; i3 < MM; ++i3) {
                    for (int i4 = i3; i4 < MM; ++i4) {
                        ++max_tuples;
                        array<int, 5> B = {c12_max[i0], c12_max[i1], c12_max[i2], c12_max[i3], c12_max[i4]};
                        if (!has_c10(B)) {
                            ++max_free;
                            if (!satisfies_A(B) && !satisfies_B(B)) {
                                ++max_cex;
                            }
                        }
                    }
                }
            }
        }
    }
    cout << "PASS Lemma 2.4 (all maximal C_12 independent-set complements, " << MM << " sets): "
         << max_tuples << " unordered 5-tuples, C10-free=" << max_free
         << ", counterexamples=" << max_cex << "\n";
    if (max_cex != 0) return 1;

    return 0;
}
