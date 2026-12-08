# Purely Non-Free Conformal Actions on Surfaces of Odd Genus

## Overview

This repository contains a mathematical paper (`paper.pdf`) and standalone zero-import exact integer verifier (`verify_gpnf_actions.py`) addressing the odd-genus maximal-order problem for purely non-free conformal group actions (*gpnf-actions*) on closed Riemann surfaces, raised by C. Bagiński, G. Gromadzki, and R. A. Hidalgo (*J. Algebra* **663** (2025), 630–651).

For a closed Riemann surface $X$ of genus $g \ge 2$, a conformal action of a finite group $G$ is *purely non-free* (gpnf) if every element of $G$ fixes at least one point of $X$. Let $\mu(g)$ denote the largest order of a finite group admitting a gpnf-action on genus $g$, and let $\mathcal{M}_{-}^d$ denote the set of accumulation points of $\{\mu(g)/(g+1) : g \ge 3 \text{ odd}\}$. In *J. Algebra* **663** (2025), Bagiński, Gromadzki, and Hidalgo proved $\mu(g) \ge 8g$ and $\mathcal{M}_{+}^d = \{8\}$ for even genera, proved $\mu(g) \ge 4g$ for odd genera (Theorem 4.9), stated the strict bound $\mu(g) < 8g$ for odd $g$ (Abstract and Section 1), conjectured that $\mu(g) = 4g$ for infinitely many odd $g$ (Conjecture 4.10), and remarked conditionally that Conjecture 4.10 would imply $\mathcal{M}_{-}^d = \{4\}$ and $\mathcal{M}^d = \{4, 8\}$ (Remark 5.5).

This work refutes Conjecture 4.10 for every genus $g \ge 2$, disproves the stated bound $\mu(g) < 8g$ for odd $g$ (as well as Theorem 2(2) of Hidalgo and Leyca, `arXiv:2610.17405`), and independently disproves the singleton conclusion $\mathcal{M}_{-}^d = \{4\}$ by determining $\mu(g)$ exactly on an infinite family of odd-genus progressions. Determining $\mu(g)$ for arbitrary odd $g$ and characterizing the full derived set $\mathcal{M}_{-}^d$ remain open.

## Main Results

1. **Refutation of Conjecture 4.10 and unified odd-genus lower bounds (Theorem 1.1, Section 3):**
   - As an immediate consequence of the classical cyclic $(0; 2, 2g+1, 4g+2)$-action of $C_{4g+2}$ (Wiman 1895; Harvey 1966; Nakagawa 1984, Theorem 1), whose gpnf property follows from Bagiński–Gromadzki–Hidalgo (2017) and Hidalgo–Leyca (2026, §2.5), we have $\mu(g) \ge 4g + 2 > 4g$ for **all** $g \ge 2$, refuting Conjecture 4.10 for every genus.
   - For every $b \ge 3$ with $b \equiv 3 \pmod 4$ and every odd $m \ge 1$ with $\gcd(m, b) = 1$ and $(b, m) \neq (3, 1)$, the group $D_{2m} \times C_b$ admits a gpnf $(0; 2, 2b, bm)$-action on odd genus $g = \frac{b-1}{2} m$ of order $\frac{4b}{b-1} g$ (taking $b = 3$ gives $\mu(g) \ge 6g$ for all odd $g \equiv 1, 5 \pmod 6$, $g \ge 5$). For $m = 1$, $D_2 \times C_b \cong C_{2b}$ reduces to the classical cyclic action credited above; for every odd $m > 1$, writing $D_{2m} \times C_b \cong G_s^0(bm)$ with $s \in \{2, \dots, bm - 2\}$, $s \equiv -1 \pmod m$, and $s \equiv 1 \pmod b$, this minimal-genus gpnf action appears in Hidalgo–Leyca (2026, Theorems 5 and 9, Proposition 2), and the order-$6g$ case for $g \equiv 5 \pmod 6$ appears in Schweizer (2017, Theorem 4.3).
   - For every $m \equiv 7 \pmod{12}$ all of whose prime divisors are $\equiv 1 \pmod 3$, the Frobenius group $C_m \rtimes_\omega C_3$ admits a gpnf $(0; 3, 3, m)$-action on odd genus $g = (m-1)/2 \equiv 3 \pmod 6$ of order $6g + 3$. For the prime subfamily ($m \equiv 1 \pmod 3$ prime), the surface-kernel epimorphisms were constructed by Dutta, Patra, and Chetiya (1997), with signature, minimum-genus, and cyclic-subgroup descriptions established by Weaver (2001, Theorem 3.1 and Corollary 4.2); Theorem 1.1(c) extends this uniformly to composite $m$.

2. **Refutation of $\mu(g) < 8g$ for odd $g$ and of Hidalgo–Leyca Theorem 2(2) (Theorem 1.2, Section 3):**
   - For every $q = 2^k$ ($k \ge 3$), the affine group $\mathrm{AGL}(1, q)$ acts gpnf with signature $(0; 2, q-1, q-1)$ on odd genus $g = 1 + \frac{q(q-5)}{4}$, and the simple group $\mathrm{PSL}(2, q)$ acts gpnf with signature $(0; 2, q-1, q+1)$ on odd genus $g = 1 + \frac{q(q^2 - 4q - 1)}{4}$.
   - At $k = 3$ ($q = 8$), $\mathrm{AGL}(1, 8)$ attains $|G| = 56 = 8g$ on odd genus $g = 7$ and $\mathrm{PSL}(2, 8)$ attains $|G| = 504 = 8g$ on odd genus $g = 63$ (matching entries `T7.10` and `T63.6–T63.8` of Conder's triangle-group catalog; `AGL(1, 16)` at $g = 45$ matches `T45.31`), disproving $\mu(g) < 8g$ for odd $g$.
   - The genus-$63$ gpnf $(0; 2, 7, 9)$-action of $\mathrm{PSL}(2, 8)$ also disproves Theorem 2(2) of Hidalgo–Leyca (2026), since its signature is not $(0; 2, 4, n)$, $g - 1 = 62 = 2 \cdot 31$ is divisible by $31 \notin \{2, 3, 5, 7, 11, 13, 19, 23, 29, 47\}$, and yet $|G| = 504 > 496 = 8(g - 1)$.

3. **Normal Centralizer Collapse (Theorem 1.3, Section 4):**
   - A structural theorem for gpnf $(0; m_1, m_2, m_3)$-groups having a prime-power divisor $\ell^a \mid m_3$ with $\ell^a / \gcd(\ell^a, k!) > \max(m_1, m_2)$ (where $k = [G : \langle z \rangle]$), proving solvability of $H = C_G(N_\ell)$ (via Lemma 3.6 of Bagiński–Gromadzki–Hidalgo 2025), full collapse $H = \langle z \rangle$ whenever $\gcd(m_1, m_2) \in \{1, 2\}$, and a sharp dichotomy when $\gcd(m_1, m_2) = 3$ (via Lemma 4.2, an elementary abelian specialization of Lemma 3.8 of Bagiński–Gromadzki–Hidalgo 2025).

4. **Exact odd-genus values and infinitude of $\mathcal{M}_{-}^d$ (Theorem 1.4, Section 5):**
   - For every prime $p \equiv 3 \pmod 4$, there exist infinitely many primes $q > Q_0(p)$ in an explicit coprime residue class such that the odd genus $g = 2q + 1$ satisfies $\mu(g) = \frac{4p}{p-1} g$ exactly.
   - Consequently, $\{4\} \cup \{\frac{4p}{p-1} : p \equiv 3 \pmod 4 \text{ prime}\} \subseteq \mathcal{M}_{-}^d$, so $\mathcal{M}_{-}^d$ is infinite, contains $6$, and has $4$ as a limit point of $\mathcal{M}_{-}^d \setminus \{4\}$, independently disproving the singleton conclusion $\mathcal{M}_{-}^d = \{4\}$ proposed conditionally in Remark 5.5 of Bagiński–Gromadzki–Hidalgo (2025).

## Repository Contents

- `paper.pdf` — Complete mathematical paper containing all proofs (Sections 1–5) and computational verification summary (Section 6).
- `verify_gpnf_actions.py` — Standalone zero-import exact integer Python 3 script implementing Checks 1–7 from Section 6 of `paper.pdf`: Wiman cyclic actions for $2 \le g \le 40$, $10$ dihedral–cyclic cases, $7$ Frobenius cases, exhaustive $\mathrm{AGL}(1, 8)$ and $\mathrm{AGL}(1, 16)$ gpnf checks, exhaustive $\mathrm{PSL}(2, 8)$ gpnf check plus $\mathrm{PSL}(2, 16)$ generation and $\mathrm{PSL}(2, 32)$ triple/trace checks, exhaustive $2$-group obstruction checks for $t \in \{2, 3, 4\}$, and CRT/coprimality/sample-prime checks ($q > 64p^3$, below the asymptotic threshold $Q_0(p)$) for $p \in \{3, 7, 11, 19, 23, 31\}$.
- `verify.sh` — Reproducible verification script checking SHA-256 integrity, PDF metadata and text markers, and running `verify_gpnf_actions.py`.
- `CHECKSUMS.sha256` — SHA-256 checksums for the release files.
- `LICENSE` — MIT License.

## Verification

### Prerequisites

- `Bash`, `awk`, `dirname`, `env`, `grep`, `sha256sum`
- Poppler utilities (`pdfinfo`, `pdftotext`)
- `Python 3` (standard runtime only; `verify_gpnf_actions.py` uses zero imports)

### Running the Verifier

`verify.sh` can be executed from the package directory or from any other working directory via its path (for example, `./verify.sh` or `/path/to/verify.sh`):

```bash
./verify.sh
```

## License

MIT License — see `LICENSE`.
