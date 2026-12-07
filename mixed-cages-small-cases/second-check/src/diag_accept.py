#!/usr/bin/env python3
"""diag_accept.py BUNDLE_SRC CERTS GRAPH_INDEX SETTING_INDEX WORKDIR
Reproduce one case of accept_bundle.py with all files kept, and examine the
assignment the solver prints: which clauses of which part of the file it violates,
with CaDiCaL (default), CaDiCaL with its own witness checking if available, and kissat."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mc_graph as mg
import importlib.util
spec = importlib.util.spec_from_file_location("accept_bundle_mod", os.path.join(HERE, "accept_bundle.py"))
src = open(os.path.join(HERE, "accept_bundle.py")).read().replace("\nmain()\n", "\n")
sys.argv_backup = sys.argv
bundle, certs, gi, si, wd = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
sys.argv = ["accept_bundle.py", bundle, certs]
ns = {"__name__": "accept_bundle_mod", "__file__": os.path.join(HERE, "accept_bundle.py")}
exec(compile(src, "accept_bundle.py", "exec"), ns)
benc, iso_clauses, SETTINGS = ns["benc"], ns["iso_clauses"], ns["SETTINGS"]
os.makedirs(wd, exist_ok=True)
d = json.load(open(os.path.join(certs, "mixed_2_3_5_n24_found24.json")))
H = d["graphs"][gi]; H = {"n": H["n"], "edges": H["edges"], "arcs": H["arcs"]}
s = SETTINGS[si]
print("graph", gi, "setting", "/".join(map(str, s)))
enc = benc.MixedCageEncoder(n=24, r=2, z=3, g=5, root_mode=s[0], sym_break=s[1], use_reversal=s[2],
                            card_method=s[3], lex_pair_order=s[4])
extra, nv = iso_clauses(enc, H, enc.cnf.num_vars)
cnf = os.path.join(wd, "a.cnf")
with open(cnf, "w") as f:
    f.write("p cnf %d %d\n" % (nv, len(enc.cnf.clauses) + len(extra)))
    for cl in enc.cnf.clauses:
        f.write(" ".join(map(str, cl)) + " 0\n")
    for cl in extra:
        f.write(" ".join(map(str, cl)) + " 0\n")
print("formula: %d vars, %d clauses; iso part: %d clauses; total vars %d" % (enc.cnf.num_vars, len(enc.cnf.clauses), len(extra), nv))
# re-read the file: is it what we think it is?
lines = [l for l in open(cnf) if l[0] not in "pc"]
print("file has %d clause lines (expected %d)" % (len(lines), len(enc.cnf.clauses) + len(extra)))

def examine(name, cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    open(os.path.join(wd, name + ".out"), "w").write(p.stdout)
    open(os.path.join(wd, name + ".err"), "w").write(p.stderr)
    print("== %s: rc=%d, stdout %d bytes, stderr %d bytes" % (name, p.returncode, len(p.stdout), len(p.stderr)))
    if p.returncode != 10:
        print("   status lines:", [l for l in p.stdout.splitlines() if l.startswith("s ")][:3], p.stderr[:300])
        return
    vals = {}
    nvl = 0
    for line in p.stdout.splitlines():
        if line.startswith("v"):
            nvl += 1
            for x in line.split()[1:]:
                x = int(x)
                if x != 0:
                    if abs(x) in vals and vals[abs(x)] != (x > 0):
                        print("   variable listed twice with different values:", abs(x))
                    vals[abs(x)] = x > 0
    print("   v-lines: %d, variables assigned: %d of %d, max var %d" % (nvl, len(vals), nv, max(vals)))
    missing = [v for v in range(1, nv + 1) if v not in vals]
    print("   variables missing from the output: %d %s" % (len(missing), missing[:10]))
    def val(l):
        return vals.get(abs(l), False) == (l > 0)
    badf = [i for i, cl in enumerate(enc.cnf.clauses) if not any(val(l) for l in cl)]
    bade = [i for i, cl in enumerate(extra) if not any(val(l) for l in cl)]
    print("   violated clauses: %d in the audited formula, %d in the isomorphism part" % (len(badf), len(bade)))
    for i in badf[:8]:
        cl = enc.cnf.clauses[i]
        print("     clause #%d: %s  values %s" % (i, cl, [vals.get(abs(l)) for l in cl]))
    if not badf:
        G = enc.decode_model({v for v, b in vals.items() if b})
        print("   decoded graph:", mg.check(G, 2, 3, 5), "isomorphic to input:", mg.canon(G) == mg.canon(H))

examine("cadical_default", ["cadical", "-q", cnf])
examine("cadical_checkwitness", ["cadical", "-q", "--check", "--checkwitness", cnf])
examine("kissat", ["kissat", "-q", cnf])
