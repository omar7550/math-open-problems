#!/usr/bin/env python3
"""Parse Tables 3-10 of arXiv:2610.14110v1 LaTeX source and build the complete
inventory of all computational entries carrying a '+' sign (lower bound only, or
cages found without exhausting the order).
"""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple


def moore_bound(r: int, g: int) -> int:
    assert g >= 3 and g % 2 == 1
    d = (g - 1) // 2
    if d == 0:
        return 1
    total = 1 + r
    cur = r
    for _ in range(1, d):
        cur *= r - 1
        total += cur
    return total


def extended_bound(r: int, z: int, g: int) -> int:
    total = 2 * z
    for i in range(1, g - 1):
        gamma = min(2 * i + 1, 2 * g - 2 * i - 1)
        total += moore_bound(r, gamma)
    return total


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            return False
    return True


def is_prime_power(n: int) -> bool:
    if n < 2:
        return False
    for p in range(2, int(n**0.5) + 1):
        if n % p == 0:
            while n % p == 0:
                n //= p
            return n == 1
    return True


# Standard undirected cage orders n(r, 0, g) for [adg3]: n <= g * n(r, 0, g).
UNDIR_CAGES: Dict[Tuple[int, int], int] = {
    (2, 3): 3, (2, 4): 4, (2, 5): 5, (2, 6): 6, (2, 7): 7, (2, 8): 8, (2, 9): 9, (2, 10): 10,
    (3, 3): 4, (3, 4): 6, (3, 5): 10, (3, 6): 14, (3, 7): 24, (3, 8): 30, (3, 9): 58, (3, 10): 70,
    (4, 3): 5, (4, 4): 8, (4, 5): 19, (4, 6): 26, (4, 7): 67, (4, 8): 80,
    (5, 3): 6, (5, 4): 10, (5, 5): 30, (5, 6): 42,
    (6, 3): 7, (6, 4): 12, (6, 5): 40, (6, 6): 62,
    (7, 3): 8, (7, 4): 14, (7, 5): 50, (7, 6): 90,
}


def best_printed_ub(r: int, z: int, g: int) -> Tuple[Optional[int], str]:
    """Compute best upper bound found in the sources searched as of 2026-11-30:
    Tables 1 & 2 of arXiv:2610.14110v1, G. Exoo (Discrete Math. Theor. Comput. Sci.
    25:2 (2023), doi:10.46298/dmtcs.11057, arXiv:2207.05904, Thm 5/6/7 in both
    parities), G. Araujo-Pardo, C. De la Cruz, D. Gonzalez-Moreno (Discrete Math.
    345(5) (2022) 112792, arXiv:2009.13709), T. B. Jajcayova and R. Jajcay (Art
    Discrete Appl. Math. 8(3) (2025) #P3.03, doi:10.26493/2590-9770.1758.c16),
    T. B. Jajcayova, R. Jajcay, G. Kiss, I. Porupsanszki (Ann. Comb. 30 (2026),
    no. 3, 797-815, online 3 November 2025, doi:10.1007/s00026-025-00788-5,
    Section 2 / Corollary 2.2), arXiv:1702.07255, arXiv:2401.14768,
    arXiv:2503.17152, and arXiv:2506.20003. Bounds stated without proof in print
    are explicitly marked as such."""
    cands: List[Tuple[int, str]] = []

    if g == 3:
        cands.append((r + 2 * z + 1, "Thm 5.1 [dp4]"))
    if g == 4:
        cands.append((2 * r + 4 * z, "Thm 2.2 [jj1]"))
        if r == 1:
            if z % 2 == 1:
                cands.append((3 * (z + 1), "[ahm6]/Thm 4.2"))
            else:
                cands.append((3 * z + 2, "[ahm7]/Thm 4.2"))
    if r == 1 and g >= 3:
        ub = z * (g - 1) + 2 if z % 2 == 0 else (z + 1) * (g - 1)
        cands.append((ub, "Thm 4.2 [dp2/dp3]"))
    if r == 2 and z <= g:
        cands.append((g * g, "Exoo Thm 5 [e3]"))
    if r == 2 and g % 2 == 0 and z <= g // 2:
        cands.append((g * g - g, "Exoo Thm 6 even [e4]"))
    if r == 2 and g % 2 == 1 and g >= 5 and z <= (g + 1) // 2:
        cands.append((g * g - 1, "Exoo Thm 6 odd (arXiv:2207.05904, stated without proof; proved UB g^2 [e3])"))
    if r == 2 and z == 2:
        cands.append((math.ceil(g / 2) * math.floor(3 * g / 2), "Exoo Thm 7 [e5]"))
    if (r, g) in UNDIR_CAGES and r >= 2 and 1 <= z <= UNDIR_CAGES[(r, g)]:
        cands.append((g * UNDIR_CAGES[(r, g)], "[adg3] arXiv:2009.13709"))
    # Jajcayova-Jajcay-Kiss-Porupsanszki, Ann. Comb. 30 (2026), no. 3, 797-815
    # (online 3 November 2025), doi:10.1007/s00026-025-00788-5, Section 2 and
    # Corollary 2.2: n(r, z; g) <= g * m for any (r, g)-graph (girth exactly g)
    # of order m >= z.
    if r == 2 and g >= 4 and z > g:
        m = max(z, 2 * g)  # smallest 2-regular graph of girth exactly g with order >= z
        tag = "JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)" if m == z else "JJKP25 Sec. 2 (Ann. Comb. 30, 2026)"
        cands.append((g * m, tag))
    if (r, g) == (3, 4) and z >= 7:
        m = max(6, z + (z % 2))  # cubic girth-4 graph of even order m >= z (Q_3 at 8, order 10)
        tag = "JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)" if m == z else "JJKP25 Sec. 2 (Ann. Comb. 30, 2026)"
        cands.append((4 * m, tag))
    if (r, g) == (4, 4) and z >= 9:
        m = max(10, z)  # no 4-regular triangle-free graph on 9 vertices; K_{5,5}-M on 10
        tag = "JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)" if m == z else "JJKP25 Sec. 2 (Ann. Comb. 30, 2026)"
        cands.append((4 * m, tag))
    if g == 5 and z != 2:
        for p in range(4 * z + 1, 5 * z + 1):
            if is_prime(p) and r <= p:
                cands.append((2 * p * r, f"[adg2] p={p}"))
    if g == 5 and is_prime_power(r) and 2 <= r - 4 * z <= 6:
        cands.append((2 * r * r - 2, "[am1] arXiv:2503.17152"))
    if g == 5 and r == 5 and z == 1:
        cands.append((50, "[jjkp2]"))
    if g == 6:
        q = r + 2 * z - 1
        if q >= 2 * z + 4 and is_prime_power(q):
            cands.append((2 * (q * q + q + 1), f"[jj4] q={q}"))
        if is_prime_power(r) and z == r // 4:
            cands.append((4 * r * r - 4, "[am2] arXiv:2506.20003"))
    if g == 8:
        q = r + 2 * z - 1
        if q >= 2 * z + 6 and is_prime_power(q):
            cands.append((2 * (q**3 + q**2 + q + 1), f"[jj5] q={q}"))

    # Specific Exoo [15] / paper entries in Table 1 & 2:
    special = {
        (4, 1, 5): (34, "[e10]"),
        (5, 1, 5): (50, "[e11]"),
        (4, 1, 6): (48, "[e12]/[dp10]"),
        (5, 1, 6): (72, "[e13]"),
        (3, 1, 7): (60, "[e14]"),
        (3, 1, 8): (76, "[e15]/[dp13]"),
    }
    if (r, z, g) in special:
        cands.append(special[(r, z, g)])

    if not cands:
        return None, "none in Tables 1-2"
    cands.sort(key=lambda x: x[0])
    return cands[0]


def parse_tables(tex_path: Path) -> List[Dict[str, object]]:
    text = tex_path.read_text(encoding="utf-8")
    # Remove commented lines.
    lines = [ln for ln in text.splitlines() if not ln.lstrip().startswith("%")]
    clean = "\n".join(lines)

    # Extract each table by captionof or caption $n(r,z,g)$.
    pat = re.compile(
        r"\\begin\{tabular\}(?:(?!\\begin\{tabular\}).)*?\\end\{tabular\}\s*\\caption(?:of\{table\})?\{\$n\(r,z,(\d+)\)\$\.\}",
        re.DOTALL,
    )
    entries: List[Dict[str, object]] = []
    cell_pat = re.compile(r"\\(cell(?:sh)?(?:bb|b)?)\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}")

    for m in pat.finditer(clean):
        g = int(m.group(1))
        body = m.group(0)
        # Parse header z values.
        z_vals: List[int] = []
        rows_raw = re.split(r"\\\\\s*\\hline(?:\\hline)?", body)
        for row in rows_raw:
            if "backslash z" in row:
                parts = row.split("&")[1:]
                z_vals = [int(re.findall(r"\d+", p)[0]) for p in parts if re.findall(r"\d+", p)]
                continue
            cells = list(cell_pat.finditer(row))
            if not cells:
                continue
            # Row starts with r value before first '&'.
            first_part = row.split("&")[0]
            nums = re.findall(r"\d+", first_part)
            if not nums:
                continue
            r = int(nums[-1])
            assert len(cells) == len(z_vals), f"g={g}, r={r}: {len(cells)} != {len(z_vals)}"
            for z, cm in zip(z_vals, cells):
                macro, val_s, exc_s, sup_s = cm.groups()
                val = int(val_s)
                exc = int(exc_s) if exc_s.strip() else 0
                has_plus = ("+" in sup_s) or ("\\smp" in sup_s)
                if not has_plus:
                    continue
                is_bold = macro in ("cellb", "cellbb", "cellshb", "cellshbb")
                is_shaded = "sh" in macro
                is_lb_only = sup_s.strip() == "+"
                eb = extended_bound(r, z, g)
                assert val - eb == exc, f"EB mismatch for ({r},{z},{g}): {val}-{eb}!={exc}"
                ub, ub_src = best_printed_ub(r, z, g)

                # Check theoretical exactness already implied by paper's theorems.
                thm_note = ""
                order_open = True
                if g == 3:
                    order_open = False
                    thm_note = "Order exact by Thm 5.1; count >= 20"
                elif is_bold:
                    order_open = False
                    thm_note = "Order exact (bold in paper); count not exhausted" if not is_lb_only else "Order exact (bold: LB matches printed UB)"
                elif g == 4 and is_shaded:
                    order_open = False
                    thm_note = f"Order exact = {2*r+4*z} by Thm 6.3 (shaded)"
                elif g == 4 and r <= 2 * z - 2 and (r, z) != (1, 2):
                    lb_thm = 3 * r + 2 * z + 2
                    if r % 2 == 1 and lb_thm % 2 == 1:
                        lb_thm += 1
                    if ub is not None and lb_thm == ub:
                        order_open = False
                        thm_note = f"Order exact = {ub} by Thm 6.3 + handshaking (odd r) + Thm 2.2"
                    elif lb_thm > val:
                        thm_note = f"Thm 6.3 (+parity) improves LB {val} -> {lb_thm}"
                elif ub is not None and val == ub:
                    order_open = False
                    thm_note = f"Paper LB {val} already equals printed UB {ub} ({ub_src})"

                entries.append(
                    {
                        "table": g,
                        "r": r,
                        "z": z,
                        "g": g,
                        "paper_n": val,
                        "paper_excess": exc,
                        "paper_sup": sup_s.replace("\\smp", "+"),
                        "bold": is_bold,
                        "shaded": is_shaded,
                        "lb_only": is_lb_only,
                        "eb": eb,
                        "ub": ub,
                        "ub_src": ub_src,
                        "order_open": order_open,
                        "thm_note": thm_note,
                    }
                )
    return entries


def main() -> int:
    tex = Path(sys.argv[1])
    out = Path(sys.argv[2])
    entries = parse_tables(tex)
    out.write_text(json.dumps(entries, indent=2) + "\n", encoding="utf-8")
    open_orders = [e for e in entries if e["order_open"]]
    non_g3 = [e for e in entries if e["g"] >= 4]
    print(f"Total '+' entries (Tables 3-10): {len(entries)}")
    print(f"Total '+' entries (Tables 4-10, g>=4): {len(non_g3)}")
    print(f"Truly open orders (not exact by Thm 5.1/6.3/bold/LB=UB): {len(open_orders)}")
    by_g: Dict[int, int] = {}
    for e in open_orders:
        by_g[e["g"]] = by_g.get(e["g"], 0) + 1
    print("Open orders by girth:", sorted(by_g.items()))
    print("\n=== Top 30 cheapest open-order entries (by paper_n, then gap) ===")
    open_orders.sort(key=lambda e: (e["g"] >= 7, e["paper_n"], (e["ub"] or 999) - e["paper_n"], e["g"]))
    for e in open_orders[:35]:
        gap = (e["ub"] - e["paper_n"]) if e["ub"] is not None else None
        print(
            f"g={e['g']} ({e['r']},{e['z']},{e['g']}): paper={e['paper_n']}_{e['paper_excess']}^{e['paper_sup']} "
            f"EB={e['eb']} UB={e['ub']} ({e['ub_src']}) gap={gap} {e['thm_note']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
