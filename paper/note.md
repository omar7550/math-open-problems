# Mixed Cages: Small Cases $(1,6,5)$, $(2,3,6)$, and $(2,3,5)$

## 1. Summary

- **Lower bounds established by computer, with `drat-trim`-verified refutations that depend on the encoder, reproduced with a separately written encoder (Section 11), and with verified witnesses:**
  - **$n(1,6,5) = 26$** (matching Conjecture 2 of C. M. De la Cruz and M. Á. Pizaña, arXiv:2610.14110v1): the upper bound 26 is published (Theorem 4.2 of arXiv:2610.14110v1, $M(6,5)$, verified in `certs/mixed_1_6_5_n26.json`). The lower bound is a computer result of this work: UNSAT at $n = 18, 20, 22, 24, 25$ (three `drat-trim`-verified option sets of the encoder at $n = 24$, one of them with the other root tree `vertex_star`, and reproduced at $n = 24$ by the separately written encoder `second-check/src/mc_encoder.py`), with odd orders excluded by handshaking ($r = 1$).
  - **$n(2,3,6) = 30$**: the upper bound 30 is published (G. Exoo, *On mixed cages*, arXiv:2207.05904, *Discrete Math. Theor. Comput. Sci.* **25:2** (2023) #14, Theorem 6, even case), and an explicit $(2,3,6)$-mixed graph on 30 vertices is also verified in `certs/mixed_2_3_6_n30.json`. The lower bound is a computer result of this work: UNSAT with `drat-trim`-verified proofs for every $n \in \{22, \dots, 29\}$ (two option sets of the encoder at $n = 27, 28$ and three at $n = 29$), reproduced at $n = 27, 28, 29$ by the separately written encoder `second-check/src/mc_encoder.py`.
  - No earlier statement of these two lower bounds was found in the sources searched, as of 2026-11-30. They depend on the correctness of the encoders; no proof readable by a person exists.
- **Explicit $(2,3,5)$-mixed graphs on 24 vertices and $n(2,3,5) = 24$:**
  - SAT solvers (CaDiCaL 3.1.0 and Kissat 4.0.4) found multiple pairwise non-isomorphic $(2,3,5)$-mixed graphs on 24 vertices (24 graphs in `certs/mixed_2_3_5_n24_found24.json`; not claimed to be all), all verified directly from the definition by two separately written verifiers (`src/verifier.py` and `src/verify_witness_bruteforce.py`) and by `second-check/src/mc_graph.py`.
  - Structural inspection of the SAT witnesses yielded an elementary, self-contained circulant construction $\vec{C}_{24}(\pm 4; 1, 9, 17)$ on $\mathbb{Z}_{24}$ (`certs/mixed_2_3_5_n24_circulant.json`), which is vertex-transitive with $|\mathrm{Aut}| = 10{,}368$ and has a four-line direct proof of exact girth $5$.
  - Together with `drat-trim`-verified UNSAT refutations of $(2,3,5)$ for every $n \in \{17, \dots, 23\}$ (at $n = 23$ with three option sets of the one encoder) plus the extended bound $\mathrm{EB}(2,3,5) = 17$, this gives **$n(2,3,5) = 24$**. Two parts of this statement are published prior work, not results of this work: the lower bound 24 is the published exhaustive search of De la Cruz and Pizaña (reproduced here with DRAT proofs), and the upper bound 24 was already stated in Exoo's Theorem 6 (order $g^2 - 1$ for $r = 2$, $g$ odd), whose printed proof treats even $g$ only, while the table paper prints the entry as an open range. What this work adds is the explicit verified graph $\vec{C}_{24}(\pm 4; 1, 9, 17)$ with a short proof of girth 5 and 23 further pairwise non-isomorphic graphs (Section 10); whether the circulant is the graph Exoo had in mind is not known.
- **25-vertex upper-bound graph:** An explicit $(2,3,5)$-mixed graph on 25 vertices ($\mathbb{Z}_5 \times \mathbb{Z}_5$ with $C_5$ fibers and 3 forward shift arcs) is constructed and verified in `certs/mixed_2_3_5_n25.json`.
- **Controls (all 4 matched exactly):** $n(2,1,5) = 13$ (1 cage), $n(2,2,5) = 19$ (1 cage), $n(3,1,5) = 24$ (exact 23 cages), and $(2,4,5)$ UNSAT at $n = 24$ with four option sets of the encoder (all DRAT-verified). The cage counts (1, 1 and 23) are exhaustions by a solver after blocking, without a proof object.

---

## 2. Definitions, Extended Bound, and Table Reference Data

All definitions and baseline entries are verified directly against C. M. De la Cruz and M. Á. Pizaña, *New mixed cages, bounds and computational results*, arXiv:2610.14110v1 (9 Oct 2026), PDF and LaTeX source on arXiv.

### 2.1 Exact Definitions (Section 2)

- **Mixed graph:** A mixed graph $G = (V, E, A)$ has undirected edges $x - y$ and directed arcs $x \to y$ (written also $y \leftarrow x$), with no loops and at most one edge or arc between any two distinct vertices (forbidding parallel edges, parallel arcs, antiparallel arcs, and edge+arc on the same pair).
- **Disjoint condition:** For each $x \in V$, let $N(x) = \{y : x - y\}$, $N^+(x) = \{y : x \to y\}$, and $N^-(x) = \{y : x \leftarrow y\}$. Then $N(x)$, $N^+(x)$, and $N^-(x)$ are pairwise disjoint (and exclude $x$).
- **Regularity:** $G$ is **$(r, z)$-regular** (or *totally regular*) if $|N(x)| = r$, $|N^+(x)| = z$, and $|N^-(x)| = z$ for all $x \in V$. (Dropping the in-degree condition yields $(r,z)$-semiregular mixed graphs.)
- **Cycles and girth:** A **$t$-cycle** ($t \ge 3$) is a sequence $(x_0, x_1, \dots, x_t)$ with $x_0 = x_t$, $x_0, \dots, x_{t-1}$ pairwise distinct, and for each $i \in \{0, \dots, t-1\}$ either $x_i - x_{i+1}$ or $x_i \to x_{i+1}$. Undirected edges may be traversed in either direction; directed arcs only along their orientation. The **girth** $g(G)$ is the minimum length of a cycle in $G$.
- **Cycles excluded for $g = 5$:** Defining the oriented step relation $u \leadsto v \iff (u - v \text{ or } u \to v)$, a $t$-cycle is precisely a sequence of $t \ge 3$ pairwise distinct vertices with $x_0 \leadsto x_1 \leadsto \dots \leadsto x_{t-1} \leadsto x_0$.
  - **Excluded 3-cycles (Figure 1 of arXiv:2610.14110v1, 4 mixed types):**
    1. `e-e-e` (three edges),
    2. `a-e-e` (one arc, two edges),
    3. `a-a-e` (two consistently oriented arcs, one edge),
    4. `a-a-a` (directed 3-cycle).
  - **Permitted non-cyclic triangles (Figure 2, infinite girth):**
    1. Transitive triple ($x \to y$, $x \to z$, $z \to y$),
    2. Sink triangle ($x - z$, $x \to y$, $z \to y$),
    3. Source triangle ($y - z$, $x \to y$, $x \to z$).
  - **Excluded 4-cycles (6 mixed types up to cyclic shift, all arcs oriented consistently around the cycle):** `eeee`, `aeee`, `aaee`, `aeae`, `aaae`, `aaaa`. Patterns with opposing arcs (e.g., $x_0 \to x_1 - x_2 \leftarrow x_3 - x_0$) are not cycles and are permitted.
- **Mixed cages:** An $(r,z,g)$-mixed graph is an $(r,z)$-regular mixed graph of girth $g$. Its minimum order is $n(r,z,g)$, and any realizing graph of order $n(r,z,g)$ is an $(r,z,g)$-mixed cage.

### 2.2 Extended Bound $\mathrm{EB}(r,z,g)$ and Tree (Section 3, Theorem 3.1)

Let $\mathrm{MB}(r, g')$ be the Moore bound for odd $g' = 2d+1$: $\mathrm{MB}(r, 3) = 1+r$ and $\mathrm{MB}(r, 5) = 1+r+r(r-1) = 1+r^2$ (valid for all $r \ge 1$). With $\gamma(i) = \min(2i+1, 2g - 2i - 1)$ for $i = 1, \dots, g-2$:
$$\mathrm{EB}(r,z,g) = 2z + \sum_{i=1}^{g-2} \mathrm{MB}(r, \gamma(i)) = \mathrm{AHM}(r, 1, g) + 2z - 2.$$
Every $(r,z,g)$-mixed graph contains the **EB tree** $T(r,z,g)$ as a subgraph on $\mathrm{EB}(r,z,g)$ pairwise distinct vertices:
- A directed spine $s_1 \to s_2 \to \dots \to s_{g-2}$ of $g - 2$ internal vertices;
- $z$ in-neighbors $A = \{a_1, \dots, a_z\}$ with $a_j \to s_1$;
- $z$ out-neighbors $B = \{b_1, \dots, b_z\}$ with $s_{g-2} \to b_j$;
- At each spine vertex $s_i$, an undirected Moore tree $M_i$ of depth $d_i = \min(i, g-1-i)$ (degree $r$ at $s_i$ and $r-1$ downward at non-root internal nodes).

For $g = 5$, $\gamma = (3, 5, 3)$, $d = (1, 2, 1)$, and $\mathrm{EB}(r,z,5) = 2z + r^2 + 2r + 3$. For $g = 6$, $\gamma = (3, 5, 5, 3)$, $d = (1, 2, 2, 1)$, and $\mathrm{EB}(2,3,6) = 6 + 3 + 5 + 5 + 3 = 22$.

### 2.3 Paper Table Entries Used (Tables 1, 2, 5, 6 and Section 7)

| Parameters $(r,z,g)$ | $\mathrm{EB}(r,z,g)$ | Paper Table Entry | Known Upper Bound in Paper | Paper Status |
|---|---|---|---|---|
| $(2,1,5)$ | $13$ | $13^1$ (Table 5) | $13$ (`[ahm4]`) | Exact $n=13$, unique cage |
| $(2,2,5)$ | $15$ | $19_4^1$ (Table 5) | $19$ (`[e6]`) | Exact $n=19$, unique cage |
| $(3,1,5)$ | $20$ | $24_4^{23}$ (Table 5) | $24$ (`[e7]`) | Exact $n=24$, 23 cages |
| $(2,4,5)$ | $19$ | $\mathbf{25}_6^+$ (Table 5) | $25$ (`[adg3]`, `[e3]`) | Exact $n=25$ (exhausted $\le 24$) |
| $(2,3,5)$ | $17$ | $24_7^+$ (Table 5) | $25$ (`[adg3]`, `[e3]`) | Open: $n \in \{24, 25\}$ (exhausted $\le 23$) |
| $(1,6,5)$ | $18$ | $24_6^+$ (Table 5) | $26$ (Thm 4.2, $M(6,5)$) | Open: $n \in \{24, 26\}$ (Conj. 2: $26$) |
| $(2,3,6)$ | $22$ | $27_5^+$ (Table 6) | $30$ (`[e4]`: $g^2 - g$) | Open: $n \in \{27, 28, 29, 30\}$ (exhausted $\le 26$) |

### 2.4 Authors' Computational Method and Symmetry Reductions (Section 7)

De la Cruz and Pizaña ran exhaustive backtracking searches with symmetry reductions in GAP 4.14.0 using YAGS 0.0.6 and `nauty` (adapting their "choosing with symmetries" framework from ref. [13]) on a single core of an Intel Core i7-10700K at 3.8 GHz, allocating 1 hour per case (and up to 39.3 days for selected promising cases) with a cap of 20 cages per case.

---

## 3. SAT Encoding, Symmetry Breaking, and Isomorphism Counting

### 3.1 Base SAT Encoding (`src/encoder.py`)

For order $n$ and parameters $(r, z, g)$:
- **Primary variables:** $E_{\{u,v\}}$ for $0 \le u < v < n$ (undirected edge $u - v$) and $A_{u,v}$ for $u \ne v$ (directed arc $u \to v$).
- **Step variables:** $S_{u,v} \iff (E_{\{u,v\}} \lor A_{u,v})$ for every ordered pair $u \ne v$ (3 clauses per pair).
- **Disjointness:** For every $u < v$, $(\neg E_{\{u,v\}} \lor \neg A_{u,v})$, $(\neg E_{\{u,v\}} \lor \neg A_{v,u})$, and $(\neg A_{u,v} \lor \neg A_{v,u})$.
- **Regularity:** At every vertex $u$, $\sum_{v \ne u} E_{\{u,v\}} = r$, $\sum_{v \ne u} A_{u,v} = z$, $\sum_{v \ne u} A_{v,u} = z$, plus the logically implied redundant constraints $\sum_{v \ne u} S_{u,v} = r+z$ and $\sum_{v \ne u} S_{v,u} = r+z$. Both Sinz sequential counters (`seq`) and Bailleux–Boufkhad totalizers (`tot`) are implemented.
- **Girth $\ge g$:**
  - $g \ge 4$: for every triple $a < b, c$ ($b \ne c$), $(\neg S_{a,b} \lor \neg S_{b,c} \lor \neg S_{c,a})$.
  - $g \ge 5$: for every 4-tuple $a < b, c, d$ (pairwise distinct), $(\neg S_{a,b} \lor \neg S_{b,c} \lor \neg S_{c,d} \lor \neg S_{d,a})$.
  - $g \ge 6$: auxiliary 2-step variables $P2_{u,w}$ with $(S_{u,v} \land S_{v,w}) \Rightarrow P2_{u,w}$ for all $v \notin \{u, w\}$, and for all $a < c, d, e$ (pairwise distinct), $(\neg P2_{a,c} \lor \neg S_{c,d} \lor \neg S_{d,e} \lor \neg S_{e,a})$. Because 3-cycles are already forbidden, any intermediate vertex $b \notin \{a, c\}$ witnessing $P2_{a,c}$ cannot equal $d$ (which would form the 3-cycle $(a,d,e,a)$) or $e$ (which would form $(e,c,d,e)$), so this clause forbids genuine simple 5-cycles if and only if one exists.

### 3.2 Root Trees and Justification of Symmetry Breaking

1. **Fixed EB tree (`root_mode=eb`):** By Theorem 3.1, every $(r,z,g)$-mixed graph contains $T(r,z,g)$ on $\mathrm{EB}(r,z,g)$ distinct vertices, leaving $e = n - \mathrm{EB}(r,z,g)$ excess vertices $X$. Relabeling any solution so $T(r,z,g)$ occupies vertices $0, \dots, \mathrm{EB}-1$ and $X$ occupies $\mathrm{EB}, \dots, n-1$ loses no solution (nor any isomorphism class). The direct automorphism group fixing the spine pointwise is:
   $$G_{\mathrm{dir}} = \left(\prod_{i=1}^{g-2} \mathrm{Aut}(M_i)\right) \times S_A \times S_B \times S_X.$$
   For $(2,3,5)$ at $n = 24$ ($e=7$), $|G_{\mathrm{dir}}| = 2! \cdot 2! \cdot 2! \cdot 3! \cdot 3! \cdot 7! = 1{,}451{,}520$.
2. **Alternative root tree (`root_mode=vertex_star`, $g \ge 5$):** Fix any vertex $v_0$, its edge-neighbors $U = N(v_0)$, their $r(r-1)$ depth-2 edge-neighbors $U_2$, $W = N^+(v_0)$, and $Y = N^-(v_0)$. By disjointness and absence of 3- and 4-cycles, all $1 + r^2 + 2z$ vertices are provably distinct in every $(r,z,g)$-mixed graph ($g \ge 5$). Its direct automorphism group is $\mathrm{Aut}(M(v_0)) \times S_W \times S_Y \times S_{X'}$.
3. **Arc-reversal involution $\tau$ (for existence/UNSAT and converse-pair enumeration):** Reversing all arcs while keeping all edges maps any $(r,z,g)$-mixed graph $G$ to an $(r,z,g)$-mixed graph $G^{\mathrm{rev}}$ and acts on step variables by $S_{u,v} \mapsto S_{\tau(v),\tau(u)}$ while preserving the fixed root tree ($s_i \leftrightarrow s_{g-1-i}$, $A \leftrightarrow B$, $M_i \leftrightarrow M_{g-1-i}$, $X$ fixed pointwise). Thus $H = \langle G_{\mathrm{dir}}, \tau \rangle = G_{\mathrm{dir}} \rtimes C_2$ is an exact symmetry group of the base+root CNF.
4. **Lex-leader soundness (Crawford–Ginsberg–Luks–Roy 1996):** Fix a total linear order $L$ on all ordered pairs $(u,v)$ (`row_major` or `rev_row_major`), giving a bit-vector $V(G) = (S_{u,v})_{(u,v) \in L}$. Every $H$-orbit (or $G_{\mathrm{dir}}$-orbit when `use_reversal=False`) has a unique $L$-lexicographic maximum (resp. minimum) $G^*$, which necessarily satisfies $V(G^*) \ge_{\mathrm{lex}} V(\pi(G^*))$ (resp. $\le_{\mathrm{lex}}$) for **every** $\pi$ in the group—in particular for our chosen set of involutive generators. Deduplicating any position whose unordered variable pair $\{v_1, v_2\}$ already appeared earlier in the prefix is logically equivalent to the full vector comparison (if all earlier pairs are equal, then $v_1 = v_2$ already holds). Therefore:
   - **No satisfiable instance can become UNSAT.**
   - **No isomorphism class is lost** during enumeration with $G_{\mathrm{dir}}$; and during enumeration with $\langle G_{\mathrm{dir}}, \tau \rangle$, at least one member of every converse pair $\{G, G^{\mathrm{rev}}\}$ survives, and `src/enum_iso.py` explicitly verifies and stores both $G$ and $G^{\mathrm{rev}}$ (whenever $G \not\cong G^{\mathrm{rev}}$) and blocks all lex-satisfying EB embeddings of both.

### 3.3 Isomorphism Counting via `nauty` (`src/canon.py`)

Because mixed graphs here forbid loops, multiple edges/arcs, and antiparallel arcs, the map $G \mapsto D(G)$ sending each undirected edge $u - v$ to the symmetric arc pair $\{(u,v), (v,u)\}$ and each directed arc $u \to v$ to the asymmetric arc $(u,v)$ is an exact bijection onto loopless digraphs: $G_1 \cong G_2 \iff D(G_1) \cong D(G_2)$. We encode $D(G)$ in standard `digraph6` format (`&` header, $n^2$ row-major bits) and canonicalize with `nauty`'s `labelg -q`, counting distinct canonical strings.

---

## 4. Control Benchmarks

Every control used the exact same `src/encoder.py`, `src/verifier.py`, and `src/canon.py` pipeline prior to drawing conclusions on the target cases.

| Control Case | Paper (Table 5) | Our Result | Solver / Encoding | Time (s) | DRAT (`drat-trim` `2e3b2dc`) | Match |
|---|---|---|---|---:|---|---|
| $(2,1,5)$ at $n=12$ | $\mathrm{EB}=13$ | UNSAT | CaDiCaL / `vertex_star`, `seq` | 0.009 | `s VERIFIED` (0.027s, 48 KB) | Exact |
| $(2,1,5)$ at $n=13$ | $13^1$ (1 cage) | 1 non-iso cage (2 labeled, exhausted) | CaDiCaL / `eb`, `seq` | 0.072 | N/A (SAT) | Exact |
| $(2,2,5)$ at $n=18$ | $\ge 19$ | UNSAT | CaDiCaL / `eb`, `seq` | 0.168 | `s VERIFIED` (0.145s, 1.2 MB) | Exact |
| $(2,2,5)$ at $n=19$ | $19_4^1$ (1 cage) | 1 non-iso cage (4 labeled, exhausted) | CaDiCaL / `eb`, `seq` | 2.304 | N/A (SAT) | Exact |
| $(3,1,5)$ at $n=23$ | $\ge 24$ | UNSAT | CaDiCaL / `eb`, `seq` | 18.188 | `s VERIFIED` (28.310s, 91.8 MB) | Exact |
| $(3,1,5)$ at $n=24$ | $24_4^{23}$ (23 cages) | **23 non-iso cages** (24 solve calls, 714 blocked, exhausted) | `enum_cadical_io` / `eb`, `tot` | 1491.544 | N/A (all 23 brute-force verified) | Exact |
| $(2,4,5)$ at $n=24$ (A) | $\mathbf{25}_6^+$ (UNSAT) | UNSAT | Kissat / `eb`, `lex_max`, rev, `seq` | 2.135 | `s VERIFIED` (1.829s, 6.3 MB) | Exact |
| $(2,4,5)$ at $n=24$ (B) | $\mathbf{25}_6^+$ (UNSAT) | UNSAT | Kissat / `eb`, `lex_max`, no-rev, `seq` | 2.238 | `s VERIFIED` (2.082s, 11.3 MB) | Exact |
| $(2,4,5)$ at $n=24$ (C) | $\mathbf{25}_6^+$ (UNSAT) | UNSAT | Kissat / `eb`, `lex_min`, `rev_rm`, no-rev, `tot` | 2.895 | `s VERIFIED` (3.609s, 13.3 MB) | Exact |
| $(2,4,5)$ at $n=24$ (D) | $\mathbf{25}_6^+$ (UNSAT) | UNSAT | Kissat / `vertex_star`, `lex_max`, no-rev, `tot` | 42.624 | `s VERIFIED` (38.489s, 197.9 MB) | Exact |

The cage counts (1, 1, and 23) are exhaustions by the solver after blocking, without a proof object.

---

## 5. Mixed $(2,3,5)$-Graphs of Order 24

### 5.1 Explicit Graphs at $n = 24$: SAT Witnesses and Elementary Circulant Proof

1. **SAT discovery:**
   - CaDiCaL 3.1.0 solved `(2,3,5)` at $n=24$ (`eb`, `lex_max`, rev, `seq`) as **SAT** in **13.908 s**, producing `certs/mixed_2_3_5_n24_witness1.json` (undirected 2-factor $C_6^4$, $|\mathrm{Aut}| = 8$, 3 vertex orbits, self-converse).
   - Kissat 4.0.4 solved `(2,3,5)` at $n=24$ (`eb`, `lex_max`, rev, `tot`) as **SAT** in **141.852 s**, producing `certs/mixed_2_3_5_n24_witness2.json` (undirected 2-factor $C_6^4$, self-converse, non-isomorphic to witness 1).
2. **Elementary human-checkable construction (`certs/mixed_2_3_5_n24_circulant.json`):**
   Analysis of the fiber structure of the SAT witnesses revealed that they decompose into four disjoint undirected 6-cycles connected in a directed 4-cycle. In the most symmetric instance (which also appears directly in our SAT enumeration), the graph is the circulant $\vec{C}_{24}(\pm 4; 1, 9, 17)$ on $\mathbb{Z}_{24}$:
   - **Undirected edges:** $x - (x + 4 \bmod 24)$ ($24$ edges, $r = 2$, forming four disjoint 6-cycles on the residue classes mod 4).
   - **Directed arcs:** $x \to (x + d \bmod 24)$ for $d \in \{1, 9, 17\}$ ($72$ arcs, $z = 3$ out-arcs and $z = 3$ in-arcs per vertex).
   - **Direct proof of validity and girth 5:**
     1. *Disjointness:* Edge jumps are $0 \pmod 4$, out-arc jumps are $1 \pmod 4$, and in-arc jumps are $-d \equiv 3 \pmod 4$, so $N(x), N^+(x), N^-(x)$ are pairwise disjoint.
     2. *Mod-4 invariant:* Each edge changes $x \bmod 4$ by $0$ and each arc changes $x \bmod 4$ by $+1$, so any cycle uses $a \equiv 0 \pmod 4$ arcs.
     3. *No 3-cycles or 4-cycles:* If $a = 0$, the cycle lies in the $\pm 4$ subgraph, whose girth is $24/4 = 6$. If $a = 4$ and there are $0$ edges (length $4$), every arc jump satisfies $d \equiv 1 \pmod 8$, so the sum of 4 arc jumps is $\equiv 4 \pmod 8 \not\equiv 0 \pmod{24}$—impossible.
     4. *Girth 5 witness:* $(0 \to 1 \to 2 \to 3 \to 4 - 0)$ is a 5-cycle.
   - Via `dreadnaut`, $\vec{C}_{24}(\pm 4; 1, 9, 17)$ is **vertex-transitive** with $|\mathrm{Aut}| = 10{,}368$.

### 5.2 Enumeration Status at $n = 24$

- **What was found and verified:** Running `src/enum_iso.py --n 24 --r 2 --z 3 --card-method seq --use-reversal` (interactive CaDiCaL with converse-pair and EB-embedding blocking) found **23** distinct non-isomorphic $(2,3,5)$-mixed graphs on 24 vertices across 20 solve calls (614 blocked embeddings, 555.8 s to the 20th solve call; includes `witness1`, `witness2`, and the vertex-transitive circulant $\vec{C}_{24}(\pm 4; 1, 9, 17)$). Blocking all 614 embeddings in the `tot` encoding (`21,846` variables, `134,490` clauses) and running Kissat yielded a **24th** distinct non-isomorphic $(2,3,5)$-mixed graph in 234.57 s (self-converse, 2-factor $C_6^4$).
- All **24** pairwise non-isomorphic graphs (canonicalized via `nauty`'s `labelg` on `digraph6`) are saved in `certs/mixed_2_3_5_n24_found24.json` and every one of the 24 passed both `src/verifier.py` and `src/verify_witness_bruteforce.py` (as well as `second-check/src/mc_graph.py`).
- **Structural observations across the 24 found graphs:** Every single one of the 24 graphs has undirected 2-factor $C_6 \cup C_6 \cup C_6 \cup C_6$. Among the 23 graphs from `out/enum_235_n24_rev.json`, automorphism group orders (computed via `dreadnaut`) span $\{4, 8, 12, 16, 24, 48, 72, 96, 128, 144, 432, 576, 864, 10368\}$ (the 24th graph has $|\mathrm{Aut}| = 288$, verified in `second-check/out/aut_24.log`).
- **What was NOT exhausted:** Complete enumeration of all $(2,3,5)$-mixed cages on 24 vertices was **not exhausted** within the time budget (incremental CaDiCaL did not finish `solve #21` within 12.7 minutes after the 23rd graph, and Kissat found a 24th graph in 234.57 s). Thus the exact count of non-isomorphic $(2,3,5)$-mixed cages of order 24 is **$\ge 24$**.

### 5.3 Lower Bound $n(2,3,5) \ge 24$ (Reproduction with DRAT-Verified Refutations)

| $n$ | Option Set (`src/encoder.py`) | Solver | Time (s) | Proof Size | DRAT Time (s) | Status |
|---:|---|---|---:|---:|---:|---|
| 17 | `eb`, `lex_max`, rev, `tot` | Kissat | 0.038 | 0.8 MB | 0.043 | UNSAT (`s VERIFIED`) |
| 18 | `eb`, `lex_max`, rev, `tot` | Kissat | 0.053 | 1.0 MB | 0.055 | UNSAT (`s VERIFIED`) |
| 19 | `eb`, `lex_max`, rev, `tot` | Kissat | 0.082 | 1.2 MB | 0.093 | UNSAT (`s VERIFIED`) |
| 20 | `eb`, `lex_max`, rev, `tot` | Kissat | 0.138 | 1.5 MB | 0.134 | UNSAT (`s VERIFIED`) |
| 21 | `eb`, `lex_max`, rev, `tot` | Kissat | 0.334 | 2.7 MB | 0.391 | UNSAT (`s VERIFIED`) |
| 22 | `eb`, `lex_max`, rev, `tot` | Kissat | 2.246 | 15.0 MB | 2.004 | UNSAT (`s VERIFIED`) |
| 23 | Option set A: `eb`, `lex_max`, rev, `tot` | Kissat | 47.418 | 323.8 MB | 41.616 | UNSAT (`s VERIFIED`) |
| 23 | Option set B: `eb`, `lex_min`, no-rev, `tot` | Kissat | 59.640 | 383.9 MB | 62.710 | UNSAT (`s VERIFIED`) |
| 23 | Option set C: `eb`, `lex_min`, no-rev, `seq` | Kissat | 71.856 | 465.3 MB | 87.472 | UNSAT (`s VERIFIED`) |
| 23 | `vertex_star`, `lex_max`, rev, `tot` | Kissat | 300.012 | — | — | TIMEOUT (unknown) |

Combined with Theorem 3.1 ($\mathrm{EB}(2,3,5) = 17$), these DRAT-verified refutations reproduce the published lower bound $n(2,3,5) \ge 24$ of De la Cruz and Pizaña. Together with the explicit 24-vertex graph $\vec{C}_{24}(\pm 4; 1, 9, 17)$ of Section 5.1—matching the upper bound 24 stated (with a printed proof for even girth only) in Theorem 6 of Exoo, while the table paper prints $(2,3,5)$ as an open range (Section 10)—this gives $n(2,3,5) = 24$.

---

## 6. Explicit Upper-Bound Graph at 25 Vertices

`certs/mixed_2_3_5_n25.json` (generated by `src/construct_25.py`) realizes the cited 25-vertex upper bound (`[adg3]` / `[e3]`, Araujo-Pardo, De la Cruz, and González-Moreno, arXiv:2009.13709, and Exoo, arXiv:2207.05904, Theorem 5) on $\mathbb{Z}_5 \times \mathbb{Z}_5$:
- Edges: $(i, j) - (i, j+1 \bmod 5)$ (five disjoint $C_5$ fibers, $r=2$).
- Arcs: $(i, j) \to (i+1 \bmod 5, j+\alpha \bmod 5)$ for $\alpha \in \{0, 1, 2\}$ ($z=3$ out/in).
- Verified by both `src/verifier.py` and `src/verify_witness_bruteforce.py` (`n=25`, 25 edges, 75 arcs, exact girth 5).

---

## 7. Lower Bounds Settled by Computer: $(1,6,5)$ and $(2,3,6)$

### 7.1 $n(1, 6, 5) = 26$ (Agrees with Conjecture 2 of arXiv:2610.14110v1)

- By Theorem 3.1, $\mathrm{EB}(1, 6, 5) = 18$.
- For $r = 1$, every vertex has undirected edge-degree $1$, so $n$ must be even (handshaking lemma excludes $n \in \{19, 21, 23, 25\}$; we also ran $n=25$ in SAT as an extra check).
- Every even order $n \in \{18, 20, 22, 24\}$ is DRAT-verified UNSAT (and $n = 24$ across **three** option sets of `src/encoder.py`, including the distinct `vertex_star` root, plus reproduction by the separately written encoder `second-check/src/mc_encoder.py` in Section 11):

| $n$ | Option Set (`src/encoder.py`) | Solver | Time (s) | Proof Size | DRAT Time (s) | Status |
|---:|---|---|---:|---:|---:|---|
| 18 | `eb`, `lex_max`, no-rev, `tot` | Kissat | 0.012 | 0.6 MB | 0.043 | UNSAT (`s VERIFIED`) |
| 20 | `eb`, `lex_max`, no-rev, `tot` | Kissat | 0.113 | 1.3 MB | 0.069 | UNSAT (`s VERIFIED`) |
| 22 | `eb`, `lex_max`, no-rev, `tot` | Kissat | 0.220 | 1.9 MB | 0.117 | UNSAT (`s VERIFIED`) |
| 24 | Option set A: `eb`, `lex_max`, rev, `tot` | Kissat | 0.556 | 3.2 MB | 0.504 | UNSAT (`s VERIFIED`) |
| 24 | Option set B: `vertex_star`, `lex_max`, no-rev, `seq` | Kissat | 1.818 | 13.9 MB | 0.792 | UNSAT (`s VERIFIED`) |
| 24 | Option set C: `eb`, `lex_min`, `rev_rm`, no-rev, `seq` | Kissat | 2.575 | 14.4 MB | 2.053 | UNSAT (`s VERIFIED`) |
| 25 | `eb`, `lex_max`, rev, `tot` | Kissat | 1.640 | 9.2 MB | 1.369 | UNSAT (`s VERIFIED`) |

- Published upper bound at $n = 26$: $M(6, 5) = \vec{C}_{26}(1, 2, 3; \pm 13; 14, 15, 16)$ from Theorem 4.2 of arXiv:2610.14110v1 is saved in `certs/mixed_1_6_5_n26.json` and verified by both verifiers (exact girth 5). Combining this published upper bound with the computer-assisted lower bound gives **$n(1, 6, 5) = 26$**, agreeing with Conjecture 2 of arXiv:2610.14110v1.

### 7.2 $n(2, 3, 6) = 30$

- By Theorem 3.1, $\mathrm{EB}(2, 3, 6) = 22$.
- Every order $n \in \{22, \dots, 29\}$ is DRAT-verified UNSAT (with two option sets of `src/encoder.py` at $n = 27, 28$ and three at $n = 29$, plus reproduction at $n = 27, 28, 29$ by the separately written encoder `second-check/src/mc_encoder.py` in Section 11):

| $n$ | Option Set (`src/encoder.py`) | Solver | Time (s) | Proof Size | DRAT Time (s) | Status |
|---:|---|---|---:|---:|---:|---|
| 22 | `eb`, `lex_max`, rev, `tot` | Kissat | 0.264 | 4.3 MB | 0.150 | UNSAT (`s VERIFIED`) |
| 23 | `eb`, `lex_max`, rev, `tot` | Kissat | 0.596 | 5.3 MB | 0.225 | UNSAT (`s VERIFIED`) |
| 24 | `eb`, `lex_max`, rev, `tot` | Kissat | 1.388 | 6.5 MB | 0.355 | UNSAT (`s VERIFIED`) |
| 25 | `eb`, `lex_max`, rev, `tot` | Kissat | 1.675 | 7.3 MB | 0.550 | UNSAT (`s VERIFIED`) |
| 26 | `eb`, `lex_max`, rev, `tot` | Kissat | 1.973 | 8.7 MB | 1.245 | UNSAT (`s VERIFIED`) |
| 27 | Option set A: `eb`, `lex_max`, rev, `tot` | Kissat | 2.937 | 16.1 MB | 3.010 | UNSAT (`s VERIFIED`) |
| 27 | Option set B: `eb`, `lex_min`, `rev_rm`, no-rev, `seq` | Kissat | 4.995 | 29.3 MB | 6.858 | UNSAT (`s VERIFIED`) |
| 28 | Option set A: `eb`, `lex_max`, rev, `tot` | Kissat | 7.117 | 48.0 MB | 8.923 | UNSAT (`s VERIFIED`) |
| 28 | Option set B: `eb`, `lex_min`, `rev_rm`, no-rev, `seq` | Kissat | 53.392 | 263.6 MB | 67.405 | UNSAT (`s VERIFIED`) |
| 29 | Option set A: `eb`, `lex_max`, rev, `tot` | Kissat | 82.755 | 487.7 MB | 77.694 | UNSAT (`s VERIFIED`) |
| 29 | Option set B: `eb`, `lex_min`, `row_major`, no-rev, `tot` | Kissat | 102.330 | 521.0 MB | 81.528 | UNSAT (`s VERIFIED`) |
| 29 | Option set C: `eb`, `lex_min`, `row_major`, no-rev, `seq` | Kissat | 97.625 | 552.0 MB | 120.385 | UNSAT (`s VERIFIED`) |

- Published upper bound at $n = 30$: Exoo's Theorem 6 (even case) gives a printed construction of order $g^2 - g = 30$. In addition, CaDiCaL found an explicit $(2, 3, 6)$-mixed graph on 30 vertices in 18.716 s (`certs/mixed_2_3_6_n30.json`), verified by both `src/verifier.py` and `src/verify_witness_bruteforce.py` (30 edges, 90 arcs, no cycles of length 3–5, 6-cycle witness `[0, 1, 2, 3, 14, 16]`). Combining the published upper bound 30 with the computer-assisted lower bound gives **$n(2, 3, 6) = 30$**.

---

## 8. Evidence Ledger: What Rests on What

- **Statements proved by hand (no software is needed for the statements themselves):**
  - Existence of a $(2,3,5)$-mixed graph on 24 vertices via $\vec{C}_{24}(\pm 4; 1, 9, 17)$ (4-line mod-4 / mod-8 proof in Section 5.1).
  - Existence of $(2,3,5)$ on 25 vertices ($\mathbb{Z}_5 \times \mathbb{Z}_5$) and $(1,6,5)$ on 26 vertices ($M(6,5)$, Theorem 4.2 of arXiv:2610.14110v1).
  - Validity of the EB tree (Theorem 3.1), `vertex_star` tree, and Crawford–Ginsberg–Luks–Roy lex-leader symmetry breaking. That `src/encoder.py` implements them correctly is a property of the program: it was tested on the controls here, and read and tested in the second check (Section 11).
- **Exact computational certificates:**
  - All 6 single-graph certificates in `certs/mixed_*.json` (plus all 24 graphs in `certs/mixed_2_3_5_n24_found24.json`, and all enumerated cages in `out/c3_n24_iso.json` and `out/enum_235_n24_rev.json`) are checked directly from the definition by two separately written verifiers (`src/verifier.py` and `src/verify_witness_bruteforce.py`, both authored as part of this work) and by the separately written verifier `second-check/src/mc_graph.py`.
  - Every UNSAT claim rests on the soundness of `src/encoder.py` (tested on all 4 controls and run with 2 to 4 option sets, and reproduced on the decisive cases by the separately written encoder `second-check/src/mc_encoder.py`) and on `drat-trim` (`s VERIFIED` on every DRAT proof; exact CNF and proof SHA-256 hashes are stored in `certs/proof_manifest.json` and `second-check/out/results_final.jsonl`). SAT solvers (Kissat 4.0.4, CaDiCaL 3.1.0) are **not** trusted for any UNSAT lower bound; only their DRAT proofs checked by `drat-trim` are relied upon.
  - Exception noted explicitly: exhaustion of the 23 cages for Control 3 `(3,1,5)` at $n=24$ (and the uniqueness counts for Controls 1 and 2, and any incremental enumeration exhaustion) relies on CaDiCaL's incremental `UNSAT` return after adding all verified EB-embedding blocking clauses, without a proof object, plus `nauty`'s `labelg` for isomorphism deduplication.
- **Trusted external base:** `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985` from `https://github.com/marijnheule/drat-trim`), `nauty` (`labelg`, `dreadnaut`), Python 3, Clang/GCC.

---

## 9. Reproduction Commands

Run all commands from the repository root directory. All commands write only to a fresh temporary directory via `mktemp -d`. The CNF SHA-256 hashes in `certs/proof_manifest.json` are deterministic; the proof SHA-256 hashes reproduce with `kissat` 4.0.4 (other solver versions generally produce different valid DRAT proofs).

```bash
# 1. Verify all unit tests, all 6 graph certificates, and all 24 graphs with both verifiers
python3 src/verify_all_certs.py

# 2. Regenerate and verify the explicit 24-vertex circulant and 25-vertex graphs
TMPD=$(mktemp -d)
python3 src/construct_24_circulant.py --out "$TMPD/c24.json"
python3 src/verifier.py "$TMPD/c24.json" --r 2 --z 3 --g 5
python3 src/verify_witness_bruteforce.py "$TMPD/c24.json" --r 2 --z 3 --g 5
python3 src/construct_25.py --z 3 --out "$TMPD/g25.json"
python3 src/verify_witness_bruteforce.py "$TMPD/g25.json" --r 2 --z 3 --g 5
rm -rf "$TMPD"

# 3. Reproduce SAT/UNSAT runs with DRAT checking (requires kissat 4.0.4, cadical 3.1.0, drat-trim in PATH)
TMPD=$(mktemp -d)
# (2,3,5) at n=24 (SAT in ~14s)
python3 src/solve_and_enum.py --n 24 --r 2 --z 3 --g 5 --use-reversal --card-method seq \
  --solver cadical --work-dir "$TMPD/t24" --out-json "$TMPD/t24.json"
# (2,3,5) at n=23 (UNSAT + DRAT in ~90s total)
python3 src/solve_and_enum.py --n 23 --r 2 --z 3 --g 5 --use-reversal --card-method tot \
  --solver kissat --drat-trim drat-trim --work-dir "$TMPD/t23" --out-json "$TMPD/t23.json"
# (1,6,5) at n=24 (UNSAT + DRAT in ~1s for Option set A, ~3s for vertex_star Option set B)
python3 src/solve_and_enum.py --n 24 --r 1 --z 6 --g 5 --use-reversal --card-method tot \
  --solver kissat --drat-trim drat-trim --work-dir "$TMPD/s165a" --out-json "$TMPD/s165a.json"
python3 src/solve_and_enum.py --n 24 --r 1 --z 6 --g 5 --root-mode vertex_star --card-method seq \
  --solver kissat --drat-trim drat-trim --work-dir "$TMPD/s165b" --out-json "$TMPD/s165b.json"
# (2,3,6) at n=29 (UNSAT + DRAT in ~160s total) and n=30 (SAT in ~19s)
python3 src/solve_and_enum.py --n 29 --r 2 --z 3 --g 6 --use-reversal --card-method tot \
  --solver kissat --drat-trim drat-trim --work-dir "$TMPD/s236_29" --out-json "$TMPD/s236_29.json"
python3 src/solve_and_enum.py --n 30 --r 2 --z 3 --g 6 --use-reversal --card-method tot \
  --solver cadical --work-dir "$TMPD/s236_30" --out-json "$TMPD/s236_30.json"
rm -rf "$TMPD"
```

---

## 10. Earlier Bounds in Print

Best upper bounds in print before this work:

| Parameters | Bound | Source |
|---|---|---|
| $(2,3,5)$ | 24, stated without a printed proof | G. Exoo, *On mixed cages*, arXiv:2207.05904 (versions of 2022 and 2023; *Discrete Math. Theor. Comput. Sci.* **25:2** (2023) #14), Theorem 6: order $g^2 - 1$ for $r = 2$, $g$ odd, $z \le (g+1)/2$. The printed proof treats even $g$ only. |
| $(2,3,5)$ | 25, proved | Exoo, Theorem 5; also G. Araujo-Pardo, C. De la Cruz, and D. González-Moreno, arXiv:2009.13709. |
| $(1,6,5)$ | 26 | De la Cruz and Pizaña, arXiv:2610.14110v1, Theorem 4.2. |
| $(2,3,6)$ | 30 | Exoo, Theorem 6, even case, with a printed construction. |

De la Cruz and Pizaña quote Exoo's Theorem 6 for even girth only and print $(2,3,5)$ as $24_7^+$, so they did not treat 24 as a known upper bound. Consequently:
- **$n(2,3,5) = 24$** combines De la Cruz and Pizaña's published lower bound with an upper bound that was already stated in print (without a printed odd-girth proof). This work adds the explicit verified graph $\vec{C}_{24}(\pm 4; 1, 9, 17)$ (with a short proof of girth 5) and 23 further pairwise non-isomorphic graphs; whether the circulant is the graph Exoo had in mind is not known.
- **$n(1,6,5) = 26$ and $n(2,3,6) = 30$:** the upper bounds are published; the lower bounds (no $(1,6,5)$-graph on 24 vertices; no $(2,3,6)$-graph on 27, 28, or 29 vertices) were not found in print in our search as of 2026-11-30. They are computer results with checked DRAT proofs, dependent on the encoders, reproduced by a separately written encoder (Section 11). No proof readable by a person exists.

---

## 11. Second Check

`second-check/README.md` reports a second check using a separately written encoder (`second-check/src/mc_encoder.py`) and verifier/canonical-form implementation (`second-check/src/mc_graph.py`), both written from the definitions before reading `src/encoder.py` (their SHA-256 hashes at creation are stored in `second-check/out/own_encoder_hash_before_reading_bundle.txt`).

**What was confirmed.**
- No symmetry-breaking constraint of `src/encoder.py` is unsound: every one is a lex-leader constraint for an involution that maps the fixed tree to itself (including the reversal of all arcs), in one total order; 248 comparisons of sets of isomorphism classes on 21 small parameter sets lost no class, and 222 acceptance tests of known graphs at the actual parameters rejected none.
- The separately written encoder `second-check/src/mc_encoder.py` reproduces, with DRAT proofs verified by `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`):
  - no $(1,6,5)$-graph on 24 vertices (with the tree of Theorem 3.1 as the only symmetry breaking, as well as with excess-vertex and tree-automorphism lex-leader tiers);
  - no $(2,3,6)$-graph on 27 vertices (tree only), and none on 28 or 29 vertices (tree and an ordering of the excess vertices, and also with tree-automorphism lex-leader constraints);
  - no $(2,3,5)$-graph on 23 vertices in its strongest setting only (tree, excess-vertex ordering, and tree-automorphism ordering).
- Three CNFs and proofs regenerated with the commands of Section 9 (`(1,6,5)` at $n=24$, `(2,3,5)` at $n=23$, `(2,3,6)` at $n=29$) matched all 64 hex digits of the CNF and proof SHA-256 hashes in `certs/proof_manifest.json` (with `kissat` 4.0.4) and passed `drat-trim` (`s VERIFIED`).
- All 24 graphs on 24 vertices in `certs/mixed_2_3_5_n24_found24.json` are valid and pairwise non-isomorphic under the separately written canonical form in `second-check/src/mc_graph.py`, and their automorphism group orders match those from `dreadnaut`.

**What gave no answer.**
- In the second check's weaker settings for $(2,3,5)$ at $n = 23$, the tree-only tier hit its 1,200 s time limit and the tree-plus-excess-ordering tier was stopped at 1,462 s (20 and 24 minutes); likewise, for the control $(2,2,5)$ at $n = 18$, the single-vertex-star tier hit its 600 s time limit. These unfinished runs are unknown, not evidence.

**A caution for reuse of the code.**
- In one of the second check's tests (`second-check/src/diag_accept.py`, outputs in `second-check/out/diag_g10_s2/`), CaDiCaL 3.1.0 printed a witness (`v` lines) that listed only 10,421 of 22,153 variables, and `parse_dimacs_solution` in `src/encoder.py` reads unlisted variables as false. No result of this work is affected (every graph is verified directly from the definition and no lower bound uses a witness), but any enumeration that blocks parsed models from textual solver output should verify that the witness lists every variable and satisfies the formula before blocking.
