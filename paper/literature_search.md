# Literature Search (2026-11-30): Balanced Weighing Matrices with Parameters (25,16,10)

**Date of search:** 2026-11-30  
**Subject:** Whether a balanced weighing matrix with parameters $(25,16,10)$ — equivalently a balanced generalized weighing matrix $\mathrm{BGW}(25,16,10;\mathbb{Z}_2)$ or a balanced $\mathbb{Z}_2$-signing of a symmetric $2$-$(25,16,10)$ design — or a classification of such matrices appears in the literature.

## Summary

To our knowledge no balanced weighing matrix with parameters $(25,16,10)$ appears in the literature. The case is undecided in Table 3.2 of de Launey's 1987 thesis and absent from the lists of Jungnickel and Kharaghani (2004) and Kharaghani, Pender and Suda (2022). One source that could be relevant, Gibbons and Mathon, *Ars Combinatoria* 23A (1987), could not be consulted.

## Necessary Conditions

The parameter triple $(v, k, \lambda) = (25, 16, 10)$ passes the known necessary conditions for a balanced weighing matrix:

- $\lambda = 10$ is even;
- $v = 25$ is odd and $k = 16 = 4^2$ is a square;
- $(v - k)^2 - (v - k) + 1 = 9^2 - 9 + 1 = 73 \ge 25$.

## Sources Consulted and Findings

1. **W. de Launey (1987).** PhD thesis, *"(O,G)-designs and applications"*, University of Sydney (1987), Table 3.2 (*"On the Existence of $\mathrm{BGW}(s,n,\lambda;G)$ Based on Non-Trivial $\mathrm{SBIBD}(s,n,\lambda)$, $s \le 50$"*): leaves $(25,16,10)$ blank in both the "Exist" and "Don't Exist" columns; a blank indicates that neither existence nor non-existence was known. The same thesis notes that Gibbons and Mathon *"tabulate existence results on signed non-trivial $\mathrm{SBIBD}(v,k;\lambda)$ with $v \le 40$"*.
2. **D. Jungnickel and H. Kharaghani (2004).** *Le Matematiche* **59** (2004), 225–261, which gives a list of the known parameters of balanced generalized weighing matrices (naming four sporadic cases: $\mathrm{BGW}(13,9,6)$ over $S_3$, $\mathrm{BGW}(15,7,3)$ and $\mathrm{BGW}(45,12,3)$ over $\mathbb{Z}_3$, and $\mathrm{BGW}(19,9,4)$ over $\mathbb{Z}_2$): $(25,16,10)$ is absent.
3. **H. Kharaghani, T. Pender, and S. Suda (2022) and related work.** *Combinatorica* **42** (2022) (`arXiv:2103.04583`), T. Pender's PhD thesis (University of Lethbridge, 2022; also Pender 2021, 2023), and the quasi-balanced weighing matrices paper (`arXiv:2202.01369`): $(25,16,10)$ is absent.
4. **Broad database and preprint search.** Searches of zbMATH Open, arXiv (2015–2026), preprint servers, and open-access papers and theses on balanced generalized weighing matrices, Bhaskar Rao designs, and weighing matrices found no construction and no non-existence result for $(25,16,10)$.
5. **Known $W(25,16)$ matrices are not balanced.** The weighing matrix $W(25,16)$ of Ben-Av, Dula, Goldberger, Kotsireas, and Strassler (*Discrete Math.* **347** (2024)) and a symmetric $W(25,16)$ posted in a public repository in October 2026 were checked by computation: their supports have pairwise row intersections $8$, $10$, and $12$, not constantly $10$. No circulant $W(25,16)$ exists: circulant weighing matrices of weight $16$ are classified (Arasu, Leung, Ma, Nabavi, and Ray-Chaudhuri, 2006; see also the table in Gordon, `arXiv:2501.14924`).
6. **Secondary accounts of Gibbons and Mathon (1987).** Four sources citing P. B. Gibbons and R. Mathon, *"Group signings of symmetric balanced incomplete block designs"*, *Ars Combinatoria* **23A** (1987), 123–134 directly — the zbMATH review (`Zbl 0625.05016`), de Launey (1992), Jungnickel and Kharaghani (2004), and Kharaghani, Pender, and Suda (`arXiv:2202.01369`) — credit it with settling symmetric generalized Bhaskar Rao designs for $v \le 19$ and with small non-existence results. None reports a $(25,16,10)$ result from it. This is indirect evidence only; the paper itself was not consulted.
7. **Method credit: W. de Launey (1992).** *"Signing balanced incomplete block designs over the group of order two"*, *J. Combin. Math. Combin. Comput.* **11** (1992), 73–82 (read in full). The $\mathrm{GF}(2)$ parity system used in this work is equation (3.2) of that paper, and searching inside its linear solution space is the approach described there (p. 77 notes that linear constraints reduce the search space for $(40,13,4)$ from $2^{468}$ to $2^{43}$ and for $(19,9,4)$ from $2^{144}$ to $2^{21}$).
8. **Design enumeration credit.** The complete enumeration of the $78$ symmetric $2$-$(25,9,3)$ designs (whose complements are the $78$ symmetric $2$-$(25,16,10)$ designs) is due to R. H. F. Denniston, *"Enumeration of symmetric designs $(25,9,3)$"*, *Annals of Discrete Mathematics* **15** (1982), 111–127, and was verified computationally by E. Spence (who makes the $40$ designs with non-trivial automorphism group available online).

## Sources Not Accessed

The following sources could not be consulted in full during this search:

- P. B. Gibbons and R. Mathon, *"Group signings of symmetric balanced incomplete block designs"*, *Ars Combinatoria* **23A** (1987), 123–134, and their paper in *J. Austral. Math. Soc. Ser. A* **42** (1987);
- the full chapter of D. de Caen, D. A. Gregory, and D. Pritikin, *"Minimum biclique partitions of the complete multigraph and related designs"*, in R. Rees (ed.), *Graphs, Matrices, and Designs*, Dekker (1993), pp. 93–119 (a search excerpt indicates unpublished computer results of R. Mathon for $(40,13,4)$, showing that unpublished signings of this kind existed);
- R. C. Mullin (1975) beyond its first two pages, and R. C. Mullin and R. G. Stanton (1975);
- the full paper of W. de Launey and D. G. Sarvate (1984);
- the *Handbook of Combinatorial Designs* chapter on balanced generalized weighing matrices;
- Y. J. Ionin and M. S. Shrikhande (2006, chapter 10) and W. de Launey and D. Flannery (2011);
- J. Seberry's tables;
- the journal versions of the two Kharaghani–Pender–Suda papers (the arXiv versions were read in full).
