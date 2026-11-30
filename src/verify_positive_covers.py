#!/usr/bin/env python3
"""Short, standalone exact integer verifier for all positive 4-class double cover certificates.
Checks for every certificate:
  (1) S = S^T, zero diagonal, entries in {-1, 0, 1};
  (2) |S| equals the explicitly constructed named SRG adjacency matrix;
  (3) |S| has the claimed SRG(v, k, lam, mu) parameters;
  (4) S^2 = k I + (lam1 - lam2) S in exact integer arithmetic;
  (5) Direct check of Theorem 1 on the 2v-vertex double cover A_1 (A_1^2 entries on R_0..R_4).
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from srg_families import (
    check_srg, complement, make_gewirtz_comp, make_h3_4_comp,
    make_no_minus_6_2_comp, make_q4_3_comp, make_rook, make_vo_minus_6_2, matmul,
)

def verify_cover_exact(S, expected_adj, expected_srg, lam1, lam2):
    v = len(S)
    assert len(expected_adj) == v
    # (1) Symmetric signing in {-1, 0, 1} with zero diagonal
    for i in range(v):
        assert len(S[i]) == v and S[i][i] == 0
        for j in range(i + 1, v):
            assert S[i][j] == S[j][i] and S[i][j] in (-1, 0, 1)
    # (2) Exact support match against named graph
    absS = [[abs(S[i][j]) for j in range(v)] for i in range(v)]
    assert absS == expected_adj, "Support |S| does not equal named graph adjacency matrix!"
    # (3) Exact SRG parameters
    params = check_srg(absS)
    assert params == tuple(expected_srg), f"SRG params {params} != {expected_srg}"
    _, k, lam, mu = params
    assert lam1 + lam2 == lam and mu % 2 == 0
    # (4) Exact integer S^2 = k I + (lam1 - lam2) S
    diff = lam1 - lam2
    S2 = matmul(S, S)
    for i in range(v):
        for j in range(v):
            exp = k if i == j else diff * S[i][j]
            assert S2[i][j] == exp, f"S^2[{i},{j}] = {S2[i][j]} != {exp}"
    # (5) Direct verification of Theorem 1 on the 2v-vertex double cover Gamma_hat
    n2 = 2 * v
    A1 = [[0] * n2 for _ in range(n2)]
    for i in range(v):
        for j in range(v):
            if S[i][j] == 1:
                A1[i][j] = A1[i + v][j + v] = 1
            elif S[i][j] == -1:
                A1[i][j + v] = A1[i + v][j] = 1
    A1_sq = matmul(A1, A1)
    for x in range(n2):
        ux = x % v
        for y in range(n2):
            uy = y % v
            val = A1_sq[x][y]
            if x == y:
                assert val == k
            elif ux == uy:
                assert val == 0
            elif absS[ux][uy] == 0:
                assert val == mu // 2
            elif A1[x][y] == 1:
                assert val == lam1
            else:
                assert val == lam2
    return True

def main():
    parser = argparse.ArgumentParser(description="Verify all positive 4-class cover certificates.")
    parser.add_argument("--certs", required=True, help="Directory containing cover JSON certificates")
    parser.add_argument("--out", default=None, help="Optional directory to write positive_covers_report.json")
    args = parser.parse_args()

    named_graphs = {
        "cover_36_20_10_12_5_5.json": make_no_minus_6_2_comp(),
        "cover_40_27_18_18_12_6.json": make_q4_3_comp(),
        "cover_45_32_22_24_13_9.json": make_h3_4_comp(),
        "cover_56_45_36_36_18_18.json": make_gewirtz_comp(),
        "cover_56_45_36_36_20_16.json": make_gewirtz_comp(),
        "cover_64_27_10_12_8_2.json": make_vo_minus_6_2(),
    }

    results = []
    for fname, expected_adj in named_graphs.items():
        path = os.path.join(args.certs, fname)
        with open(path) as f:
            d = json.load(f)
        assert verify_cover_exact(d["S"], expected_adj, d["srg"], d["lam1"], d["lam2"])
        rec = {
            "file": fname,
            "name": d["name"],
            "table": d["table"],
            "srg": d["srg"],
            "lam1": d["lam1"],
            "lam2": d["lam2"],
            "aut_cover_order": d.get("aut_cover_order"),
            "verified_exact": True,
        }
        results.append(rec)
        print(f"[PASS] {fname:32s} Table {d['table']} {d['name']:28s} "
              f"SRG{tuple(d['srg'])} ({d['lam1']},{d['lam2']}) |Aut|={d.get('aut_cover_order')}")

    # Also verify all 10 Comp(L_2(6)) covers if present
    l2_6_path = os.path.join(args.certs, "comp_l2_6_ten_covers.json")
    if os.path.exists(l2_6_path):
        comp_l2_6 = complement(make_rook(6))
        with open(l2_6_path) as f:
            d6 = json.load(f)
        for idx, c in enumerate(d6["covers"]):
            assert verify_cover_exact(c["S"], comp_l2_6, [36, 25, 16, 20], 8, 8)
        print(f"[PASS] comp_l2_6_ten_covers.json: all {len(d6['covers'])} Comp(L_2(6)) covers verified exactly!")
        results.append({"file": "comp_l2_6_ten_covers.json", "count": len(d6["covers"]), "verified_exact": True})

    if args.out:
        os.makedirs(args.out, exist_ok=True)
        with open(os.path.join(args.out, "positive_covers_report.json"), "w") as f:
            json.dump(results, f, indent=2)

if __name__ == "__main__":
    main()
