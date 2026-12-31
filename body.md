**Note on the printed problem.** Both original questions of Erdős Problem #43 were already disproved by others (Barreto, Dec 2025, equal sizes; Sandhu, Apr 2026, via #42 and an observation of Tao, bounded excess). We prove all-$N$, all-$k$ theorems for the $k$-set generalization and classify exact $2$-Sidon difference partitions.

Repository: https://github.com/palmentropyc/erdos-43

## Statement
Call $(A_1, \dots, A_k)$ admissible in $\{1, \dots, N\}$ ($N, k \ge 1$) if each $A_i \subseteq \{1, \dots, N\}$ is a non-empty Sidon set and $(A_i - A_i) \cap (A_j - A_j) = \{0\}$ ($i \ne j$). Define $F(N, k) := \max \sum_{i=1}^k \binom{|A_i|}{2}$ ($F(N, 1) = \binom{f(N)}{2}$, $F(N, 2)$ is #43), $S(N, k) := \max \sum_{i=1}^k |A_i|$, and $E(N, k) := \max \{ k \binom{m}{2} : \exists \text{ admissible } (A_1, \dots, A_k),\ |A_1| = \cdots = |A_k| = m \}$.

## Known
- $k = 1$: Lindström (1969) proved $f(N) \le \sqrt{N} + N^{1/4} + 1$, matching Singer (1938) and Bose–Chowla (1960).
- $k = 2$: Barreto (Dec 2025) gave $E(N, 2) = \frac{N}{2} - O(N^{3/4})$ along $N = (q^2 - 1)/2$; Sandhu (Apr 2026) resolved #42, disproving $F(N, 2) \le \binom{f(N)}{2} + O(1)$ ineffectively; Tao noted $|A| \le (1/\sqrt{2} + o(1))\sqrt{N}$ when $|A| = |B|$; `itsfinidi/erdos-155-sidon-increments` bounds this case explicitly (#155).
- Uniform fixed-$t$ rulers (unbounded $k$): Ma–Yi (Aug 2026, arXiv:2608.13739) proved asymptotic full coverage iff $3 \le t \le 5$, using Wild (1986)/Mathon (1987) for $t = 5$ and an asymptotic Fourier obstruction with the constant $\gamma_0$ below for $t \ge 6$.
- Finite $F(N, 2)$ tables: $N \le 63$ (`przchojecki/agentic-erdos`, Mar 2026) and $N \le 80$ (Bitmatico, Zenodo 10.5281/zenodo.25725974, Dec 2026).
- Graceful graphs: $F(N, 2) = N - 1$ iff some $K_a$ and $K_b$ sharing one vertex, with $N - 1$ edges in total, form a graceful graph. Known, via Gallian's survey: $b = 1$; $a = b$; $(3, 2)$; $(4, 2)$; and, for *disjoint* $K_a \cup K_b$ with $a, b \ge 2$, graceful iff $\{a, b\} = \{4, 2\}$ or $\{5, 2\}$ (Zhou 1993). Also $(5, 4)$ (Garcia-Milà, Zenodo 10.5281/zenodo.25488661). Papers on perfect systems of difference sets with few components were not opened.

## Result
Let $x_0 \in (\pi, 3\pi/2)$ satisfy $\tan x_0 = x_0$, $\gamma_0 := -2\sin x_0/x_0 = 0.4344672564\ldots$, and $\alpha_0 := (5\gamma_0 - 1)/15 = 0.0781557521\ldots$.

1. **Theorem 1 (All-$(N, k)$ Lindström bounds — by hand):** For all $N, k, L \ge 1$ and every admissible family ($S = \sum |A_i|$, $F = \sum \binom{|A_i|}{2}$), $2F \le N + L - 2 + (N - 1)(S - 1)/L$, whence $F \le \frac{N-1}{2} + \sqrt{(N-1)(S-1)}$ and
   $$S(N, k) \le \min(k + N - 1,\; \sqrt{kN} + k^{3/4} N^{1/4} + k), \qquad F(N, k) \le \min\bigl(N - 1,\; \tfrac{N-1}{2} + k^{1/4} N^{3/4} + \sqrt{kN}\bigr),$$
   recovering Lindström's exact $k = 1$ constants.
2. **Theorem 2 (Sublinear rigidity & all-$N$, all-$k$ equal-size disproofs — by hand):** For all $k = o(N)$, $F(N, k) = (\frac{1}{2} + o(1))N$ and $S(N, k) = (1 + o(1))\sqrt{kN}$. For equal sizes: (a) a modular $k$-class Bose–Chowla split gives $E(N, k) > \frac{N}{2} - (kN + 1)^{3/4}$ for every $k \ge 1$ and prime power $q > k^2$ with $k \mid (q^2 - 1)$ at $N = (q^2 - 1)/k$; (b) Singer interval partitioning + variance stability gives $E(N, k) = (\frac{1}{2} - o(1))N$ for **all** sufficiently large $N$ and every fixed $k \ge 1$ (PNT), and uniformly for $k = o(N^{1/5})$ (Baker–Harman–Pintz 2001).
3. **Theorem 3 (Exact $S(N, k)$ for $k \ge (N - 1)/3$ — by hand):** For all $N \ge 1$: if $k \ge N - 1$, $S(N, k) = k + N - 1$; if $\frac{N-1}{3} \le k \le N - 1$, then $S(N, k) = 3k - 1$ when $N = 3k + 1$ with $k \equiv 2, 3 \pmod 4$, and $S(N, k) = \lfloor (N - 1 + 3k)/2 \rfloor$ otherwise.
4. **Theorem 4 (Exact finite-$N$ mixed-size Fourier obstruction & phase transition — by hand):** For all $N \ge 2$, $k \ge 1$, and arbitrary sizes, $2F - S < (2 - \gamma_0)N - 3 + \gamma_0/2$, hence for every integer $r \ge 1$,
   $$F(N, k) < \frac{r(2 - \gamma_0)N + \binom{r+1}{2}k - r(3 - \gamma_0/2)}{2r - 1}.$$
   Thus $F(N, k) = N - 1$ forces $k > \alpha_0 N + (12 - 5\gamma_0)/30 > 0.07815575\, N + 0.327588$. Writing $\Phi_\pm(\alpha) = \limsup/\liminf F(N, \lfloor \alpha N \rfloor)/N$: $\Phi(0^+) = 1/2$, $\Phi_+(\alpha) \le 1 - \frac{5}{3}(\alpha_0 - \alpha) < 1$ for $\alpha < \alpha_0$, and $\Phi_-(\alpha) = 1$ for $\alpha \ge 1/10$ (via Ma–Yi / Wild), pinning the critical mixed-size density to $[\alpha_0, 1/10]$.
5. **Theorem 5 (All-$N$ classification of exact $2$-partitions):** For all $N \ge 1$, $F(N, 2) = N - 1$ iff $N \in \{1, 2, 3, 4, 5, 7, 8, 10, 12\}$. Theorem 4 excludes all $N \ge 22$ and $N \in \{16, 19\}$ by hand; $N \in \{11, 13, 14, 17, 21\}$ are checked exhaustively by two scripts. Equivalently, for $a \ge b \ge 2$, $K_a$ and $K_b$ sharing one vertex are graceful iff $(a, b) \in \{(2,2), (3,2), (4,2), (4,3), (5,2)\}$. We claim no novelty for Theorem 5, nor for the bound on $k$ in Theorem 4.

## Method
Sliding-window Cauchy–Schwarz; $k$-class Bose–Chowla splitting and Singer interval partitioning; Skolem constructions and parity; finite-$N$ Dirichlet kernel at $\theta = x_0/(N - 1/2)$ ($\sin u < u$ gives a zero-error strict bound) paired with $\binom{a}{2} \ge ra - \binom{r+1}{2}$.

## How to check
Run `sh run_all.sh` (< 1 s, pure Python 3 stdlib, zero `assert`). `verify_all.py` and `verify_independent.py` certify $(x_0, \gamma_0, \alpha_0)$, test the theorems with different algorithms, and run controls.

## What is not ours
Disproofs of printed #43 (Barreto, Sandhu, Tao); Singer, Bose–Chowla, Lindström ($k=1$), Skolem/O'Keefe, Baker–Harman–Pintz; uniform $t$-mark threshold (Ma–Yi / Wild); tables for $N \le 80$; the bound for #155; the known cases of Theorem 5.

## Status
Partial multi-set generalization of an already-disproved Erdős problem. Written by Google Gemini (in Antigravity) at Daniel Seijo's request; graceful-graph comparison by Claude Opus 5.6; not reviewed by a human mathematician.
