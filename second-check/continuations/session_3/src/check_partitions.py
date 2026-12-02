#!/usr/bin/env python3
"""
check_partitions.py -- the eight partition files out/*_cnc*_meta.json, the two prepared files in
src/, and the cube records of out/results.jsonl.

P1  every partition file: over all assignments of the variables that occur in its cubes, EXACTLY
    one cube is satisfied (cover and pairwise disjoint), by truth table.
P2  every refined file: its cube list is the parent's list with each cube named in split_indices
    replaced, in place, by a block of sub-cubes; every sub-cube contains the literals of the cube
    it replaces; and over all assignments the replaced cube is true exactly when one (and then
    exactly one) of its sub-cubes is true.  So a refined set is a partition of the cube it replaces.
P3  the prepared files in src/ and the files of the earlier session they were copied from have the
    same cubes, base formula hash and header as the files written by this session.
P4  every cube record: the literal list of the record equals, in order, the cube of the partition
    file at the index given by the tag (cNN: cube NN of the parent file; cNN_r2: the same cube, run
    again; cNN_sK: sub-cube K of cube NN in the refined file; cNN_s0_tK: in the second refinement).
P5  per partition: for every cube of the finest partition, the records that ran it and the best
    outcome; counts of cubes with a refutation whose proof was accepted.  A cube counts only once,
    whatever the number of records for it; a refuted cube also settles every refinement of it.
Output: Markdown (--md) and JSON (--json).
"""
import argparse, itertools, json, os, re


def truth(cubes):
    vs = sorted({abs(l) for c in cubes for l in c})
    sets = [set(c) for c in cubes]
    hist = {}
    for bits in itertools.product((False, True), repeat=len(vs)):
        asg = {v if b else -v for v, b in zip(vs, bits)}
        k = sum(1 for c in sets if c <= asg)
        hist[k] = hist.get(k, 0) + 1
    return vs, hist


def refines(parent_cube, subs):
    """parent_cube true <=> exactly one sub true (truth table over all variables involved)."""
    vs = sorted({abs(l) for c in [parent_cube] + subs for l in c})
    P = set(parent_cube)
    S = [set(c) for c in subs]
    for bits in itertools.product((False, True), repeat=len(vs)):
        asg = {v if b else -v for v, b in zip(vs, bits)}
        k = sum(1 for c in S if c <= asg)
        if (P <= asg) != (k == 1) or k > 1:
            return False
    return all(P <= c for c in S)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", required=True)
    ap.add_argument("--earlier", required=True, help="out/ of the earlier session with the prepared files")
    ap.add_argument("--md", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    out_dir = os.path.join(a.bundle, "out")
    metas = {}
    for fn in sorted(os.listdir(out_dir)):
        if fn.endswith("_meta.json"):
            metas[fn] = json.load(open(os.path.join(out_dir, fn)))
    res = {"P1": {}, "P2": {}, "P3": {}, "P4": {}, "P5": {}}
    ok_all = True
    # P1
    for fn, m in metas.items():
        vs, hist = truth(m["cubes"])
        ok = (set(hist) == {1}) and len(m["cubes"]) == m["num_cubes"]
        res["P1"][fn] = {"cubes": len(m["cubes"]), "split_variables": vs, "assignments": 2 ** len(vs),
                         "satisfied_cube_count_histogram": hist, "exact_partition": ok}
        ok_all &= ok
    # P2
    blocks = {}   # fn -> {parent index: [indices in refined list]}
    for fn, m in metas.items():
        if "parent_meta_file" not in m:
            continue
        par = metas[m["parent_meta_file"]]
        pc, rc = par["cubes"], m["cubes"]
        i = j = 0
        blk = {}
        good = True
        while i < len(pc):
            if j < len(rc) and rc[j] == pc[i]:
                blk[i] = [j]
                i += 1; j += 1
                continue
            sub = []
            while j < len(rc) and set(pc[i]) <= set(rc[j]) and rc[j] != pc[i]:
                sub.append(j); j += 1
            if not sub:
                good = False
                break
            blk[i] = sub
            i += 1
        good = good and j == len(rc)
        split = sorted(k for k, v in blk.items() if len(v) > 1)
        ref_ok = all(refines(pc[k], [rc[t] for t in blk[k]]) for k in split) if good else False
        res["P2"][fn] = {"parent_file": m["parent_meta_file"], "parent_cubes": len(pc), "refined_cubes": len(rc),
                         "split_parent_indices_found": split, "split_indices_declared": m.get("split_indices"),
                         "sub_cubes_per_split": {str(k): len(blk[k]) for k in split} if good else None,
                         "list_is_parent_with_blocks": good,
                         "each_block_partitions_its_cube": ref_ok,
                         "same_base": m["base_cnf_sha256"] == par["base_cnf_sha256"]}
        blocks[fn] = blk if good else None
        ok_all &= good and ref_ok and m["base_cnf_sha256"] == par["base_cnf_sha256"]
    # P3
    for pre, cur, old in (("prebuilt_3_7_4_n30_bundle_cnc_meta.json", "h2_3_7_4_n30_bundle_cnc_meta.json", "g3_3_7_4_n30_bundle_cnc_meta.json"),
                          ("prebuilt_5_7_4_n36_bundle_cnc_meta.json", "h2_5_7_4_n36_bundle_cnc_meta.json", "g3_5_7_4_n36_bundle_cnc_meta.json")):
        p = json.load(open(os.path.join(a.bundle, "src", pre)))
        o = json.load(open(os.path.join(a.earlier, old)))
        c = metas[cur]
        same = all(p[k] == c[k] == o[k] for k in ("cubes", "base_cnf_sha256", "base_vars", "base_clauses", "instance", "encoder_file", "encoder_sha256"))
        res["P3"][cur] = {"prepared_file": "src/" + pre, "earlier_file": old, "same_cubes_base_and_encoder": same}
        ok_all &= same
    # P4, P5
    recs = [json.loads(l) for l in open(os.path.join(out_dir, "results.jsonl")) if l.strip()]
    bymeta = {m["cnc_parent"]: fn for fn, m in metas.items()}
    leaf = {}  # (base parent, partition file, cube index) -> list of records
    for r in recs:
        if r.get("cube") is None:
            continue
        tag, par = r["tag"], r["cnc_parent"]
        root = re.sub(r"_(r2|refined2|refined)$", "", par)
        m = re.match(re.escape(root) + r"_c(\d\d)((?:_s\d)?)((?:_t\d)?)((?:_r2)?)$", tag)
        entry = {"tag": tag, "cnc_parent": par, "result": r["result"], "verified": r["drat_verified"]}
        if not m:
            entry["cube_equal_partition_file"] = False
            res["P4"][tag] = entry; ok_all = False
            continue
        nn = int(m.group(1))
        s = m.group(2); t = m.group(3)
        if not s:
            fn = bymeta[root]; idx = nn
        elif not t:
            fn = bymeta[root + "_refined"]; idx = blocks[fn][nn][int(s[2:])]
        else:
            fn1 = bymeta[root + "_refined"]; fn = bymeta[root + "_refined2"]
            i1 = blocks[fn1][nn][int(s[2:])]
            idx = blocks[fn][i1][int(t[2:])]
        want_parent = root + ("_refined2" if t else "_refined" if s else "")
        eq = metas[fn]["cubes"][idx] == r["cube"]
        par_ok = par in (want_parent, want_parent + "_r2")
        entry.update({"partition_file": fn, "cube_index": idx, "cube_equal_partition_file": eq, "parent_name_consistent": par_ok})
        res["P4"][tag] = entry
        ok_all &= eq and par_ok
        leaf.setdefault((root, fn, idx), []).append(entry)
    # P5: status of the finest partition of each root
    for root in sorted({k[0] for k in leaf}):
        chain = [bymeta[root]] + [bymeta[root + sfx] for sfx in ("_refined", "_refined2") if root + sfx in bymeta]
        # status of every cube in every file of the chain
        status = {}
        for fn in chain:
            for idx in range(len(metas[fn]["cubes"])):
                rs = leaf.get((root, fn, idx), [])
                status[(fn, idx)] = {"records": [x["tag"] for x in rs],
                                     "refuted_checked": any(x["result"] == "UNSAT" and x["verified"] for x in rs)}
        # propagate downwards: a refuted cube settles its refinements
        for fn in chain[1:]:
            par_fn = metas[fn]["parent_meta_file"]
            for pidx, subs in blocks[fn].items():
                if status[(par_fn, pidx)]["refuted_checked"] or status[(par_fn, pidx)].get("settled_by_ancestor"):
                    for t in subs:
                        status[(fn, t)]["settled_by_ancestor"] = True
        per = {}
        for fn in chain:
            n = len(metas[fn]["cubes"])
            done = [i for i in range(n) if status[(fn, i)]["refuted_checked"] or status[(fn, i)].get("settled_by_ancestor")]
            per[fn] = {"cubes": n, "settled": len(done), "open": [i for i in range(n) if i not in done],
                       "open_cubes_with_records": {str(i): status[(fn, i)]["records"] for i in range(n) if i not in done}}
        inst = metas[chain[0]]["instance"]
        res["P5"][root] = {"instance": inst, "encoder_file": metas[chain[0]]["encoder_file"], "files": per,
                           "complete": per[chain[-1]]["settled"] == per[chain[-1]]["cubes"]}
    res["all_checks_pass"] = bool(ok_all)
    json.dump(res, open(a.json, "w"), indent=1)
    with open(a.md, "w") as f:
        f.write("# Partition files\n\nAll checks pass: %s\n\n" % res["all_checks_pass"])
        f.write("## P1 exact partition by truth table\n\n| file | cubes | split variables | assignments | each assignment satisfies exactly one cube |\n|---|---:|---|---:|---|\n")
        for fn, x in res["P1"].items():
            f.write("| `%s` | %d | %s | %d | %s |\n" % (fn, x["cubes"], x["split_variables"], x["assignments"], x["exact_partition"]))
        f.write("\n## P2 refined files\n\n| file | parent | cubes parent -> refined | cubes split (index: sub-cubes) | list is the parent's with blocks | each block is a partition of its cube | same base formula |\n|---|---|---|---|---|---|---|\n")
        for fn, x in res["P2"].items():
            f.write("| `%s` | `%s` | %d -> %d | %s | %s | %s | %s |\n" % (fn, x["parent_file"], x["parent_cubes"], x["refined_cubes"], x["sub_cubes_per_split"], x["list_is_parent_with_blocks"], x["each_block_partitions_its_cube"], x["same_base"]))
        f.write("\n## P3 prepared files\n\n")
        for fn, x in res["P3"].items():
            f.write("- `%s` = `%s` = earlier `%s`: %s\n" % (fn, x["prepared_file"], x["earlier_file"], x["same_cubes_base_and_encoder"]))
        bad = [t for t, x in res["P4"].items() if not (x.get("cube_equal_partition_file") and x.get("parent_name_consistent"))]
        f.write("\n## P4 cube records\n\n%d cube records; cube of the record equal to the cube of the partition file at the index of the tag: %d; not equal: %s\n" % (len(res["P4"]), len(res["P4"]) - len(bad), bad))
        f.write("\n## P5 status per partition (a cube counts once)\n\n| partition | instance | encoder | file | cubes | settled | open cubes (records that ran them) |\n|---|---|---|---|---:|---:|---|\n")
        for root, x in res["P5"].items():
            for fn, y in x["files"].items():
                i = x["instance"]
                f.write("| `%s` | (%d,%d,%d) n=%d | `%s` | `%s` | %d | %d | %s |\n" % (root, i["r"], i["z"], i["g"], i["n"], x["encoder_file"], fn, y["cubes"], y["settled"], json.dumps(y["open_cubes_with_records"]) if y["open"] else "none"))
    print(json.dumps({"all_checks_pass": res["all_checks_pass"],
                      "P5": {k: {fn: "%d/%d" % (y["settled"], y["cubes"]) for fn, y in v["files"].items()} for k, v in res["P5"].items()}}, indent=1))


if __name__ == "__main__":
    main()
