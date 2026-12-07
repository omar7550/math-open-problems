# Prior work: edge-disjoint Hoffman–Singleton graphs in $K_{50}$

This survey covers the published and announced literature on the problem of packing and decomposing $K_{50}$ into pairwise edge-disjoint copies of the Hoffman–Singleton graph (HoSi), and states the relation of the results in [`paper/note.md`](note.md) to earlier work.

Literature checked on 2026-11-30. A packing is a set of pairwise edge-disjoint HoSi copies on the 50 vertices of $K_{50}$; seven copies would be a decomposition ($7 \times 175 = 1{,}225 = \binom{50}{2}$).

## 1. Summary

- **Published:** Every published source we found—papers, theses, problem lists, abstracts, web pages, and Q&A threads from 2003 to 2025—gives **five** as the largest known number of pairwise edge-disjoint copies (Šiagiová and Meszka, 2003, and later references). No published source states six or more.
- **Unpublished:** M. Mačaj (Comenius University, Bratislava) announced results on packings whose copies share a non-trivial automorphism in a conference talk in Pilsen (July 2018, no numerical details given) and explicitly in Rotorua (February 2020): an exhaustive computer search shows that no seven-copy packing of that kind exists, and he presented "a complete list of largest packings of HoSi which share an automorphism group of order 7 or 25". The six-packings given in this repository share an automorphism of order 7, so the largest packings of that kind have at least six copies, and by his announced result fewer than seven. Assuming that search is complete, his list therefore consists of six-copy packings, **in which case six copies were known to Mačaj by 10 February 2020**; no abstract states the number, and no list, slides, or paper containing such packings is publicly available.
- **Priority:** We make no claim of priority for six copies; priority for six copies most likely belongs to Mačaj's unpublished 2018–2020 work. We found no paper, thesis, or data set containing explicit six-packings; this repository provides explicit, independently checkable six-packings together with a machine-checked Lean certificate for one of them.
- **Decomposition results (Sections 4–6 of [`paper/note.md`](note.md)):**
  - **Theorem A** (no decomposition has a common automorphism of order 7) is covered as a statement by Mačaj's SODO 2020 announcement; our proof via the 21 quotient row-pattern equations is separate and reproducible.
  - **Lemma B** ($\mathrm{Aut}(D)$ contains no element of order 2 or 3) was not found in any source and does not follow from Mačaj's announcement.
  - **Corollary C** (classification of possible symmetry types of a decomposition) was not found in any source; unconditionally it leaves four types (`T7`, `T5K`, `T5F`, `T5R`) with $|\mathrm{Aut}(D)| \in \{1, 5, 7, 25\}$, and shrinks to three types (`T7`, `T5F`, `T5R`) with $|\mathrm{Aut}(D)| \in \{1, 5, 7\}$ when Mačaj's unpublished announcement is also assumed.
  - **Delete-1 SAT exclusion** (84 UNSAT instances around 14 six-packing representatives) concerns our 14 explicit representatives.

## 2. Sources in chronological order

1. **2002, problem posed.** A. Rosa, Fourth Cracow Conference on Graph Theory (Czorsztyn, 2002), published in R. Kalinowski and M. Meszka, *Research problems from the Fourth Cracow Conference (Czorsztyn, 2002)*, Discrete Math. 307 (2007) 1545–1549. Not read directly (paywalled); the attribution to Rosa is from sources 4 and 13.
2. **2003, five copies.** J. Šiagiová and M. Meszka, *A covering construction for packing disjoint copies of the Hoffman-Singleton graph into $K_{50}$*, J. Combin. Des. 11 (2003) 408–412, `doi:10.1002/jcd.10049`. Not read directly (paywalled); quoted in the math.SE answer of source 6:
   > "A complete solution seems to be difficult to obtain; nevertheless we show a construction of packing of five Hoffman-Singleton graphs into K50 using the covering method."
   > "The question whether more than five copies of the Hoffman-Singleton graph can be packed into K50 still remains open."
3. **Undated (2002–2003), West's problem page,** http://dwest.web.illinois.edu/openp/hoffsing.html. It cites source 2 as "to appear" and has not been updated since:
   > "Question: Does K50 decompose into 7 copies of the Hoffman-Singleton graph?"
   > "Comments/Partial results: Meszka and Siagiova [MS] have found five edge-disjoint copies of the Hoffman-Singleton graph in K50, using voltage graph methods."
4. **2009, REGS problem sheet.** UofL Summer 2009 Research Workshop in Discrete Mathematics, problem 7, "Packing Disjoint Hoffman-Singleton Graphs into K50", posed by van Dam, Klin, and Muzychuk, presented by A. Kézdy, http://dwest.web.illinois.edu/regs/09probl2.pdf:
   > "Problem. How many copies of the Hoffman-Singleton graph can be packed edge-disjointly into K50?"
   > "Meszka and Šiagiová [3] used topological graph theoretic methods to pack five edge-disjoint copies of the Hoffman-Singleton graph into K50. Their packing is maximal, in that no further copies the Hoffman-Singleton graph can be added to their packing. Consequently, the answer is either 5, 6, or 7."
5. **2010.** E. R. van Dam and M. Muzychuk, *Some implications on amorphic association schemes*, J. Combin. Theory Ser. A 117 (2010) 111–127 (author version in the Tilburg University repository):
   > "Is it possible to decompose the complete graph on 50 vertices into 7 Hoffman–Singleton graphs? An attempt to solve this problem by Šiagiová and Meszka [51] resulted in a packing of 5 Hoffman–Singleton graphs."
6. **2011, math.SE question 69399,** "Can 7 Hoffman-Singleton graphs cover K_50?" (asked 2011-10-03). The only answer (2011-10-07) calls it an open problem and quotes source 2. No comments, no later answers.
7. **2014/2015.** P. J. Cameron and S. M. Cioabă, *A graph partition problem*, arXiv:1408.0371, Amer. Math. Monthly 122 (2015) 972–982:
   > "Šiagiová and Meszka [14] obtained a packing of five Hoffman–Singleton graphs in the complete graph K50. At present time, it is not known if it is possible to decompose K50 into seven Hoffman–Singleton graphs."
8. **15 December 2017, seminar talk.** J. Šiagiová, "Packing of the Hoffman-Singleton graph into complete graph K_50", Algebraic Graph Theory Seminar, Comenius University (announcement posted by M. Mačaj on the faculty website):
   > "The theoretical upper bound on the number of copies in this case is 7. We will present a construction of packing five its copies into K_50 using the covering construction method."
9. **3 July 2018, WL2018 (Pilsen).** M. Mačaj, "On packings of disjoint copies of the Hoffman-Singleton graph into K50", WL2018 "Symmetry vs. Regularity", book of abstracts pp. 27–28. After the $K_{50}$ question, the abstract recalls that van Dam and Muzychuk (source 5) asked whether some $\mathrm{SRG}(50, 21, 8, 9)$ decomposes into three HoSi copies, and the analogous question for $\mathrm{SRG}(50, 28, 15, 16)$ and four copies:
   > "Using methods of J. Šiagiová and M. Meszka, we answer these questions under the condition that all HoSis share a non-trivial automorphism."

   No numbers are given.
10. **5 June 2019, CSGT 2019.** M. Mačaj, "Packing ovals into projective planes", http://csgt2019.tuke.sk/pdfs/MACAJ.pdf:
    > "Motivated by the problem of packing edge-disjoint copies of Hoffman-Singleton graph into K50 we study sets of q + 1 pairwise disjoint ovals in the Desarguesian plane of order q."
11. **10 February 2020, SODO 2020 (Rotorua).** M. Mačaj, "On packings of the Hoffman Singleton graph with a non-trivial automorphism", talk on Monday 10 February (abstract booklet https://www.math.auckland.ac.nz/~conder/SODO-2020/Abstracts-SODO-2020-Booklet.pdf, p. 8):
    > "Using exhaustive computer search based on methods of J. Šiagiová and M. Meszka, we have shown that there is no packing of 7 copies of HoSi in which all graphs share a non-trivial automorphism. We also present a complete list of largest packings of HoSi which share an automorphism group of order 7 or 25."

    The SODO 2020 web page posts slides of the keynote talks only; slides of this talk were not found.
12. **2023 and 2024, order-25 classification.** D. Wilsch, "Hoffman-Singleton graph and ovals in the projective plane of order 5", 11th PhD Summer School in Discrete Mathematics (University of Primorska, 2023), book of abstracts p. 9:
    > "In 2003, Šiagiová and Meszka [1] used methods from topological graph theory to construct a set of five edge-disjoint copies of the Hoffman-Singleton graph in K50 which share a common group of automorphisms of order 25. We completely classify all possible edge-disjoint quintuples of Hoffman-Singleton graphs that share such an automorphism group and show their correspondence to special sets of ovals in projective plane of order 5. This is joint work with my supervisor Martin Mačaj."

    The same abstract, with "We also search for similar sets of ovals in projective planes of higher orders", was given at the Bratislava graph theory seminar (25 April 2024) and at CSGT 2024 (Trojanovice, 3–7 June 2024, authors D. Wilsch and M. Mačaj).
13. **2025, PhD thesis.** D. Wilsch, *McKay-Miller-Širáň graphs*, doctoral thesis, Comenius University, supervisor M. Mačaj, 37 pp. (Slovak thesis register CRZP: submitted 29.04.2025, public from 01.10.2025). Abstract:
    > "we establish that there are 16 non-isomorphic sets of five edge-disjoint Hoffman-Singleton graphs that share an automorphism group of order 25, which stem from the unique quintuple of mutually disjoint ovals in the classical projective plane of order 5, which have the line at infinity as a common tangent line."

    The full text was read. Chapter 7 states Rosa's question and five copies as the known partial answer. It says nothing about six copies or about packings with a common automorphism of order 7, and it does not cite sources 9–11. It reports that in all 16 cases the complement of the five copies is disconnected, with two components of order 25; this agrees with the hand argument in Section 3.4 of [`paper/note.md`](note.md). Wilsch's earlier theses (bachelor 2019, "Steinerovské systémy trojíc"; master 2021, "Sofic groups") are unrelated.
14. **2025.** M. Mačaj and D. Wilsch, *All McKay-Miller-Širáň graphs are bi-Cayley*, Acta Math. Univ. Comenian. (N.S.) 94 (2025), no. 3, 135–143 (zbMATH 1569.05141). On MMS graphs only; no packing results (judged from the zbMATH summary).
15. **July 2026.** External problem catalogue `jzone3/solving-math-problems` (entry `P21-hoffman-singleton-k50.md`), an automatically compiled catalogue rather than a mathematical publication. It lists five copies (Meszka and Šiagiová 2003) as the best known. This only reflects what web searches surfaced in 2026.

**Index checks:** OpenAlex lists three works citing source 2 (sources 1, 5, and 7); Semantic Scholar lists the same three, source 4, and the 2008 discussion-paper version of source 5. zbMATH Open: the query "Hoffman-Singleton packing" returns only source 2 (and one unrelated paper); none of the 33 zbMATH entries of M. Mačaj is about these packings. MathOverflow: no question found. math.SE: only question 69399.

## 3. Relation of our results to prior work

### Six-copy packings

| Result in [`paper/note.md`](note.md) | Relation to prior work |
|---|---|
| Six pairwise edge-disjoint copies (archived packings A–G; at least 14 non-isomorphic six-packings, all with a common automorphism $\alpha$ of order 7) | Not stated in any published source; very likely contained in Mačaj's unpublished list (source 11 and Section 1 above). No claim of priority is made. Explicit witnesses, exact verifier, and the Lean certificate for packing A are provided here. |
| No $\beta$ in the normaliser of $\langle \alpha \rangle$ gives seven copies $\beta^k(H_0)$; no $\alpha$-invariant decomposition contains a 3-chain or 4-chain | Special cases of source 11 and of Theorem A below. |
| Hand argument: at most five copies when all are invariant under $\mathbb{Z}_5 \times \mathbb{Z}_5$ with two regular orbits | Consistent with sources 4 and 13; a short argument likely familiar to those authors, included for self-containedness. |

### Seven-copy decomposition constraints

- **Theorem A (no decomposition has a common automorphism of order 7).** Covered by source 11 as part of "no common non-trivial automorphism" (and source 9 already announces an answer under the same condition without giving details). That earlier computation is unpublished and no proof is available. Theorem A in [`paper/note.md`](note.md) gives a separate, short, reproducible proof of the order-7 case: the 21 row-pair quotient equations $(*)$ alone have no solution, checked by two separate programs (`z7pattern.c` and `z7pattern_check.py`).
- **Lemma B ($\mathrm{Aut}(D)$ has no element of order 2 or 3).** Not found in any source. It does not follow from source 11: an element of order 2 in $\mathrm{Aut}(D)$ fixes 1, 3, 5, or 7 of the seven copies, an element of order 3 fixes 1, 4, or 7, and source 11 only excludes the case in which all seven copies are fixed. Lemma B's count of fixed edges covers every case. The argument is short and elementary; we found no mention of it in the literature.
- **Corollary C ($|\mathrm{Aut}(D)| \in \{1, 5, 7, 25\}$, four types `T7`, `T5K`, `T5F`, `T5R`; or $|\mathrm{Aut}(D)| \in \{1, 5, 7\}$, three types `T7`, `T5F`, `T5R` assuming source 11).** Not found in any source. Unconditionally, using Theorem A and the $\mathbb{Z}_5 \times \mathbb{Z}_5$ hand argument, we obtain $|\mathrm{Aut}(D)| \in \{1, 5, 7, 25\}$ and four symmetry types. Combining this with source 11 gives a stronger conclusion:
  - $K$, the subgroup of $\mathrm{Aut}(D)$ fixing every copy, is precisely the group of common automorphisms of all seven copies. Source 11 announces $K = 1$.
  - Then $\mathrm{Aut}(D)$ acts faithfully on the seven copies, so it embeds in $\mathrm{Sym}(7)$ (order $5040 = 2^4 \cdot 3^2 \cdot 5 \cdot 7$). By Lemma B, $|\mathrm{Aut}(D)| = 5^a \cdot 7^b$, so $|\mathrm{Aut}(D)| \in \{1, 5, 7, 35\}$. A group of order 35 is cyclic, and $\mathrm{Sym}(7)$ has no element of order 35 (a 5-cycle and a disjoint 7-cycle require 12 points). Hence **$|\mathrm{Aut}(D)| \in \{1, 5, 7\}$**.
  - Type `T5K` (an element of $K$) and the case $|\mathrm{Aut}(D)| = 25$ (which requires $|K| = 5$) are eliminated. **The remaining types are `T7`, `T5F`, and `T5R`**; any non-trivial $\mathrm{Aut}(D)$ is cyclic of order 5 or 7.

  This three-type statement rests on Mačaj's unpublished computation for $K = 1$. Without that assumption, our unconditional result has four types. Our own SAT run for `T5K` was undecided, so `T5K` is announced excluded (unpublished) and not checked independently here.
- **Delete-1 SAT exclusion (no decomposition shares five copies with any of the 14 six-packing representatives; 84 instances UNSAT).** Specific to our 14 explicit representatives; established with two SAT solvers (`kissat` and `CaDiCaL`), without DRAT proof objects.

## 4. Open questions regarding priority

- Whether Mačaj's unpublished list of largest packings with a common automorphism of order 7 contains six-copy packings, how many classes it contains, and whether any of our packings appear in it (his slides and any manuscript are not public).
- Whether a written version of his 2018–2020 results exists in proceedings, preprints, or thesis chapters (none was found).
- Whether anyone has found six copies by other means (without symmetry, or with other automorphism groups).
- Sources not checked: MathSciNet (subscription), the full paywalled texts of sources 1 and 2, Google Scholar citation lists, and slides of the talks in sources 9–12.
