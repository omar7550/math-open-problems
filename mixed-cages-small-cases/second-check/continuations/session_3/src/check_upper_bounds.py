#!/usr/bin/env python3
"""
check_upper_bounds.py -- point 5 of the audit: the upper-bound graphs.

1. (3,7,4) on 32 vertices: the certificate ../table-entries/certs/cayley_3_7_4_n32.json
     * its SHA-256 against the manifest of that bundle,
     * rebuilt from its own description (circulant on Z_32 with the listed jumps) and compared,
     * verified from the definition by four routines: mc_graph.check and p2lib.own_check (the two
       the brief asks for), and the bundle's verifier.py and verify_witness_bruteforce.py.
2. The published construction at exactly r = 3, z = 7, g = 4 (Jajcayova, Jajcay, Kiss,
   Porupsanszki, Ann. Comb. 30 (2026) 797-815, Section 2, the paragraph before Corollary 2.2):
   an (r,g)-graph of order m >= z, here the cube Q_3 (cubic, girth 4, m = 8 >= 7), in place of
   every vertex of a directed g-cycle, all arcs between consecutive copies, minus m - z perfect
   matchings.  Built here (arcs j_i -> (j+k)_{i+1}, k = 0..6) and verified; order 4 * 8 = 32.
   The same with the other cubic graph of girth 4 on 8 vertices (the Moebius ladder).
3. (4,6,4) on 32 vertices (the published upper bound next to the claim n(4,6,4) >= 31):
   Theorem 2.2 of the source paper (explicit rule, m = r + 2z = 16) and the construction of
   arXiv:2009.13709 (four copies of K_{4,4}, z = 6 <= 8).  Built and verified.
4. The five graph files of this bundle's certs/ against the files of ../followup/certs/
   and against the graphs the second audit built: byte identity, identity as graphs (same vertex
   labels, same edge and arc sets), and verification by the four routines.
Graphs built here are written to --out-dir.  Output: JSON (--json) and Markdown (--md).
"""
import argparse, hashlib, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p2lib as L


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def norm(d):
    return (d["n"], sorted(tuple(sorted(e)) for e in d["edges"]), sorted(tuple(a) for a in d["arcs"]))


def four_checks(mg, src, path, r, z, g):
    d = json.load(open(path))
    G = {"n": d["n"], "edges": d["edges"], "arcs": d["arcs"]}
    out = {}
    ok, msg = mg.check(G, r, z, g)
    out["mc_graph.check"] = [ok, msg]
    ok, msg = L.own_check(G, r, z, g)
    out["p2lib.own_check"] = [ok, msg]
    p = subprocess.run([sys.executable, "-B", os.path.join(src, "verifier.py"), path, "--r", str(r), "--z", str(z), "--g", str(g)],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    out["verifier.py"] = [p.returncode == 0, p.stdout.strip().splitlines()[-1][:160] if p.stdout.strip() else ""]
    p = subprocess.run([sys.executable, "-B", os.path.join(src, "verify_witness_bruteforce.py"), path, "--r", str(r), "--z", str(z), "--g", str(g)],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    out["verify_witness_bruteforce.py"] = [p.returncode == 0 and "PASS" in p.stdout, p.stdout.strip().splitlines()[-1][:160] if p.stdout.strip() else ""]
    out["all_ok"] = all(v[0] for v in out.values())
    return out


def write_graph(out_dir, name, r, z, g, G):
    path = os.path.join(out_dir, name + ".json")
    d = {"n": G["n"], "r": r, "z": z, "g": g, "edges": sorted(sorted(e) for e in G["edges"]), "arcs": sorted(list(a) for a in G["arcs"])}
    json.dump(d, open(path, "w"))
    return path


def cube():
    return 8, [(u, v) for u in range(8) for v in range(u + 1, 8) if bin(u ^ v).count("1") == 1]


def moebius8():
    return 8, sorted({tuple(sorted((i, (i + 1) % 8))) for i in range(8)} | {(i, i + 4) for i in range(4)})


def k_mm(m):
    return 2 * m, [(i, m + j) for i in range(m) for j in range(m)]


def dp_thm22(r, z):
    """source paper, Theorem 2.2: x_i ~ y_{i+a} (0 <= a < r), x_i -> y_{i+a} (r <= a < r+z),
    y_{i+a} -> x_i (r+z <= a < r+2z); x_i = i, y_i = m + i."""
    m = r + 2 * z
    E, A = [], []
    for i in range(m):
        for a in range(m):
            y = m + (i + a) % m
            if a < r:
                E.append([i, y])
            elif a < r + z:
                A.append([i, y])
            else:
                A.append([y, i])
    return {"n": 2 * m, "edges": E, "arcs": A}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True, help="directory that holds the three bundles")
    ap.add_argument("--src", required=True, help="scratch copy of this bundle's src/")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--json", required=True)
    ap.add_argument("--md", required=True)
    a = ap.parse_args()
    mc, p2, plus, mg = L.load_bundle(a.src)
    os.makedirs(a.out_dir, exist_ok=True)
    T1, T2, T3 = [os.path.join(a.base, t) for t in ("table-entries", "followup", "session_3")]
    res = {}
    # 1
    cert = os.path.join(T1, "certs", "cayley_3_7_4_n32.json")
    d = json.load(open(cert))
    man = [l.split()[0] for l in open(os.path.join(T1, "CHECKSUMS.sha256")) if l.strip().endswith("certs/cayley_3_7_4_n32.json")]
    n = d["n"]
    SE, SA = d["SE"], d["SA"]
    reb = {"n": n, "edges": sorted({tuple(sorted((x, (x + s) % n))) for x in range(n) for s in SE}),
           "arcs": sorted({(x, (x + s) % n) for x in range(n) for s in SA})}
    res["cert_3_7_4_n32"] = {"file": "../table-entries/certs/cayley_3_7_4_n32.json", "sha256": sha(cert),
                             "sha256_equal_manifest_of_that_bundle": man == [sha(cert)],
                             "description": d.get("construction"), "edges": len(d["edges"]), "arcs": len(d["arcs"]),
                             "file_equals_circulant_rebuilt_from_its_jumps": norm(d) == norm({"n": n, "edges": [list(e) for e in reb["edges"]], "arcs": [list(x) for x in reb["arcs"]]}),
                             "edge_jumps": SE, "arc_jumps": SA,
                             "checks": four_checks(mg, a.src, cert, 3, 7, 4)}
    # 2, 3
    built = {}
    n0, E0 = cube()
    built["ub_3_7_4_n32_jjkp_sec2_cube"] = (3, 7, 4, L.adg_product(n0, E0, 7, 4), "JJKP Section 2 with the cube Q_3 (order 8 >= z = 7)")
    n0, E0 = moebius8()
    built["ub_3_7_4_n32_jjkp_sec2_moebius"] = (3, 7, 4, L.adg_product(n0, E0, 7, 4), "JJKP Section 2 with the Moebius ladder on 8 vertices")
    built["ub_4_6_4_n32_dp_thm22"] = (4, 6, 4, dp_thm22(4, 6), "source paper, Theorem 2.2 (2r + 4z = 32)")
    n0, E0 = k_mm(4)
    built["ub_4_6_4_n32_adg22_k44"] = (4, 6, 4, L.adg_product(n0, E0, 6, 4), "arXiv:2009.13709, upper-bound theorem with K_{4,4} (4 * 8 = 32, z = 6 <= 8)")
    res["built"] = {}
    for name, (r, z, g, G, what) in built.items():
        path = write_graph(a.out_dir, name, r, z, g, G)
        res["built"][name] = {"what": what, "n": G["n"], "r": r, "z": z, "g": g, "edges": len(G["edges"]), "arcs": len(G["arcs"]),
                              "sha256": sha(path), "checks": four_checks(mg, a.src, path, r, z, g)}
    # 4
    res["certs"] = {}
    ref = {"witness_adg3_5_8_4_n40.json": ["ub_5_8_4_n40_adg22.json"],
           "witness_jj25_6_7_4_n40.json": ["ub_6_7_4_n40_jj25.json", "ub_6_7_4_n40_dp_thm22.json"],
           "witness_Mzg_1_5_6_n30.json": ["ub_1_5_6_n30_M.json"], "witness_Mzg_1_3_8_n28.json": ["ub_1_3_8_n28_M.json"],
           "cayley_2_7_4_n28.json": ["cert_2_7_4_n28_as_filed.json"]}
    for fn in sorted(os.listdir(os.path.join(T3, "certs"))):
        p3 = os.path.join(T3, "certs", fn)
        d3 = json.load(open(p3))
        r, z, g = d3["r"], d3["z"], d3["g"]
        row = {"sha256": sha(p3), "n": d3["n"], "r": r, "z": z, "g": g, "edges": len(d3["edges"]), "arcs": len(d3["arcs"]),
               "checks": four_checks(mg, a.src, p3, r, z, g)}
        earlier = os.path.join(T2 if fn.startswith("witness") else T1, "certs", fn)
        row["earlier_file"] = ("../followup/certs/" if fn.startswith("witness") else "../table-entries/certs/") + fn
        if os.path.exists(earlier):
            d2 = json.load(open(earlier))
            row.update({"earlier_sha256": sha(earlier), "byte_identical_to_earlier": sha(earlier) == sha(p3),
                        "same_graph_as_earlier": norm(d2) == norm(d3)})
        row["same_graph_as_second_audit_built"] = {}
        for rf in ref.get(fn, []):
            pr = os.path.join(T2, "audit", "out", "ub_graphs", rf)
            if os.path.exists(pr):
                row["same_graph_as_second_audit_built"][rf] = norm(json.load(open(pr))) == norm(d3)
        res["certs"][fn] = row
    json.dump(res, open(a.json, "w"), indent=1)
    with open(a.md, "w") as f:
        c = res["cert_3_7_4_n32"]
        f.write("# Upper-bound graphs\n\n## (3,7,4) on 32 vertices: the certificate\n\n")
        f.write("- file `%s`, SHA-256 `%s`, equal to the manifest of that bundle: %s\n" % (c["file"], c["sha256"], c["sha256_equal_manifest_of_that_bundle"]))
        f.write("- %s; %d edges, %d arcs; the file equals the circulant rebuilt from the jumps (edges %s, arcs %s): %s\n" % (c["description"], c["edges"], c["arcs"], c["edge_jumps"], c["arc_jumps"], c["file_equals_circulant_rebuilt_from_its_jumps"]))
        for k, v in c["checks"].items():
            if k != "all_ok":
                f.write("- %s: %s (%s)\n" % (k, v[0], v[1]))
        f.write("\n## Graphs built here from published constructions\n\n| file | construction | parameters | order | four routines | SHA-256 (12) |\n|---|---|---|---:|---|---|\n")
        for name, x in res["built"].items():
            f.write("| `%s.json` | %s | (%d,%d,%d) | %d | %s | `%s` |\n" % (name, x["what"], x["r"], x["z"], x["g"], x["n"], "all pass" if x["checks"]["all_ok"] else "FAIL " + json.dumps(x["checks"]), x["sha256"][:12]))
        f.write("\n## The five files of this bundle's `certs/`\n\n| file | parameters, order | four routines | SHA-256 (12) | earlier file | byte-identical | same graph | same graph as the second audit's |\n|---|---|---|---|---|---|---|---|\n")
        for fn, x in res["certs"].items():
            f.write("| `%s` | (%d,%d,%d), %d | %s | `%s` | `%s` (`%s`) | %s | %s | %s |\n" % (
                fn, x["r"], x["z"], x["g"], x["n"], "all pass" if x["checks"]["all_ok"] else "FAIL", x["sha256"][:12],
                x["earlier_file"], x.get("earlier_sha256", "")[:12], x.get("byte_identical_to_earlier"), x.get("same_graph_as_earlier"),
                json.dumps(x["same_graph_as_second_audit_built"])))
    print(json.dumps({"cert_3_7_4_ok": res["cert_3_7_4_n32"]["checks"]["all_ok"],
                      "built_ok": {k: v["checks"]["all_ok"] for k, v in res["built"].items()},
                      "certs": {k: [v["checks"]["all_ok"], v.get("byte_identical_to_earlier"), v.get("same_graph_as_earlier"), v["same_graph_as_second_audit_built"]] for k, v in res["certs"].items()}}, indent=1))


if __name__ == "__main__":
    main()
