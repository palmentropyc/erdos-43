# Multi-Set Difference-Disjoint Sidon Families: All-$`(N, k)`$ Bounds, Exact Total Cardinality, Linear-Regime Phase Transition, and Complete Classification of Exact $`2`$-Partitions (Erdős Problem #43)

> **Status of the printed problem.** Both original questions of Erdős Problem #43 were already answered in the negative by others: the second (equal-size) question was disproved by Kevin Barreto (December 2025), and the first (bounded-excess) question was disproved via Harjas Sandhu's resolution of Erdős Problem #42 (April 2026, following an observation of Terence Tao). The present work does not claim to solve Erdős Problem #43 as originally printed; it establishes new all-$`N`$, all-$`k`$ theorems for the $`k`$-set generalization of Problem #43 across all regimes of $`k`$, together with a complete all-$`N`$ classification of exact $`2`$-Sidon difference partitions.

---

## 1. Definitions and Statement of Results

A finite subset $A \subset \mathbb{Z}$ is a **Sidon set** (or $`B_2`$-set, or Golomb ruler) if all pairwise sums $a + a'$ ($a, a' \in A$, $a \le a'$) are distinct; equivalently, all nonzero differences $a - a'$ ($a, a' \in A$, $a \ne a'$) are distinct. Write
$$\Delta^+(A) := \lbrace a' - a : a, a' \in A,\ a < a'\rbrace$$
for the set of positive differences of $A$, so $|\Delta^+(A)| = \binom{|A|}{2}$ whenever $A$ is a Sidon set. Let $f(N)$ denote the maximum size of a Sidon subset of $\lbrace1, \dots, N\rbrace$.

For integers $N \ge 1$ and $`k \ge 1`$, a **$`k`$-disjoint-difference Sidon family in $\lbrace1, \dots, N\rbrace$** (briefly, an **admissible** $`k`$-family) is a $`k`$-tuple $(A_1, \dots, A_k)$ of non-empty Sidon subsets of $\lbrace1, \dots, N\rbrace$ such that
$$(A_i - A_i) \cap (A_j - A_j) = \lbrace0\rbrace \qquad \text{for all } 1 \le i < j \le k.$$
Because every $A_i$ is non-empty, $0 \in A_i - A_i$ for every $i$, and this condition is equivalent to $\Delta^+(A_i) \cap \Delta^+(A_j) = \emptyset$ for all $1 \le i < j \le k$. Notice that singletons $A_i = \lbrace x\rbrace$ are admissible and have $\Delta^+(A_i) = \emptyset$.

For all integers $N \ge 1$ and $`k \ge 1`$, define the three extremal functions:
$$F(N, k) := \max \sum_{i=1}^k \binom{|A_i|}{2}, \qquad S(N, k) := \max \sum_{i=1}^k |A_i|,$$
$$E(N, k) := \max \left\lbrace k \binom{m}{2} : \exists \text{ admissible } (A_1, \dots, A_k) \text{ with } |A_1| = \cdots = |A_k| = m \right\rbrace,$$
where the maxima run over all admissible $`k`$-families $(A_1, \dots, A_k)$ in $\lbrace1, \dots, N\rbrace$. In this notation, $F(N, 1) = \binom{f(N)}{2}$, $S(N, 1) = f(N)$, and $F(N, 2)$ and $E(N, 2)$ are the two extremal quantities of Erdős Problem #43.

Let $x_0 \in (\pi, 3\pi/2)$ be the unique solution to $\tan x = x$ in $(\pi, 3\pi/2)$, and define
$$\gamma_0 := -\frac{2\sin x_0}{x_0} = 0.4344672564\ldots, \qquad \alpha_0 := \frac{5\gamma_0 - 1}{15} = 0.0781557521\ldots.$$

### Summary of Main Theorems

- **Theorem 1 (Universal All-$`(N, k)`$ Lindström Bounds and Sublinear Rigidity — proved by hand).**
  For all integers $N \ge 1$, $`k \ge 1`$, and every admissible $`k`$-family $(A_1, \dots, A_k)$ in $\lbrace1, \dots, N\rbrace$ with $S = \sum_{i=1}^k |A_i|$, $F = \sum_{i=1}^k \binom{|A_i|}{2}$, and $Q = \sum_{i=1}^k |A_i|^2 = 2F + S$:
  1. For every integer $L \ge 1$,
     $$2F \le N + L - 2 + \frac{(N - 1)(S - 1)}{L}.$$
  2. Optimizing $L$ gives
     $$F \le \frac{N - 1}{2} + \sqrt{(N - 1)(S - 1)} \qquad \text{and} \qquad Q \le N - 1 + S + 2\sqrt{(N - 1)(S - 1)}.$$
  3. Eliminating $S$ yields the closed-form bounds valid for all $N \ge 1$ and $`k \ge 1`$:
     $$S(N, k) \le \min\negthinspace\left(k + N - 1,\thickspace\thickspace \sqrt{k N} + k^{3/4} N^{1/4} + k\right),$$
     $$F(N, k) \le \min\negthinspace\left(N - 1,\thickspace\thickspace \frac{N - 1}{2} + k^{1/4} N^{3/4} + \sqrt{k N}\right).$$
  At $k = 1$, this recovers Lindström's 1969 bound $f(N) \le \sqrt{N} + N^{1/4} + 1$ with identical constants.

- **Theorem 2 (Sharp Sublinear Asymptotics and All-$`N`$, All-$`k`$ Equal-Size Constructions — proved by hand).**
  1. *(Sublinear-$`k`$ rigidity and total cardinality)* For every sequence $k = k(N) \ge 1$ with $`k = o(N)`$ as $`N \to \infty`$,
     $$F(N, k) = \left(\frac{1}{2} + o(1)\right) N = (1 + o(1))\binom{f(N)}{2}, \qquad S(N, k) = (1 + o(1))\sqrt{k N}.$$
  2. *(Modular $`k`$-residue-class split — elementary, zero analytic number theory)* For every $`k \ge 1`$ and every prime power $q > k^2$ with $k \mid (q^2 - 1)$ (such $q$ exist for every $`k \ge 1`$, e.g., $q = p^{\varphi(k)}$ for any prime $p \nmid k$ with $p^{\varphi(k)} > k^2$), setting $N = (q^2 - 1)/k$ yields
     $$E(N, k) > \frac{N}{2} - (k N + 1)^{3/4}.$$
     In particular, along these scales $E(N, k) = (\frac{1}{2} - o(1)) N$ for all $k = o(N^{1/3})$.
  3. *(Interval-partition construction — all sufficiently large $`N`$)* For every $N \ge 1$ and $`k \ge 1`$ with $k N \ge 7$, letting $q$ be the largest prime power with $q^2 + q + 1 \le k N$ and $\Delta := \max(0, \sqrt{k N} - (q + 1))$, partitioning a Singer Sidon set $U \subseteq \lbrace1, \dots, q^2 + q + 1\rbrace$ into $`k`$ consecutive blocks of length $`N`$ gives $`k`$ (possibly empty) pairwise difference-disjoint Sidon sets $A_1, \dots, A_k \subseteq \lbrace1, \dots, N\rbrace$ with
     $$\sum_{r=1}^k \left(|A_r| - \frac{q + 1}{k}\right)^2 \le 2\sqrt{\frac{N}{k}}\thinspace\Delta + (q + 1) + 2\sqrt{(N - 1) q}.$$
     Consequently:
     - *(Explicit scales, zero analytic number theory)* At $N = \lceil (q^2 + q + 1)/k \rceil$ for any prime power $q$, $\Delta \le \sqrt{k/N}$, so $E(N, k) = (\frac{1}{2} - o(1)) N$ whenever $k = o(N^{1/5})$.
     - *(Every fixed $`k \ge 1`$, all $`N \to \infty`$, via the Prime Number Theorem)* $E(N, k) = (\frac{1}{2} - o_k(1)) N = (1 - o_k(1))\binom{f(N)}{2}$.
     - *(Growing $`k`$, all sufficiently large $`N`$, via Baker–Harman–Pintz 2001)* $E(N, k) = (\frac{1}{2} - o(1)) N$ uniformly for all $k = k(N) = o(N^{1/5})$.

- **Theorem 3 (Exact Closed-Form Total Cardinality $S(N, k)$ for $k \ge (N - 1)/3$ — proved by hand).**
  For every integer $N \ge 1$ and every integer $k \ge \frac{N - 1}{3}$:
  1. If $k \ge N - 1$, then $S(N, k) = k + N - 1$.
  2. If $\frac{N - 1}{3} \le k \le N - 1$, then
     ```math
     S(N, k) = \begin{cases} 3k - 1 & \text{if } N = 3k + 1 \text{ and } k \equiv 2, 3 \pmod 4, \cr \left\lfloor \dfrac{N - 1 + 3k}{2} \right\rfloor & \text{otherwise.} \end{cases}
     ```

- **Theorem 4 (Exact Finite-$`N`$ Mixed-Size Fourier Obstruction and Linear-Regime Phase Transition — proved by hand).**
  1. For every integer $N \ge 2$, every $`k \ge 1`$, and every admissible $`k`$-family $(A_1, \dots, A_k)$ in $\lbrace1, \dots, N\rbrace$ (with arbitrary sizes $a_i = |A_i| \ge 1$, $S = \sum a_i$, $F = \sum \binom{a_i}{2}$),
     $$2F - S < (2 - \gamma_0) N - 3 + \frac{\gamma_0}{2}.$$
  2. Consequently, for every integer $N \ge 2$, every $`k \ge 1`$, and every integer $r \ge 1$,
     $$F(N, k) < \frac{r(2 - \gamma_0) N + \binom{r + 1}{2} k - r\left(3 - \frac{\gamma_0}{2}\right)}{2r - 1}.$$
  3. *(Non-asymptotic exact-partition obstruction)* If $F(N, k) = N - 1$ for some $N \ge 2$ and $`k \ge 1`$, then
     $$k > \alpha_0 N + \frac{12 - 5\gamma_0}{30} > 0.07815575\thinspace N + 0.327588.$$
  4. *(Linear-regime phase transition)* Let $\Phi_-(\alpha) := \liminf_{N \to \infty} F(N, \lfloor \alpha N \rfloor)/N$ and $\Phi_+(\alpha) := \limsup_{N \to \infty} F(N, \lfloor \alpha N \rfloor)/N$ for $\alpha > 0$. Then:
     - $\lim_{\alpha \to 0^+} \Phi_-(\alpha) = \lim_{\alpha \to 0^+} \Phi_+(\alpha) = \frac{1}{2}$.
     - For every $\alpha > 0$,
       $$\max\negthinspace\left(\min\negthinspace\left(\frac{1}{2} + \alpha,\thickspace 1\right),\thickspace \min(3\alpha,\thickspace 1)\right) \le \Phi_-(\alpha) \le \Phi_+(\alpha) \le \min\negthinspace\left(1,\thickspace \frac{1}{2} + \alpha^{1/4} + \sqrt{\alpha},\thickspace \inf_{r \in \mathbb{Z}\sb{\ge 1}} \frac{r(2 - \gamma_0) + \binom{r+1}{2}\alpha}{2r - 1}\right),$$
       and combining with Ma–Yi (2026, Theorem 1.1) / Wild (1986) for $`5`$-mark Golomb difference packings strengthens the lower bound to $\max(\min(\frac{1}{2} + \alpha, 1), \min(10\alpha, 1))$, yielding $\Phi_-(\alpha) = \Phi_+(\alpha) = 1$ for all $\alpha \ge \frac{1}{10}$.
     - For all $\alpha \in (0, \alpha_0)$, $\Phi_+(\alpha) \le 1 - \frac{5}{3}(\alpha_0 - \alpha) < 1$. Thus the critical full-coverage densities $\alpha_{\mathrm{crit}}^+ := \inf\lbrace\alpha > 0 : \Phi_+(\alpha) = 1\rbrace$ and $\alpha_{\mathrm{crit}}^- := \inf\lbrace\alpha > 0 : \Phi_-(\alpha) = 1\rbrace$ satisfy
       $$0.07815575\ldots = \alpha_0 \le \alpha_{\mathrm{crit}}^+ \le \alpha_{\mathrm{crit}}^- \le \frac{1}{10} = 0.10.$$

- **Theorem 5 (Complete All-$`N`$ Classification of Exact $`2`$-Sidon Difference Partitions — proved by hand for all $N \ge 22$ and $N \in \lbrace16, 19\rbrace$, and by two independent exhaustive computations for the five remaining finite cases $N \in \lbrace11, 13, 14, 17, 21\rbrace$).**
  For every integer $N \ge 1$, the trivial upper bound $F(N, 2) \le N - 1$ holds with equality if and only if
  $$N \in \lbrace1, 2, 3, 4, 5, 7, 8, 10, 12\rbrace.$$

  *(Equivalent form, §3.6)* For integers $a \ge b \ge 2$, let $K_a \cdot K_b$ be the graph formed by a $K_a$ and a $K_b$ with exactly one vertex in common. It is graceful if and only if
  $$(a, b) \in \lbrace(2, 2),\ (3, 2),\ (4, 2),\ (4, 3),\ (5, 2)\rbrace.$$
  Parts of this are known, and we make no claim of novelty for Theorem 5; see "Graceful graphs and perfect systems of difference sets" in Section 2.

---

## 2. Prior Work and Precise Boundaries of Credit

The 2026 works below and the sources marked *Read* were opened. Classical theorems are quoted as standard results. In the item on graceful graphs, papers that we know only by title or through another source are marked as such.

- **Erdős Problem #43 statement and resolutions.** Formalized in Google DeepMind's `FormalConjectures/ErdosProblems/43.lean` (from Erdős 1982, 1995):
  - Part (i) asked whether $\binom{|A|}{2} + \binom{|B|}{2} \le \binom{f(N)}{2} + O(1)$ for two difference-disjoint Sidon sets $A, B \subseteq \lbrace1, \dots, N\rbrace$. Disproved via Erdős Problem #42 (resolved for all $M$ by Harjas Sandhu in April 2026 using an ineffective compactness/Fourier argument, following Terence Tao's observation that Problem #42 implies a negative answer to #43(i)).
  - Part (ii) asked whether equal-size pairs $|A| = |B|$ obey $\binom{|A|}{2} + \binom{|B|}{2} \le (1 - c + o(1))\binom{f(N)}{2}$ for some $c > 0$. Disproved by Kevin Barreto (December 2025) by splitting a Bose–Chowla modular Sidon set modulo $q^2 - 1$ into even and odd elements, attaining $E(N, 2) = \frac{N}{2} - O(N^{3/4})$ along the sparse sequence $N = (q^2 - 1)/2$ ($q$ odd prime power).
  - Terence Tao noted the equal-size asymptotic upper bound $|A| \le (1/\sqrt{2} + o(1))\sqrt{N}$ (also discussed in `rjwalters/lean-genius` and `plby/lean-proofs`).
- **Classical Sidon and Skolem building blocks (not ours):**
  - J. Singer (1938), modular Sidon sets of size $q + 1$ in $\mathbb{Z}/(q^2 + q + 1)\mathbb{Z}$ for every prime power $q$.
  - R. C. Bose and S. Chowla (1960), modular Sidon sets of size $q$ in $\mathbb{Z}/(q^2 - 1)\mathbb{Z}$ for every prime power $q$.
  - B. Lindström (1969), single-set sliding-window bound $f(N) \le \sqrt{N} + N^{1/4} + 1$.
  - T. Skolem (1957) and E. S. O'Keefe (1961), Skolem and hooked Skolem sequences (Heffter's first difference problem). We include explicit closed-form pairings for all $m \ge 1$ below so Theorem 3 is completely self-contained.
  - R. C. Baker, G. Harman, and J. Pintz (2001), primes in $[x - x^{0.525}, x]$ for all sufficiently large $x$ (used only for the quantitative growing-$`k`$ version of Theorem 2(3)).
- **Recent 2026 works related to Problem #43 (all checked and credited honestly):**
  - C. Ma and X. Yi (August 2026, `arXiv:2608.13739`), *An Almost-Covering Threshold for Golomb-Ruler Difference Packings*: proved that for fixed mark count $t \ge 3$, uniform $`t`$-mark Golomb difference packings cover $U - o(U)$ integers in $[1, U]$ iff $3 \le t \le 5$ (using Wild 1986 / Mathon 1987 for $t = 5$, and a one-frequency asymptotic Fourier obstruction with $\gamma_0 = -2\sin x_0/x_0$ for $t \ge 6$). Our Theorem 4 adapts this one-frequency Fourier idea to **finite $N \ge 2$ with zero asymptotic error term** (via $\theta = x_0 / (N - 1/2)$ and $\sin u < u$) and to **unrestricted mixed-size $`k`$-families** via the exact integer convex hull $\binom{a}{2} \ge r a - \binom{r+1}{2}$.
  - H. Chen (October 2026, Zenodo `10.5281/zenodo.23112228`), *Interval capacity and second-order bounds for distinct-difference configurations*: proves second-order bounds for sonar sequences, weak Sidon sets, and uniform $(n, k)$ difference triangle sets for $k \ge 20365$.
  - `itsfinidi/erdos-155-sidon-increments` (December 2026): proves the $k = 2$ equal-size bound $F_2(N) < \sqrt{N/2} + 2^{-1/4} N^{1/4} + 5/8$ and $\lim F_2(N)/\sqrt{N} = 1/\sqrt{2}$ via cyclic Singer halving for Erdős Problem #155. Our Theorems 1–2 extend to arbitrary $`k \ge 1`$ (fixed and growing), mixed sizes, and both $`F(N, k)`$ and $S(N, k)$.
  - `przchojecki/agentic-erdos` (March 2026) and Bitmatico (December 2026, Zenodo `10.5281/zenodo.25725974`): computed exact finite values of $F(N, 2)$ for $N \le 63$ and $N \le 80$ respectively. In particular, the finite cases $N \le 21$ of Theorem 5 agree with their tables; our Theorem 5 proves $F(N, 2) < N - 1$ for **every** $N \ge 22$ in four lines by hand (and provides two fresh independent verifications for $N \le 21$).
- **Graceful graphs and perfect systems of difference sets (added on 31 December 2026 after a review).** A graph with $q$ edges is *graceful* if its vertices can be labelled with distinct integers from $\lbrace0, \dots, q\rbrace$ so that the differences along the edges are $1, \dots, q$. A *perfect system of difference sets* (PSDS) with threshold $1$ is a family of finite integer sets, its *components*, whose positive differences are $1, \dots, U$, each exactly once. In our notation, $F(N, k) = N - 1$ says that there is a PSDS with threshold $1$, $U = N - 1$ and at most $`k`$ components with two or more elements. For $k = 2$ this is the gracefulness of two complete graphs with one vertex in common (§3.6).
  - *Read:* J. A. Gallian, *A Dynamic Survey of Graph Labeling*, Electronic J. Combin., DS6, 27th edition (15 November 2024), Section 2.4, the part of Section 2.5 on $`K_m \cup K_n`$, and the definition of PSDS in Section 3.4. According to it, $K_n$ is graceful if and only if $n \le 4$ (this is the case $b = 1$); a windmill graph $K_n^{(m)}$ ($m$ copies of $K_n$ with a common vertex) can be graceful only if $n \le 5$ (Koh, Rogers, Teo and Yap 1980); $K_3^{(m)}$ is graceful if and only if $`m \equiv 0, 1 \pmod 4`$ (Bermond, Brouwer and Germa 1978; Bermond, Kotzig and Turgeon 1978); $K_4^{(2)}$, $K_4^{(3)}$ and $K_5^{(2)}$ are not graceful (Bermond, Kotzig and Turgeon 1978). So the case $a = b$ of the equivalent form was known. For different sizes the survey reports three related results. Dragons (a cycle joined to the end of a path) are graceful (Truszczyński 1984), which includes $(3, 2)$. The one-point union of $K_4$ and an end vertex of a path is graceful (Clemens, Coulibaly, Garvens, Gonnering, Lucas and Winters 2004), which includes $`(4, 2)`$. The *disjoint* union $`K_m \cup K_n`$ with $m, n > 1$ is graceful if and only if $\lbrace m, n\rbrace = \lbrace4, 2\rbrace$ or $\lbrace5, 2\rbrace$ (S. C. Zhou, "Gracefulness of the graph K_m ∪ K_n", J. Lanzhou Railway Inst. 12 (1993), 70–72; not opened). A graceful labelling of the disjoint union $`K_a \cup K_b`$ is an exact $`2`$-partition with $`A \cap B = \emptyset`$, so Zhou's theorem is Theorem 5 under this extra condition, and it gives the pairs $`(4, 2)`$ and $`(5, 2)`$. For one common vertex we found no statement in the survey on the gracefulness of $`(4, 3)`$ or on the exclusion of $`(5, 3)`$, $`(6, 2)`$, $`(6, 3)`$ and larger unequal pairs.
  - *Read (introduction and concluding remarks):* H. Liu, T. Feng, X. Wang and M. Zhang, *Perfect difference families, perfect systems of difference sets and their applications*, J. Combin. Theory Ser. A 223 (2026), 106199, `arXiv:2510.20446`. It attributes the notion of PSDS to Bermond, Kotzig and Turgeon, and to Kotzig and Turgeon (1977) the non-existence of systems with threshold $1$ and all components of size $`k`$ for $k \ge 6$, and for two components of size $4$ or of size $5$. It also reports a conjecture of Erdős on this subject, proved by P. J. Laufer and J. Turgeon (Discrete Math. 47 (1983), 255–266): for all but finitely many $U$ there is a non-trivial PSDS whose differences are $1, \dots, U$.
  - *Read (Sections 1 and 2):* P. Garcia-Milà, *Perfect systems of differences with blocks of size at least four* (December 2026, Zenodo `10.5281/zenodo.25488661`), determines all $U$ for which there is a PSDS with threshold $1$ and all components of size at least $4$. The values $U = 12, 16, 20$ are not among them, which excludes the size pairs $(4, 4)$, $(5, 4)$ and $(5, 5)$.
  - *Not opened:* J.-C. Bermond, A. Kotzig and J. Turgeon, *On a combinatorial problem of antennas in radioastronomy*, Colloq. Math. Soc. János Bolyai 18 (1978), 135–149; J.-C. Bermond, *Graceful graphs, radio antennae and French windmills*, in: Graph Theory and Combinatorics, Pitman (1979), 18–37; A. Kotzig and J. Turgeon, *Sur l'existence de petites composantes dans tout système parfait d'ensembles de différences*, Ann. Discrete Math. 8 (1980), 71–75; J. Abrham, *Bounds for the sizes of components in perfect systems of difference sets* (1982); J. Abrham, A. Kotzig and P. J. Laufer, *Perfect systems of difference sets with a small number of components* (1983); J. Abrham, *Perfect systems of difference sets – a survey*, Ars Combin. 17A (1984), 5–36; J. Abrham and A. Kotzig, *Minimizing the number of components in perfect systems of difference sets* (1985); D. G. Rogers, *Improved bounds for perfect systems of difference sets*, J. Combin. Theory Ser. A 62 (1993), 15–29. Four of these titles are about the number or the sizes of the components. **Theorem 5, or a part of it, may be in these papers, and so may bounds of the kind of Theorem 4(3)** (a lower bound for the number of components of a PSDS). They should be compared before either statement is called new.

---

## 3. Proofs

### 3.1 Proof of Theorem 1

Let $(A_1, \dots, A_k)$ be a $`k`$-tuple of (possibly empty, though in our definition non-empty) Sidon subsets of $\lbrace1, \dots, N\rbrace$ whose positive-difference sets $\Delta^+(A_i)$ are pairwise disjoint. Write $a_i := |A_i| \ge 0$, $S := \sum_{i=1}^k a_i$, $F := \sum_{i=1}^k \binom{a_i}{2}$, and $Q := \sum_{i=1}^k a_i^2 = 2F + S$. Assume $S \ge 1$ (which holds automatically when $`k \ge 1`$ and each $A_i \ne \emptyset$).

**Step 1 (Sliding-window double counting).** Fix an integer $L \ge 1$. For each $i \in \lbrace1, \dots, k\rbrace$ and each integer $t \in \lbrace2 - L, \dots, N\rbrace$ (a total of $N + L - 1$ windows), set
$$c_i(t) := \bigl|A_i \cap \lbrace t, t + 1, \dots, t + L - 1\rbrace\bigr|.$$
Every $a \in A_i \subseteq \lbrace1, \dots, N\rbrace$ belongs to $\lbrace t, \dots, t + L - 1\rbrace$ if and only if $a - L + 1 \le t \le a$. All $L$ such integers $t$ lie in $\lbrace2 - L, \dots, N\rbrace$, so
$$\sum_{t=2-L}^{N} c_i(t) = L a_i.$$
Similarly, every unordered pair $\lbrace a, a'\rbrace \subseteq A_i$ with $1 \le a' - a \le L - 1$ lies inside $\lbrace t, \dots, t + L - 1\rbrace$ if and only if $a' - L + 1 \le t \le a$, which holds for exactly $a - (a' - L + 1) + 1 = L - (a' - a)$ values of $t \in \lbrace2 - L, \dots, N\rbrace$. Writing $`r_i(d) := \mathbf{1}_{d \in \Delta^+(A_i)}`$, we obtain
$$\sum_{t=2-L}^{N} \binom{c_i(t)}{2} = \sum_{d=1}^{L-1} (L - d)\thinspace r_i(d).$$
(This identity holds verbatim even if $L > N$, since $r_i(d) = 0$ for $d \ge N$, and even if $a_i = 0$, when both sides vanish.)

By Cauchy–Schwarz over the $N + L - 1$ indices $t \in \lbrace2 - L, \dots, N\rbrace$,
$$\sum_{t=2-L}^{N} c_i(t)^2 \ge \frac{\left(\sum_{t=2-L}^{N} c_i(t)\right)^2}{N + L - 1} = \frac{L^2 a_i^2}{N + L - 1}.$$
Hence
$$\sum_{d=1}^{L-1} (L - d)\thinspace r_i(d) = \frac{1}{2}\sum_{t=2-L}^{N}\bigl(c_i(t)^2 - c_i(t)\bigr) \ge \frac{L^2 a_i^2}{2(N + L - 1)} - \frac{L a_i}{2}.$$
Summing over $i = 1, \dots, k$ and using pairwise disjointness $\sum_{i=1}^k r_i(d) \le 1$ for every $d \in \lbrace1, \dots, L - 1\rbrace$, we obtain
$$\frac{L^2 Q}{2(N + L - 1)} - \frac{L S}{2} \le \sum_{d=1}^{L-1} (L - d) = \frac{L(L - 1)}{2}.$$
Multiplying by $\frac{2(N + L - 1)}{L^2} > 0$ gives
$$Q \le (N + L - 1)\left(1 - \frac{1}{L} + \frac{S}{L}\right) = (N + L - 1)\left(1 + \frac{S - 1}{L}\right) = N + L - 2 + S + \frac{(N - 1)(S - 1)}{L}.$$
Subtracting $S$ from both sides and recalling $Q - S = 2F$ proves Part (1):
$$2F \le N + L - 2 + \frac{(N - 1)(S - 1)}{L} \qquad \text{for every integer } L \ge 1.$$

**Step 2 (Optimal choice of $L$).** We claim that for every real $X \ge 0$,
$$\min_{L \in \mathbb{Z}\sb{\ge 1}} \left(L + \frac{X}{L}\right) \le 2\sqrt{X} + 1.$$
Indeed, if $X = 0$ then $L = 1$ gives $1 = 2\sqrt{0} + 1$. If $X > 0$, choose $L = \lceil \sqrt{X} \rceil \ge 1$ and write $\theta := L - \sqrt{X} \in [0, 1)$; then
$$L + \frac{X}{L} - 2\sqrt{X} = \frac{(L - \sqrt{X})^2}{L} = \frac{\theta^2}{L} < \frac{1}{1} = 1.$$
Applying this with $X := (N - 1)(S - 1) \ge 0$ (since $N \ge 1$ and $S \ge 1$) yields
$$2F \le N - 2 + 2\sqrt{(N - 1)(S - 1)} + 1 = N - 1 + 2\sqrt{(N - 1)(S - 1)}.$$
Dividing by $`2`$ gives $F \le \frac{N - 1}{2} + \sqrt{(N - 1)(S - 1)}$, and adding $S$ gives $Q \le N - 1 + S + 2\sqrt{(N - 1)(S - 1)}$, proving Part (2).

**Step 3 (Closed-form bounds on $S(N, k)$ and $`F(N, k)`$).**
First, the disjoint positive-difference sets $\Delta^+(A_i)$ are subsets of $\lbrace1, \dots, N - 1\rbrace$, so $F = \sum_{i=1}^k \binom{a_i}{2} \le N - 1$. Since $a - 1 \le \binom{a}{2}$ for every integer $a \ge 1$, summing over $i = 1, \dots, k$ gives $S - k \le F \le N - 1$, i.e., $S \le k + N - 1$.

Second, from Part (2), since $N - 1 < N$ and $S - 1 < S$,
$$Q \le N - 1 + S + 2\sqrt{(N - 1)(S - 1)} \le N + S + 2\sqrt{N S} = \bigl(\sqrt{N} + \sqrt{S}\bigr)^2.$$
By Cauchy–Schwarz, $S^2 = \left(\sum_{i=1}^k a_i\right)^2 \le k \sum_{i=1}^k a_i^2 = k Q \le k(\sqrt{N} + \sqrt{S})^2$. Taking nonnegative square roots gives
$$S \le \sqrt{k}\bigl(\sqrt{N} + \sqrt{S}\bigr).$$
Completing the square in $\sqrt{S}$,
$$\left(\sqrt{S} - \frac{\sqrt{k}}{2}\right)^2 \le \sqrt{k N} + \frac{k}{4},$$
and hence
$$\sqrt{S} \le \frac{\sqrt{k}}{2} + \sqrt{\sqrt{k N} + \frac{k}{4}}.$$
Using $\sqrt{u + v} \le \sqrt{u} + \sqrt{v}$ for $u, v \ge 0$, we obtain two consequences:
1. $\sqrt{S} \le \frac{\sqrt{k}}{2} + (k N)^{1/4} + \frac{\sqrt{k}}{2} = (k N)^{1/4} + \sqrt{k}$.
2. Squaring the previous inequality directly,
   $$S \le \frac{k}{4} + \left(\sqrt{k N} + \frac{k}{4}\right) + \sqrt{k}\sqrt{\sqrt{k N} + \frac{k}{4}} = \sqrt{k N} + \frac{k}{2} + \sqrt{k^{3/2} N^{1/2} + \frac{k^2}{4}} \le \sqrt{k N} + k^{3/4} N^{1/4} + k.$$
Finally, substituting $\sqrt{S} \le (k N)^{1/4} + \sqrt{k}$ into Part (2) gives
$$F \le \frac{N - 1}{2} + \sqrt{(N - 1)(S - 1)} \le \frac{N - 1}{2} + \sqrt{N}\thinspace\sqrt{S} \le \frac{N - 1}{2} + k^{1/4} N^{3/4} + \sqrt{k N}.$$
This completes the proof of Theorem 1. $\square$

---

### 3.2 Proof of Theorem 2

**Proof of Part (2) (Modular $`k`$-residue-class split).**
Let $`k \ge 1`$ be any integer. For any prime $p \nmid k$, Euler's theorem gives $k \mid (p^{\varphi(k)} - 1)$, so $q := p^{\varphi(k)}$ is a prime power with $k \mid (q - 1) \mid (q^2 - 1)$; choosing $p$ sufficiently large ensures $q > k^2$.

Fix any prime power $q > k^2$ with $k \mid (q^2 - 1)$, and set $M := q^2 - 1$ and $`N := M / k \in \mathbb{Z}_{\ge 1}`$. By the Bose–Chowla theorem (1960), there exists a subset $U \subseteq \lbrace0, 1, \dots, M - 1\rbrace$ of size $|U| = q$ whose nonzero differences $u - u' \pmod M$ ($u, u' \in U$, $u \ne u'$) are all distinct in $\mathbb{Z}/M\mathbb{Z}$. (Explicitly, if $\theta$ generates $`\mathbb{F}_{q^2}^\times`$, then $`U = \lbrace a \in \lbrace0, \dots, q^2 - 2\rbrace : \theta^a \in \theta + \mathbb{F}_q\rbrace`$.)

Partition $U$ into its $`k`$ residue classes modulo $`k`$: for $r \in \lbrace0, 1, \dots, k - 1\rbrace$, let $U_r := \lbrace u \in U : u \equiv r \pmod k\rbrace$ and define
$$A_r := \left\lbrace \frac{u - r}{k} + 1 : u \in U_r \right\rbrace \subseteq \lbrace1, \dots, N\rbrace.$$
Write $a_r := |A_r| = |U_r|$, so $\sum_{r=0}^{k-1} a_r = |U| = q$.

We check admissibility and modular disjointness: suppose $(a_1 - a_2) \equiv (b_1 - b_2) \pmod N$ with $a_1, a_2 \in A_r$, $b_1, b_2 \in A_s$, and $a_1 \ne a_2$. Writing $u_j = k(a_j - 1) + r \in U_r$ and $v_j = k(b_j - 1) + s \in U_s$, we get
$$u_1 - u_2 = k(a_1 - a_2) \equiv k(b_1 - b_2) = v_1 - v_2 \pmod{k N},$$
with $u_1 \ne u_2$. Since $U$ is Sidon modulo $M = k N$, this forces $u_1 = v_1$ and $u_2 = v_2$, hence $r = s$ and $(a_1, a_2) = (b_1, b_2)$. Thus:
- Every $A_r$ is a Sidon set modulo $`N`$ (hence a Sidon set in $\mathbb{Z}$);
- The nonzero differences modulo $`N`$ of $A_0, \dots, A_{k-1}$ are pairwise disjoint subsets of $\mathbb{Z}/N\mathbb{Z} \setminus \lbrace0\rbrace$ (hence their nonzero differences in $\mathbb{Z}$ are pairwise disjoint as well).

Counting nonzero residues in $\mathbb{Z}/N\mathbb{Z} \setminus \lbrace0\rbrace$ gives
$$\sum_{r=0}^{k-1} a_r(a_r - 1) \le N - 1.$$
Since $\sum_{r=0}^{k-1} a_r = q$ and $k N = q^2 - 1$, the variance identity gives
$$\sum_{r=0}^{k-1} \left(a_r - \frac{q}{k}\right)^2 = \sum_{r=0}^{k-1} a_r^2 - \frac{q^2}{k} \le (N - 1 + q) - \frac{k N + 1}{k} = q - 1 - \frac{1}{k} < q.$$
Hence for every $r \in \lbrace0, \dots, k - 1\rbrace$, $\left|a_r - \frac{q}{k}\right| < \sqrt{q}$, so
$$m := \min_{0 \le r < k} a_r > \frac{q}{k} - \sqrt{q} =: x.$$
Because $q > k^2$, we have $x > 0$, so the integer $m$ satisfies $m \ge 1$ (in particular, every $A_r$ is non-empty). Trimming each $A_r$ to an arbitrary subset $A_r' \subseteq A_r$ of size $m$ preserves admissibility. We claim that $m(m - 1) \ge x(x - 1)$: if $0 < x \le 1$, then $x(x - 1) \le 0 \le m(m - 1)$; if $x > 1$, then $t \mapsto t(t - 1)$ is increasing on $[1, \infty)$ and $m > x > 1$ implies $m(m - 1) > x(x - 1)$. Expanding $\frac{k}{2} x(x - 1)$ and substituting $q^2 = k N + 1$ gives
$$E(N, k) \ge k \binom{m}{2} \ge \frac{k}{2}\left(\frac{q}{k} - \sqrt{q}\right)\left(\frac{q}{k} - \sqrt{q} - 1\right) = \frac{q^2}{2k} - q^{3/2} + \frac{(k - 1) q + k\sqrt{q}}{2} > \frac{N}{2} - (k N + 1)^{3/4},$$
since $\frac{q^2}{2k} = \frac{N}{2} + \frac{1}{2k} > \frac{N}{2}$, $q^{3/2} = (k N + 1)^{3/4}$, and $(k - 1) q + k \sqrt{q} > 0$ for all $`k \ge 1`$. This proves Part (2).

**Proof of Parts (1) and (3) (Interval-partition construction and variance stability).**
Let $N \ge 1$ and $`k \ge 1`$ with $k N \ge 7$, and let $q$ be the largest prime power with $q^2 + q + 1 \le k N$ (which exists since $2^2 + 2 + 1 = 7 \le k N$). By Singer's theorem (1938), there exists a Sidon set $U \subseteq \lbrace1, \dots, q^2 + q + 1\rbrace \subseteq \lbrace1, \dots, k N\rbrace$ of cardinality $|U| = q + 1$.

Partition $\lbrace1, \dots, k N\rbrace$ into the $`k`$ disjoint consecutive blocks $I_r := \lbrace(r - 1)N + 1, \dots, r N\rbrace$ ($r = 1, \dots, k$), and set
$$A_r := \lbrace u - (r - 1)N : u \in U \cap I_r\rbrace \subseteq \lbrace1, \dots, N\rbrace.$$
Each $A_r$ is a translate of a subset of $U$, hence a Sidon set. Suppose $a_1 - a_2 = b_1 - b_2 > 0$ with $a_1, a_2 \in A_r$ and $b_1, b_2 \in A_s$ ($r \ne s$). Setting $u_j = a_j + (r - 1)N \in U \cap I_r$ and $v_j = b_j + (s - 1)N \in U \cap I_s$, we get $u_1 - u_2 = v_1 - v_2 > 0$ with $u_1 \in I_r$, $v_1 \in I_s$, so $u_1 \ne v_1$ (as $I_r \cap I_s = \emptyset$), contradicting that $U$ is Sidon. Thus the sets $\Delta^+(A_1), \dots, \Delta^+(A_k)$ are pairwise disjoint.

Let $a_r := |A_r| \ge 0$, so $\sum_{r=1}^k a_r = |U| = q + 1 \ge 3$. Note that if any $A_r$ is empty, replacing it by $\lbrace1\rbrace$ produces a non-empty admissible $`k`$-family without reducing total cardinality, so $S(N, k) \ge q + 1$.

Now apply Theorem 1(2) to the sequence $(A_1, \dots, A_k)$ (whose proof explicitly allowed $a_r = 0$ provided $S = \sum a_r \ge 1$):
$$\sum_{r=1}^k a_r^2 \le N - 1 + (q + 1) + 2\sqrt{(N - 1) q}.$$
Write $\Delta := \max(0, \sqrt{k N} - (q + 1)) \ge 0$, so $q + 1 \ge \sqrt{k N} - \Delta$ and hence
$$\frac{(q + 1)^2}{k} \ge \frac{(\sqrt{k N} - \Delta)^2}{k} = N - 2\sqrt{\frac{N}{k}}\thinspace\Delta + \frac{\Delta^2}{k} \ge N - 2\sqrt{\frac{N}{k}}\thinspace\Delta.$$
(If $\sqrt{k N} - \Delta < 0$, the bound $\frac{(q+1)^2}{k} \ge N - 2\sqrt{N/k}\thinspace\Delta$ still holds trivially because the right-hand side is negative: $\Delta > \sqrt{kN} \implies N - 2\sqrt{N/k}\thinspace\Delta < N - 2N = -N < 0$.)
By the variance identity,
$$\sum_{r=1}^k \left(a_r - \frac{q + 1}{k}\right)^2 = \sum_{r=1}^k a_r^2 - \frac{(q + 1)^2}{k} \le 2\sqrt{\frac{N}{k}}\thinspace\Delta + (q + 1) + 2\sqrt{(N - 1) q} - 1,$$
proving the displayed variance inequality of Part (3).

Let us derive the consequences:
- **Explicit scales $N = \lceil (q^2 + q + 1)/k \rceil$ (zero analytic number theory):** Here $k N < q^2 + q + 1 + k < (q + 1)^2 + k$, so $(q + 1)^2 > k N - k = k(N - 1)$. Hence $q + 1 > \sqrt{k(N - 1)}$, and therefore
  $$\Delta = \max(0, \sqrt{k N} - (q + 1)) \le \sqrt{k N} - \sqrt{k(N - 1)} = \frac{k}{\sqrt{k N} + \sqrt{k(N - 1)}} \le \sqrt{\frac{k}{N}}.$$
  Thus $2\sqrt{\frac{N}{k}}\thinspace\Delta \le 2$, and every block satisfies $\left|a_r - \frac{q+1}{k}\right| \le \sqrt{2 + (q + 1) + 2\sqrt{(N - 1) q}} = O(k^{1/8} N^{3/8})$. Whenever $k = o(N^{1/5})$, we have $k^{1/8} N^{3/8} = o(\sqrt{N/k})$, so $m := \min_r a_r = (1 - o(1))\sqrt{N/k} \ge 1$ and $E(N, k) \ge k\binom{m}{2} = (\frac{1}{2} - o(1)) N$.
- **All $`N \to \infty`$ for fixed $`k \ge 1`$ (Prime Number Theorem):** Since $q = (1 - o(1))\sqrt{k N}$ as $k N \to \infty$, we have $\Delta = o(\sqrt{k N})$, so $2\sqrt{\frac{N}{k}}\thinspace\Delta = o(N)$ while $(q+1) + 2\sqrt{(N-1)q} = O_k(N^{3/4})$. Hence $\left|a_r - \frac{q+1}{k}\right| = o_k(\sqrt{N})$, so $m = (1 - o_k(1))\sqrt{N/k}$ and $E(N, k) = (\frac{1}{2} - o_k(1)) N = (1 - o_k(1))\binom{f(N)}{2}$.
- **All sufficiently large $`N`$ with $k = o(N^{1/5})$ (Baker–Harman–Pintz 2001):** By Theorem 1 of Baker–Harman–Pintz (2001), for all sufficiently large $x$ there is a prime in $[x - x^{0.525}, x]$. Taking $x = \sqrt{k N} - 1$ gives $q = \sqrt{k N} - O((k N)^{0.2625})$, i.e., $\Delta = O((k N)^{0.2625})$. Then
  $$\sqrt{2\sqrt{\frac{N}{k}}\thinspace\Delta + (q + 1) + 2\sqrt{(N - 1) q}} = O\bigl(N^{0.38125} k^{-0.11875} + k^{0.125} N^{0.375}\bigr).$$
  Both error terms are $o(\sqrt{N/k})$ whenever $k = o(N^{1/5})$ (since $N^{0.38125} k^{-0.11875} \ll N^{0.5} k^{-0.5} \iff k \ll N^{19/61}$ and $k^{0.125} N^{0.375} \ll N^{0.5} k^{-0.5} \iff k \ll N^{1/5}$). Trimming to $m = \min_r a_r$ yields $E(N, k) = (\frac{1}{2} - o(1)) N$.
- **Part (1) (Sublinear $`k = o(N)`$):** For $`F(N, k)`$, monotonicity gives $F(N, k) \ge F(N, 1) = \binom{f(N)}{2} = (\frac{1}{2} - o(1)) N$ (from Singer's construction for $k = 1$), while Theorem 1(3) gives $F(N, k) \le \frac{N-1}{2} + k^{1/4} N^{3/4} + \sqrt{k N} = (\frac{1}{2} + o(1)) N$ whenever $`k = o(N)`$. For $S(N, k)$, our interval-partition construction gives $S(N, k) \ge q + 1 = (1 - o(1))\sqrt{k N}$ (using PNT since $k N \to \infty$), while Theorem 1(3) gives $S(N, k) \le \sqrt{k N} + k^{3/4} N^{1/4} + k = (1 + o(1))\sqrt{k N}$ whenever $`k = o(N)`$. $\square$

---

### 3.3 Proof of Theorem 3

We first prove the upper bounds, then exhibit explicit closed-form constructions (via Skolem and hooked Skolem sequences) matching every case.

**Step 1 (Upper bounds and the mod-$`4`$ parity obstruction).**
For every integer $a \ge 1$, two elementary quadratic inequalities hold:
$$\binom{a}{2} - (a - 1) = \frac{(a - 1)(a - 2)}{2} \ge 0, \qquad \binom{a}{2} - (2a - 3) = \frac{(a - 2)(a - 3)}{2} \ge 0,$$
with equality in the second if and only if $a \in \lbrace2, 3\rbrace$.
Summing over any admissible $`k`$-family $(A_1, \dots, A_k)$ in $\lbrace1, \dots, N\rbrace$ and using $F = \sum_{i=1}^k \binom{a_i}{2} \le N - 1$ gives:
1. $S - k \le F \le N - 1 \implies S(N, k) \le k + N - 1$;
2. $2 S - 3 k \le F \le N - 1 \implies S(N, k) \le \left\lfloor \frac{N - 1 + 3k}{2} \right\rfloor$.

Now suppose $N = 3k + 1$ with $k \equiv 2$ or $3 \pmod 4$. Here $\left\lfloor \frac{N - 1 + 3k}{2} \right\rfloor = 3k$. Suppose for contradiction that an admissible $`k`$-family $(A_1, \dots, A_k)$ in $\lbrace1, \dots, 3k + 1\rbrace$ achieves $S = 3k$. Then
$$0 \le \sum_{i=1}^k \frac{(a_i - 2)(a_i - 3)}{2} = F - 2S + 3k \le 3k - 6k + 3k = 0.$$
Therefore every summand vanishes and $F = 3k$. Thus $a_i \in \lbrace2, 3\rbrace$ for every $i = 1, \dots, k$; since $\sum_{i=1}^k a_i = 3k$, we must have $a_i = 3$ for every $i = 1, \dots, k$. Writing $A_i = \lbrace x_i < y_i < z_i\rbrace$, the positive differences of $A_i$ are $r_i := y_i - x_i$, $s_i := z_i - y_i$, and $r_i + s_i = z_i - x_i$. Because $F = 3k = N - 1$, these $`k`$ triples $\lbrace r_i, s_i, r_i + s_i\rbrace$ partition $\lbrace1, 2, \dots, 3k\rbrace$. Summing all elements gives
$$\frac{3k(3k + 1)}{2} = \sum_{d=1}^{3k} d = \sum_{i=1}^k \bigl(r_i + s_i + (r_i + s_i)\bigr) = 2\sum_{i=1}^k (r_i + s_i),$$
which is even. However, when $k \equiv 2 \pmod 4$ we have $3k \equiv 2 \pmod 4$ and $3k + 1$ odd, so $\frac{3k(3k+1)}{2}$ is odd; when $k \equiv 3 \pmod 4$ we have $3k$ odd and $3k + 1 \equiv 2 \pmod 4$, so $\frac{3k(3k+1)}{2}$ is again odd. Contradiction. Hence $S(3k + 1, k) \le 3k - 1$ whenever $k \equiv 2, 3 \pmod 4$.

**Step 2 (Explicit Skolem and hooked Skolem constructions).**
**Lemma 3.1 (Skolem 1957; O'Keefe 1961).** For every integer $m \ge 1$, there exists a set $`\mathcal{P}_m`$ of $m$ disjoint pairs $(u_j, v_j)$ with $\lbrace v_j - u_j : 1 \le j \le m\rbrace = \lbrace1, 2, \dots, m\rbrace$ such that:
- if $`m \equiv 0, 1 \pmod 4`$, the $2m$ endpoints of $`\mathcal{P}_m`$ partition $\lbrace1, 2, \dots, 2m\rbrace$;
- if $`m \equiv 2, 3 \pmod 4`$, the $2m$ endpoints of $`\mathcal{P}_m`$ partition $\lbrace1, 2, \dots, 2m + 1\rbrace \setminus \lbrace2m\rbrace$.

*Self-contained explicit proof of Lemma 3.1.* Small cases:
- $m = 1$: $\lbrace(1, 2)\rbrace$;
- $m = 2$: $\lbrace(1, 2), (3, 5)\rbrace$;
- $m = 3$: $\lbrace(1, 4), (2, 3), (5, 7)\rbrace$;
- $m = 4$: $\lbrace(1, 2), (3, 6), (4, 8), (5, 7)\rbrace$;
- $m = 5$: $\lbrace(1, 6), (2, 4), (3, 7), (5, 8), (9, 10)\rbrace$.

For all remaining $m \ge 6$, write $m = 4s + r$ with $r \in \lbrace0, 1, 2, 3\rbrace$:
- **$`m = 4s`$ ($s \ge 2$):** Take
  - $(4s + i - 1,\thickspace 8s - i + 1)$ for $1 \le i \le 2s$ (even differences $4s, 4s - 2, \dots, 2$; endpoints $[4s, 8s] \setminus \lbrace6s\rbrace$);
  - $(2s + 1,\thickspace 6s)$ (difference $4s - 1$);
  - $(i,\thickspace 4s - 1 - i)$ for $1 \le i \le s - 1$ (odd differences $4s - 3, \dots, 2s + 1$; endpoints $[1, s - 1] \cup [3s, 4s - 2]$);
  - $(2s,\thickspace 4s - 1)$ (difference $2s - 1$);
  - $(s,\thickspace s + 1)$ (difference $1$);
  - $(s + 2 + j,\thickspace 3s - 1 - j)$ for $0 \le j \le s - 3$ (odd differences $2s - 3, \dots, 3$; endpoints $[s + 2, 2s - 1] \cup [2s + 2, 3s - 1]$).
  A direct check verifies that the intervals partition $[1, 8s]$ disjointly and the differences cover $\lbrace1, \dots, 4s\rbrace$ bijectively.
- **$`m = 4s + 1`$ ($s \ge 2$):** Take
  - $(4s + 1 + i,\thickspace 8s + 3 - i)$ for $1 \le i \le 2s$ (even differences $4s, \dots, 2$; endpoints $[4s + 2, 8s + 2] \setminus \lbrace6s + 2\rbrace$);
  - $(2s + 1,\thickspace 6s + 2)$ (difference $4s + 1$);
  - $(i,\thickspace 4s + 1 - i)$ for $1 \le i \le s$ (odd differences $4s - 1, \dots, 2s + 1$; endpoints $[1, s] \cup [3s + 1, 4s]$);
  - $(2s + 2,\thickspace 4s + 1)$ (difference $2s - 1$);
  - $(s + 1,\thickspace s + 2)$ (difference $1$);
  - $(s + 3 + j,\thickspace 3s - j)$ for $0 \le j \le s - 3$ (odd differences $2s - 3, \dots, 3$; endpoints $[s + 3, 2s] \cup [2s + 3, 3s]$).
  The endpoints partition $[1, 8s + 2]$ and the differences cover $\lbrace1, \dots, 4s + 1\rbrace$.
- **$`m = 4s + 2`$ ($s \ge 1$):** Set $c := 4s + 1$ and take
  - $(i,\thickspace 4s + 2 - i)$ for $1 \le i \le 2s$ (even differences $4s, \dots, 2$; endpoints $[1, 4s + 1] \setminus \lbrace2s + 1\rbrace$);
  - $(2s + 1,\thickspace 6s + 3)$ (difference $4s + 2$);
  - $(c + j,\thickspace c + 4s + 3 - j)$ for $1 \le j \le s$ (odd differences $4s + 1, \dots, 2s + 3$; endpoints $[c + 1, c + s] \cup [c + 3s + 3, c + 4s + 2]$);
  - $(c + 2s + 3,\thickspace c + 4s + 4)$ (difference $2s + 1$);
  - $(c + s + 1,\thickspace c + s + 2)$ (difference $1$);
  - $(c + s + 3 + j,\thickspace c + 3s + 2 - j)$ for $0 \le j \le s - 2$ (odd differences $2s - 1, \dots, 3$; endpoints $[c + s + 3, c + 2s + 1] \cup [c + 2s + 4, c + 3s + 2]$).
  Since $c + 2s + 2 = 6s + 3$ and $c + 4s + 3 = 8s + 4 = 2m$, the endpoints partition $[1, 8s + 5] \setminus \lbrace8s + 4\rbrace$ and the differences cover $\lbrace1, \dots, 4s + 2\rbrace$.
- **$`m = 4s + 3`$ ($s \ge 1$):** Set $c := 4s + 3$ and take
  - $(i,\thickspace 4s + 4 - i)$ for $1 \le i \le 2s + 1$ (even differences $4s + 2, \dots, 2$; endpoints $[1, 4s + 3] \setminus \lbrace2s + 2\rbrace$);
  - $(2s + 2,\thickspace 6s + 5)$ (difference $4s + 3$);
  - the exact same four odd-difference families as in $4s + 2$ with offset $c = 4s + 3$: $(c + j, c + 4s + 3 - j)$ ($1 \le j \le s$), $(c + 2s + 3, c + 4s + 4)$, $(c + s + 1, c + s + 2)$, and $(c + s + 3 + j, c + 3s + 2 - j)$ ($0 \le j \le s - 2$).
  Since $c + 2s + 2 = 6s + 5$ and $c + 4s + 3 = 8s + 6 = 2m$, the endpoints partition $[1, 8s + 7] \setminus \lbrace8s + 6\rbrace$ and the differences cover $\lbrace1, \dots, 4s + 3\rbrace$. $\square$

**Consequence of Lemma 3.1 (Triple packing).** Shifting every pair $`(u_j, v_j) \in \mathcal{P}_m`$ by $m$ yields $m$ pairwise disjoint triples
$$T_j := \lbrace v_j - u_j,\thickspace u_j + m,\thickspace v_j + m\rbrace \qquad (1 \le j \le m),$$
each of the form $\lbrace r_j, s_j, r_j + s_j\rbrace$ with $r_j < s_j$, whose union is $\lbrace1, \dots, 3m\rbrace$ if $`m \equiv 0, 1 \pmod 4`$, and $\lbrace1, \dots, 3m + 1\rbrace \setminus \lbrace3m\rbrace$ if $`m \equiv 2, 3 \pmod 4`$. Each triple $T_j$ is the positive difference set of the $`3`$-element Sidon set $A_j := \lbrace1,\thickspace 1 + r_j,\thickspace 1 + r_j + s_j\rbrace \subseteq \lbrace1, \dots, v_j + m + 1\rbrace$.

**Step 3 (Matching lower bounds in Theorem 3).**
1. If $k \ge N - 1$: take the $N - 1$ pairs $A_d := \lbrace1, 1 + d\rbrace$ for $1 \le d \le N - 1$ and $k - (N - 1)$ singletons $A_j := \lbrace1\rbrace$ for $N \le j \le k$. All $`k`$ sets are non-empty, Sidon, pairwise difference-disjoint in $\lbrace1, \dots, N\rbrace$, and have $\sum |A_i| = 2(N - 1) + (k - N + 1) = k + N - 1$.
2. If $\frac{N - 1}{3} \le k \le N - 1$: set $m := \left\lfloor \frac{N - 1 - k}{2} \right\rfloor \ge 0$. Since $N - 1 \le 3k$, we have $2m \le N - 1 - k \le 2k$, hence $m \le k$ and $3m \le 2m + k \le N - 1$.
   - *Subcase 2a ($`3m \le N - 2`$, or $`m \equiv 0, 1 \pmod 4`$):* The $m$ triples $T_1, \dots, T_m$ from Lemma 3.1 (empty when $m = 0$) all lie inside $\lbrace1, \dots, N - 1\rbrace$ (since $3m \le N - 1$ when $`m \equiv 0, 1 \pmod 4`$, and $3m + 1 \le N - 1$ when $`3m \le N - 2`$), so the corresponding $`3`$-element Sidon sets $A_1, \dots, A_m$ lie in $\lbrace1, \dots, N\rbrace$ and use $3m$ distinct positive differences. There remain $(N - 1) - 3m \ge (k + 2m) - 3m = k - m$ unused integers in $\lbrace1, \dots, N - 1\rbrace$. Choosing $k - m$ of them as $`2`$-element sets $A_j = \lbrace1, 1 + d_j\rbrace$ ($m + 1 \le j \le k$) yields an admissible $`k`$-family with total size
     $$3m + 2(k - m) = 2k + m = 2k + \left\lfloor \frac{N - 1 - k}{2} \right\rfloor = \left\lfloor \frac{N - 1 + 3k}{2} \right\rfloor.$$
   - *Subcase 2b ($`3m = N - 1`$ and $`m \equiv 2, 3 \pmod 4`$):* Since $3m = N - 1 \le 3k$ and $2m \le N - 1 - k = 3m - k$, we have $k \le m \le k$, so $m = k$ and $N = 3k + 1$ with $k \equiv 2, 3 \pmod 4$. Take $m' := k - 1 \ge 1$ triples from Lemma 3.1; their largest difference is at most $3(k - 1) + 1 = 3k - 2 < 3k = N - 1$, leaving at least $3k - 3(k - 1) = 3 \ge 1$ unused difference $d \in \lbrace1, \dots, 3k\rbrace$. Adding the pair $A_k := \lbrace1, 1 + d\rbrace$ yields an admissible $`k`$-family of total size $3(k - 1) + 2 = 3k - 1$, matching Step 1.

This completes the proof of Theorem 3. $\square$

---

### 3.4 Proof of Theorem 4

**Step 1 (Properties of $x_0$ and $\gamma_0$).**
On the interval $(\pi, 3\pi/2)$, the function $g(x) = \tan x - x$ satisfies $g'(x) = \sec^2 x - 1 = \tan^2 x > 0$, $\lim_{x \to \pi^+} g(x) = -\pi < 0$, and $\lim_{x \to (3\pi/2)^-} g(x) = +\infty$. Therefore $g$ has a unique root $x_0 \in (\pi, 3\pi/2)$. Since $x_0 \in (\pi, 3\pi/2)$, we have $\sin x_0 < 0$ and $\gamma_0 = -\frac{2\sin x_0}{x_0} > 0$. (Certified interval arithmetic in `verify_all.py` and `verify_independent.py` establishes $x_0 \in (4.493409457, 4.493409458)$ and $\gamma_0 \in (0.434467256, 0.434467257)$, so $\alpha_0 = \frac{5\gamma_0 - 1}{15} \in (0.078155752, 0.078155753)$.)

**Step 2 (Exact finite-$`N`$ one-frequency Fourier inequality).**
Let $N \ge 2$ and let $(A_1, \dots, A_k)$ be any admissible $`k`$-family in $\lbrace1, \dots, N\rbrace$ with $S = \sum_{i=1}^k |A_i|$ and $D := \bigcup_{i=1}^k \Delta^+(A_i) \subseteq \lbrace1, \dots, N - 1\rbrace$, so $|D| = F = \sum_{i=1}^k \binom{|A_i|}{2}$. Set $E := \lbrace1, \dots, N - 1\rbrace \setminus D$, so $|E| = N - 1 - F$.

For every real $\theta$, expanding the squared modulus gives
$$0 \le \sum_{i=1}^k \left| \sum_{a \in A_i} e^{i \theta a} \right|^2 = \sum_{i=1}^k \left(|A_i| + 2\sum_{d \in \Delta^+(A_i)} \cos(\theta d)\right) = S + 2\sum_{d \in D} \cos(\theta d).$$
Since $\cos(\theta d) \ge -1$ for every $d \in E$,
$$\sum_{d \in D} \cos(\theta d) = \sum_{d=1}^{N-1} \cos(\theta d) - \sum_{d \in E} \cos(\theta d) \le \sum_{d=1}^{N-1} \cos(\theta d) + (N - 1 - F).$$
Now recall the exact Dirichlet telescoping identity for every $\theta \notin 2\pi\mathbb{Z}$:
$$2\sin\negthinspace\left(\frac{\theta}{2}\right)\sum_{d=1}^{N-1} \cos(\theta d) = \sum_{d=1}^{N-1}\left[\sin\negthinspace\left(\left(d + \frac{1}{2}\right)\theta\right) - \sin\negthinspace\left(\left(d - \frac{1}{2}\right)\theta\right)\right] = \sin\negthinspace\left(\left(N - \frac{1}{2}\right)\theta\right) - \sin\negthinspace\left(\frac{\theta}{2}\right),$$
so
$$\sum_{d=1}^{N-1} \cos(\theta d) = \frac{\sin\negthinspace\left(\left(N - \frac{1}{2}\right)\theta\right)}{2\sin(\theta/2)} - \frac{1}{2}.$$
Choose
$$\theta := \frac{x_0}{N - \frac{1}{2}} = \frac{2 x_0}{2N - 1}.$$
Because $N \ge 2$ implies $2N - 1 \ge 3$ and $x_0 < \frac{3\pi}{2}$, the half-angle $u := \frac{\theta}{2} = \frac{x_0}{2N - 1}$ satisfies $0 < u < \frac{\pi}{2}$. Hence $0 < \sin u < u$, so $\frac{1}{\sin u} > \frac{1}{u}$. Multiplying by the **negative** number $\frac{1}{2}\sin x_0 < 0$ reverses the inequality:
$$\frac{\sin x_0}{2\sin u} < \frac{\sin x_0}{2 u} = \frac{\sin x_0}{2 x_0}(2N - 1) = -\frac{\gamma_0}{4}(2N - 1).$$
Therefore,
$$2\sum_{d=1}^{N-1} \cos(\theta d) < -\frac{\gamma_0}{2}(2N - 1) - 1 = -\gamma_0 N + \frac{\gamma_0}{2} - 1.$$
Substituting this into $0 \le S + 2\sum_{d=1}^{N-1}\cos(\theta d) + 2(N - 1 - F)$ gives
$$0 < S - \gamma_0 N + \frac{\gamma_0}{2} - 1 + 2N - 2 - 2F = S - 2F + (2 - \gamma_0) N - 3 + \frac{\gamma_0}{2},$$
and rearranging yields Part (1):
$$2F - S < (2 - \gamma_0) N - 3 + \frac{\gamma_0}{2}.$$

**Step 3 (Integer convex-hull elimination of $S$).**
For every integer $a \ge 0$ and every integer $r \ge 1$, the product of the two consecutive integers $(a - r)$ and $(a - r - 1)$ is nonnegative:
$$\binom{a}{2} - r a + \binom{r + 1}{2} = \frac{(a - r)(a - r - 1)}{2} \ge 0.$$
Summing over $i = 1, \dots, k$ gives $F - r S + \binom{r + 1}{2} k \ge 0$, so $S \le \frac{F + \binom{r+1}{2} k}{r}$. Substituting into Part (1):
$$\frac{2r - 1}{r} F - \frac{r + 1}{2} k = 2F - \frac{F + \binom{r+1}{2} k}{r} \le 2F - S < (2 - \gamma_0) N - 3 + \frac{\gamma_0}{2}.$$
Multiplying by $\frac{r}{2r - 1} > 0$ gives Part (2):
$$F(N, k) < \frac{r(2 - \gamma_0) N + \binom{r + 1}{2} k - r\left(3 - \frac{\gamma_0}{2}\right)}{2r - 1}.$$

**Step 4 (Non-asymptotic exact-partition obstruction and linear-regime phase transition).**
Setting $r = 5$ and $F(N, k) = N - 1$ in Part (2) yields
$$9(N - 1) < 5(2 - \gamma_0) N + 15 k - 15 + \frac{5}{2}\gamma_0 \implies (5\gamma_0 - 1) N + 6 - \frac{5}{2}\gamma_0 < 15 k,$$
which is Part (3):
$$k > \frac{5\gamma_0 - 1}{15} N + \frac{12 - 5\gamma_0}{30} = \alpha_0 N + \frac{12 - 5\gamma_0}{30} > 0.07815575\thinspace N + 0.327588.$$

For Part (4), let $k = \lfloor \alpha N \rfloor$ with $\alpha > 0$:
- *Upper bounds:* Theorem 1(3) gives $\frac{F(N, \lfloor \alpha N \rfloor)}{N} \le \min\negthinspace\left(1,\thickspace \frac{1}{2} + \alpha^{1/4} + \sqrt{\alpha}\right)$ for all $`N`$, and Part (2) divided by $`N`$ gives $\Phi_+(\alpha) \le \frac{r(2 - \gamma_0) + \binom{r+1}{2}\alpha}{2r - 1}$ for every integer $r \ge 1$. At $r = 5$, this equals $\frac{5(2 - \gamma_0) + 15\alpha}{9} = 1 - \frac{5}{3}(\alpha_0 - \alpha) < 1$ for every $\alpha \in (0, \alpha_0)$.
- *Self-contained lower bounds:*
  1. Take $A_1 \subseteq \lbrace1, \dots, N\rbrace$ to be a Singer Sidon set of size $(1 - o(1))\sqrt{N}$ (covering $\frac{1}{2} N - o(N)$ differences in $\lbrace1, \dots, N - 1\rbrace$). There remain $\frac{1}{2} N + o(N)$ unused differences in $\lbrace1, \dots, N - 1\rbrace$; choosing $\min(\lfloor \alpha N \rfloor - 1,\thickspace |\lbrace1, \dots, N - 1\rbrace \setminus \Delta^+(A_1)|)$ of them as $`2`$-element sets $\lbrace1, 1 + d\rbrace$ (and singletons $\lbrace1\rbrace$ for any remaining indices) gives $\Phi_-(\alpha) \ge \min(\frac{1}{2} + \alpha,\thickspace 1)$.
  2. Taking $m = \min(\lfloor \alpha N \rfloor,\thickspace \lfloor (N - 2)/3 \rfloor)$ triples from Lemma 3.1 (each contributing $3$ differences in $\lbrace1, \dots, 3m + 1\rbrace \subseteq \lbrace1, \dots, N - 1\rbrace$) gives $\Phi_-(\alpha) \ge \min(3\alpha,\thickspace 1)$.
- *Sharper lower bound via Ma–Yi (2026) / Wild (1986):* By Theorem 1.1 of Ma–Yi (2026, `arXiv:2608.13739`), for every $\varepsilon > 0$ and all sufficiently large $U$, there exists a family of $b \le U / 10$ pairwise difference-disjoint $`5`$-mark Golomb rulers whose positive differences lie in $\lbrace1, \dots, U\rbrace$ and cover at least $(1 - \varepsilon) U$ integers. Applying this with $U = \min(N - 1,\thickspace \lfloor 10 \alpha N \rfloor)$ (and padding with singletons $\lbrace1\rbrace$ up to $k = \lfloor \alpha N \rfloor$) yields $\Phi_-(\alpha) \ge \min(10\alpha,\thickspace 1)$. In particular, $\Phi_-(\alpha) = \Phi_+(\alpha) = 1$ for all $\alpha \ge \frac{1}{10}$.
- Combining the subcritical upper bound ($\alpha < \alpha_0 \implies \Phi_+(\alpha) < 1$) and supercritical lower bound ($\alpha \ge \frac{1}{10} \implies \Phi_-(\alpha) = 1$) proves $\alpha_0 \le \alpha_{\mathrm{crit}}^+ \le \alpha_{\mathrm{crit}}^- \le \frac{1}{10}$. Finally, $\frac{1}{2} + \alpha \le \Phi_-(\alpha) \le \Phi_+(\alpha) \le \frac{1}{2} + \alpha^{1/4} + \sqrt{\alpha}$ implies $\lim_{\alpha \to 0^+} \Phi_-(\alpha) = \lim_{\alpha \to 0^+} \Phi_+(\alpha) = \frac{1}{2}$. $\square$

---

### 3.5 Proof of Theorem 5

We classify all integers $N \ge 1$ for which $F(N, 2) = N - 1$.

**1. Infinite range $N \ge 22$ (proved by hand).**
Suppose $N \ge 22$ and $F(N, 2) = N - 1$. By Theorem 4(3) with $k = 2$,
$$2 > \alpha_0 N + \frac{12 - 5\gamma_0}{30} \ge 22\thinspace\alpha_0 + \frac{12 - 5\gamma_0}{30} > 22(0.07815575) + 0.327588 = 2.0470145 > 2,$$
a contradiction. Thus $F(N, 2) < N - 1$ for **every** $N \ge 22$.

**2. Finite range $1 \le N \le 21$.**
An exact $`2`$-partition requires integers $a \ge b \ge 1$ with $\binom{a}{2} + \binom{b}{2} = N - 1$.
- **No integer solutions $(a, b)$:** For $N \in \lbrace6, 9, 15, 18, 20\rbrace$ (corresponding to $N - 1 \in \lbrace5, 8, 14, 17, 19\rbrace$), no pair of triangular numbers sums to $N - 1$.
- **Excluded directly by Theorem 4(1) by hand:**
  - $N = 16$ ($N - 1 = 15$): the unique solution is $(a, b) = (6, 1)$, giving $S = 7$ and $2F - S = 30 - 7 = 23$, whereas Theorem 4(1) requires $2F - S < 16(2 - \gamma_0) - 3 + \frac{\gamma_0}{2} < 22.266$.
  - $N = 19$ ($N - 1 = 18$): the unique solution is $(a, b) = (6, 3)$, giving $S = 9$ and $2F - S = 36 - 9 = 27$, whereas Theorem 4(1) requires $2F - S < 19(2 - \gamma_0) - 3 + \frac{\gamma_0}{2} < 26.963$.
- **Nine positive witnesses ($N \in \lbrace1, 2, 3, 4, 5, 7, 8, 10, 12\rbrace$):**
  - $N = 1$: $(\lbrace1\rbrace, \lbrace1\rbrace)$;
  - $N = 2$: $(\lbrace1, 2\rbrace, \lbrace1\rbrace)$;
  - $N = 3$: $(\lbrace1, 2\rbrace, \lbrace1, 3\rbrace)$;
  - $N = 4$: $(\lbrace1, 2, 4\rbrace, \lbrace1\rbrace)$;
  - $N = 5$: $(\lbrace1, 2, 4\rbrace, \lbrace1, 5\rbrace)$;
  - $N = 7$: $(\lbrace1, 2, 5, 7\rbrace, \lbrace1\rbrace)$;
  - $N = 8$: $(\lbrace1, 2, 4, 8\rbrace, \lbrace1, 6\rbrace)$;
  - $N = 10$: $(\lbrace1, 4, 6, 10\rbrace, \lbrace1, 2, 9\rbrace)$;
  - $N = 12$: $(\lbrace1, 2, 5, 10, 12\rbrace, \lbrace1, 7\rbrace)$.
  Direct inspection confirms every pair is admissible in $\lbrace1, \dots, N\rbrace$ and satisfies $\binom{|A|}{2} + \binom{|B|}{2} = N - 1$.
- **Five remaining finite cases ($N \in \lbrace11, 13, 14, 17, 21\rbrace$):** The only candidate size pairs are $(5, 1)$ for $N = 11$, $(4, 4)$ for $N = 13$, $`(5, 3)`$ for $N = 14$, $(5, 4)$ and $`(6, 2)`$ for $N = 17$, and $(5, 5)$ for $N = 21$. Two completely independent exhaustive computer searches (`verify_all.py` via direct element backtracking and `verify_independent.py` via gap-sequence ruler enumeration with bitmask complementation) prove that none of these five values admits an exact $`2`$-Sidon difference partition. (Note that by translation invariance every non-empty Sidon set in $\lbrace1, \dots, N\rbrace$ may be shifted to have minimum element $1$ without altering its difference set or leaving $\lbrace1, \dots, N\rbrace$, so restricting $\min A = \min B = 1$ is exhaustive.)

This completes the proof of Theorem 5. $\square$

### 3.6 Theorem 5 as a statement on graceful graphs

For $a, b \ge 1$ let $K_a \cdot K_b$ be the union of a $K_a$ and a $K_b$ that have exactly one vertex in common. It has $a + b - 1$ vertices and $q := \binom{a}{2} + \binom{b}{2}$ edges, and $K_a \cdot K_1 = K_a$.

**Lemma 3.2.** Let $a, b \ge 1$ and $N := \binom{a}{2} + \binom{b}{2} + 1$. The graph $K_a \cdot K_b$ is graceful if and only if there is an admissible pair $(A, B)$ in $\lbrace1, \dots, N\rbrace$ with $|A| = a$ and $|B| = b$.

*Proof.* If $N = 1$, both statements are true. Let $N \ge 2$, so $q = N - 1 \ge 1$.

Let $f$ be a graceful labelling, and let $A$ and $B$ be the sets of the numbers $f(v) + 1$ for $v$ in $K_a$ and in $K_b$. They are subsets of $\lbrace1, \dots, N\rbrace$ with $a$ and $b$ elements. The $q$ edges have $q$ different differences, so $A$ and $B$ are Sidon sets and $\Delta^+(A) \cap \Delta^+(B) = \emptyset$.

Conversely, let $(A, B)$ be admissible with these sizes. The sets $\Delta^+(A)$ and $\Delta^+(B)$ are disjoint subsets of $\lbrace1, \dots, N - 1\rbrace$ with $N - 1$ elements in total, so they partition $\lbrace1, \dots, N - 1\rbrace$. The difference $N - 1$ belongs to one of them. The statement is symmetric in $(A, a)$ and $(B, b)$, so let it belong to $\Delta^+(A)$; then $1, N \in A$. Translate $B$ so that $\min B = 1$; it stays in $\lbrace1, \dots, N\rbrace$ and $\Delta^+(B)$ does not change. Now $1 \in A \cap B$, and there is no second common element, since two common elements would give a common difference. So $A$ and $B$ can be used, after subtracting $1$, as labels of $K_a$ and $K_b$ with the common vertex labelled $0$. The labels are distinct, lie in $\lbrace0, \dots, q\rbrace$, and the differences along the edges are $1, \dots, q$, each once. $\square$

**Corollary 3.3.** For $a \ge b \ge 2$, the graph $K_a \cdot K_b$ is graceful if and only if $(a, b) \in \lbrace(2, 2), (3, 2), (4, 2), (4, 3), (5, 2)\rbrace$.

*Proof.* The pairs given in §3.5 for $N = 3, 5, 8, 10, 12$ have sizes $(2, 2)$, $(3, 2)$, $`(4, 2)`$, $`(4, 3)`$, $`(5, 2)`$, so Lemma 3.2 gives one direction. For the other, let $K_a \cdot K_b$ be graceful with $a \ge b \ge 2$, and let $`N`$ be as in Lemma 3.2. Then $N \ge 3$ and $F(N, 2) = N - 1$, so $N \in \lbrace3, 4, 5, 7, 8, 10, 12\rbrace$ by Theorem 5. The solutions of $\binom{a}{2} + \binom{b}{2} = N - 1$ with $a \ge b \ge 2$ are $(2, 2)$ for $N = 3$, none for $N = 4$, $(3, 2)$ for $N = 5$, $(3, 3)$ for $N = 7$, $`(4, 2)`$ for $N = 8$, $`(4, 3)`$ for $N = 10$ and $`(5, 2)`$ for $N = 12$. The pair $(3, 3)$ is impossible by parity: the three differences of $x < y < z$ have the even sum $2(z - x)$, while $1 + 2 + \dots + 6 = 21$ is odd. $\square$

The case $b = 1$ of Lemma 3.2 with Theorem 5 is the known fact that $K_a$ is graceful if and only if $a \le 4$. Also known are the cases $a = b$ of Corollary 3.3, the pairs $(3, 2)$, $`(4, 2)`$ and $`(5, 2)`$, and the exclusion of $(5, 4)$ (Section 2).

---

## 4. What Is Computational and Limitations

- **Proved entirely by hand (zero computation):** Theorem 1, Theorem 2, Theorem 3 (including the self-contained explicit proof of Lemma 3.1), Theorem 4 (with certified interval arithmetic for the decimal value of $\gamma_0$ and $\alpha_0$), and the infinite range $N \ge 22$ plus $N \in \lbrace16, 19\rbrace$ of Theorem 5.
- **Proved by hand + finite exhaustive computation:** The five finite cases $N \in \lbrace11, 13, 14, 17, 21\rbrace$ of Theorem 5 are checked exhaustively by two independently written pure-Python programs using distinct representations (element backtracking vs. gap-sequence bitmask complementation).
- **External published inputs clearly identified:** Singer (1938), Bose–Chowla (1960), Prime Number Theorem, Baker–Harman–Pintz (2001) for the growing-$`k`$ clause of Theorem 2(3), and Ma–Yi (2026, `arXiv:2608.13739`) / Wild (1986) for the $10\alpha$ lower bound (and $\alpha_{\mathrm{crit}}^- \le 1/10$) in Theorem 4(4).
- **Open questions left unresolved:**
  1. Closing the gap $\alpha_0 \approx 0.078156 \le \alpha_{\mathrm{crit}}^+ \le \alpha_{\mathrm{crit}}^- \le 0.10$ for mixed-size $`k`$-families, and determining whether the limit $\Phi(\alpha) = \lim_{N \to \infty} F(N, \lfloor \alpha N \rfloor)/N$ exists for all $\alpha \in (0, 1/10)$.
  2. Determining whether the asymptotic size-pair region $\lbrace(\alpha, \beta) \ge 0 : \exists \text{ admissible } (A_N, B_N) \text{ with } |A_N|/\sqrt{N} \to \alpha,\ |B_N|/\sqrt{N} \to \beta\rbrace$ equals the entire quarter-disk $\alpha^2 + \beta^2 \le 1$ (beyond the known boundary points $(1, 0)$, $(0, 1)$, and $`(1/\sqrt{2}, 1/\sqrt{2})`$).
  3. Obtaining an effective (non-compactness) lower bound on the excess $F(N, 2) - \binom{f(N)}{2}$ in Erdős Problem #43(i).
