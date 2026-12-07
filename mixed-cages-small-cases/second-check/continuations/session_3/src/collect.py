#!/usr/bin/env python3
"""
collect.py SCRATCH_THIS_HOST SCRATCH_COPY_OF_SECOND_MACHINE AUDIT_DIR [FILE_WITH_MACHINE_NAMES]

Copies the results of the two scratch directories into audit/out (the second machine's scratch
"out" directory is first copied next to this host's by the caller).  Every text file is passed
through a filter that removes home paths, scratch paths and machine names (replay.py has done so
already for the solver and checker logs; this is a second pass).  Solver logs are stored as an
excerpt (banner, parsing, result, statistics and resources; the progress table is dropped); the
checker logs are stored in full.
"""
import json, os, re, shutil, socket, sys

S1, S2, A = sys.argv[1], sys.argv[2], sys.argv[3]
OUT = os.path.join(A, "out")
NAMES = []                    # machine names to remove: one per line in the file given as 4th argument
if len(sys.argv) > 4 and os.path.exists(sys.argv[4]):
    NAMES = [l.strip() for l in open(sys.argv[4]) if len(l.strip()) >= 5]


def clean(text, label):
    text = re.sub(r"/(?:home|Users)/[A-Za-z0-9_.-]+/\.cache/mc3-audit-scratch", "<scratch>", text)
    text = re.sub(r"/(?:home|Users)/[A-Za-z0-9_.-]+", "<home>", text)
    text = re.sub(r"/opt/homebrew/Cellar/[^ ]*", "<python>", text)
    for n in sorted(set(NAMES + [socket.gethostname(), socket.gethostname().split(".")[0]]), key=len, reverse=True):
        if len(n) >= 5:
            text = re.sub(r"(?<![A-Za-z0-9])" + re.escape(n) + r"(?![A-Za-z0-9])", label, text, flags=re.I)
    return text


def excerpt_solver(text):
    lines = text.split("\n")
    keep = []
    in_solving = False
    for l in lines:
        if l.startswith("c ---- [ solving ]"):
            in_solving = True
            keep.append(l)
            keep.append("c   (progress table of the solver omitted in this stored excerpt)")
            continue
        if in_solving and l.startswith("c ---- [") and "solving" not in l:
            in_solving = False
        if in_solving and not l.startswith("s "):
            continue
        keep.append(l)
    return "\n".join(keep)


def put(src, dst, label, solver=False):
    if not os.path.exists(src):
        return False
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    t = open(src, "rb").read().decode("utf-8", "replace")
    if solver:
        t = excerpt_solver(t)
    open(dst, "w").write(clean(t, label))
    return True


def copy_logs(scr, sub, label, kind):
    d = os.path.join(scr, "out", kind)
    n = 0
    if not os.path.isdir(d):
        return 0
    for tag in sorted(os.listdir(d)):
        for fn in ("enc.log", "solver.log", "drat.log"):
            if put(os.path.join(d, tag, fn), os.path.join(OUT, kind, sub, tag, fn), label, solver=(fn == "solver.log")):
                n += 1
    return n


n1 = copy_logs(S1, "this_host", "this host", "replay_logs")
n2 = copy_logs(S2, "the_second_machine", "the second machine", "replay_logs")
n3 = copy_logs(S2, "the_second_machine", "the second machine", "extra_logs")
n4 = copy_logs(S1, "this_host", "this host", "extra_logs")
put(os.path.join(S1, "out", "replay.jsonl"), os.path.join(OUT, "replay_this_host.jsonl"), "this host")
put(os.path.join(S2, "out", "replay.jsonl"), os.path.join(OUT, "replay_second_machine.jsonl"), "the second machine")
ex = ""
for scr, label in ((S2, "the second machine"), (S1, "this host")):
    p = os.path.join(scr, "out", "extra.jsonl")
    if os.path.exists(p):
        ex += clean(open(p).read(), label)
open(os.path.join(OUT, "extra.jsonl"), "w").write(ex)
mut = ""
for scr, fn, label in ((S1, "p2_enum_mutants.jsonl", "this host"), (S2, "p2_enum_mutants_b.jsonl", "the second machine")):
    pth = os.path.join(scr, "out", fn)
    if os.path.exists(pth):
        mut += clean(open(pth).read(), label)
open(os.path.join(OUT, "p2_enum_mutants.jsonl"), "w").write(mut)
put(os.path.join(S2, "out", "p2_accept_mutant.jsonl"), os.path.join(OUT, "p2_accept_mutant.jsonl"), "the second machine")
for fn in ("p2_accept.jsonl", "accept_plus.jsonl",
           "accept_primary_at_claimed_orders.jsonl", "p2_core.json", "p2_girth_semantics.json", "p2_girth_semantics.log",
           "regen_cnf.jsonl"):
    put(os.path.join(S1, "out", fn), os.path.join(OUT, fn), "this host")
put(os.path.join(S2, "out", "p2_accept_big.jsonl"), os.path.join(OUT, "p2_accept_big.jsonl"), "the second machine")
crs = ""
for fn in ("p2_cross.jsonl", "p2_cross_b.jsonl", "p2_cross_c.jsonl"):
    pth = os.path.join(S2, "out", fn)
    if os.path.exists(pth):
        crs += clean(open(pth).read(), "the second machine")
open(os.path.join(OUT, "p2_cross.jsonl"), "w").write(crs)
put(os.path.join(S2, "out", "converse_check.json"), os.path.join(OUT, "converse_check.json"), "the second machine")
# model-set comparison: this host's cases and the two batches run on the second machine; when a
# parameter set was run more than once (a higher cap, or a batch that was stopped and started
# again), the run with the most finished rows is kept
cases = {}
order = []
for scr, fn, host in ((S1, "p2_enum.jsonl", "this host"), (S2, "p2_enum_b.jsonl", "the second machine"), (S2, "p2_enum_c.jsonl", "the second machine")):
    pth = os.path.join(scr, "out", fn)
    if not os.path.exists(pth):
        continue
    for line in open(pth):
        if not line.strip():
            continue
        d = json.loads(line)
        d["host"] = host
        k = tuple(d["params"])
        fin = sum(1 for x in d["rows"] if x.get("ref_status") == "exhausted" or x.get("status") == "exhausted")
        if k not in cases:
            order.append(k)
        if k not in cases or fin > cases[k][0]:
            cases[k] = (fin, d)
order.sort(key=lambda k: (k[2], k[0], k[1], k[3]))
with open(os.path.join(OUT, "p2_enum.jsonl"), "w") as f:
    for k in order:
        f.write(json.dumps(cases[k][1]) + "\n")
for scr in (S1, S2):
    d = os.path.join(scr, "out", "built_graphs")
    if os.path.isdir(d):
        os.makedirs(os.path.join(OUT, "built_graphs"), exist_ok=True)
        for fn in sorted(os.listdir(d)):
            shutil.copyfile(os.path.join(d, fn), os.path.join(OUT, "built_graphs", fn))
# lanes: process numbers and lane logs of both machines
txt = []
for scr, label in ((S1, "this host"), (S2, "the second machine")):
    txt.append("==== %s: process numbers recorded at launch and at each stop (out/pids.txt)" % label)
    p = os.path.join(scr, "out", "pids.txt")
    txt.append(clean(open(p).read(), label) if os.path.exists(p) else "(none)")
    for fn in sorted(os.listdir(os.path.join(scr, "out"))):
        if re.match(r"(lane_.*|lane\d.*|xlane_.*)\.log$", fn):
            txt.append("---- %s: %s" % (label, fn))
            txt.append(clean(open(os.path.join(scr, "out", fn)).read(), label))
open(os.path.join(OUT, "lanes.txt"), "w").write("\n".join(txt) + "\n")
print("logs copied: replay this host %d, replay second machine %d, extra %d + %d" % (n1, n2, n3, n4))
