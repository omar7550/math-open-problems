#!/usr/bin/env python3
"""Standalone exact verifier for ASCII LRAT unsatisfiability proofs (supports .lrat and .lrat.gz)."""
import gzip
import sys
import time

def open_text(path):
    if path.endswith(".gz"):
        return gzip.open(path, "rt", encoding="ascii")
    return open(path, "r", encoding="ascii")

def parse_dimacs(path):
    clauses = {}
    nvars = 0
    declared_clauses = 0
    cid = 0
    cur = []
    with open_text(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("c"):
                continue
            if line.startswith("p"):
                parts = line.split()
                assert parts[1] == "cnf"
                nvars = int(parts[2])
                declared_clauses = int(parts[3])
                continue
            for tok in line.split():
                lit = int(tok)
                if lit == 0:
                    cid += 1
                    clauses[cid] = tuple(cur)
                    cur = []
                else:
                    cur.append(lit)
    assert not cur, "Trailing unterminated clause in DIMACS"
    assert cid == declared_clauses, f"Clause count mismatch: {cid} != {declared_clauses}"
    return nvars, clauses

def verify_lrat(cnf_path, lrat_path):
    t0 = time.perf_counter()
    nvars, db = parse_dimacs(cnf_path)
    orig_count = len(db)
    derived_empty = False
    add_steps = 0
    del_steps = 0
    rat_steps = 0
    # Track occurrences only if RAT is ever encountered (lazy)
    with open_text(lrat_path) as f:
        for lineno, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith("c"):
                continue
            toks = line.split()
            cid = int(toks[0])
            if toks[1] == "d":
                del_steps += 1
                assert toks[-1] == "0", f"Line {lineno}: deletion not 0-terminated"
                for tok in toks[2:-1]:
                    did = int(tok)
                    db.pop(did, None)
                continue
            add_steps += 1
            nums = [int(t) for t in toks[1:]]
            z1 = nums.index(0)
            cl = tuple(nums[:z1])
            rest = nums[z1+1:]
            assert rest and rest[-1] == 0, f"Line {lineno}: hints not 0-terminated"
            hints = rest[:-1]

            # Check if pure RUP (all hints > 0) or RAT (contains negative hints)
            has_neg = any(h < 0 for h in hints)
            if not has_neg:
                # RUP check: assume negation of every literal in cl
                assigned = set()
                taut = False
                for lit in cl:
                    if lit in assigned:
                        taut = True
                        break
                    assigned.add(-lit)
                if not taut:
                    conflict = False
                    for h in hints:
                        if h not in db:
                            raise ValueError(f"Line {lineno}: hint clause {h} not in active DB")
                        h_cl = db[h]
                        unit_lit = None
                        sat = False
                        unassigned_cnt = 0
                        for lit in h_cl:
                            if lit in assigned:
                                sat = True
                                break
                            if -lit not in assigned:
                                unassigned_cnt += 1
                                unit_lit = lit
                                if unassigned_cnt > 1:
                                    break
                        if sat:
                            raise ValueError(f"Line {lineno}: hint {h} already satisfied")
                        if unassigned_cnt > 1:
                            raise ValueError(f"Line {lineno}: hint {h} not unit under RUP")
                        if unassigned_cnt == 0:
                            conflict = True
                            break
                        assigned.add(unit_lit)
                    if not conflict:
                        raise ValueError(f"Line {lineno}: RUP step for clause {cid} did not reach conflict")
            else:
                # Full RAT check
                rat_steps += 1
                if not cl:
                    raise ValueError(f"Line {lineno}: RAT on empty clause invalid")
                pivot = cl[0]
                base_assigned = set()
                for lit in cl:
                    base_assigned.add(-lit)
                # Split hints into initial RUP prefix and (-r, r_hints...) blocks
                idx = 0
                base_conflict = False
                while idx < len(hints) and hints[idx] > 0:
                    h = hints[idx]
                    idx += 1
                    h_cl = db[h]
                    unassigned = [l for l in h_cl if l not in base_assigned and -l not in base_assigned]
                    if any(l in base_assigned for l in h_cl):
                        raise ValueError(f"Line {lineno}: RAT prefix hint {h} already satisfied")
                    if len(unassigned) > 1:
                        raise ValueError(f"Line {lineno}: RAT prefix hint {h} not unit")
                    if len(unassigned) == 0:
                        base_conflict = True
                        break
                    base_assigned.add(unassigned[0])
                if not base_conflict:
                    covered = set()
                    while idx < len(hints):
                        neg_r = hints[idx]
                        assert neg_r < 0
                        r = -neg_r
                        idx += 1
                        covered.add(r)
                        r_cl = db[r]
                        assert -pivot in r_cl, f"Line {lineno}: RAT clause {r} lacks {-pivot}"
                        local_assigned = set(base_assigned)
                        # Add negations of r_cl \ {-pivot}
                        skip = False
                        for l in r_cl:
                            if l == -pivot:
                                continue
                            if l in local_assigned:
                                skip = True
                                break
                            local_assigned.add(-l)
                        r_hints = []
                        while idx < len(hints) and hints[idx] > 0:
                            r_hints.append(hints[idx])
                            idx += 1
                        if skip:
                            continue
                        r_conflict = False
                        for h in r_hints:
                            h_cl = db[h]
                            if any(l in local_assigned for l in h_cl):
                                raise ValueError(f"Line {lineno}: RAT branch {r} hint {h} satisfied")
                            unassigned = [l for l in h_cl if -l not in local_assigned]
                            if len(unassigned) > 1:
                                raise ValueError(f"Line {lineno}: RAT branch {r} hint {h} not unit")
                            if len(unassigned) == 0:
                                r_conflict = True
                                break
                            local_assigned.add(unassigned[0])
                        if not r_conflict:
                            raise ValueError(f"Line {lineno}: RAT branch {r} did not reach conflict")
                    # Verify all active clauses containing -pivot were either satisfied by base_assigned or covered
                    for aid, acl in db.items():
                        if -pivot in acl and aid not in covered:
                            # Must be blocked (tautological resolvent with cl / satisfied by base_assigned)
                            if not any(l in base_assigned for l in acl if l != -pivot):
                                raise ValueError(f"Line {lineno}: active clause {aid} with {-pivot} uncovered in RAT")

            db[cid] = cl
            if len(cl) == 0:
                derived_empty = True
                break

    if not derived_empty:
        raise ValueError("LRAT proof ended without deriving the empty clause!")
    dt = time.perf_counter() - t0
    print(f"VERIFIED UNSAT: {cnf_path} + {lrat_path}")
    print(f"  orig_clauses={orig_count}, add_steps={add_steps} (rat={rat_steps}), del_steps={del_steps}, time={dt:.3f}s")
    return True

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <cnf> <lrat[.gz]>")
        sys.exit(2)
    verify_lrat(sys.argv[1], sys.argv[2])
