# Non-Cardinality-Preserving Isomorphisms of Reduced Finitary Power Monoids and the Cancellative Dichotomy

This module resolves an open question of Salvatore Tringali and Weihao Yan from *Bulletin of the London Mathematical Society* **58** (2026), no. 7, Art. ID e70439 (`doi:10.1112/blms.70439`; `arXiv:2601.19592v2`), Section 3 (immediately following Corollary 3.3).

## Problem Statement

Quoted verbatim from Tringali and Yan (*Bull. London Math. Soc.* **58** (2026), no. 7, Art. ID e70439, Section 3):

> "It remains an open question whether Theorem 3.2 can be generalized to show that, for arbitrary monoids $H$ and $K$, every isomorphism from $\mathcal{P}_{\mathrm{fin},1}(H)$ to $\mathcal{P}_{\mathrm{fin},1}(K)$ is cardinality-preserving (the theorem yields a positive answer for sets of cardinality one or two); this remains unclear even in the cancellative case."

## Summary of Results

Full proofs and constructions are presented in [`paper.pdf`](paper.pdf).

1. **Sharp Negative Answer at Order 5 (Theorem 1.1):**
   - A $5$-element commutative monoid $H_2$ (an inflation of $\mathbb{Z}/2\mathbb{Z}$ with adjoined identity) satisfies $\operatorname{Aut}(H_2) = \{\operatorname{id}_{H_2}\}$ and $\operatorname{Aut}(\mathcal{P}_{\mathrm{fin},1}(H_2)) = \{\operatorname{id}, \tau\} \cong \mathbb{Z}/2\mathbb{Z}$, where $\tau$ is an involutive automorphism with trivial pullback $\operatorname{id}_{H_2}$ swapping a $3$-element set with a $4$-element set.
   - Conversely, whenever $\min(|H|, |K|) \le 4$, every isomorphism $\mathcal{P}_{\mathrm{fin},1}(H) \to \mathcal{P}_{\mathrm{fin},1}(K)$ is cardinality-preserving.
   - Adjoining a top element $u$ with $u^2 = 1$ (resp. $u^2 = u$) yields non-isomorphic $6$-element commutative monoids $H_6 \not\cong K_6$ with a non-cardinality-preserving isomorphism $\mathcal{P}_{\mathrm{fin},1}(H_6) \xrightarrow{\sim} \mathcal{P}_{\mathrm{fin},1}(K_6)$ shifting cardinalities $3 \leftrightarrow 4$ and $4 \leftrightarrow 5$.
2. **Unbounded Additive Distortion (Theorem 1.2):**
   - For every odd prime $p \ge 3$, the commutative inflation $H_p$ of $\mathbb{Z}/p\mathbb{Z}$ (order $2p+1$) yields an embedding $\operatorname{Sym}(2^p - p - 1) \hookrightarrow \ker(\operatorname{Aut}(\mathcal{P}_{\mathrm{fin},1}(H_p)) \to \operatorname{Sym}(H_p))$ realizing every swap of distinct sizes $k, \ell \in \{p+1, \dots, 2p-1\}$; taking $k = p+1$ and $\ell = 2p-1$ achieves additive distortion $p-2 \to \infty$ and ratio $(2p-1)/(p+1) \to 2$.
   - Taking $0$-direct unions of $r$ copies of $H_2 \setminus \{1_{H_2}\}$ gives commutative monoids $M_r$ of order $4r+2$ with involutive trivial-pullback automorphisms shifting cardinalities $2r+1 \leftrightarrow 3r+1$.
3. **Universal Cubic Distortion Bound (Theorem 1.3):**
   - For arbitrary monoids $H, K$, every isomorphism $f \colon \mathcal{P}_{\mathrm{fin},1}(H) \to \mathcal{P}_{\mathrm{fin},1}(K)$ and every $X \in \mathcal{P}_{\mathrm{fin},1}(H)$ satisfy $|X|^{1/3} \le |f(X)| \le |X^3| \le |X|^3$ (and $|f(X)| \le \binom{|X|+2}{3}$ when $H$ is commutative).
4. **Non-Abelian Infinite Torsion Cancellative Extension (Theorem 1.4):**
   - Prior results of Bhowmik and Tringali (`arXiv:2607.23301`, Proposition 2.4, for arbitrary non-torsion cancellative monoids), Rago (`arXiv:2510.17533`, Theorem 13 and Example 2, for finite abelian groups), and Peng and Deng (`arXiv:2611.10645`, Theorem 3.4, for infinite abelian torsion groups) together already settle cardinality preservation for all commutative cancellative monoids and all non-torsion cancellative monoids.
   - Extending this to the non-abelian torsion setting, we prove that for arbitrary (not necessarily commutative) infinite torsion cancellative monoids $H, K$, every isomorphism $\mathcal{P}_{\mathrm{fin},1}(H) \to \mathcal{P}_{\mathrm{fin},1}(K)$ is cardinality-preserving whenever $H$ (equivalently $K$) either has unbounded exponent or contains infinitely many elements of prime order—in particular, for every infinite locally finite group.

## Contents

- `paper.pdf` — Self-contained paper with complete proofs.
- `verify_power_monoid_cardinality.py` — Standalone exact-integer Python 3 verifier (zero external imports, zero floating-point arithmetic).
- `verify.sh` — End-to-end verification script checking SHA-256 checksums, PDF integrity, and all computational checks.
- `CHECKSUMS.sha256` — SHA-256 manifest for the module files.
- `LICENSE` — MIT License.

## Verification

### Prerequisites

- `Bash`
- `awk`
- `dirname`
- `grep`
- `sha256sum`
- Poppler utilities (`pdfinfo`, `pdftotext`)
- `Python 3`

### Running Verification

From this directory:

```bash
./verify.sh
```

The script resolves its own directory and may also be invoked from any working directory via `/path/to/verify.sh`.

## License

Released under the [MIT License](LICENSE).
