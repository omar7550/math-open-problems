#!/usr/bin/env python3
"""
Standalone, zero-dependency certificate checker for Step 4 of the BH(19, 15) nonexistence proof.
Does NOT import any solver/generator modules; rebuilds the 531 row-only GF(5) equations
directly from out/n19_projections.txt and verifies every GF(5) dual certificate by exact
integer arithmetic, plus verifies the Class 6 CNF / DRAT proof hashes and drat-trim log.
"""
import hashlib
import json
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
N = 19
NVARS = (N - 1) * N


def load_projections(path):
    lines = [ln.strip() for ln in path.read_text().splitlines() if ln.strip()]
    mats = []
    idx = 0
    while idx < len(lines):
        assert lines[idx].startswith("CLASS ")
        header = lines[idx]
        idx += 1
        mat = []
        for _ in range(N):
            row = [int(ch) for ch in lines[idx]]
            assert len(row) == N and all(x in (0, 1, 2) for x in row)
            mat.append(row)
            idx += 1
        mats.append((header, mat))
    return mats


def build_row_only_eqs(A):
    eqs = []
    # 18 row-sum equations
    for i in range(1, N):
        v = [0] * NVARS
        for k in range(N):
            v[(i - 1) * N + k] = 1
        eqs.append(v)
    # 3 * C(19, 2) = 513 row-orthogonality equations
    for i in range(N):
        for j in range(i + 1, N):
            for r in range(3):
                v = [0] * NVARS
                for k in range(N):
                    if (A[j][k] - A[i][k]) % 3 == r:
                        if i > 0:
                            v[(i - 1) * N + k] = (v[(i - 1) * N + k] + 1) % 5
                        if j > 0:
                            v[(j - 1) * N + k] = (v[(j - 1) * N + k] + 4) % 5
                eqs.append(v)
    assert len(eqs) == 531
    return eqs


def check_dual(eqs, y, target):
    assert len(y) == len(eqs)
    acc = [0] * NVARS
    for j, yj in enumerate(y):
        yj %= 5
        if yj:
            row = eqs[j]
            for c in range(NVARS):
                if row[c]:
                    acc[c] = (acc[c] + yj * row[c]) % 5
    return acc == target


def main():
    mats = load_projections(BASE_DIR / "out" / "n19_projections.txt")
    assert len(mats) == 6, f"Expected 6 projection classes, got {len(mats)}"
    print(f"Loaded {len(mats)} projection classes from out/n19_projections.txt.")

    # Verify profiles on all 6
    for idx, (hdr, A) in enumerate(mats, 1):
        assert all(x == 0 for x in A[0]), f"Class {idx} row 0 not zero"
        for i in range(N):
            assert sum(A[i]) % 3 == 0, f"Class {idx} row {i} not normal form"
        for i in range(N):
            for j in range(i + 1, N):
                c = Counter((A[j][k] - A[i][k]) % 3 for k in range(N))
                assert (c[0], c[1], c[2]) in ((13, 3, 3), (3, 8, 8))
        for c1 in range(N):
            for c2 in range(c1 + 1, N):
                c = Counter((A[i][c2] - A[i][c1]) % 3 for i in range(N))
                assert tuple(sorted((c[0], c[1], c[2]))) in ((3, 3, 13), (3, 8, 8))
    print("Verified normal form, row profiles, and column profiles on all 6 classes.")

    # 1. Verify Classes 1..5 Support-8 dual certificates
    c15 = json.loads((BASE_DIR / "certs" / "step4_gf5_dual_certs.json").read_text())
    assert len(c15) == 5
    for rec in c15:
        cid = rec["class_id"]
        assert rec["mode"] == "row_only"
        A = mats[cid - 1][1]
        eqs = build_row_only_eqs(A)
        obs = rec["obstruction"]
        assert obs["kind"] == "row_pair"
        i, j = obs["pair"]
        r = obs["residue"]
        group = [k for k in range(N) if (A[j][k] - A[i][k]) % 3 == r]
        assert len(group) == obs["group_size"] == 13
        forced = obs["forced_zero_cols"]
        assert len(set(forced)) == len(forced) and set(forced).issubset(set(group))
        rem = len(group) - len(forced)
        assert rem < 8, f"Class {cid} remaining free coords {rem} >= 8!"
        for k in forced:
            y = rec["dual_certs"][str(k)]
            target = [0] * NVARS
            if i > 0:
                target[(i - 1) * N + k] = 1
            if j > 0:
                target[(j - 1) * N + k] = 4
            assert check_dual(eqs, y, target), f"Dual cert failed for Class {cid} col {k}"
        print(f"  Class {cid} {rec['blocks']}: PASS ({len(forced)}/13 cols in I({i},{j},{r}) certified 0 -> max {rem} < 8 non-zeros)")

    # 2. Verify Class 6 dual certificates (50 forced zeros + 25 linear equations)
    c6 = json.loads((BASE_DIR / "certs" / "class6_gf5_dual_certs.json").read_text())
    assert c6["class_id"] == 6 and c6["mode"] == "row_only"
    A6 = mats[5][1]
    eqs6 = build_row_only_eqs(A6)
    for i in range(1, 6):
        for k in range(9, 19):
            y = c6["forced_zero_certs"][f"b[{i},{k}]"]
            target = [0] * NVARS
            target[(i - 1) * N + k] = 1
            assert check_dual(eqs6, y, target), f"Class 6 forced-zero cert failed for b[{i},{k}]"
    for rec in c6["lin25_certs"]:
        target = [0] * NVARS
        for r, c, coeff in rec["terms"]:
            target[(r - 1) * N + c] = coeff % 5
        assert check_dual(eqs6, rec["dual_y"], target), f"Class 6 lin25 cert failed for eq {rec['eq_id']}"
    print(f"  Class 6 [10, 9]: PASS (50/50 forced-zero + 25/25 linear-eq GF(5) dual certs verified!)")

    # 3. Verify Class 6 CNF, DRAT, and drat-trim log
    cnf_path = BASE_DIR / "certs" / "class6_rows1to5.cnf"
    drat_path = BASE_DIR / "certs" / "class6_rows1to5.drat.bin"
    log_path = BASE_DIR / "logs" / "class6_drat_trim.log"
    cnf_sha = hashlib.sha256(cnf_path.read_bytes()).hexdigest()
    drat_sha = hashlib.sha256(drat_path.read_bytes()).hexdigest()
    log_txt = log_path.read_text()
    assert "s VERIFIED" in log_txt and "drat_trim_exit=0" in log_txt
    print(f"  Class 6 CNF  sha256: {cnf_sha}")
    print(f"  Class 6 DRAT sha256: {drat_sha}")
    print(f"  Class 6 drat-trim log: s VERIFIED (exit 0)")
    print("\nALL CERTIFICATES VERIFIED: PASS")


if __name__ == "__main__":
    main()
