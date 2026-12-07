# Literature Search (2026-11-30): Nonexistence of $\mathrm{BH}(19,15)$

**Date of search:** 2026-11-30  
**Subject:** Whether the nonexistence of Butson Hadamard matrices $\mathrm{BH}(19,15)$ is already known, announced, claimed, or implied by a published theorem.

---

## Summary Verdict Table

| # | Area Checked | Verdict | Key Finding |
|---|---|---|---|
| 1 | Reference paper (`arXiv:2611.24322`) | `NOT_FOUND` | Only `v1` (2026-11-18) exists. Zero mention of $n = 19$, order 19, $\mathrm{BH}(19,15)$, or ongoing computations; Remark 2.10 only notes general difficulty as $n$ grows. |
| 2 | arXiv since 2026-11-01 (`math.CO`, `math.NT`, `quant-ph`, `cs.IT`, `cs.DM`) | `NOT_FOUND` | No new preprint or revision addresses $\mathrm{BH}(19,15)$ or order 19 over 15th roots of unity. |
| 3 | Authors (Szöllősi, Bruzda, D. Czifra, I. Nagy, G. P. Nagy, Lampio, Östergård) | `NOT_FOUND` | Homepages, ORCID, Researchmap, 2025–2026 talk slides/abstracts, and GitHub repos contain no claim or announcement for $\mathrm{BH}(19,15)$. |
| 4 | Aalto wiki ("Butson Home" / "Matrices up to monomial equivalence") | `NOT_FOUND` | Cell `(19, 15)` remains `"U"` as of version 33 (`2026-11-23`), when `(16, 15)` and `(17, 15)` were updated to `0`. No data or `NONEX` file for `(19, 15)` exists. |
| 5 | Catalogue of complex Hadamard matrices (old & migrated) | `NOT_FOUND` | Main catalogue stops at $N=16$ (plus $L_{21}^{(0)}$); migrated catalogue (`v.2026.11.28`) lists 25 entries at $N=19$ ($F_{19}$ plus 24 non-Butson/isolated matrices), with no note on 15th roots. |
| 6 | Published theorems that could exclude $(19,15)$ | `NOT_FOUND` | None of the classical or 2021–2026 general nonexistence theorems excludes $\mathrm{BH}(19,15)$ (full arithmetic verified below). Only group-invariant/circulant $\mathrm{BH}(\mathbb{Z}_{19}, 15)$ is excluded. |
| 7 | Other claims (MO, Math.SE, Zenodo, GitHub, OEIS, public problem trackers) | `NOT_FOUND` | No public claim, proof, code, or tracker entry found for $\mathrm{BH}(19,15)$. |
| 8 | Neighbours $\mathrm{BH}(15,12)$ and $\mathrm{BH}(17,12)$ since 2020 | `PARTIAL` | Both remain `"U"` (open) with no existence/nonexistence claims since 2020; `arXiv:2511.11230` (2025/2026) explicitly documents a negative obstacle for $(15,12)$ under its positive-definite criterion. |

---

## Detailed Evidence

### 1. The Reference Paper Itself (`arXiv:2611.24322`)

- **Verdict:** `NOT_FOUND`
- **URL:** `https://arxiv.org/abs/2611.24322` (PDF `https://arxiv.org/pdf/2611.24322`, TeX source `https://arxiv.org/e-print/2611.24322`)
- **Date accessed:** 2026-11-30
- **Bibliographic details & version check:**
  - Title: *Power projections, Gram structures, and finite-field lifting of Butson Hadamard matrices*
  - Exact authors on the paper: **Wojciech Bruzda, Domonkos Czifra, Ilona Nagy, and Ferenc Szöllősi** (note: the coauthors are Domonkos Czifra and Ilona Nagy, not Dániel Czifra and Gábor P. Nagy; all of these names are checked in Item 3).
  - Submission history: only `[v1]` exists (`Wed, 18 Nov 2026 12:25:41 UTC`). No `v2` exists.
- **Full-text and TeX-source search:** Both the extracted PDF (`535` lines) and the LaTeX source (`main.tex`, including comments) were read in full.
  - Mentions of `order 19`, `n = 19`, `BH(19,15)`, `"larger orders"`, `"in preparation"`, `"forthcoming"`, or ongoing/running computations: **none** (0 matches; the only occurrence of `19` in `main.tex` is in reference/page/year/grant numbers).
  - All sentences discussing generalizations, other pairs $(n, q)$, or future directions are quoted verbatim below:
    - **Remark 2.5 (p. 4):**
      > "While we do not rely on these observations, these can be useful during the study of other pairs $(n, q)$. See also Table 1."
    - **Remark 2.10 (p. 6, verbatim in full):**
      > "Remark 2.10. We are confident that similar nonexistence results can be obtained for other suitably chosen pairs $(n, q)$ as well by simply following our approach. However, as $n$ grows, it becomes increasingly difficult to analyse (and cumbersome to document) the arising projection matrices (cf. (2)), and it seems that new ideas are required for further significant progress."
    - **Remark 3.5 (p. 8, verbatim in full):**
      > "Remark 3.5. Proposition 3.2 has further applications. For example, a $\mathrm{BH}(50, 3 \cdot 29)$ matrix would lead to a cube root projection matrix $A$ which corresponds to an existing strongly regular graph with parameters $(50, 7, 0, 1)$: the Hoffman–Singleton graph [5]. Unfortunately, a very similar lifting argument with minor modifications as described in Lemma 2.7 shows that no such Butson matrix can exist. It would be interesting to see a case where this lifting works and leads to a new Butson matrix."

---

### 2. arXiv Since 2026-11-01 (`math.CO`, `math.NT`, `quant-ph`, `cs.IT`, `cs.DM`)

- **Verdict:** `NOT_FOUND`
- **URLs queried:** arXiv API (`https://export.arxiv.org/api/query`) on 2026-11-30 with queries:
  1. `all:Butson` sorted by `submittedDate` and by `lastUpdatedDate`
  2. `all:Butson AND (cat:math.CO OR cat:math.NT OR cat:quant-ph OR cat:cs.IT OR cat:cs.DM)`
  3. `all:"complex Hadamard"` sorted by `submittedDate`
  4. `all:Hadamard AND all:"roots of unity"` sorted by `lastUpdatedDate`
  5. `all:"BH(19"` and `all:"order 19" AND all:Hadamard`
  6. `(cat:math.CO OR cat:math.NT OR cat:quant-ph OR cat:cs.IT OR cat:cs.DM) AND all:Hadamard AND submittedDate:[202611010000 TO 202611302359]` (34 papers returned; all titles checked)
- **Five newest arXiv papers matching `all:Butson` (submitted date descending):**
  1. `2026-11-27` — `arXiv:2611.37355v1` (`math.QA`, `math-ph`): *Wakimoto-type realization via BV quantization* — Taichi Yano (matches author surname "Butson and Yoo" in chiral field theory, unrelated to Butson Hadamard matrices).
  2. `2026-11-23` — `arXiv:2611.31067v1` (`math.CO`): *$k$-ary Legendre pairs* — Ilias S. Kotsireas, Huaning Liu, Arne Winterhof (constructs $\mathrm{BH}(2p, 2\ell+2)$ from $p$-ary Legendre pairs; unrelated to $\mathrm{BH}(19,15)$).
  3. `2026-11-18` — `arXiv:2611.24322v1` (`math.CO`): *Power projections, Gram structures, and finite-field lifting of Butson Hadamard matrices* — Wojciech Bruzda, Domonkos Czifra, Ilona Nagy, Ferenc Szöllősi (the reference paper).
  4. `2026-11-15` (updated `2026-11-23`) — `arXiv:2611.20136v2` (`math.CO`, `math.OA`, `math.QA`, `quant-ph`): *An isolated complex Hadamard matrix with nonzero defect* — Shannon Hall, Remus Nicoara (concerns $\mathrm{BH}(13,6)$; unrelated to $(19,15)$).
  5. `2026-11-13` — `arXiv:2611.18296v1` (`math.CO`): *From Butson Hadamard switching to graph switching and back* — Aida Abiad, Ronan Egan, Stef Mohnen (switching operations; unrelated to $(19,15)$).
  *(The next newest `math.CO` Butson paper is `2026-10-20`, `arXiv:2610.28394v1`: "On complete morphisms of Butson Hadamard matrices" by Ronan Egan and Pádraig Ó Catháin; also `2026-09-10` updated `2026-11-13`, `arXiv:2609.11796v2` (`quant-ph`), "Absolutely Maximally Entangled States for Odd Prime Power Local Dimension" by M. Hontarenko and K. Życzkowski.)*
- **Other November 2026 complex-Hadamard / roots-of-unity papers inspected:**
  - `arXiv:2611.21871v1` (`2026-11-16`, `math.OA`, `math.CO`): *Obstructions to Hadamard Deformations of Fourier Matrices* — Shuler Hopkins, Remus Nicoara.
  - `arXiv:2611.27591v1` (`2026-11-20`, `math.CO`): *Determinantal upper bounds for ternary matrices* — Akihiro Munemasa, Guillermo Núñez Ponasso.
  - `arXiv:2611.19809v1` (`2026-11-15`, `quant-ph`, `math.CO`): *No complete set of mutually unbiased bases in $\mathbb{C}^6$ without Fourier vanishing*.
  - `arXiv:2611.18232v1` (`2026-11-13`, `quant-ph`): *Maximally Entangled Mutually Unbiased Bases in Bipartite Systems of Unequal Prime Dimensions* — B. S. Damski, K. Życzkowski.
  - `arXiv:2611.06917v1` (`2026-11-04`, `quant-ph`, `math.CO`): *Using topology to reveal all mutually unbiased bases in dimension six*.
- **Queries for `"BH(19"` and `"order 19" AND Hadamard`:**
  - `all:"BH(19"` returned only an astrophysics paper (`1703.05299v2`).
  - `all:"order 19" AND all:Hadamard` returned only `1204.5166v1` (Ferenc Szöllősi, *A note on the existence of $\mathrm{BH}(19,6)$ matrices*, 2012).

---

### 3. The Authors (Homepages, Profiles, Talks, Theses, GitHub)

- **Verdict:** `NOT_FOUND`
- **Date accessed:** 2026-11-30
- **Ferenc Szöllősi** (Shimane University; ORCID `0000-0002-7792-1049`):
  - Homepages: `https://www.math.shimane-u.ac.jp/~szollosi/` and `https://www.math.shimane-u.ac.jp/~szollosi/index_en.html` (last updated April 1, 2025; links updated to 2026 materials), plus `CV-EN.pdf`, `BHPosterB5.pdf` (order 94 complex Hadamard matrix, `arXiv:2603.09572`), and `DMA2026.pdf`.
  - Researchmap API (`https://api.researchmap.jp/szollosi`, modified `2026-07-08`): lists 2025–2026 talks:
    - `2026-03-21`: *Hadamard matrices 111* (Algebraic Combinatorics Mini-Workshop)
    - `2026-03-17`: *Towards new constructions of Butson-type Hadamard matrices* (International Workshop on Discrete Mathematics and Algorithms 2026, Matsue, Japan) — full PDF `https://www.math.shimane-u.ac.jp/~szollosi/DMA2026.pdf` downloaded and read via `pdftotext -layout` (17 slides; concerns $\mathrm{BH}(94,4)$ / order-94 complex Hadamard matrix; open problems slide lists only orders 668 and 118, no mention of $\mathrm{BH}(19,15)$).
    - `2025-06-18`: *On Hadamard matrices appearing in MUB triplets* (41st Symposium on Algebraic Combinatorics)
    - `2025-05-30`: *Old and new results on Hadamard matrices of order 6* (Hadamard 2025, Sevilla) — full slides PDF (`Szollosi.pdf`, 21 slides) downloaded and read; no mention of $\mathrm{BH}(19,15)$.
  - ORCID works (`2026–2027`): *A nonexistence criterion and new constructions for Butson Hadamard matrices* (`arXiv:2511.11230`), *A complex Hadamard matrix of order 94* (`arXiv:2603.09572`), *Sets of equiangular lines in dimension 18 constructed from $A_{53}\oplus A_{14}$*.
  - Mathematics Days in Sofia (July 2026): co-organizer of mini-workshop *Spherical Codes and Designs*; no Butson/order-19 announcement found.
- **Wojciech Bruzda** (Center for Theoretical Physics, Polish Academy of Sciences; ORCID `0000-0001-9743-7927`; GitHub `matrix-toolbox`):
  - Homepage & publications/talks: `https://chaos.if.uj.edu.pl/~wojtek/` and `https://chaos.if.uj.edu.pl/~wojtek/publications/index.html` (last updated `2026-11-24`). Lists `arXiv:2611.24322` as his newest preprint; lists no follow-up or "in preparation" Butson paper.
  - 2025–2026 talks inspected:
    - `2026-11-24` (CraBaBa 2026, Kraków): slides `https://chaos.if.uj.edu.pl/~wojtek/publications/xi_20261124.pdf` downloaded and read via `pdftotext -layout` (15 slides, titled *Equi-Entropic Maps for Multipartite Quantum States*, based on `arXiv:2607.25954`; zero mention of Butson matrices or order 19).
    - `2026-10-20` (CETEF-26, Poznań) and `2026` (CEQIP 2026, Mikulov, "soon"): no slides posted.
    - `2025-05-29` (Hadamard 2025, Sevilla): slides `Bruzda.pdf` (*Isolated (complex) Hadamard Matrices*, 16 slides) downloaded and read; zero mention of $\mathrm{BH}(19,15)$.
  - GitHub (`https://github.com/matrix-toolbox`): 9 repositories checked (`chm`, `AME_4_6`, `defect`, `GAME`, `MARS.COM`, `matrix-toolbox.github.io`, `QMC-DMP`, `VMPOMC`, `x86`). Recent commits to `matrix-toolbox/chm` through `2026-11-29` concern $A_{11}$, `matrices.js`, and appendix F/G; nothing on $\mathrm{BH}(19,15)$.
- **Domonkos Czifra** (HUN-REN Alfréd Rényi Institute of Mathematics / PhD student at BME; ORCID `0009-0007-6019-2357`; also searched **Dániel Czifra**):
  - MSc from ELTE; started PhD studies at BME Mathematics Doctoral School in 2025 under Máté Matolcsi. No completed doctoral thesis exists in public repositories.
  - Known 2025–2026 combinatorics papers: `arXiv:2511.11230` (with M. Matolcsi and F. Szöllősi, *J. Algebraic Combin.* 64 (2026), art. 29) and `arXiv:2611.24322` (reference paper). No mention of $\mathrm{BH}(19,15)$ found in either paper or in any conference/seminar listing.
  - Searches for `"Dániel Czifra"` + Butson/Hadamard returned no matches.
- **Ilona Nagy** (HUN-REN Rényi Institute & BME, `https://math.bme.hu/~nagyi/`; ORCID `0000-0002-9565-7827`) and **Gábor P. Nagy** (BME/SZTE, `https://math.bme.hu/~nagyg/`, `https://www.math.u-szeged.hu/~nagyg/`):
  - `math.bme.hu/~nagyi/` lists only teaching pages and Mathematica notebooks; no preprints or talks on $\mathrm{BH}(19,15)$.
  - `math.bme.hu/~nagyg/` and `math.u-szeged.hu/~nagyg/` list no 2025–2026 Butson Hadamard papers or talks.
- **Pekka H. J. Lampio** and **Patric R. J. Östergård** (Aalto University):
  - Östergård's homepage (`https://users.aalto.fi/~pat/`, updated `2025-11-24`) and publications list (`https://users.aalto.fi/~pat/patric_pub.html`): newest complex Hadamard paper is Östergård & Valtonen, *Equivalence of complex Hadamard matrices*, *J. Algebraic Combin.* 64 (2026), Paper No. 20 (`arXiv:2609.21653`). No paper on $\mathrm{BH}(19,15)$.
  - Lampio maintains the Aalto Butson wiki (see Item 4) and spoke at Hadamard 2025 on *Classification of weighing matrices* (`Lampio.pdf` downloaded and read; no mention of $\mathrm{BH}(19,15)$).
- **Hadamard 2025 conference booklet & slides** (`https://gestioneventos.us.es/hadamard2025`, May 26–30, 2025, Sevilla):
  - Downloaded and extracted `Book_of_abstracts.pdf` (2500 lines) and 11 individual talk slide PDFs (`Bruzda.pdf`, `Egan.pdf`, `Karol.pdf`, `Kharaghani.pdf`, `Kotsireas.pdf`, `Lampio.pdf`, `Matolcsi.pdf`, `OCathain.pdf`, `Svob.pdf`, `Szollosi.pdf`, `Valtonen.pdf`) with `pdftotext -layout`. Full-text regex search across all of them for `(19,15)`, `(15,12)`, `(17,12)`, `(16,15)`, `(17,15)`, `BH(19`, `BH(15`, `BH(17` returned **0 matches**.

---

### 4. The Aalto Wiki ("Butson Home")

- **Verdict:** `NOT_FOUND` (status remains `"U"`)
- **URLs:**
  - Table page: `https://wiki.aalto.fi/spaces/Butson/pages/120482304/Matrices+up+to+monomial+equivalence`
  - Overview page: `https://wiki.aalto.fi/display/Butson/Butson+Home`
  - Confluence REST metadata: `https://wiki.aalto.fi/rest/api/content/120482304?expand=history,history.lastUpdated,version`
  - Attachment inventories: `https://wiki.aalto.fi/rest/api/content/120482261/child/attachment?limit=200` (67 files) and `https://wiki.aalto.fi/rest/api/content/122454628/child/attachment?limit=100` (33 files)
- **Date accessed:** 2026-11-30
- **Last change metadata (verbatim from REST API & HTML):**
  - Page version: `33`
  - Last modified: `2026-11-23T11:50:07.678+02:00` by `Pekka Lampio` (HTML `aria-label='modified on Nov 23, 2026, select to show changes'`).
  - The interactive HTML history/diff views (`/pages/viewpreviousversions.action?pageId=120482304` and `/pages/diffpagesbyversion.action?...`) return `"Login required: Page history, version comparison and PDF or Word export are available to logged-in users only."` However, the attachment timestamps on `NONEX-BH-16-15.txt` (`modificationDate=1795427040346`, i.e., `2026-11-23T09:44:00Z`) and `NONEX-BH-17-15.txt` (`modificationDate=1795427082900`, i.e., `2026-11-23T09:44:42Z`) confirm that the `2026-11-23` edit updated `(16,15)` and `(17,15)` to `0` based on `arXiv:2611.24322v1`.
- **Verbatim HTML cell for $n = 19, q = 15$ (row `19`, column `15`):**
  ```html
  <td class="highlight-grey confluenceTd" style="text-align: center;" colspan="1" data-highlight-colour="grey">U</td>
  ```
  Legend verbatim: `"or 'U' which means existence is unknown."`
- **Verbatim contents of the two newly added `2026-11-23` nonexistence files (for context):**
  - `NONEX-BH-16-15.txt`: `"The BH(n=16,q=15) case is nonexistent. This is established by Theorem 2.9 in the paper \"Power projections, Gram structures, and finite-field lifting of Butson Hadamard matrices\" by Wojciech Bruzda, Domonkos Czifra, Ilona Nagy, and Ferenc Szöllősi published in arXiv on Nov 18, 2026 (arXiv:2611.24322v1 [math.CO])."`
  - `NONEX-BH-17-15.txt`: `"The BH(n=17,q=15) case is nonexistent. This is established by Corollary 3.4 in the paper ... (arXiv:2611.24322v1 [math.CO])."`
- **Data file check for $(19, 15)$:**
  - Direct probes for `BH-19-15.txt`, `BH-19-15.zip`, and `NONEX-BH-19-15.txt` all returned HTTP `404`.
  - Complete REST attachment listings for both container pages (`120482261` and `122454628`) contain **no** file for `(19, 15)` (for $n = 19$, only `NONEX-BH-19-10.txt` and `NONEX-BH-19-14.txt` exist).

---

### 5. Catalogue of Complex Hadamard Matrices (Bruzda, Tadej, Życzkowski)

- **Verdict:** `NOT_FOUND`
- **URLs:**
  - Original URL: `https://chaos.if.uj.edu.pl/~karol/hadamard/` (last updated `v.2026.08.17`; displays a banner: *"The Catalog has been migrated to `https://matrix-toolbox.github.io/chm/`. This version is outdated and no longer updated! (2026-08-17)"*)
  - Migrated active catalogue: `https://matrix-toolbox.github.io/chm/` (`v.2026.11.28`), including `news.html`, `browse.html`, `appendix.html`, `literature.html`, `theory.html`, and the master dataset `https://raw.githubusercontent.com/matrix-toolbox/chm/main/matrices.js` (`4619` entries).
- **Date accessed:** 2026-11-30
- **Findings for $N = 19$:**
  - The main index table (`index.html`) on both the old and migrated sites covers orders $N = 2, \dots, 16$ plus one oversized example $L_{21}^{(0)} \in \mathrm{BH}(21,3)$; it has **no** main-table section for $N = 19$.
  - In the migrated catalogue's combined table (`matrices.js` / `browse.html` / appendices), there are **25** entries with `n = 19`:
    - 1 Butson entry: `F19` (Appendix C, symmetric isolated Fourier matrix, `q = 19`, comment `"BH(19, 19)"`).
    - 2 block-circulant isolated matrices (Appendix E): `LH_19_0_919` and `VH_19_0_1711`.
    - 22 bordered group-developed isolated matrices (Appendix F): `GH_19_0_*` over groups of order 18 (`D9`, `DihZ3xZ3`, `Z2xZ3xZ3`, `Z2xZ9`, `Z3sZ6`).
  - There is **no** entry, comment, or literature note regarding $\mathrm{BH}(19,15)$ or 15th roots of unity at $N = 19$. For Butson-type classifications for $2 \le N \le 21$, both pages simply link out to Aalto's *Butson Home*.

---

### 6. Published Theorems That Could Already Exclude $\mathrm{BH}(19,15)$

- **Verdict:** `NOT_FOUND` (no published general theorem excludes arbitrary $\mathrm{BH}(19,15)$).
- **Date accessed:** 2026-11-30
- **Theorem-by-theorem check with arithmetic for $n = 19$, $q = 15 = 3 \cdot 5$:**

1. **Lam & Leung (2000)** (*On Vanishing Sums of Roots of Unity*, J. Algebra 224, 91–109, Theorem 5.2 & Corollary 3.4; cited via `arXiv:1707.02287` Theorem 2.2 & Lemma 3.2):
   - *Criterion:* An $n$-term vanishing sum in $\Omega_q$ (with prime divisors $p_1, \dots, p_r$ of $q$) exists iff $n \in \sum_{i=1}^r \mathbb{Z}_{\ge 0} p_i$.
   - *Arithmetic for $(19,15)$:* $q = 3 \cdot 5$, and $19 = 3 \cdot 3 + 5 \cdot 2$ (unique nonnegative integer solution $(a,b) = (3,2)$).
   - *Applies?* **No** — does not exclude $(19,15)$ (rather, it guarantees that every row quotient decomposes uniquely into three $3$-cycles and two $5$-cycles).

2. **de Launey (1984)** (*On the Non-Existence of Generalised Hadamard Matrices*, J. Statist. Plann. Inference 10, 385–396; cited via `arXiv:1110.5590`, `arXiv:1707.02287`, and Aalto `NONEX` files) — determinant and self-conjugacy conditions:
   - *Determinant norm condition:* Any $H \in \mathrm{BH}(n, q)$ satisfies $\det(H) \in \mathbb{Z}[\zeta_q]$ and $|\det(H)|^2 = \det(H)\overline{\det(H)} = n^n$.
   - *Arithmetic for $(19,15)$:* Since $19 \equiv 1 \pmod 3$, $19$ splits in the Eisenstein integers $\mathbb{Z}[\omega] = \mathbb{Z}[\zeta_3] \subset \mathbb{Z}[\zeta_{15}]$:
     $$|5 + 2\omega|^2 = 5^2 - 5\cdot 2 + 2^2 = 25 - 10 + 4 = 19.$$
     Thus $\alpha = (5 + 2\omega)^{19} \in \mathbb{Z}[\zeta_{15}]$ solves $\alpha\bar\alpha = 19^{19}$.
   - *Self-conjugacy condition:* For $p = 19$ and $q = 15$, $\gcd(19,15) = 1$, $19 \equiv 4 \pmod{15}$, and $4^2 = 16 \equiv 1 \pmod{15}$, so the subgroup $\langle 19 \rangle = \{1, 4\} \subset (\mathbb{Z}/15\mathbb{Z})^\times$ has order $2$ and does **not** contain $-1 \equiv 14 \pmod{15}$. Hence $19$ is **not** self-conjugate modulo $15$.
   - *Applies?* **No**.

3. **Brock (1988)** (*Hermitian Congruence and the Existence and Completion of Generalized Hadamard Matrices*, J. Combin. Theory Ser. A 49, 233–261, Theorems 2.5, 3.1, 4.2; verified via `arXiv:1407.6548` Section 3):
   - *Criterion:* If $\mathrm{BH}(n, q)$ exists for odd $n$, then $n I_n$ is Hermitian congruent to $I_n$ over $\mathbb{Q}(\zeta_q)$, requiring $\alpha\bar\alpha = n$ for some $\alpha \in \mathbb{Q}(\zeta_q)$ (Theorem 2.5). In particular (Theorem 4.2(i)), no $\mathrm{BH}(n, q)$ exists if the square-free part of $n$ has a prime divisor $p$ that is self-conjugate modulo $q$ (i.e., $p^j \equiv -1 \pmod q$ for some $j$).
   - *Arithmetic for $(19,15)$:* $n = 19$ is odd and square-free, and as computed above, $\langle 19 \rangle \bmod 15 = \{1, 4\} \not\ni -1$. Moreover, the explicit diagonal matrix $D = (5 + 2\omega) I_{19} \in M_{19}(\mathbb{Z}[\zeta_{15}])$ satisfies $D D^* = 19 I_{19}$, proving that $19 I_{19}$ **is** Hermitian congruent to $I_{19}$ over $\mathbb{Q}(\zeta_{15})$ (and even over $\mathbb{Z}[\zeta_{15}]$). (By contrast, for $(19,10)$, $19 \equiv -1 \pmod{10}$, so Brock Theorem 4.2 excludes $\mathrm{BH}(19,10)$.)
   - *Applies?* **No** — and the same factorization rules out the class-number refinement of **Winterhof, Yayla & Ziegler (2014)** (`arXiv:1407.6548`, Theorem 4.1 / Corollary 4.2), which also requires class number $h_q \ge 2$, whereas $h_{15} = 1$ ($\mathbb{Z}[\zeta_{15}]$ is a PID).

4. **Winterhof (2000)** (*On the Non-Existence of Generalized Hadamard Matrices*, J. Statist. Plann. Inference 84, 337–342, Theorem 5; verified via `arXiv:1110.5590` Theorem 1.4.4(3) and `arXiv:1407.6548` Remark (iii)):
   - *Criterion:* Applies to $q = p^a$ or $q = 2p^a$ with prime $p \equiv 3 \pmod 4$: if odd $n = p^b r^2 s$ ($s$ square-free, $\gcd(s,p)=1$) has a prime divisor $\ell \mid s$ with Legendre symbol $\left(\frac{\ell}{p}\right) = -1$, then $\mathrm{BH}(n, q) = \emptyset$.
   - *Arithmetic for $(19,15)$:* $q = 15 = 3 \cdot 5$ is not of the form $p^a$ or $2p^a$. Furthermore, for $p = 3$, $\left(\frac{19}{3}\right) = \left(\frac{1}{3}\right) = +1 \neq -1$. (By contrast, for $(19,14)$, $q = 2\cdot 7$, $7 \equiv 3 \pmod 4$, and $\left(\frac{19}{7}\right) = \left(\frac{5}{7}\right) = -1$, excluding $\mathrm{BH}(19,14)$.)
   - *Applies?* **No**.

5. **Östergård & Paavola (2018)** (*Mappings of Butson-type Hadamard matrices*, Discrete Math. 341, 2387–2397) and **Egan, Ó Catháin & Swartz** (Egan–Ó Catháin 2019, `arXiv:1707.08815`, LAA 577, 78–93; Egan–Ó Catháin–Swartz 2019, `arXiv:1807.04238`, Australas. J. Combin. 73, 501–512; Ó Catháin–Swartz 2019/2021, `arXiv:1904.10771`, *Discrete Math.* 342(12) 111606; Egan–Ó Catháin 2026, `arXiv:2610.28394`):
   - *Criteria (via contrapositive of complete morphisms $\mathrm{BH}(n,q) \to \mathrm{BH}(mn, t)$):*
     - Östergård–Paavola (2018) and Ó Catháin–Swartz (2019, Theorem 1.1–1.2) require a prime $p$ with $p^2 \mid q$ to map $\mathrm{BH}(n, q) \to \mathrm{BH}(pn, q/p)$. Since $q = 15 = 3 \cdot 5$ is **square-free**, no prime satisfies $p^2 \mid 15$.
     - Egan–Ó Catháin–Swartz (2019) construct morphisms $\mathrm{BH}(n, 2^t) \to \mathrm{BH}(2^{2^{t-1}-1}n, 2)$ — applies only to $q = 2^t$.
     - Egan–Ó Catháin (2019) classify degree-2 morphisms $\mathrm{BH}(n, k) \to \mathrm{BH}(2n, \ell)$ ($\ell < k$), requiring even $k$.
     - Egan–Ó Catháin (2026, `arXiv:2610.28394`) prove complete morphisms into $\mathrm{BH}(mn, 2)$ exist iff $k = 2^a$, and construct a prime-eliminating morphism $\mathrm{BH}(n, 7) \to \mathrm{BH}(6n, 6)$ (only for $k = 7$, not $15$).
   - *Applies?* **No**.

6. **Lampio, Östergård & Szöllősi (2020)** (*Orderly Generation of Butson Hadamard Matrices*, Math. Comp. 89, 313–331; `arXiv:1707.02287`):
   - Computational orderly-generation classifications and nonexistence proofs covering $\mathrm{BH}(8,15)$, $\mathrm{BH}(11, q)$ ($q \in \{10, 12, 14, 15\}$), $\mathrm{BH}(13,10)$, and (in the published version / companion wiki) $\mathrm{BH}(13,15)$ and $\mathrm{BH}(14,15)$.
   - Tables 2 and 7 explicitly list $(19,15)$ as `"U"`.
   - *Applies?* **No**.

7. **2021–2026 nonexistence papers on Butson matrices:**
   - **Czifra, Matolcsi & Szöllősi (2025/2026)** (`arXiv:2511.11230`; *J. Algebraic Combin.* 64 (2026), art. 29): Positive-definite function criterion (Theorem 1). Proves nonexistence for $\mathrm{BH}(p+1, 2p)$ with prime $p \equiv 1 \pmod 4$ (Theorem 2), $\mathrm{BH}(p+2, 2p)$ with odd prime $p$ (Theorem 3), and $\mathrm{BH}(5, 12)$ (Theorem 4). None of these families includes $(19, 15)$ ($q = 15$ is odd), and the paper does not test $(19,15)$.
   - **Bruzda, Czifra, Nagy & Szöllősi (2026)** (`arXiv:2611.24322`): Section 2 handles only $n = 16, q = 15$. Section 3 (Lemma 3.1, Proposition 3.2, Theorem 3.3) requires $p \equiv 2 \pmod 3$, $n = p + 3s$ with $s \in \{2, \dots, p-1\}$ (so $n < 4p$ and row quotients have **one** $p$-cycle). For $p = 5$, $n = 5 + 3s \in \{11, 14, 17\}$ (and condition (9) forces $s = 4$, $n = 17$). For $n = 19$, $19 \not\equiv 5 \pmod 3$ ($19 = 2 \cdot 5 + 3 \cdot 3$ has **two** $5$-cycles), so Theorem 3.3 does not apply.
   - **Group-invariant / circulant nonexistence results (2021–2026):** **Leung, Chue & Zhao (2025)** (*On vanishing sums and cyclic Butson matrices*, Des. Codes Cryptogr. 93, 5143–5157), **Matsuki (2025)** (*On the Nonexistence of Hermitian Circulant Butson Hadamard Matrices*, IJCMS 2025), **Do Duc & Schmidt (2026)** (*Classification of Butson matrices invariant under elementary abelian groups of order $p^2$*, J. Algebraic Combin. 63, art. 7), and the Lean-formalized preprint `acprk/butson-hadamard-prime-once` (Oct 2026, Theorem S′: no abelian $G$-invariant $\mathrm{BH}(G,h)$ if prime $p \parallel |G|$ is unramified in $\mathbb{Q}(\zeta_h)$). While these rule out **circulant ($\mathbb{Z}_{19}$-invariant)** $\mathrm{BH}(19,15)$ matrices (since $19 \parallel 19$ and $19 \nmid 15$), none of them applies to arbitrary (non-group-invariant) $\mathrm{BH}(19,15)$ matrices.

---

### 7. Other Claims (Q&A Sites, Repositories, Databases, Trackers)

- **Verdict:** `NOT_FOUND`
- **Date accessed:** 2026-11-30
- **Sources checked:**
  - **MathOverflow** (Stack Exchange API `site=mathoverflow`): queries `BH(19,15)` (0 hits), `Butson 19 15` (0 hits), `Butson Hadamard` (1 hit: Q277947, unrelated).
  - **Mathematics Stack Exchange** (Stack Exchange API `site=math`): queries `BH(19,15)` (8 unrelated geometry/triangle hits matching `BH` and numbers), `Butson 19 15` (0 hits), `Butson Hadamard` (1 hit: Q4880870, unrelated).
  - **Zenodo** (web search `site:zenodo.org "Butson" OR "BH(19,15)" OR "Butson Hadamard"`): returns Lampio–Östergård–Szöllősi dataset (`10.5281/zenodo.2585766`) and complex Hadamard deformation entries; 0 Butson entries for `(19, 15)`.
  - **OEIS** (web search `site:oeis.org "Butson" OR "BH(" OR "complex Hadamard"`): returns e.g. `A385034` (3rd-root maximal determinants); 0 hits mentioning $\mathrm{BH}(19,15)$.
  - **GitHub code & repository search** (authenticated `gh search code` and `gh search repos`):
    - Code queries `"BH(19,15)"`, `Butson 19 15`, `"BH(15,12)"`, `"BH(17,12)"`: **0** public third-party code matches.
    - Repository query `Butson` (13 public repos total, sorted by updated): inspected all recent mathematical repos (`teobanica/030`, `teobanica/022`, `teobanica/003`, `yooeonwoo/butson-hadamard-lean`, `sashakolpakov/butson_towers`, `zblore/butson-hadamard-lean`, `acprk/butson-hadamard-prime-once`, `Tiborculosis/hadamard`, `chengyiinong/BH-C_5-C_5-12-Classification`). None mentions or claims nonexistence of $\mathrm{BH}(19,15)$.
  - **`github.com/1337isnot1337/solved-conjectures`**: inspected full file tree (`20,363` files), `README.md`, and 100 most recent PRs. Contains real Hadamard work (`results/hadamard-2396/`, order 2396 / length 598 / quotient 133), **0** files or PRs mentioning Butson or $\mathrm{BH}(19,15)$.
  - **Left to Solve** (`https://lefttosolve.com/` and `https://github.com/lefttosolve2/open-math-agents`) and **`google-deepmind/formal-conjectures`** (`FormalConjectures/Wikipedia/ButsonHadamardMatrix.lean`): contains only three Butson statements (`butson_prime_divisibility`, `not_forall_odd_prime_mul_exists` citing $H(3,15)$, and `butson_hadamard_fourth_roots_conjecture` for $H(4,2m)$). No entry for $\mathrm{BH}(19,15)$.
  - **Public open-problem trackers:**
    - `https://asidiscoveries.com/p/hadamard`: lists `arXiv:2611.24322` under recent arXiv papers for the Hadamard conjecture, with zero entries posted for $\mathrm{BH}(19,15)$.
    - `https://github.com/openai/math`: code search for `Butson` returns only a reference to Lampio–Östergård–Szöllősi (2020) in an order-6 complex Hadamard preprint (`September-24-2026`); nothing on $\mathrm{BH}(19,15)$.
  - **General web searches:** `"BH(19,15)" OR "BH(19, 15)" OR "Butson" "order 19"`, `("19 x 19" OR "19×19") "15th roots of unity"`, `("Butson-type Hadamard" OR "Butson Hadamard") nonexistence (2024 OR 2025 OR 2026)` — no claim or announcement found.

---

### 8. The Two Neighbours: $\mathrm{BH}(15,12)$ and $\mathrm{BH}(17,12)$ Since 2020

- **Verdict:** `PARTIAL` (no existence or nonexistence claims found since 2020; both remain `"U"`, with one explicit published obstacle for $(15,12)$).
- **Date accessed:** 2026-11-30
- **$\mathrm{BH}(15,12)$:** Still listed as `"U"` on the Aalto wiki as of `2026-11-23` (no `BH-15-12` or `NONEX-BH-15-12` file), with no existence or nonexistence claim found in 2020–2026 literature. Notably, **Czifra, Matolcsi & Szöllősi** (`arXiv:2511.11230`, Example 1, p. 7) explicitly state a methodological obstacle: because a feasible positive-definite function $g_{15,3}$ exists for $(15,3)$ and copies to every multiple of $3$, *"appropriate functions exist for the values $(15, 6), (15, 9), (15, 12)$"*, so their Theorem 1 **cannot** prove the nonexistence of $\mathrm{BH}(15,12)$. Moreover, $15 = |(1-\omega)(2+i)|^2$ in $\mathbb{Z}[\zeta_{12}]$ (ruling out determinant/Brock obstructions), the Östergård–Paavola morphism maps $\mathrm{BH}(15,12) \to \mathrm{BH}(30,6)$ (which is nonempty via $\mathrm{BH}(10,6) \otimes F_3$), and $15 = 2a + 3b$ has three vanishing-sum decompositions $(a,b) \in \{(0,5),(3,3),(6,1)\}$ (breaking the unique-decomposition hypothesis used in `arXiv:2611.24322`).
- **$\mathrm{BH}(17,12)$:** Still listed as `"U"` on the Aalto wiki as of `2026-11-23`, with no claims or partial results found since 2020 across arXiv, Hadamard 2025, GitHub, or web search. Similarly, $17 = |4+i|^2$ in $\mathbb{Z}[i] \subset \mathbb{Z}[\zeta_{12}]$ (so Brock/de Launey/Winterhof do not apply), the Östergård–Paavola morphism maps $\mathrm{BH}(17,12) \to \mathrm{BH}(34,6)$ (which is nonempty), and $17 = 2a + 3b$ also admits three vanishing-sum decompositions $(a,b) \in \{(1,5),(4,3),(7,1)\}$, obstructing direct application of unique-decomposition power-projection methods.

---

## Summary

**Not found in any source searched.** As of 2026-11-30, no proof, announcement, claim, or published theorem excluding $\mathrm{BH}(19,15)$ was found in any source searched: the reference paper `arXiv:2611.24322v1` (PDF and TeX source), arXiv submissions and updates since 2026-11-01 across `math.CO`/`math.NT`/`quant-ph`/`cs.IT`/`cs.DM` (and broader historical arXiv queries), the homepages/ORCID/Researchmap/GitHub profiles and 2025–2026 conference slides and abstract booklets (including Hadamard 2025, IWDMA 2026, and CraBaBa 2026) of Ferenc Szöllősi, Wojciech Bruzda, Domonkos Czifra, Ilona Nagy, Gábor P. Nagy, Pekka Lampio, and Patric Östergård, the Aalto *Butson Home* wiki (version 33, updated 2026-11-23, and its attachment inventories), both the legacy (`chaos.if.uj.edu.pl/~karol/hadamard/`) and migrated (`matrix-toolbox.github.io/chm/`, `v.2026.11.28`) Complex Hadamard Matrix Catalogues, the classical and 2021–2026 Butson nonexistence literature (Lam–Leung, de Launey, Brock, Winterhof, Winterhof–Yayla–Ziegler, Östergård–Paavola, Egan–Ó Catháin–Swartz, Lampio–Östergård–Szöllősi, Czifra–Matolcsi–Szöllősi, Bruzda–Czifra–Nagy–Szöllősi, and recent group-invariant/circulant results), MathOverflow, Mathematics Stack Exchange, Zenodo, OEIS, GitHub code/repository search, `1337isnot1337/solved-conjectures`, Left to Solve (`lefttosolve2/open-math-agents`) and `google-deepmind/formal-conjectures`, `asidiscoveries.com`, `openai/math`, and general web searches.

---

## Sources Not Directly Accessible

1. **Aalto wiki HTML version history / diff pages** (`/pages/viewpreviousversions.action?pageId=120482304`, `/pages/diffpagesbyversion.action?...`): gated behind Confluence login (`"Login required"`). Partially mitigated via the publicly readable Confluence REST metadata and attachment endpoints, which confirmed version 33, editor Pekka Lampio, timestamp `2026-11-23T11:50:07.678+02:00`, and the exact attachment lists.
2. **Direct API endpoints returning HTTP 403 / 429:** OpenAlex author API (`HTTP 429`), Zenodo records API (`HTTP 403`), and OEIS JSON search (`HTTP 403`). Mitigated via ORCID, Researchmap, arXiv API, direct author homepages, and `site:zenodo.org` / `site:oeis.org` web searches.
3. **Google Scholar profile pages** (bot-gated) and **MTMT exact-label API query** (0 hits under exact-label filter): mitigated via ORCID, Researchmap, arXiv, BME/SZTE/Shimane homepages, and web search.
4. **Paywalled publisher PDFs** of Brock (1988), de Launey (1984), Winterhof (2000), Östergård & Paavola (2018), Leung–Chue–Zhao (2025), Do Duc–Schmidt (2026), and the published AMS *Math. Comp.* (2020) version of Lampio–Östergård–Szöllősi: exact theorem statements were verified from open-access arXiv preprints (`1110.5590`, `1407.6548`, `1707.02287`, `1707.08815`, `1807.04238`, `1904.10771`, `2511.11230`, `2610.28394`, `2611.24322`) and Aalto `NONEX` notes.
5. **Non-public / unindexed channels:** private seminar talks without posted abstracts, mailing lists, social media (X/Twitter, Mastodon, Discord, Zulip), and unpublished drafts in preparation.
