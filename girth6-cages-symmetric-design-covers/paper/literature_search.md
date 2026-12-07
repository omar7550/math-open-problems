# Prior art for the balanced weighing matrices (checked 2026-11-30)

This sweep produced signed symmetric designs $M$ with entries $0, +1, -1$ and $M M^{\top} = M^{\top} M = k I$ (balanced weighing matrices; equivalently $\mathrm{BGW}(v,k,\lambda; \mathbb{Z}_2)$). The two explicit matrices included in this repository—parameters $(40,13,4)$ and $(31,16,8)$—were re-checked in exact integers by a separately written checker ([`second-check/REPLAY.md`](../second-check/REPLAY.md)). The $(25,16,10)$ balanced weighing matrices, which were only partly investigated here, are settled and documented in the separate repository [`omar7550/balanced-weighing-matrices-25-16-10`](https://github.com/omar7550/balanced-weighing-matrices-25-16-10).

This note documents what the literature says about the $(31,16,8)$ and $(40,13,4)$ matrices and about the $\mathrm{GF}(2)$ parity constraints; the limits of the search are listed at the end.

| $(v,k,\lambda)$ | support | status | decisive source |
|---|---|---|---|
| $(31,16,8)$ | complement of the point-hyperplane design of $\mathrm{PG}(4,2)$ | **Known since 1995**, even as a circulant matrix with this support | Arasu, Dillon, Jungnickel, Pott, "The solution of the Waterloo problem", *J. Combin. Theory Ser. A* 71 (1995) 316–331 |
| $(40,13,4)$ | points and planes of $\mathrm{PG}(3,3)$ | **Existence announced in 1993, no published matrix found** | de Caen, Gregory, Pritikin, "Minimum biclique partitions of the complete multigraph and related designs", in Rees (ed.), *Graphs, Matrices, and Designs*, Dekker 1993, pp. 93–119 |

## (31,16,8): known

Arasu, Dillon, Jungnickel and Pott characterise the Singer difference sets $D(d,q)$ (the complements of the point-hyperplane designs of $\mathrm{PG}(d,q)$) that admit a "Waterloo decomposition":

> "THEOREM. $D(d, q)$ admits a Waterloo decomposition if and only if $d$ is even."
> "The existence of such a decomposition is equivalent to the existence of a group invariant balanced weighing matrix."

With $d = 4, q = 2$ this is a circulant balanced weighing matrix on exactly the support used here. More generally a balanced weighing matrix with parameters $(2^{n+1}-1, 2^n, 2^{n-1})$ exists if and only if $n$ is even (for $n$ odd, $v$ is odd and $k$ is not a square). See also Arasu, Dillon, Leung, Ma, *J. Combin. Theory Ser. A* 94 (2001), and Gordon, [arXiv:2501.14924](https://arxiv.org/abs/2501.14924) (*J. Alg. Comb.* 63, 24, 2026). The question goes back to Mullin, "A note on balanced weighing matrices", *Lecture Notes in Math.* 452 (1975). The matrix of this work re-finds a known object; whether it is equivalent to the circulant one was not checked.

## (40,13,4): announced by Mathon, apparently never published

A search excerpt of the 1993 chapter of de Caen, Gregory and Pritikin reads:

> "A $\mathrm{BWH}(n,k,\lambda)$, or balanced weighing matrix with parameters $(n,k,\lambda)$ ... Since there exists a $\mathrm{BWH}(40,13,4)$ (R. Mathon, private communication) ..."

The full text of that chapter was not accessible, so this rests on the excerpt. No explicit matrix was found anywhere. The lists of known balanced generalized weighing matrices do not contain it: Jungnickel and Kharaghani (*Le Matematiche* 59 (2004) 225–261) give "a complete list of the known parameters" and name four sporadic cases, $\mathrm{BGW}(13,9,6)$ over $S_3$, $\mathrm{BGW}(15,7,3)$ and $\mathrm{BGW}(45,12,3)$ over $\mathbb{Z}_3$, and $\mathrm{BGW}(19,9,4)$ over $\mathbb{Z}_2$; Kharaghani, Pender and Suda (*Combinatorica* 42 (2022) 881–894, [arXiv:2103.04583](https://arxiv.org/abs/2103.04583)) write: "a known sporadic example is one with parameters $(19, 9, 4)$, constructed by Mathon". De Launey's 1987 thesis (Table 3.2) leaves the row $(40,13,4)$ blank. A group-invariant matrix with these parameters is impossible (Arasu, Jungnickel, Ma, Pott, *Discrete Math.* 147 (1995), abstract: Singer-parameter difference sets "never admit liftings to relative difference sets with $n = 2$"), so any example is non-invariant, as the one here is expected to be.

Moreover, $(40,13,4)$ was an open search problem in 1992: W. de Launey, "Signing balanced incomplete block designs over the group of order two", *J. Combin. Math. Combin. Comput.* 11 (1992) 73–82 (read in full), p. 77, writes: "Preliminary investigations using a computer show that the linear constraints reduce the search space when $(v, k, \lambda) = (40, 13, 4)$ from $2^{468}$ to $2^{43}$, and when $(v, k, \lambda) = (19, 9, 4)$ from $2^{144}$ to $2^{21}$."

Summary status for $(40,13,4)$: a $\mathrm{BW}(40,13,4)$ was announced by R. Mathon (private communication, cited by de Caen, Gregory and Pritikin 1993); to our knowledge no explicit matrix has been published. We make no claim of priority or novelty.

## Method credit: de Launey (1992)

A second literature check confirmed the verdicts above and noted that the $\mathrm{GF}(2)$ parity filter used in this work is equation (3.2) of W. de Launey, "Signing balanced incomplete block designs over the group of order two", *J. Combin. Math. Combin. Comput.* 11 (1992) 73–82, not an original device.

## Not accessed

The following sources were not consulted in full: Gibbons and Mathon, *Ars Combinatoria* 23A (1987) 123–134 and *J. Austral. Math. Soc. Ser. A* 42 (1987); the full de Caen–Gregory–Pritikin (1993) chapter; Mullin (1975) beyond its opening two pages, and Mullin–Stanton (1975); the full de Launey–Sarvate (1984) paper; the *Handbook of Combinatorial Designs* chapter on balanced generalized weighing matrices; Ionin and Shrikhande (2006, chapter 10); de Launey and Flannery (2011); Seberry's tables; the journal versions of the two Kharaghani–Pender–Suda papers (the arXiv versions [arXiv:2103.04583](https://arxiv.org/abs/2103.04583) and [arXiv:2202.01369](https://arxiv.org/abs/2202.01369) were read in full). One caution found on the way: the row "$(7,4) \to (31,16)$" of Table 1 in arXiv:2108.12593 should not be cited for $(31,16)$, since the construction would need a $W(5,4)$, which does not exist.
