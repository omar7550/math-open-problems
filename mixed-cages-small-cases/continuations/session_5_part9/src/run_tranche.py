#!/usr/bin/env python3
"""Unified SAT / DRAT / Cube-and-Conquer driver for tranche session_4.

Runs at most --workers (<= 4) solver or proof-checker subprocesses concurrently,
writes one JSON line per run to results.jsonl, records both wall-clock solve
seconds and kissat CPU seconds, records full drat-trim logs and exit codes,
limits concurrent drat-trim checks of proofs >= 300 MB to at most 2, sanitizes
hostnames and home/scratch paths in all stored logs, verifies any SAT witness
with all three verifiers (verifier.py, verify_witness_bruteforce.py, mc_graph.py),
supports continued and fresh cube-and-conquer partitions with truth-table
tautology verification, and deletes CNFs and DRAT proofs immediately after
verification.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import queue
import re
import signal
import socket
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple


SRC_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_loadavg() -> str:
    try:
        parts = Path("/proc/loadavg").read_text(encoding="utf-8").strip().split()
        return " ".join(parts[:3])
    except Exception:
        return "unknown"


def sanitize_log_text(text: str, scratch_dir: Path) -> str:
    """Replace home/scratch paths by <scratch> and machine names by 'the compute server'."""
    out = text
    scratch_str = str(scratch_dir)
    home_str = str(Path.home())
    if scratch_str:
        out = out.replace(scratch_str, "<scratch>")
    if home_str:
        out = out.replace(home_str, "<scratch>")
    hostname = socket.gethostname()
    short_host = hostname.split(".")[0]
    for h in sorted({hostname, short_host}, key=len, reverse=True):
        if h and len(h) >= 3:
            out = out.replace(h, "the compute server")
    return out


def parse_cnf_header(cnf_path: Path) -> Tuple[int, int]:
    with cnf_path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("p cnf "):
                parts = line.split()
                return int(parts[2]), int(parts[3])
    raise ValueError(f"No 'p cnf' header found in {cnf_path}")


def parse_kissat_cpu_sec(solver_log_text: str) -> Optional[float]:
    m = re.search(r"c\s+process-time:.*?\s([0-9]+(?:\.[0-9]+)?)\s+seconds", solver_log_text)
    if m:
        return round(float(m.group(1)), 2)
    return None


def parse_dimacs_model(text: str) -> Optional[set[int]]:
    sat = False
    true_vars: set[int] = set()
    for line in text.splitlines():
        if line.startswith("s "):
            if "SATISFIABLE" in line and "UNSATISFIABLE" not in line:
                sat = True
            elif "UNSATISFIABLE" in line:
                return None
        elif line.startswith("v "):
            for tok in line.split()[1:]:
                val = int(tok)
                if val > 0:
                    true_vars.add(val)
    return true_vars if sat else None


def decode_from_map(map_path: Path, true_vars: set[int], r: int, z: int, g: int) -> Dict[str, Any]:
    m = json.loads(map_path.read_text(encoding="utf-8"))
    n = int(m["n"])
    if "E" in m and isinstance(m["E"], list):
        edges = [[int(u), int(v)] for u, v, x in m["E"] if int(x) in true_vars]
        arcs = [[int(u), int(v)] for u, v, x in m["A"] if int(x) in true_vars]
    elif "E_vars" in m:
        edges = []
        for k, var in m["E_vars"].items():
            if int(var) in true_vars:
                u, v = k.split(",")
                edges.append([int(u), int(v)])
        edges.sort()
        arcs = []
        for k, var in m["A_vars"].items():
            if int(var) in true_vars:
                u, v = k.split(",")
                arcs.append([int(u), int(v)])
        arcs.sort()
    else:
        raise ValueError(f"Unrecognized map schema in {map_path}")
    return {"n": n, "r": r, "z": z, "g": g, "edges": edges, "arcs": arcs}


def verify_graph_all_three(graph_path: Path, r: int, z: int, g: int) -> Dict[str, Any]:
    """Run verifier.py, verify_witness_bruteforce.py, and mc_graph.py."""
    import mc_graph
    from verifier import load_graph, verify_mixed_graph

    out: Dict[str, Any] = {}
    try:
        n, edges, arcs = load_graph(graph_path)
        info = verify_mixed_graph(n, edges, arcs, r=r, z=z, g=g, exact_girth=True)
        out["verifier_py"] = {"ok": True, "info": info}
    except Exception as exc:
        out["verifier_py"] = {"ok": False, "error": str(exc)}

    try:
        proc = subprocess.run(
            [sys.executable, str(SRC_DIR / "verify_witness_bruteforce.py"),
             str(graph_path), "--r", str(r), "--z", str(z), "--g", str(g)],
            text=True, capture_output=True, timeout=600,
        )
        out["verify_witness_bruteforce_py"] = {
            "ok": proc.returncode == 0,
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip(),
            "returncode": proc.returncode,
        }
    except Exception as exc:
        out["verify_witness_bruteforce_py"] = {"ok": False, "error": str(exc)}

    try:
        G = json.loads(graph_path.read_text(encoding="utf-8"))
        ok, msg = mc_graph.check(G, r, z, g)
        out["mc_graph_py"] = {"ok": bool(ok), "message": msg}
    except Exception as exc:
        out["mc_graph_py"] = {"ok": False, "error": str(exc)}

    out["all_ok"] = (
        out["verifier_py"].get("ok", False)
        and out["verify_witness_bruteforce_py"].get("ok", False)
        and out["mc_graph_py"].get("ok", False)
    )
    return out


def encode_instance(
    encoder_file: str,
    n: int, r: int, z: int, g: int,
    options: Dict[str, Any],
    cnf_path: Path,
    map_path: Path,
    enc_log_path: Path,
) -> Tuple[int, int]:
    """Encode an instance with one of the unchanged encoder scripts."""
    t0 = time.monotonic()
    if encoder_file in ("mc_encoder.py", "mc_encoder_plus.py", "mc_encoder_walk.py", "mc_encoder_p2.py"):
        root = options.get("root", "eb")
        lex = options.get("lex", "XT")
        cmd = [
            sys.executable, str(SRC_DIR / encoder_file),
            "--n", str(n), "--r", str(r), "--z", str(z), "--g", str(g),
            "--root", root, "--lex", lex,
            "--out", str(cnf_path), "--map", str(map_path),
        ]
        proc = subprocess.run(cmd, text=True, capture_output=True)
        enc_log_path.write_text(
            f"elapsed_sec={time.monotonic()-t0:.2f}\n{proc.stdout}{proc.stderr}",
            encoding="utf-8",
        )
        if proc.returncode != 0:
            raise RuntimeError(f"Encode failed ({encoder_file}): {proc.stderr[:400]}")
    elif encoder_file == "encoder.py":
        cmd = [
            sys.executable, str(SRC_DIR / "encoder.py"),
            "--n", str(n), "--r", str(r), "--z", str(z), "--g", str(g),
            "--root-mode", options.get("root_mode", "eb"),
            "--sym-break", options.get("sym_break", "lex_max"),
            "--card-method", options.get("card_method", "tot"),
            "--lex-pair-order", options.get("lex_pair_order", "row_major"),
            "--out-cnf", str(cnf_path), "--out-meta", str(map_path),
        ]
        if options.get("use_reversal", True):
            cmd.append("--use-reversal")
        proc = subprocess.run(cmd, text=True, capture_output=True)
        enc_log_path.write_text(
            f"elapsed_sec={time.monotonic()-t0:.2f}\n{proc.stdout}{proc.stderr}",
            encoding="utf-8",
        )
        if proc.returncode != 0:
            raise RuntimeError(f"Encode failed (encoder.py): {proc.stderr[:400]}")
    elif encoder_file == "encoder_r1_high_g.py":
        helper = (
            "import json, sys; from pathlib import Path; "
            f"sys.path.insert(0, {str(SRC_DIR)!r}); "
            "from encoder import extended_bound; "
            "from encoder_r1_high_g import R1HighGEncoder; "
            f"enc = R1HighGEncoder(n={n}, z={z}, g={g}, "
            f"sym_break={options.get('sym_break', 'lex_max')!r}, "
            f"use_reversal={bool(options.get('use_reversal', True))!r}, "
            f"card_method={options.get('card_method', 'tot')!r}); "
            f"enc.cnf.write_dimacs(Path({str(cnf_path)!r})); "
            f"eb = extended_bound(1, {z}, {g}); "
            "meta = {'n': enc.n, 'r': 1, 'z': enc.z, 'g': enc.g, 'tree_size': eb, "
            "'num_vars': enc.cnf.num_vars, 'num_clauses': len(enc.cnf.clauses), "
            "'E_vars': {f'{u},{v}': var for (u, v), var in enc.E.items()}, "
            "'A_vars': {f'{u},{v}': var for (u, v), var in enc.A.items()}}; "
            f"Path({str(map_path)!r}).write_text(json.dumps(meta), encoding='utf-8'); "
            "print(f'vars {enc.cnf.num_vars} clauses {len(enc.cnf.clauses)}')"
        )
        proc = subprocess.run([sys.executable, "-c", helper], text=True, capture_output=True)
        enc_log_path.write_text(
            f"elapsed_sec={time.monotonic()-t0:.2f}\n{proc.stdout}{proc.stderr}",
            encoding="utf-8",
        )
        if proc.returncode != 0:
            raise RuntimeError(f"Encode failed (encoder_r1_high_g.py): {proc.stderr[:400]}")
    else:
        raise ValueError(f"Unknown encoder_file: {encoder_file}")

    return parse_cnf_header(cnf_path)


def check_drat_log(
    log_text: str,
    expected_vars: int,
    expected_clauses: int,
    expected_proof_bytes: int,
    drat_rc: Optional[int],
) -> Dict[str, Any]:
    cleaned = log_text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [ln.strip() for ln in cleaned.split("\n") if ln.strip()]
    verdicts = [ln for ln in lines if ln.startswith("s ")]
    m_form = re.search(r"parsing input formula with (\d+) variables and (\d+) clauses", cleaned)
    m_bytes = re.search(r"read (\d+) bytes from proof file", cleaned)
    formula_matches = bool(
        m_form and int(m_form.group(1)) == expected_vars and int(m_form.group(2)) == expected_clauses
    )
    proof_bytes_match = bool(m_bytes and int(m_bytes.group(1)) == expected_proof_bytes)
    if any(v == "s NOT VERIFIED" for v in verdicts):
        verdict = "NOT_VERIFIED"
    elif verdicts == ["s VERIFIED"]:
        verdict = "VERIFIED"
    else:
        verdict = "NO_VERDICT"
    verified = (
        (verdict == "VERIFIED")
        and formula_matches
        and proof_bytes_match
        and (drat_rc == 0)
    )
    return {
        "drat_verdict": verdict,
        "drat_verdict_lines": verdicts,
        "drat_formula_matches": formula_matches,
        "drat_proof_bytes_match": proof_bytes_match,
        "drat_verified": verified,
        "drat_full_cleaned": cleaned,
    }


def verify_tautology(cubes: Sequence[Sequence[int]]) -> bool:
    vars_set = sorted({abs(lit) for c in cubes for lit in c})
    if len(vars_set) > 20:
        raise ValueError(f"Too many split variables ({len(vars_set)}) for truth-table tautology check")
    cube_sets = [set(c) for c in cubes]
    for bits in itertools.product((False, True), repeat=len(vars_set)):
        asgn = {v if b else -v for v, b in zip(vars_set, bits)}
        if not any(c.issubset(asgn) for c in cube_sets):
            return False
    return True


def verify_subsplit_partition(parent_cube: Sequence[int], sub_cubes: Sequence[Sequence[int]]) -> bool:
    """Verify by truth table that sub_cubes form an exact partition of parent_cube."""
    pset = set(parent_cube)
    for sc in sub_cubes:
        if not pset.issubset(set(sc)):
            return False
    extra_vars = sorted({abs(lit) for sc in sub_cubes for lit in sc if abs(lit) not in {abs(x) for x in pset}})
    if len(extra_vars) > 16:
        raise ValueError(f"Too many extra split variables ({len(extra_vars)})")
    extra_parts = [set(sc) - pset for sc in sub_cubes]
    for bits in itertools.product((False, True), repeat=len(extra_vars)):
        asgn = {v if b else -v for v, b in zip(extra_vars, bits)}
        hits = sum(1 for ep in extra_parts if ep.issubset(asgn))
        if hits != 1:
            return False
    return True


def select_cnc_cubes(
    map_path: Path,
    cnf_path: Path,
    num_pairs: int = 2,
    g: int = 4,
) -> Tuple[List[List[int]], Dict[str, Any]]:
    """Build a tautological 4^num_pairs partition on genuinely live non-spine pairs
    involving the earliest excess vertex."""
    m = json.loads(map_path.read_text(encoding="utf-8"))
    n = int(m["n"])
    forced: set[int] = set()
    with cnf_path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("p ") or line.startswith("c "):
                continue
            toks = line.split()
            if len(toks) == 2 and toks[1] == "0":
                forced.add(abs(int(toks[0])))

    E_map: Dict[Tuple[int, int], int] = {}
    A_map: Dict[Tuple[int, int], int] = {}
    if "E" in m and isinstance(m["E"], list):
        for u, v, x in m["E"]:
            E_map[(int(u), int(v))] = int(x)
        for u, v, x in m["A"]:
            A_map[(int(u), int(v))] = int(x)
        tree_size = int(m.get("tree_size", 0))
    else:
        for k, x in m["E_vars"].items():
            u, v = map(int, k.split(","))
            E_map[(u, v)] = int(x)
        for k, x in m["A_vars"].items():
            u, v = map(int, k.split(","))
            A_map[(u, v)] = int(x)
        if "tree_size" in m:
            tree_size = int(m["tree_size"])
        else:
            roles = m.get("vertex_roles", {})
            excess_vs = sorted(int(v) for v in roles.get("X", []))
            tree_size = excess_vs[0] if excess_vs else max(0, n - 4)

    start_u = max(0, g - 2)
    x_candidates = list(range(tree_size, n))
    chosen_pairs: List[Tuple[int, int, int, int, int]] = []
    for u_range_start in (start_u, 0):
        for x in x_candidates:
            for u in range(u_range_start, x):
                if any(p[0] == u and p[1] == x for p in chosen_pairs):
                    continue
                e_var = E_map.get((u, x))
                a_ux = A_map.get((u, x))
                a_xu = A_map.get((x, u))
                if e_var and a_ux and a_xu:
                    live = [v for v in (e_var, a_ux, a_xu) if v not in forced]
                    if len(live) == 3:
                        chosen_pairs.append((u, x, e_var, a_ux, a_xu))
                        if len(chosen_pairs) >= num_pairs:
                            break
            if len(chosen_pairs) >= num_pairs:
                break
        if len(chosen_pairs) >= num_pairs:
            break

    if len(chosen_pairs) < num_pairs:
        live_vars: List[int] = []
        for x in x_candidates:
            for u in range(start_u, x):
                for var in (E_map.get((u, x)), A_map.get((u, x)), A_map.get((x, u))):
                    if var and var not in forced and var not in live_vars:
                        live_vars.append(var)
                        if len(live_vars) >= 2 * num_pairs:
                            break
                if len(live_vars) >= 2 * num_pairs:
                    break
            if len(live_vars) >= 2 * num_pairs:
                break
        cubes = [
            [v if b else -v for v, b in zip(live_vars, bits)]
            for bits in itertools.product((False, True), repeat=len(live_vars))
        ]
        assert verify_tautology(cubes)
        return cubes, {"mode": "binary_vars", "tree_size": tree_size, "split_vars": live_vars}

    per_pair_branches = [
        [[e], [-e, a1], [-e, -a1, a2], [-e, -a1, -a2]]
        for (_, _, e, a1, a2) in chosen_pairs
    ]
    cubes = []
    for combo in itertools.product(*per_pair_branches):
        c: List[int] = []
        for part in combo:
            c.extend(part)
        cubes.append(c)
    assert verify_tautology(cubes), "Pair partition failed tautology check!"
    return cubes, {
        "mode": "pair_4way",
        "tree_size": tree_size,
        "start_u": start_u,
        "pairs": [{"u": u, "x": x, "e": e, "a_ux": a1, "a_xu": a2} for (u, x, e, a1, a2) in chosen_pairs],
    }


class Driver:
    def __init__(
        self,
        kissat: Path,
        drat_trim: Path,
        scratch_dir: Path,
        out_dir: Path,
        certs_dir: Path,
        queue_file: Path,
        workers: int = 4,
        stop_file: Optional[Path] = None,
        max_wall_sec: Optional[int] = None,
        keep_alive: bool = False,
    ) -> None:
        self.kissat = kissat
        self.drat_trim = drat_trim
        self.scratch_dir = scratch_dir
        self.out_dir = out_dir
        self.certs_dir = certs_dir
        self.queue_file = queue_file
        self.workers = workers
        self.stop_file = stop_file
        self.max_wall_sec = max_wall_sec
        self.keep_alive = keep_alive
        self.start_time = time.monotonic()

        self.results_file = out_dir / "results.jsonl"
        self.jobs_dir = out_dir / "jobs"
        self.jobs_dir.mkdir(parents=True, exist_ok=True)
        self.certs_dir.mkdir(parents=True, exist_ok=True)
        (self.scratch_dir / "work").mkdir(parents=True, exist_ok=True)

        self.lock = threading.Lock()
        # Never run more than 2 proof checks of proofs above 300 MB at once
        self.big_drat_sem = threading.Semaphore(2)
        self.stop_event = threading.Event()
        self.active_procs: Dict[int, subprocess.Popen] = {}
        self.done_tags: set[str] = set()
        self.queued_tags: set[str] = set()
        self.sat_instances: set[Tuple[int, int, int, int]] = set()
        self.resolved_keys: Dict[Tuple[int, int, int, int, str], str] = {}
        self.cnc_state: Dict[str, Dict[str, Any]] = {}
        self.failed_cnc_parents: set[str] = set()
        self.pq: queue.PriorityQueue = queue.PriorityQueue()
        self.seq = 0
        self.encoder_hashes: Dict[str, str] = {}
        self.solver_version = self._detect_kissat_version()

        if self.results_file.exists():
            for line in self.results_file.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                try:
                    rec = json.loads(line)
                    self.done_tags.add(rec["tag"])
                    ins = rec["instance"]
                    ikey = (int(ins["r"]), int(ins["z"]), int(ins["g"]), int(ins["n"]))
                    rkey = (*ikey, str(rec["encoder_family"]))
                    if rec.get("result") == "SAT" and rec.get("sat_verification", {}).get("all_ok"):
                        self.sat_instances.add(ikey)
                        self.resolved_keys[rkey] = "SAT"
                    elif rec.get("result") == "UNSAT" and rec.get("drat_verified") and not rec.get("cnc_parent"):
                        self.resolved_keys[rkey] = "UNSAT"
                except Exception:
                    pass

    def _detect_kissat_version(self) -> str:
        proc = subprocess.run([str(self.kissat), "--version"], text=True, capture_output=True)
        ver = proc.stdout.strip() or proc.stderr.strip()
        return f"kissat {ver}"

    def _encoder_sha(self, encoder_file: str) -> str:
        if encoder_file not in self.encoder_hashes:
            self.encoder_hashes[encoder_file] = sha256_file(SRC_DIR / encoder_file)
        return self.encoder_hashes[encoder_file]

    def log(self, msg: str) -> None:
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        safe = sanitize_log_text(msg, self.scratch_dir)
        print(f"[{ts}] {safe}", flush=True)

    def append_result(self, rec: Dict[str, Any]) -> None:
        with self.lock:
            with self.results_file.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
                f.flush()
            self.done_tags.add(rec["tag"])

    def enqueue(self, priority: int, job: Dict[str, Any]) -> bool:
        with self.lock:
            tag = job["tag"]
            if tag in self.done_tags or tag in self.queued_tags:
                return False
            self.queued_tags.add(tag)
            self.seq += 1
            self.pq.put((priority, self.seq, job))
            return True

    def load_queue_file(self) -> int:
        if not self.queue_file.exists():
            return 0
        added = 0
        for line in self.queue_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                job = json.loads(line)
            except Exception:
                continue
            prio = int(job.get("priority", 50))
            if self.enqueue(prio, job):
                added += 1
        return added

    def _check_wall_or_stop(self) -> bool:
        if self.stop_event.is_set():
            return True
        if self.max_wall_sec is not None and (time.monotonic() - self.start_time) >= self.max_wall_sec:
            self.log(f"WALL_BUDGET_REACHED ({self.max_wall_sec}s), stopping active subprocesses...")
            self.terminate_all()
            return True
        if self.stop_file is not None and self.stop_file.exists():
            try:
                content = self.stop_file.read_text(encoding="utf-8").strip().lower()
            except Exception:
                content = ""
            if content == "now":
                self.log("STOP_FILE_NOW detected, stopping active subprocesses...")
                self.terminate_all()
                return True
        return False

    def _kill_proc(self, proc: subprocess.Popen) -> int:
        try:
            os.killpg(proc.pid, signal.SIGTERM)
        except Exception:
            try:
                proc.terminate()
            except Exception:
                pass
        try:
            return proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass
            return proc.wait()

    def _run_subprocess(
        self,
        cmd: List[str],
        stdout_path: Path,
        timeout: Optional[int] = None,
        on_tick: Optional[Callable[[float], bool]] = None,
    ) -> Tuple[int, float, bool]:
        t0 = time.monotonic()
        aborted = False
        with stdout_path.open("w", encoding="utf-8") as fout:
            proc = subprocess.Popen(cmd, stdout=fout, stderr=subprocess.STDOUT, start_new_session=True)
            with self.lock:
                self.active_procs[proc.pid] = proc
            try:
                while True:
                    try:
                        rc = proc.wait(timeout=5.0)
                        break
                    except subprocess.TimeoutExpired:
                        elapsed = time.monotonic() - t0
                        if self._check_wall_or_stop():
                            rc = self._kill_proc(proc)
                            break
                        if on_tick is not None and on_tick(elapsed):
                            aborted = True
                            rc = self._kill_proc(proc)
                            break
                        if timeout is not None and elapsed >= timeout:
                            rc = self._kill_proc(proc)
                            break
            finally:
                with self.lock:
                    self.active_procs.pop(proc.pid, None)
        return rc, time.monotonic() - t0, aborted

    def terminate_all(self) -> None:
        self.stop_event.set()
        with self.lock:
            procs = list(self.active_procs.values())
        for proc in procs:
            try:
                os.killpg(proc.pid, signal.SIGTERM)
            except Exception:
                try:
                    proc.terminate()
                except Exception:
                    pass

    def _is_resolved(self, r: int, z: int, g: int, n: int, encoder_family: str, goal: str = "") -> bool:
        if goal == "micro_trial":
            return False
        with self.lock:
            return (r, z, g, n, encoder_family) in self.resolved_keys or (r, z, g, n) in self.sat_instances

    def _run_continue_cnc_setup(self, job: Dict[str, Any]) -> None:
        tag = job["tag"]
        meta_path = SRC_DIR / job["partition_file"]
        src_meta = json.loads(meta_path.read_text(encoding="utf-8"))
        ins = src_meta["instance"]
        r, z, g, n = int(ins["r"]), int(ins["z"]), int(ins["g"]), int(ins["n"])
        encoder_file = src_meta["encoder_file"]
        encoder_family = job.get("encoder_family", src_meta["encoder_family"])
        default_opts = (
            {"root": "eb", "lex": "XT"}
            if encoder_file.startswith("mc_encoder")
            else {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot", "lex_pair_order": "row_major"}
        )
        options = job.get("options", default_opts)
        cnc_tag = job.get("cnc_parent", f"{tag}_cnc")

        cnc_dir = self.scratch_dir / "work" / cnc_tag
        cnc_dir.mkdir(parents=True, exist_ok=True)
        base_cnf = cnc_dir / "base.cnf"
        base_map = cnc_dir / "base_map.json"
        enc_log = cnc_dir / "enc.log"

        nvars, nclauses = encode_instance(encoder_file, n, r, z, g, options, base_cnf, base_map, enc_log)
        base_sha = sha256_file(base_cnf)
        assert base_sha == src_meta["base_cnf_sha256"], (
            f"Base CNF hash mismatch for {cnc_tag}: {base_sha} != {src_meta['base_cnf_sha256']}"
        )
        assert nvars == int(src_meta["base_vars"]) and nclauses == int(src_meta["base_clauses"])
        cubes = src_meta["cubes"]
        assert verify_tautology(cubes), f"Partition failed tautology check for {cnc_tag}!"

        # Optional subsplit verification if parent_partition_file is given
        if job.get("verify_subsplit_of_parent_file") is not None:
            pmeta = json.loads((SRC_DIR / job["verify_subsplit_of_parent_file"]).read_text(encoding="utf-8"))
            pidx = int(job["verify_subsplit_parent_index"])
            sub_idxs = [int(i) for i in job["only_indices"]]
            assert verify_subsplit_partition(pmeta["cubes"][pidx], [cubes[i] for i in sub_idxs]), (
                f"Sub-split verification failed for {cnc_tag}!"
            )

        cnc_meta = dict(src_meta)
        cnc_meta["cnc_parent"] = cnc_tag
        cnc_meta["encoder_family"] = encoder_family
        cnc_meta["source_partition_file"] = job["partition_file"]
        cnc_meta["source_partition_sha256"] = sha256_file(meta_path)
        cnc_meta["tautological_cover_verified"] = True
        cnc_meta["base_cnf_reverified"] = True
        cnc_meta["continued_indices"] = job.get("only_indices", list(range(len(cubes))))
        meta_out = self.out_dir / f"{cnc_tag}_meta.json"
        meta_out.write_text(json.dumps(cnc_meta, indent=2) + "\n", encoding="utf-8")

        only_indices = job.get("only_indices", list(range(len(cubes))))
        already_verified = int(job.get("already_verified_count", len(cubes) - len(only_indices)))
        cube_tag_names = job.get("cube_tag_names", {})

        with self.lock:
            self.cnc_state[cnc_tag] = {
                "instance": (r, z, g, n),
                "encoder_family": encoder_family,
                "num_cubes": len(cubes),
                "unsat_verified": already_verified,
                "sat": False,
                "base_cnf": base_cnf,
                "base_map": base_map,
                "fail_fast": bool(job.get("cnc_fail_fast_on_unknown", False)),
                "keep_base_on_complete": False,
                "completed": False,
            }

        self.log(
            f"CONTINUE_CNC {cnc_tag}: {len(cubes)} total cubes ({already_verified} prior verified, "
            f"{len(only_indices)} queued), base_sha={base_sha[:12]} matched verbatim"
        )
        cube_tl = int(job.get("cnc_cube_tl", 1800))
        cnc_prio = int(job.get("cnc_priority", 10))
        for idx in only_indices:
            cube = cubes[int(idx)]
            suffix = cube_tag_names.get(str(idx), f"c{int(idx):02d}")
            cjob = {
                "tag": f"{cnc_tag}_{suffix}",
                "goal": job["goal"],
                "r": r, "z": z, "g": g, "n": n,
                "encoder_family": encoder_family,
                "encoder_file": encoder_file,
                "tier_or_options": f"{src_meta['tier_or_options']} [CnC cube {suffix}, idx {idx}/{len(cubes)}]",
                "options": options,
                "time_limit_sec": cube_tl,
                "cube": cube,
                "cnc_parent": cnc_tag,
                "base_cnf_path": str(base_cnf),
                "base_map_path": str(base_map),
                "base_cnf_sha256": base_sha,
            }
            self.enqueue(cnc_prio, cjob)

    def _run_fresh_cnc_setup(self, job: Dict[str, Any]) -> None:
        tag = job["tag"]
        cnc_tag = job.get("cnc_parent", f"{tag}_cnc")
        r, z, g, n = int(job["r"]), int(job["z"]), int(job["g"]), int(job["n"])
        encoder_file = job["encoder_file"]
        encoder_family = job["encoder_family"]
        options = job.get("options", {})
        num_pairs = int(job.get("cnc_num_pairs", 2))

        cnc_dir = self.scratch_dir / "work" / cnc_tag
        cnc_dir.mkdir(parents=True, exist_ok=True)
        base_cnf = cnc_dir / "base.cnf"
        base_map = cnc_dir / "base_map.json"
        enc_log = cnc_dir / "enc.log"

        nvars, nclauses = encode_instance(encoder_file, n, r, z, g, options, base_cnf, base_map, enc_log)
        base_sha = sha256_file(base_cnf)
        cubes, meta = select_cnc_cubes(base_map, base_cnf, num_pairs=num_pairs, g=g)
        assert verify_tautology(cubes), f"Fresh CnC partition failed tautology check for {cnc_tag}!"

        cnc_meta = {
            "cnc_parent": cnc_tag,
            "source_tag": tag,
            "instance": {"r": r, "z": z, "g": g, "n": n},
            "encoder_family": encoder_family,
            "encoder_file": encoder_file,
            "encoder_sha256": self._encoder_sha(encoder_file),
            "tier_or_options": job["tier_or_options"],
            "base_cnf_sha256": base_sha,
            "base_vars": nvars,
            "base_clauses": nclauses,
            "num_cubes": len(cubes),
            "tautological_cover_verified": True,
            "partition_meta": meta,
            "cubes": cubes,
        }
        meta_out = self.out_dir / f"{cnc_tag}_meta.json"
        meta_out.write_text(json.dumps(cnc_meta, indent=2) + "\n", encoding="utf-8")

        only_indices = job.get("only_indices", list(range(len(cubes))))
        with self.lock:
            self.cnc_state[cnc_tag] = {
                "instance": (r, z, g, n),
                "encoder_family": encoder_family,
                "num_cubes": len(cubes),
                "unsat_verified": 0,
                "sat": False,
                "base_cnf": base_cnf,
                "base_map": base_map,
                "fail_fast": bool(job.get("cnc_fail_fast_on_unknown", False)),
                "keep_base_on_complete": bool(job.get("keep_base_on_complete", True)),
                "completed": False,
            }

        self.log(
            f"FRESH_CNC {cnc_tag}: {len(cubes)} tautological cubes ({meta['mode']}, "
            f"queueing {len(only_indices)} cubes) base_sha={base_sha[:12]}"
        )
        cube_tl = int(job.get("cnc_cube_tl", 1200))
        cnc_prio = int(job.get("cnc_priority", 20))
        width = max(2, len(str(len(cubes) - 1)))
        for idx in only_indices:
            cube = cubes[int(idx)]
            cjob = {
                "tag": f"{cnc_tag}_c{int(idx):0{width}d}",
                "goal": job["goal"],
                "r": r, "z": z, "g": g, "n": n,
                "encoder_family": encoder_family,
                "encoder_file": encoder_file,
                "tier_or_options": f"{job['tier_or_options']} [CnC cube {idx}/{len(cubes)}]",
                "options": options,
                "time_limit_sec": cube_tl,
                "cube": cube,
                "cnc_parent": cnc_tag,
                "base_cnf_path": str(base_cnf),
                "base_map_path": str(base_map),
                "base_cnf_sha256": base_sha,
            }
            self.enqueue(cnc_prio, cjob)

    def _update_cnc_progress(self, cnc_parent: str, rec: Dict[str, Any]) -> None:
        cleanup_paths: List[Path] = []
        with self.lock:
            st = self.cnc_state.get(cnc_parent)
            if not st or st["completed"]:
                return
            if rec["result"] == "SAT" and rec.get("sat_verification", {}).get("all_ok"):
                st["sat"] = True
                st["completed"] = True
                ins = st["instance"]
                self.sat_instances.add(ins)
                self.resolved_keys[(*ins, st["encoder_family"])] = "SAT"
                if not st.get("keep_base_on_complete"):
                    cleanup_paths = [st["base_cnf"], st["base_map"]]
            elif rec["result"] == "UNSAT" and rec.get("drat_verified"):
                st["unsat_verified"] += 1
                if st["unsat_verified"] >= st["num_cubes"]:
                    st["completed"] = True
                    ins = st["instance"]
                    self.resolved_keys[(*ins, st["encoder_family"])] = "UNSAT"
                    if not st.get("keep_base_on_complete"):
                        cleanup_paths = [st["base_cnf"], st["base_map"]]
            elif st.get("fail_fast") and not rec.get("superseded"):
                st["completed"] = True
                self.failed_cnc_parents.add(cnc_parent)
                self.log(f"CNC_FAIL_FAST {cnc_parent}: cube {rec['tag']} ended {rec['result']}; skipping remaining cubes")

        if cleanup_paths:
            self.log(f"CNC_COMPLETE {cnc_parent}: all {st['num_cubes']} cubes resolved (sat={st['sat']})")
            for p in cleanup_paths:
                try:
                    p.unlink(missing_ok=True)
                except Exception:
                    pass

    def run_single_job(self, job: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        mode = job.get("mode")
        if mode == "continue_cnc":
            self._run_continue_cnc_setup(job)
            return None
        if mode == "fresh_cnc":
            self._run_fresh_cnc_setup(job)
            return None

        tag = job["tag"]
        goal = job["goal"]
        r, z, g, n = int(job["r"]), int(job["z"]), int(job["g"]), int(job["n"])
        encoder_file = job["encoder_file"]
        encoder_family = job["encoder_family"]
        tier_or_options = job["tier_or_options"]
        options = job.get("options", {})
        tl = int(job.get("time_limit_sec", 1800))
        cube: Optional[List[int]] = job.get("cube")
        cnc_parent: Optional[str] = job.get("cnc_parent")

        if self._is_resolved(r, z, g, n, encoder_family, goal=goal):
            self.log(f"SKIP_RESOLVED {tag} ({r},{z},{g}) n={n} {encoder_family}")
            return None
        if cnc_parent is not None:
            with self.lock:
                if cnc_parent in self.failed_cnc_parents:
                    self.log(f"SKIP_FAILED_CNC {tag} ({cnc_parent})")
                    return None

        work = self.scratch_dir / "work" / tag
        work.mkdir(parents=True, exist_ok=True)
        jlog_dir = self.jobs_dir / tag
        jlog_dir.mkdir(parents=True, exist_ok=True)

        cnf_path = work / "f.cnf"
        map_path = work / "map.json"
        proof_path = work / "proof.drat"
        enc_log = work / "enc.log"
        solver_log = work / "solver.log"
        drat_log = work / "drat.log"

        load_start = read_loadavg()
        self.log(f"START {tag} ({goal}: ({r},{z},{g}) n={n}, {encoder_file}, {tier_or_options}, tl={tl}s, load={load_start})")

        base_cnf_sha: Optional[str] = job.get("base_cnf_sha256")
        try:
            if cube is not None and job.get("base_cnf_path"):
                base_cnf = Path(job["base_cnf_path"])
                base_map = Path(job["base_map_path"])
                if not base_cnf.exists():
                    self.log(f"SKIP_CUBE_NO_BASE {tag} (base CNF absent)")
                    return None
                if not base_cnf_sha:
                    base_cnf_sha = sha256_file(base_cnf)
                lines = base_cnf.read_text(encoding="utf-8").splitlines(keepends=True)
                hi = next(i for i, ln in enumerate(lines) if ln.startswith("p cnf "))
                p = lines[hi].split()
                bv, bc = int(p[2]), int(p[3])
                with cnf_path.open("w", encoding="utf-8") as fout:
                    fout.write(f"p cnf {bv} {bc + len(cube)}\n")
                    fout.writelines(lines[hi + 1:])
                    for lit in cube:
                        fout.write(f"{lit} 0\n")
                map_path = base_map
                nvars, nclauses = bv, bc + len(cube)
                enc_log.write_text(
                    f"cube_of=base.cnf base_sha256={base_cnf_sha} cube={cube} vars={nvars} clauses={nclauses}\n",
                    encoding="utf-8",
                )
            else:
                nvars, nclauses = encode_instance(encoder_file, n, r, z, g, options, cnf_path, map_path, enc_log)
            cnf_sha = sha256_file(cnf_path)
        except Exception as exc:
            self.log(f"ENCODE_ERROR {tag}: {exc}")
            rec = {
                "tag": tag, "goal": goal,
                "instance": {"r": r, "z": z, "g": g, "n": n},
                "encoder_family": encoder_family, "encoder_file": encoder_file,
                "encoder_sha256": self._encoder_sha(encoder_file),
                "tier_or_options": tier_or_options,
                "cnf_sha256": "none", "variables": 0, "clauses": 0,
                "solver_version": self.solver_version,
                "drat_trim_commit": "2e3b2dc0ecf938addbd779d42877b6ed69d9a985",
                "result": "ERROR", "error": sanitize_log_text(str(exc), self.scratch_dir),
                "solver_rc": None, "solve_sec": 0.0, "solver_cpu_sec": None,
                "drat_sec": 0.0, "drat_rc": None,
                "proof_bytes": 0, "proof_sha256": "none",
                "drat_verdict": "none", "drat_verdict_lines": [],
                "drat_formula_matches": False, "drat_proof_bytes_match": False,
                "drat_verified": False,
                "host": "the compute server", "host_load_start": load_start,
                "time_limit_sec": tl,
                "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            }
            self.append_result(rec)
            return rec

        def on_tick(elapsed: float) -> bool:
            if self._is_resolved(r, z, g, n, encoder_family, goal=goal):
                return True
            if cnc_parent is not None:
                with self.lock:
                    if cnc_parent in self.failed_cnc_parents:
                        return True
            return False

        cmd = [str(self.kissat), f"--time={tl}", str(cnf_path), str(proof_path)]
        rc, solve_sec, aborted = self._run_subprocess(cmd, solver_log, timeout=tl + 60, on_tick=on_tick)

        stext_raw = solver_log.read_text(encoding="utf-8", errors="replace") if solver_log.exists() else ""
        solver_cpu_sec = parse_kissat_cpu_sec(stext_raw)

        result = "UNKNOWN"
        proof_bytes = 0
        proof_sha = "none"
        drat_sec = 0.0
        drat_rc: Optional[int] = None
        drat_info: Dict[str, Any] = {
            "drat_verdict": "none",
            "drat_verdict_lines": [],
            "drat_formula_matches": False,
            "drat_proof_bytes_match": False,
            "drat_verified": False,
            "drat_full_cleaned": "",
        }
        sat_cert_rel: Optional[str] = None
        sat_verify: Optional[Dict[str, Any]] = None

        if aborted:
            result = "UNKNOWN"
        elif rc == 10:
            result = "SAT"
            tv = parse_dimacs_model(stext_raw)
            if tv is None:
                result = "ERROR"
            else:
                graph = decode_from_map(map_path, tv, r, z, g)
                cert_name = f"sat_{r}_{z}_{g}_n{n}_{encoder_family}_{tag}.json"
                cert_path = self.certs_dir / cert_name
                cert_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
                sat_cert_rel = f"certs/{cert_name}"
                sat_verify = verify_graph_all_three(cert_path, r, z, g)
                (jlog_dir / "verify.json").write_text(
                    sanitize_log_text(json.dumps(sat_verify, indent=2) + "\n", self.scratch_dir),
                    encoding="utf-8",
                )
                if sat_verify.get("all_ok"):
                    with self.lock:
                        self.sat_instances.add((r, z, g, n))
                        self.resolved_keys[(r, z, g, n, encoder_family)] = "SAT"
        elif rc == 20:
            result = "UNSAT"
            proof_bytes = proof_path.stat().st_size
            proof_sha = sha256_file(proof_path)
            need_big_lock = proof_bytes >= 300_000_000
            if need_big_lock:
                self.log(f"WAIT_BIG_DRAT {tag} ({proof_bytes/1e6:.1f} MB)")
                self.big_drat_sem.acquire()
            try:
                d_cmd = [str(self.drat_trim), str(cnf_path), str(proof_path), "-t", "40000"]
                drat_rc, drat_sec, _ = self._run_subprocess(d_cmd, drat_log, timeout=14400)
            finally:
                if need_big_lock:
                    self.big_drat_sem.release()
            dtext = drat_log.read_text(encoding="utf-8", errors="replace") if drat_log.exists() else ""
            drat_info = check_drat_log(dtext, nvars, nclauses, proof_bytes, drat_rc)
            if drat_info["drat_verified"] and cube is None:
                with self.lock:
                    self.resolved_keys[(r, z, g, n, encoder_family)] = "UNSAT"
        elif rc == 0:
            result = "UNKNOWN"
        else:
            result = "UNKNOWN" if self.stop_event.is_set() else f"UNKNOWN(rc={rc})"

        # Store sanitized logs (full drat.log!)
        if enc_log.exists():
            etext = sanitize_log_text(enc_log.read_text(encoding="utf-8", errors="replace"), self.scratch_dir)
            (jlog_dir / "enc.log").write_text(etext, encoding="utf-8")
        if solver_log.exists():
            stext = sanitize_log_text(stext_raw, self.scratch_dir)
            if len(stext) > 500_000:
                kept = [ln for ln in stext.splitlines() if not ln.startswith("v ")]
                (jlog_dir / "solver.log").write_text("\n".join(kept) + "\n", encoding="utf-8")
            else:
                (jlog_dir / "solver.log").write_text(stext, encoding="utf-8")
        if drat_log.exists():
            dfull = sanitize_log_text(drat_info["drat_full_cleaned"], self.scratch_dir)
            if dfull and not dfull.endswith("\n"):
                dfull += "\n"
            (jlog_dir / "drat.log").write_text(dfull, encoding="utf-8")

        # Delete CNF and proof immediately after checking
        for p in (proof_path, cnf_path):
            try:
                p.unlink(missing_ok=True)
            except Exception:
                pass
        if cube is None:
            try:
                map_path.unlink(missing_ok=True)
            except Exception:
                pass

        rec: Dict[str, Any] = {
            "tag": tag,
            "goal": goal,
            "instance": {"r": r, "z": z, "g": g, "n": n},
            "encoder_family": encoder_family,
            "encoder_file": encoder_file,
            "encoder_sha256": self._encoder_sha(encoder_file),
            "tier_or_options": tier_or_options,
            "cnf_sha256": cnf_sha,
            "variables": nvars,
            "clauses": nclauses,
            "solver_version": self.solver_version,
            "drat_trim_commit": "2e3b2dc0ecf938addbd779d42877b6ed69d9a985",
            "result": result,
            "solver_rc": rc,
            "solve_sec": round(solve_sec, 2),
            "solver_cpu_sec": solver_cpu_sec,
            "drat_sec": round(drat_sec, 2),
            "drat_rc": drat_rc,
            "proof_bytes": proof_bytes,
            "proof_sha256": proof_sha,
            "drat_verdict": drat_info["drat_verdict"],
            "drat_verdict_lines": drat_info["drat_verdict_lines"],
            "drat_formula_matches": drat_info["drat_formula_matches"],
            "drat_proof_bytes_match": drat_info["drat_proof_bytes_match"],
            "drat_verified": drat_info["drat_verified"],
            "host": "the compute server",
            "host_load_start": load_start,
            "time_limit_sec": tl,
            "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        if aborted:
            rec["superseded"] = True
        if cube is not None:
            rec["cube"] = cube
            rec["cnc_parent"] = cnc_parent
            if base_cnf_sha:
                rec["base_cnf_sha256"] = base_cnf_sha
        if sat_cert_rel is not None:
            rec["cert_file"] = sat_cert_rel
            rec["sat_verification"] = sat_verify

        self.append_result(rec)
        self.log(
            f"DONE {tag}: {result} wall={rec['solve_sec']}s cpu={rec['solver_cpu_sec']}s "
            f"drat={rec['drat_sec']}s drat_rc={drat_rc} "
            f"proof={proof_bytes/1e6:.1f}MB verified={rec['drat_verified']}"
            + (" superseded=True" if aborted else "")
            + (f" sat_all_ok={sat_verify['all_ok']}" if sat_verify else "")
        )

        if cnc_parent is not None:
            self._update_cnc_progress(cnc_parent, rec)
        else:
            self._handle_followups(job, rec)
        return rec

    def _handle_followups(self, job: Dict[str, Any], rec: Dict[str, Any]) -> None:
        if self.stop_event.is_set() or rec.get("superseded"):
            return
        if job.get("followup_on_unsat") and rec["result"] == "UNSAT" and rec["drat_verified"]:
            for fjob in job["followup_on_unsat"]:
                fprio = int(fjob.get("priority", 30))
                if self.enqueue(fprio, fjob):
                    self.log(f"ENQUEUE_FOLLOWUP {fjob['tag']} (prio {fprio})")
        if job.get("followup_on_unknown") and rec["result"] == "UNKNOWN":
            for fjob in job["followup_on_unknown"]:
                fprio = int(fjob.get("priority", 30))
                if self.enqueue(fprio, fjob):
                    self.log(f"ENQUEUE_FOLLOWUP_ON_UNKNOWN {fjob['tag']} (prio {fprio})")

    def _is_drain_requested(self) -> bool:
        if self.stop_file is None or not self.stop_file.exists():
            return False
        try:
            content = self.stop_file.read_text(encoding="utf-8").strip().lower()
        except Exception:
            content = ""
        return content in ("drain", "now")

    def worker_loop(self, wid: int) -> None:
        idle_checks = 0
        while not self._check_wall_or_stop():
            if self._is_drain_requested():
                break
            self.load_queue_file()
            try:
                prio, _, job = self.pq.get(timeout=2.0)
            except queue.Empty:
                idle_checks += 1
                if self.stop_file is not None and self.stop_file.exists():
                    break
                if not self.keep_alive and idle_checks >= 5:
                    if self.load_queue_file() == 0 and idle_checks >= 8:
                        break
                continue
            idle_checks = 0
            try:
                self.run_single_job(job)
            except Exception as exc:
                self.log(f"WORKER_{wid}_ERR {job.get('tag')}: {exc}")
            finally:
                self.pq.task_done()

    def run(self) -> None:
        def _sig(signum, frame):
            self.log(f"Received signal {signum}, stopping active subprocesses...")
            self.terminate_all()

        signal.signal(signal.SIGTERM, _sig)
        signal.signal(signal.SIGINT, _sig)

        n_init = self.load_queue_file()
        self.log(
            f"Driver started: workers={self.workers}, initial_jobs={n_init}, "
            f"solver={self.solver_version}, keep_alive={self.keep_alive}, "
            f"max_wall_sec={self.max_wall_sec}, pid={os.getpid()}"
        )
        threads = [
            threading.Thread(target=self.worker_loop, args=(i,), name=f"w{i}", daemon=False)
            for i in range(self.workers)
        ]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.log("Driver finished cleanly.")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kissat", type=Path, required=True)
    ap.add_argument("--drat-trim", type=Path, required=True)
    ap.add_argument("--scratch", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--certs", type=Path, required=True)
    ap.add_argument("--queue", type=Path, required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--stop-file", type=Path, default=None)
    ap.add_argument("--max-wall-sec", type=int, default=23400)
    ap.add_argument("--keep-alive", action="store_true")
    args = ap.parse_args()
    assert 1 <= args.workers <= 4, "Must use at most 4 workers"
    drv = Driver(
        args.kissat, args.drat_trim, args.scratch, args.out, args.certs,
        args.queue, args.workers, stop_file=args.stop_file,
        max_wall_sec=args.max_wall_sec, keep_alive=args.keep_alive,
    )
    drv.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
