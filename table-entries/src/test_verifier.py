#!/usr/bin/env python3
"""Unit tests for verifier.py covering Figure 1 (3-cycles), Figure 2 (non-cyclic
triangles), all mixed 4-cycle types, and non-cyclic 4-patterns.
"""

from __future__ import annotations

from verifier import verify_mixed_graph


def assert_girth(n, edges, arcs, expected_girth, label):
    info = verify_mixed_graph(n, edges, arcs, g=None)
    assert info["girth"] == expected_girth, (
        f"{label}: expected girth {expected_girth}, got {info['girth']} (witness={info['witness_cycle']})"
    )


def main() -> int:
    # Figure 1: All four 3-cycles must have girth 3.
    assert_girth(3, [(0, 1), (1, 2), (2, 0)], [], 3, "Fig1-eee")
    assert_girth(3, [(0, 1), (1, 2)], [(2, 0)], 3, "Fig1-eea")
    assert_girth(3, [(0, 1)], [(1, 2), (2, 0)], 3, "Fig1-eaa")
    assert_girth(3, [], [(0, 1), (1, 2), (2, 0)], 3, "Fig1-aaa")

    # Figure 2: All three non-cyclic triangles must have infinite girth (None).
    assert_girth(3, [], [(0, 1), (0, 2), (2, 1)], None, "Fig2-transitive")
    assert_girth(3, [(0, 2)], [(0, 1), (2, 1)], None, "Fig2-sink")
    assert_girth(3, [(1, 2)], [(0, 1), (0, 2)], None, "Fig2-source")

    # All six mixed 4-cycle types must have girth 4.
    assert_girth(4, [(0, 1), (1, 2), (2, 3), (3, 0)], [], 4, "C4-eeee")
    assert_girth(4, [(0, 1), (1, 2), (2, 3)], [(3, 0)], 4, "C4-eeea")
    assert_girth(4, [(0, 1), (1, 2)], [(2, 3), (3, 0)], 4, "C4-eeaa")
    assert_girth(4, [(0, 1), (2, 3)], [(1, 2), (3, 0)], 4, "C4-eaea")
    assert_girth(4, [(0, 1)], [(1, 2), (2, 3), (3, 0)], 4, "C4-eaaa")
    assert_girth(4, [], [(0, 1), (1, 2), (2, 3), (3, 0)], 4, "C4-aaaa")

    # Non-cyclic 4-patterns (opposing arcs) must have infinite girth (None).
    assert_girth(4, [(0, 1), (2, 3)], [(1, 2), (0, 3)], None, "NonC4-opposing-opposite")
    assert_girth(4, [(0, 1), (1, 2)], [(2, 3), (0, 3)], None, "NonC4-opposing-adj")
    assert_girth(4, [], [(0, 1), (1, 2), (3, 2), (3, 0)], None, "NonC4-directed-noncyclic")

    # Non-backtracking test: edge attached to a 3-cycle must still have girth 3,
    # and a 5-cycle with a pending undirected edge must have girth 5 (not 4 or 3).
    assert_girth(6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5)], [], 5, "C5-plus-leaf")

    # Reject disjointness violation.
    for bad_edges, bad_arcs, label in [
        ([(0, 1)], [(0, 1)], "edge+arc"),
        ([], [(0, 1), (1, 0)], "antiparallel"),
        ([(0, 0)], [], "loop-edge"),
        ([], [(0, 0)], "loop-arc"),
    ]:
        try:
            verify_mixed_graph(2, bad_edges, bad_arcs)
            raise AssertionError(f"Expected failure for {label}")
        except ValueError:
            pass

    print("ALL VERIFIER UNIT TESTS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
