#!/usr/bin/env python3
"""H0: Build and verify explicit upper-bound witness graphs for the five exact values
reported in followup:
  - (5,8,4) on n=40: 8r construction C_4[K_{5,5}] minus 2 perfect matchings (arXiv:2009.13709)
  - (6,7,4) on n=40: 2r + 4z bipartite construction (Jajcayova-Jajcay 2025, Theorem 3.3)
  - (1,5,6) on n=30: M(5,6) circulant (De la Cruz-Pizana, arXiv:2610.14110, Theorem 4.2)
  - (1,3,8) on n=28: M(3,8) circulant (De la Cruz-Pizana, arXiv:2610.14110, Theorem 4.2)
  - (2,7,4) on n=28: existing certificate table-entries/certs/cayley_2_7_4_n28.json
                     (lexicographic product of directed C_4 with C_7; JJKP 2026 Sec. 2 applied to C_7)

Every graph is checked from the definition by all three verifiers:
  1. src/verifier.py
  2. src/verify_witness_bruteforce.py
  3. src/mc_graph.py
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

SRC_DIR = Path(__file__).resolve().parent
TRANCHE_DIR = SRC_DIR.parent
CERTS_DIR = TRANCHE_DIR / "certs"
OUT_DIR = TRANCHE_DIR / "out"
PRIOR_274_CERT = TRANCHE_DIR.parent / "table-entries" / "certs" / "cayley_2_7_4_n28.json"

sys.path.insert(0, str(SRC_DIR))
import mc_graph
from verifier import load_graph, verify_mixed_graph


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_adg3_c4_krr(r: int, z: int) -> Tuple[int, List[List[int]], List[List[int]], Dict[str, Any]]:
    assert z <= 2 * r
    h = 2 * r
    n = 4 * h
    edges: List[List[int]] = []
    arcs: List[List[int]] = []
    for f in range(4):
        base = f * h
        nbase = ((f + 1) % 4) * h
        for a in range(r):
            for b in range(r, 2 * r):
                edges.append([base + a, base + b])
        for i in range(h):
            for k in range(z):
                arcs.append([base + i, nbase + ((i + k) % h)])
    edges.sort()
    arcs.sort()
    meta = {
        "construction": "C_4[K_{r,r}] minus (2r - z) inter-fiber perfect matchings",
        "source": "G. Araujo-Pardo, C. M. De la Cruz, D. Gonzalez-Moreno, arXiv:2009.13709 (order 8r for z <= 2r)",
        "formula": "n = 8r",
    }
    return n, edges, arcs, meta


def build_jj25_g4(r: int, z: int) -> Tuple[int, List[List[int]], List[List[int]], Dict[str, Any]]:
    m = r + 2 * z
    n = 2 * m
    edges: List[List[int]] = []
    arcs: List[List[int]] = []
    for i in range(m):
        for a in range(r):
            u, v = i, m + ((i + a) % m)
            edges.append([min(u, v), max(u, v)])
        for a in range(r, r + z):
            arcs.append([i, m + ((i + a) % m)])
        for a in range(r + z, r + 2 * z):
            arcs.append([m + ((i + a) % m), i])
    edges.sort()
    arcs.sort()
    meta = {
        "construction": "Bipartite mixed (r, z, 4)-graph on 2(r + 2z) vertices",
        "source": "T. B. Jajcayova and R. Jajcay, Art Discrete Appl. Math. (2025), Theorem 3.3 (quoted as Theorem 2.2 in arXiv:2610.14110)",
        "formula": "n = 2r + 4z",
    }
    return n, edges, arcs, meta


def build_M_zg(z: int, g: int) -> Tuple[int, List[List[int]], List[List[int]], Dict[str, Any]]:
    n = z * (g - 1) + 2 if z % 2 == 0 else (z + 1) * (g - 1)
    assert n % 2 == 0
    m = n // 2
    ce = (z + 1) // 2
    fl = z // 2
    edge_jumps = [m]
    arc_jumps = list(range(1, ce + 1)) + [m + k for k in range(1, fl + 1)]
    edges_set = set()
    arcs_set = set()
    for u in range(n):
        v = (u + m) % n
        edges_set.add((min(u, v), max(u, v)))
        for j in arc_jumps:
            arcs_set.add((u, (u + j) % n))
    meta = {
        "construction": f"Circulant M({z}, {g}) on Z_{n}",
        "source": "C. M. De la Cruz and M. A. Pizana, arXiv:2610.14110, Theorem 4.2",
        "group": f"Z{n}",
        "SE": edge_jumps,
        "SA": arc_jumps,
        "formula": "N(z, g) = z(g - 1) + 2 (z even) or (z + 1)(g - 1) (z odd)",
    }
    return n, [list(e) for e in sorted(edges_set)], [list(a) for a in sorted(arcs_set)], meta


def verify_all_three(path: Path, r: int, z: int, g: int) -> Dict[str, Any]:
    res: Dict[str, Any] = {}
    # 1. verifier.py
    try:
        n, edges, arcs = load_graph(path)
        info = verify_mixed_graph(n, edges, arcs, r=r, z=z, g=g, exact_girth=True)
        res["verifier_py"] = {"ok": True, "info": info}
    except Exception as exc:
        res["verifier_py"] = {"ok": False, "error": str(exc)}

    # 2. verify_witness_bruteforce.py
    proc = subprocess.run(
        [sys.executable, str(SRC_DIR / "verify_witness_bruteforce.py"),
         str(path), "--r", str(r), "--z", str(z), "--g", str(g)],
        text=True, capture_output=True, timeout=600,
    )
    res["verify_witness_bruteforce_py"] = {
        "ok": proc.returncode == 0,
        "returncode": proc.returncode,
        "stdout": proc.stdout.strip(),
        "stderr": proc.stderr.strip(),
    }

    # 3. mc_graph.py
    try:
        G = json.loads(path.read_text(encoding="utf-8"))
        ok, msg = mc_graph.check(G, r, z, g)
        res["mc_graph_py"] = {"ok": bool(ok), "message": msg}
    except Exception as exc:
        res["mc_graph_py"] = {"ok": False, "error": str(exc)}

    res["all_ok"] = (
        res["verifier_py"].get("ok", False)
        and res["verify_witness_bruteforce_py"].get("ok", False)
        and res["mc_graph_py"].get("ok", False)
    )
    return res


def main() -> int:
    CERTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    specs = [
        ("witness_adg3_5_8_4_n40.json", 5, 8, 4, build_adg3_c4_krr(5, 8)),
        ("witness_jj25_6_7_4_n40.json", 6, 7, 4, build_jj25_g4(6, 7)),
        ("witness_Mzg_1_5_6_n30.json", 1, 5, 6, build_M_zg(5, 6)),
        ("witness_Mzg_1_3_8_n28.json", 1, 3, 8, build_M_zg(3, 8)),
    ]

    summary: List[Dict[str, Any]] = []
    for fname, r, z, g, (n, edges, arcs, meta) in specs:
        out_path = CERTS_DIR / fname
        payload = {
            "r": r,
            "z": z,
            "g": g,
            "n": n,
            "edges": edges,
            "arcs": arcs,
            "meta": meta,
        }
        out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        ver = verify_all_three(out_path, r, z, g)
        entry = {
            "instance": {"r": r, "z": z, "g": g, "n": n},
            "cert_file": f"certs/{fname}",
            "cert_sha256": sha256_file(out_path),
            "num_edges": len(edges),
            "num_arcs": len(arcs),
            "source": meta["source"],
            "construction": meta["construction"],
            "verification": ver,
        }
        summary.append(entry)
        print(f"H0 ({r},{z},{g}) n={n} -> certs/{fname}: all_ok={ver['all_ok']}")
        print(f"  verifier.py: {ver['verifier_py']}")
        print(f"  verify_witness_bruteforce.py: {ver['verify_witness_bruteforce_py']['stdout']}")
        print(f"  mc_graph.py: {ver['mc_graph_py']}")

    # 5th graph: (2,7,4) n=28 from table-entries/certs/cayley_2_7_4_n28.json
    prior_data = json.loads(PRIOR_274_CERT.read_text(encoding="utf-8"))
    ver_prior = verify_all_three(PRIOR_274_CERT, 2, 7, 4)
    out_274 = CERTS_DIR / "cayley_2_7_4_n28.json"
    out_274.write_text(PRIOR_274_CERT.read_text(encoding="utf-8"), encoding="utf-8")
    ver_copy = verify_all_three(out_274, 2, 7, 4)
    assert sha256_file(out_274) == sha256_file(PRIOR_274_CERT)
    entry_274 = {
        "instance": {"r": 2, "z": 7, "g": 4, "n": int(prior_data["n"])},
        "cert_file": "certs/cayley_2_7_4_n28.json",
        "prior_cert_file": "table-entries/certs/cayley_2_7_4_n28.json",
        "cert_sha256": sha256_file(out_274),
        "num_edges": len(prior_data["edges"]),
        "num_arcs": len(prior_data["arcs"]),
        "source": "Lexicographic product of directed C_4 with C_7 (Jajcayova-Jajcay-Kiss-Porupsanszki, Ann. Comb. 30 (2026) 797-815, Sec. 2 applied to C_7); byte-identical copy of table-entries/certs/cayley_2_7_4_n28.json",
        "construction": prior_data.get("construction", "Circulant Z_28(SE=[8, 20]; SA=[1, 5, 9, 13, 17, 21, 25])"),
        "verification": ver_copy,
        "prior_file_verification_all_ok": ver_prior["all_ok"],
    }
    summary.append(entry_274)
    print(f"H0 (2,7,4) n=28 -> certs/cayley_2_7_4_n28.json: all_ok={ver_copy['all_ok']}")
    print(f"  verifier.py: {ver_copy['verifier_py']}")
    print(f"  verify_witness_bruteforce.py: {ver_copy['verify_witness_bruteforce_py']['stdout']}")
    print(f"  mc_graph.py: {ver_copy['mc_graph_py']}")

    out_json = OUT_DIR / "h0_verification.json"
    out_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    all_pass = all(e["verification"]["all_ok"] for e in summary)
    print(f"\nH0 summary: {sum(1 for e in summary if e['verification']['all_ok'])}/{len(summary)} passed all 3 verifiers (all_pass={all_pass})")
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
