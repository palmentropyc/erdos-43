# Research Notes and Prior-Art Log — Erdős Problem #43

## 1. Candidate Screening (#1, #52, #138, #43)

Before selecting Problem #43, all four assigned 3-point prize candidates were screened via `ops/mm.py`, `ops/status.py`, `COUNTED.md`, `ops/rev.py`, `erdosproblemaday.com/problem/N`, `erdosproblemaday.com/report/N`, and `FormalConjectures/ErdosProblems/N.lean`:

- **#1 ($500, distinct subset sums):** `mm.py`: open for partials, 0 counted partials, 0 set aside. `status.py`: solved (disproved; claims `2026_09_03_adamczewski`, `2026_09_15_alexeev` proving $N < 2^{n+1}/\log_2 n$ and cube-root saving $n^{-1/3}$). `ztitle.py` / `prior.py`: Bitmatico published exact finite data for $N \le 180$ on 2026-12-29 (`10.5281/zenodo.25740894`), and Jamar Johnson published modular subset-sum results on 2026-12-29 (`10.5281/zenodo.25733837`). Main remaining asymptotic gap ($2^n/\sqrt{n}$ vs. $2^n/n^{1/3}$) is open and very hard. **Grade: B-.**
- **#52 ($250, sum-product):** `mm.py`: open for partials, 1 counted partial, 3 set aside. `COUNTED.md`: `4zh15b` (2026-12-28, VERIFIED — finite brackets $SP(13)\text{--}SP(16)$, noting Cheng Zenodo 24385428 and Miguel III Zenodo 25503123), `j98srw` (2026-12-24, VERIFIED — Lean replay), `byk6eu` (2026-12-24, PARTIAL — Lean replay), `zcehf8` (2026-12-14, PARTIAL — shifted multiplication tables). Integer version proved in Dec 2026 (Qiu / Alpöge–anonymous–AI); real version disproved (`arXiv:2605.28781`). **Grade: C.**
- **#138 ($500, van der Waerden $W(k)$):** `mm.py`: open for partials, 0 counted partials, 1 set aside (`zkc6th`, 2026-12-23, VERIFIED — OpenAI Lean replay). `status.py`: solved ($W(k)^{1/k} \to \infty$ proved by OpenAI, $W(k+1)-W(k) \to \infty$ by DeepMind, $W(k)/2^k \to \infty$ by Campos–Fox–Schildkraut). `hexagrep.py`: crowded in Dec 2026 on mixed van der Waerden (`2612.09340`, `2612.04823`) and Schur–van der Waerden (`2612.08628`, `2612.09092`); main open variant $W(k+1)/W(k) \to \infty$ is notoriously hard. **Grade: B-.**
- **#43 ($100, Sidon sets with disjoint differences):** `mm.py`: open for partials, **0 counted partials, 0 set aside**. `status.py`: solved (disproved; claims `2025_12_19_barreto` for Part (ii) equal-size via Bose–Chowla parity split on $N=(q^2-1)/2$, `2026_04_27_sandhu` for Part (i) via Problem #42 and Tao's observation). Natural multi-set ($k$-set) generalization across all regimes of $k$, exact total cardinality $S(N, k)$, exact finite-$N$ mixed-size Fourier obstruction, and all-$N$ classification of exact $2$-partitions are completely untouched on MathMining and open for clean all-$N$, all-$k$ hand proofs. **Grade: A (selected).**

---

## 2. Prior-Art Search Log (Problem #43 and Exact Results)

Every search query run before and after proving the results:

1. **`python3 ops/mm.py 43`** and **`python3 ops/status.py 43`**:
   - Open for partials, 0 counted partials, 0 set aside.
   - `plasma-ai/erdos`: `wiki/problems/additive_bases/E0043/_index.md`, `2025_12_19_barreto.md`, `2026_04_27_sandhu.md`; also inspected `E0042/_index.md` and `E0042/claims/2026_04_27_sandhu.md`.
2. **`python3 ops/ghtree.py 43`**:
   - `grandchallenge/MATH-PROGRAMME` (`editorial/0043.md` — inspected: summarizes two-part disproof via Barreto and Problem #42).
   - `plby/lean-proofs` (`ErdosProblems/Erdos43.md`, `src/latest/ErdosProblems/Erdos43.lean` — inspected: formalizes Barreto's $k=2$ disproof and #42 implication).
   - `rjwalters/lean-genius` (`proofs/Proofs/Erdos43Problem.lean`, `research/problems/erdos-43-oq-05/knowledge.md` — inspected: trivial counting bound $\binom{|A|}{2}+\binom{|B|}{2} \le N$ and comments on Tao's equal-size asymptotic bound).
   - `lefttosolve2/open-math-agents` and `oneski/left-to-solve-dossiers` (`Erdos43.erdos_43.parts.i.md`, `parts.ii.md` — inspected: formalizations of the two original disproofs).
3. **`sh ops/ghprior.sh 43`**:
   - `vibemathing/problem-erdosproblems-43` (inspected README: harness boilerplate).
   - No repositories containing multi-set $k$-generalization phase transition or exact $S(N, k)$ theorem for #43.
4. **`python3 -I ops/ztitle.py 43`** and **`python3 -I ops/prior.py 'Erdős Problem 43' 'Sidon sets disjoint differences' 'Barreto Sidon'`**:
   - `10.5281/zenodo.25725974` (Bitmatico, 2026-12-28): *Erdős Problem 43: the exact maximum for two Sidon sets with disjoint differences, for $N \le 80$* (inspected via DataCite API: extends `przchojecki/agentic-erdos` $N \le 63$ table to $N \le 80$; finite table only, no all-$N$ or multi-set theorems). Credited in `PROOF.md` and `body.md`.
   - `10.48550/arxiv.2409.14409` (Xu, Xiu, Fan, Liang, 2024): *Some constructive results on Disjoint Golomb Rulers* (inspected abstract via `ops/axget.py`: concerns *element*-disjoint Golomb rulers, not difference-disjoint).
   - `10.5281/zenodo.18704246` / `18227962` (Britt B, Jan–Feb 2026): heuristic computational exploration of #42 and #43.
5. **`python3 -I ops/hexagrep.py 'subset sum|sum-distinct|sidon.*disjoint|disjoint.*difference|sum-product|van der Waerden'`** and **`grep -iE '...' ops/nistal.txt`**:
   - Zero hits overlapping with our #43 multi-set theorems.
6. **`sh ops/ghname.sh 'Sidon disjoint' 'difference triangle' 'Golomb packing' 'Erdos 43' 'Barreto Sidon' 'Skolem Sidon'`**:
   - `itsfinidi/erdos-155-sidon-increments` (2026-12-21; inspected README and branches — only `main`): for Erdős #155, proves $k = 2$ equal-size ceiling $F_2(N) < \sqrt{N/2} + 2^{-1/4} N^{1/4} + 5/8$ and $\lim F_2(N)/\sqrt{N} = 1/\sqrt{2}$ via cyclic Singer halving. Credited honestly in `PROOF.md` and `body.md`; does not treat general $k \ge 1$, mixed sizes, $S(N, k)$, or the linear-regime Fourier phase transition.
   - `mwayers/five-mark-difference-triangle-sets`, `mwayers/four-mark-difference-triangle-sets`, `fly-ctrl/difference-triangle-bounds`, `Tyorden/dts-k4-lean`: fixed-mark ($4$- and $5$-mark) difference triangle set finite scope bounds; distinct from our mixed-size all-$k$ framework.
7. **`gh api -X GET search/issues`** (`Sidon disjoint differences`, `repo:1337isnot1337/solved-conjectures Erdos 43`):
   - `TheJustinSunPrize/awards/pull/5060` (inspected: JSP-000070 is Erdős #42, Sandhu/CreizyLabs).
   - No overlap in `solved-conjectures` or other issues.
8. **`python3 -I ops/dcs.py`** (`Golomb AND Fourier`, `difference triangle AND Sidon`, `Barreto AND Sidon`, `Ma AND Golomb`):
   - `arXiv:2608.13739` (C. Ma and X. Yi, Aug 2026): *An Almost-Covering Threshold for Golomb-Ruler Difference Packings* (full HTML fetched and inspected via `ops/axget.py`). Proves asymptotic almost-covering for uniform fixed-$t$ Golomb rulers holds iff $3 \le t \le 5$, using Wild (1986)/Mathon (1987) for $t = 5$ and an asymptotic one-frequency Fourier obstruction with $\gamma_0 = -2\sin x_0 / x_0$ for $t \ge 6$. Directly cited and clearly distinguished: our Theorem 4 upgrades the one-frequency Fourier argument to an **exact finite-$N$ bound with zero asymptotic error** (via $\theta = x_0/(N - 1/2)$ and $\sin u < u$) and extends it to **unrestricted mixed-size $k$-families** via the exact integer convex hull $\binom{a}{2} \ge ra - \binom{r+1}{2}$, yielding the all-$N$ exact-partition obstruction (Theorem 4(3)), the mixed-size phase transition $[\alpha_0, 1/10]$ (Theorem 4(4)), and the complete all-$N$ classification of exact $2$-partitions (Theorem 5).
   - `10.5281/zenodo.23112228` (H. Chen, Oct 2026; inspected via DataCite API): *Interval capacity and second-order bounds for distinct-difference configurations*. Studies sonar sequences, weak Sidon sets, $g$-representation sets, and uniform $(n, k)$ DTS for $k \ge 20365$. Credited in `PROOF.md`.
9. **Post-result targeted searches** (confirming zero duplication of our exact formulas and statements):
   - Web searches for `"difference triangle set" asymptotic bound`, `"Golomb-ruler difference packings" "tan x = x"`, `"Sidon sets" "pairwise disjoint" "differences" "(A_i - A_i)"`, `"Erdős Problem 42" quantitative effective`. Zero prior papers contain Theorems 1–5 in this form. (Superseded on 31 December 2026 for Theorem 5 and Theorem 4(3); see Section 5.)

---

## 3. Failed Attempts and Blind Alleys

1. **Full quarter-circle Pareto frontier for $(|A|/\sqrt{N}, |B|/\sqrt{N})$ ($\alpha^2 + \beta^2 = 1$, $\alpha \ne \beta$):**
   - Verified computationally that small exact cyclic $2$-block difference families $(N, \lbrace a, b\rbrace, 1)$ exist for every tested $(a, b)$ with $a(a-1) + b(b-1) = N - 1$ up to $N \le 45$ (e.g., $(4, 3)$ at $N = 19$, $(5, 4)$ at $N = 33$, $(6, 4)$ at $N = 43$).
   - Attempted to blow up a small cyclic $(m, \lbrace a_0, b_0\rbrace, 1)$ difference family via a twisted product $\mathbb{Z}/m\mathbb{Z} \times \mathbb{Z}/M\mathbb{Z}$ using a $k$-class split of a modular Sidon set in $\mathbb{Z}/(kM)\mathbb{Z}$ ($k = a_0 + b_0$). While all cross-fiber collisions vanish automatically, the single fiber $d_1 = 0$ forces $\sum |W_r|^2 \le M$, losing a factor of $k = a_0 + b_0$ in $|A|^2 + |B|^2$.
   - Attempted parabolic subsets in $\mathbb{F}_p^2$ and Ruzsa subsets in $\mathbb{Z}/p(p-1)\mathbb{Z}$: disjoint subsets of a single Sidon set satisfy $|A| + |B| \le \sqrt{N}$, losing $2\alpha\beta$. Left as Open Question 2 in `PROOF.md`.
2. **Effective (compactness-free) lower bound for Erdős #42 / #43(i):**
   - Analyzed the induced Cayley graph $H_V = \operatorname{Cay}(\mathbb{Z}/P\mathbb{Z}, (A - A)\setminus\lbrace0\rbrace)[V]$ on $V = \lbrace1, \dots, N\rbrace$, which satisfies $M_{H_V} + |A| I_N \succeq 0$.
   - Tested whether $\lambda_{\min}(H_V) \ge -|A|$ plus edge density $\le 3/4$ alone forces large independent sets; refuted by $K_{N/2} \sqcup K_{N/2} = \operatorname{Cay}(\mathbb{Z}/(2N)\mathbb{Z}, 2\mathbb{Z}\setminus\lbrace0\rbrace)[V]$, which has $\lambda_{\min} = -1$ and independence number $2$. Hence primality of the ambient modulus (no index-$2$ subgroup) and the Sidon density profile are essential. Left as Open Question 3 in `PROOF.md`.
3. **Single-frequency bathtub refinement of Ma–Yi's fixed-$t$ constant:**
   - Numerically tested replacing the pointwise bound $\cos(x_0 t) \ge -1$ on the uncovered set $E$ by the exact level-set (bathtub) integral and optimizing the frequency $x$. For $t = 6$, this only moved the constant from $0.021542$ to $0.021750$—far too small a tweak to be worthwhile, so discarded.
4. **Initial parity check for $F(N, k)$ vs. $S(N, k)$ at $N = 3k + 1$ ($k \equiv 2, 3 \pmod 4$):**
   - Checked whether $F(3k + 1, k) < 3k$ also failed by parity at $N = 7, k = 2$. Caught immediately that $A_1 = \lbrace1, 2, 5, 7\rbrace, A_2 = \lbrace1\rbrace$ achieves $F(7, 2) = 6 = N - 1$ using sizes $(4, 1)$ instead of $(3, 3)$, whereas $S(7, 2) = 5 < 6$ genuinely drops by $1$ because the quadratic identity $\sum \frac{(a_i-2)(a_i-3)}{2} = F - 2S + 3k \le 0$ forces all $a_i = 3$. This sharp distinction is reflected accurately in Theorem 3 and Theorem 5.

---

## 4. Self-Audit Notes

- Every inequality in Theorems 1–5 was checked step by step, including all boundary cases ($N = 1$, $N = 2$, $k = 1$, $m = 0, \dots, 5$, empty-block edge cases in Theorem 2(3), and sign of $\sin x_0 < 0$ with $0 < \frac{x_0}{2N - 1} < \frac{\pi}{2}$ for all $N \ge 2$ in Theorem 4).
- Both verification scripts (`verify_all.py` and `verify_independent.py`) use pure Python 3 stdlib only, contain zero `assert` statements, verify constants independently via exact `Fraction` Taylor intervals and 60-digit `Decimal` Newton brackets, check finite-field constructions via both polynomial arithmetic and companion matrices, verify Theorem 5 via both element backtracking and gap-sequence bitmask complementation, and verify Theorem 3 via both branch-and-bound and bitmask DP.
- `run_all.sh` uses `set -eu` and avoids `| tee` (redirects to `logs/` then `cat`), completing in under 1 second.

---

## 5. Change after review (2026-12-31): graceful graphs and perfect systems of difference sets

A review (submission `vyedjf`) pointed out that Theorem 5 is equivalent to asking when two complete graphs glued at a vertex are graceful, and asked for a check of the older literature. Claude Opus 5.6 in Claude Code did this. `PROOF.md` now has the equivalence with proof (§3.6, Lemma 3.2 and Corollary 3.3) and a comparison in Section 2.

- **Opened:** Gallian's survey (DS6, 27th edition: Section 2.4 and the part of Section 2.5 on $K_m \cup K_n$ read, the whole text searched for "one-point union", "in common", "perfect system", "Bermond"); `arXiv:2510.20446` (introduction and concluding remarks); Garcia-Milà, Zenodo `10.5281/zenodo.25488661` (Sections 1 and 2); `arXiv:2110.10367` and `arXiv:2608.13739` (introductions).
- **OpenAlex searches:** "perfect systems of difference sets", "graceful graphs radio antennae windmills", "graceful one-point union complete graphs", and the titles listed as not opened in `PROOF.md`.
- **Not opened:** the papers listed as such in `PROOF.md`. The journal copies are behind paywalls or were not found online, and the repository that holds a copy of Bermond (1979) excludes Claude in its robots file. A person can open that copy: https://hal.inria.fr/hal-02340680.
- **Known before us:** the case $b = 1$; the case $a = b$; that $(3, 2)$, $(4, 2)$ and $(5, 2)$ are graceful; the exclusion of $(5, 4)$; and the full answer for *disjoint* unions, $\lbrace4, 2\rbrace$ and $\lbrace5, 2\rbrace$ only (Zhou 1993, quoted in Gallian's survey). A referee (another run of a language model) found Zhou's theorem in the survey; our first draft of this section had missed it. For one common vertex we found no statement on $(4, 3)$ or on the exclusion of the other unequal pairs. Because papers on systems with few components were not opened, no novelty is claimed for Theorem 5.
- Theorem 5 itself, its proof and the programs did not change.
