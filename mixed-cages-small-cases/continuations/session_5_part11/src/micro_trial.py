#!/usr/bin/env python3
"""Quick exact-oracle micro-trial gate testing all encoder families (primary, second, third),
drat-trim cross-checks, SAT decoding + all 3 verifiers, and CnC tautological cubes on small
known instances."""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))
import run_tranche as rt


def main() -> int:
    S = Path(sys.argv[1])
    kissat = S / "tools/kissat/build/kissat"
    drat = S / "tools/drat-trim/drat-trim"

    with tempfile.TemporaryDirectory(prefix="mc_micro_", dir=S / "work") as td:
        tdir = Path(td)
        out_dir = tdir / "out"
        certs_dir = tdir / "certs"
        qfile = tdir / "q.jsonl"
        out_dir.mkdir()
        certs_dir.mkdir()

        cases = [
            # (2,2,4) n=11 UNSAT (primary + second)
            {"tag": "mt_224_11_second", "goal": "micro_trial", "r": 2, "z": 2, "g": 4, "n": 11,
             "encoder_family": "second", "encoder_file": "mc_encoder_plus.py",
             "tier_or_options": "T3+ (root=eb, lex=XT)", "options": {"root": "eb", "lex": "XT"}, "time_limit_sec": 60},
            {"tag": "mt_224_11_primary", "goal": "micro_trial", "r": 2, "z": 2, "g": 4, "n": 11,
             "encoder_family": "primary", "encoder_file": "encoder.py",
             "tier_or_options": "Option A (eb, lex_max, reversal, tot)",
             "options": {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot"}, "time_limit_sec": 60},
            # (2,2,4) n=12 SAT (primary + second)
            {"tag": "mt_224_12_second", "goal": "micro_trial", "r": 2, "z": 2, "g": 4, "n": 12,
             "encoder_family": "second", "encoder_file": "mc_encoder_plus.py",
             "tier_or_options": "T3+ (root=eb, lex=XT)", "options": {"root": "eb", "lex": "XT"}, "time_limit_sec": 60},
            {"tag": "mt_224_12_primary", "goal": "micro_trial", "r": 2, "z": 2, "g": 4, "n": 12,
             "encoder_family": "primary", "encoder_file": "encoder.py",
             "tier_or_options": "Option A (eb, lex_max, reversal, tot)",
             "options": {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot"}, "time_limit_sec": 60},
            # (1,3,6) n=14 UNSAT, (1,2,6) n=12 SAT (r=1 walk + r1_high_g)
            {"tag": "mt_136_14_second", "goal": "micro_trial", "r": 1, "z": 3, "g": 6, "n": 14,
             "encoder_family": "second", "encoder_file": "mc_encoder_walk.py",
             "tier_or_options": "T3 (walk, root=eb, lex=XT)", "options": {"root": "eb", "lex": "XT"}, "time_limit_sec": 60},
            {"tag": "mt_136_14_primary", "goal": "micro_trial", "r": 1, "z": 3, "g": 6, "n": 14,
             "encoder_family": "primary", "encoder_file": "encoder_r1_high_g.py",
             "tier_or_options": "Option A (r1_high_g, eb, lex_max, reversal, tot)",
             "options": {"sym_break": "lex_max", "use_reversal": True, "card_method": "tot"}, "time_limit_sec": 60},
            {"tag": "mt_126_12_second", "goal": "micro_trial", "r": 1, "z": 2, "g": 6, "n": 12,
             "encoder_family": "second", "encoder_file": "mc_encoder_walk.py",
             "tier_or_options": "T3 (walk, root=eb, lex=XT)", "options": {"root": "eb", "lex": "XT"}, "time_limit_sec": 60},
            {"tag": "mt_126_12_primary", "goal": "micro_trial", "r": 1, "z": 2, "g": 6, "n": 12,
             "encoder_family": "primary", "encoder_file": "encoder_r1_high_g.py",
             "tier_or_options": "Option A (r1_high_g, eb, lex_max, reversal, tot)",
             "options": {"sym_break": "lex_max", "use_reversal": True, "card_method": "tot"}, "time_limit_sec": 60},
            # Third encoder mc_encoder_p2.py on (1,1,5) n=9 UNSAT and (1,1,5) n=10 SAT
            {"tag": "mt_115_9_third", "goal": "micro_trial", "r": 1, "z": 1, "g": 5, "n": 9,
             "encoder_family": "third", "encoder_file": "mc_encoder_p2.py",
             "tier_or_options": "T3+ (p2, root=eb, lex=XT)", "options": {"root": "eb", "lex": "XT"}, "time_limit_sec": 60},
            {"tag": "mt_115_10_third", "goal": "micro_trial", "r": 1, "z": 1, "g": 5, "n": 10,
             "encoder_family": "third", "encoder_file": "mc_encoder_p2.py",
             "tier_or_options": "T3+ (p2, root=eb, lex=XT)", "options": {"root": "eb", "lex": "XT"}, "time_limit_sec": 60},
        ]
        drv = rt.Driver(kissat, drat, tdir, out_dir, certs_dir, qfile, workers=1)
        expected = {
            "mt_224_11_second": "UNSAT", "mt_224_11_primary": "UNSAT",
            "mt_224_12_second": "SAT", "mt_224_12_primary": "SAT",
            "mt_136_14_second": "UNSAT", "mt_136_14_primary": "UNSAT",
            "mt_126_12_second": "SAT", "mt_126_12_primary": "SAT",
            "mt_115_9_third": "UNSAT", "mt_115_10_third": "SAT",
        }
        for c in cases:
            rec = drv.run_single_job(c)
            exp = expected[c["tag"]]
            assert rec["result"] == exp, f"{c['tag']}: expected {exp}, got {rec['result']}"
            assert rec["solver_cpu_sec"] is not None, f"{c['tag']}: solver_cpu_sec missing"
            if exp == "UNSAT":
                assert rec["drat_verified"] is True, f"{c['tag']}: DRAT not verified: {rec}"
                assert rec["drat_rc"] == 0, f"{c['tag']}: drat_rc != 0: {rec}"
            else:
                assert rec["sat_verification"]["all_ok"] is True, f"{c['tag']}: SAT verify failed: {rec}"

        # Test CnC partition generation & tautology check on (2,2,4) n=11
        cnf_p = tdir / "cnc_test.cnf"
        map_p = tdir / "cnc_test.json"
        log_p = tdir / "cnc_test.log"
        rt.encode_instance(
            "encoder.py", 11, 2, 2, 4,
            {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot"},
            cnf_p, map_p, log_p,
        )
        cubes, meta = rt.select_cnc_cubes(map_p, cnf_p, num_pairs=2)
        assert rt.verify_tautology(cubes), "CnC cubes not tautological!"
        print(f"CnC test PASS: {len(cubes)} tautological cubes ({meta['mode']})")
        print("ALL 10 MICRO-TRIAL CASES + CNC TAUTOLOGY CHECK PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
