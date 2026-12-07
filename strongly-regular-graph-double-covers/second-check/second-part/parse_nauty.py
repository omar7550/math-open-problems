#!/usr/bin/env python3
"""Parse dreadnaut outputs (group orders, orbits, stabiliser orbits) and labelg canonical forms.

Usage: python3 -I parse_nauty.py <out_dir>   (layout: files written by check_covers.py, plus the
dreadnaut outputs in <out_dir>/dreadnaut/ and labelg output in <out_dir>/labelg/all_graphs.canon.g6)
Reads <out_dir>/dreadnaut/*.out, <out_dir>/relations.json, <out_dir>/labelg/all_graphs.names
(or <out_dir>/all_graphs.names), <out_dir>/labelg/all_graphs.canon.g6; writes <out_dir>/nauty_summary.json.
"""
import json
import os
import re
import sys


def parse_orbit_block(text):
    """Parse a dreadnaut 'o' listing into a list of sets."""
    text = re.sub(r'\(\d+\)', '', text)
    orbits = []
    for part in text.split(';'):
        part = part.strip()
        if not part:
            continue
        s = set()
        for tok in part.split():
            if ':' in tok:
                a, b = tok.split(':')
                s.update(range(int(a), int(b) + 1))
            else:
                s.add(int(tok))
        orbits.append(s)
    return orbits


def parse_dre(path):
    txt = open(path).read()
    runs = []
    # each run: summary line then orbit listing until a line starting with '[' or 'dreadnaut' or end
    pattern = re.compile(r'(\d+) orbits?; grpsize=([0-9.e+]+);[^\n]*\n[^\n]*cpu time[^\n]*\n(.*?)(?=\n\[|\ndreadnaut|\Z)', re.S)
    for m in pattern.finditer(txt):
        runs.append({'n_orbits': int(m.group(1)), 'grpsize': m.group(2),
                     'orbits': parse_orbit_block(m.group(3))})
    return runs


def main():
    od = sys.argv[1]
    rel = json.load(open(os.path.join(od, 'relations.json')))
    summary = {}
    ddir = os.path.join(od, 'dreadnaut')
    for fn in sorted(os.listdir(ddir)):
        runs = parse_dre(os.path.join(ddir, fn))
        name = fn.replace('.out', '')
        base = name.replace('.coverfib', '').replace('.cover', '')
        entry = {'aut_order': runs[0]['grpsize'] if runs else None,
                 'n_orbits_all_vertices': runs[0]['n_orbits'] if runs else None,
                 'stab0_order': runs[1]['grpsize'] if len(runs) > 1 else None}
        if base in rel and len(runs) > 1:
            r0 = rel[base]
            ncov = len(r0)
            classes = {}
            for y, h in enumerate(r0):
                classes.setdefault(h, set()).add(y)
            stab_orbits_cover = [o & set(range(ncov)) for o in runs[1]['orbits']]
            stab_orbits_cover = [o for o in stab_orbits_cover if o]
            entry['stab0_orbits_on_cover_vertices'] = len(stab_orbits_cover)
            entry['orbit_sizes'] = sorted(len(o) for o in stab_orbits_cover)
            # does every orbit lie in one relation, and does every relation class equal one orbit?
            entry['orbits_equal_relations'] = (
                sorted(map(sorted, stab_orbits_cover)) == sorted(map(sorted, classes.values())))
            all_orbits_cover = [o & set(range(ncov)) for o in runs[0]['orbits']]
            entry['vertex_transitive_on_cover'] = sum(1 for o in all_orbits_cover if o) == 1
        summary[name] = entry
    # labelg canonical forms
    names_path = os.path.join(od, 'labelg', 'all_graphs.names')
    if not os.path.exists(names_path):
        names_path = os.path.join(od, 'all_graphs.names')
    names = [l.strip() for l in open(names_path)]
    canon = [l.strip() for l in open(os.path.join(od, 'labelg', 'all_graphs.canon.g6'))]
    assert len(names) == len(canon)
    cf = dict(zip(names, canon))
    iso = {}

    def same(a, b):
        return cf[a] == cf[b]
    # identification of supports with the separately written constructions
    pairs = [('cover_36_20_10_12_5_5.support', 'own_NOminus62_complement'),
             ('cover_40_27_18_18_12_6.support', 'own_Q43_complement'),
             ('cover_40_27_18_18_12_6.support', 'own_W3_complement'),
             ('own_Q43_complement', 'own_W3_complement'),
             ('cover_45_32_22_24_13_9.support', 'own_H34_complement'),
             ('cover_56_45_36_36_18_18.support', 'own_Gewirtz_complement'),
             ('cover_56_45_36_36_20_16.support', 'own_Gewirtz_complement'),
             ('cover_64_27_10_12_8_2.support', 'own_VOminus62'),
             ('f3cover_Q43.support', 'own_Q43_complement'),
             # F3 orthogonal cover of Q(4,3) vs the certificate (with S and with -S)
             ('cover_40_27_18_18_12_6.cover', 'f3cover_Q43.cover'),
             ('cover_40_27_18_18_12_6.cover', 'f3cover_Q43.minus_cover'),
             ('cover_40_27_18_18_12_6.coverfib', 'f3cover_Q43.coverfib'),
             # F3 orthogonal cover of Q+(3,3) vs C4 (x) C4
             ('kron_C4C4.cover', 'f3cover_Qplus33.cover'),
             ('kron_C4C4.cover', 'f3cover_Qplus33.minus_cover'),
             ('kron_C4C4.coverfib', 'f3cover_Qplus33.coverfib'),
             # Gewirtz-bar: are the two covers' Gamma-hat graphs related?
             ('cover_56_45_36_36_18_18.cover', 'cover_56_45_36_36_18_18.minus_cover'),
             ('cover_36_20_10_12_5_5.cover', 'cover_36_20_10_12_5_5.minus_cover')]
    for a, b in pairs:
        iso[a + ' ~ ' + b] = same(a, b)
    # ten L2(6)-bar covers: pairwise non-isomorphism of Gamma-hat, and of the schemes
    ten = ['l2_6_%d' % i for i in range(10)]
    distinct_cover = len({cf[t + '.cover'] for t in ten})
    distinct_scheme = len({cf[t + '.coverfib'] for t in ten})
    # identify S with -S: classes of schemes up to swapping R1 and R3
    classes = set()
    for t in ten:
        classes.add(frozenset([cf[t + '.coverfib'], cf[t + '.minus_coverfib']]))
    cross = []
    for i in range(10):
        for j in range(10):
            if i != j and cf['l2_6_%d.minus_cover' % i] == cf['l2_6_%d.cover' % j]:
                cross.append((i, j))
    self_dual = [i for i in range(10) if cf['l2_6_%d.minus_cover' % i] == cf['l2_6_%d.cover' % i]]
    iso['ten_L2_6_distinct_cover_graphs'] = distinct_cover
    iso['ten_L2_6_distinct_scheme_graphs'] = distinct_scheme
    iso['ten_L2_6_classes_up_to_swapping_R1_R3'] = len(classes)
    iso['ten_L2_6_pairs_i_j_with_minus_cover_i_iso_cover_j'] = cross
    iso['ten_L2_6_self_dual_indices'] = self_dual
    out = {'dreadnaut': summary, 'labelg': iso}
    with open(os.path.join(od, 'nauty_summary.json'), 'w') as f:
        json.dump(out, f, indent=1)
    for k, v in summary.items():
        print(k, v)
    for k, v in iso.items():
        print(k, v)


if __name__ == '__main__':
    main()
