# Multi-Set Difference-Disjoint Sidon Families (Erdős Problem #43)

Both original printed questions of Erdős Problem #43 were already disproved by others (Kevin Barreto in December 2025 for equal sizes, and Harjas Sandhu in April 2026 via Erdős Problem #42 for bounded excess). This package establishes new all-$N$, all-$k$ theorems for the $k$-set generalization—maximizing $\sum_{i=1}^k \binom{|A_i|}{2}$, its equal-size restriction $E(N, k)$, and total cardinality $S(N, k) = \max \sum_{i=1}^k |A_i|$ over non-empty Sidon sets $A_1, \dots, A_k \subseteq \lbrace1, \dots, N\rbrace$ with $(A_i - A_i) \cap (A_j - A_j) = \lbrace0\rbrace$—together with a complete all-$N$ classification of exact $2$-Sidon difference partitions.

The last classification (Theorem 5) is equivalent to asking when two complete graphs with one common vertex are graceful. Parts of the answer are in the older literature on graph labellings and perfect systems of difference sets, and several papers of that literature could not be opened. We make no claim of novelty for Theorem 5, nor for the lower bound on $k$ in Theorem 4(3) (`PROOF.md`, Section 2).

## Contents
- `PROOF.md`: Self-contained proofs of Theorems 1–5 and Lemma 3.1, with full attribution and limitations.
- `body.md`: Concise submission summary (under 6,000 characters).
- `verify_all.py`: Primary pure-Python stdlib verification suite (exact `Fraction` interval certification, finite-field Bose–Chowla and Singer audits, Lemma 3.1 for $m \le 300$, exact searches, 3 positive and 7 negative controls).
- `verify_independent.py`: Independently written pure-Python stdlib verifier (60-digit `Decimal` certification, gap-sequence bitmask complementation, bitmask DP, companion-matrix finite-field checks, literal window/Fourier audits, 2 positive and 5 negative controls).
- `run_all.sh`: Reproduces both verification suites and writes logs to `logs/`.
- `NOTES.md`: Prior-art search log, failed attempts, and self-audit record.

## Reproduction
```sh
sh run_all.sh
```

## Use of AI
This work—including the proofs, verification scripts, and self-checks—was drafted by Google Gemini (in Antigravity) at Daniel Seijo's request. Every theorem is proved by hand (with the five finite cases $N \in \lbrace11, 13, 14, 17, 21\rbrace$ of Theorem 5 checked exhaustively by two independent Python scripts), and the work has not been reviewed by a human mathematician. On 31 December 2026, after a review, Claude Opus 5.6 in Claude Code added the comparison with graceful graphs and perfect systems of difference sets (`PROOF.md`, Section 2 and §3.6).
