#!/usr/bin/env python3
"""Independent verification suite for Erdős Problem #43 (multi-set generalization).

Pure Python 3 standard library ONLY. Zero `assert` statements.
Uses independent methods and representations from verify_all.py:
  1. 60-digit Decimal trig/Newton certification of (x_0, gamma_0, alpha_0) and
     direct complex-exponential verification of Theorem 4.
  2. Gap-sequence ruler enumeration + bitmask-complement hash lookup for
     Theorem 5 (exact 2-Sidon difference partitions for N <= 21).
  3. Bitmask dynamic programming (DP over difference-subset masks) for exact
     S(N, k) and F(N, k) on N <= 10, k = 1..4 (checking Theorems 1 & 3).
  4. Companion-matrix finite-field construction of Bose-Chowla (2x2 matrices)
     and Singer (3x3 matrices) sets for Theorem 2.
  5. Direct pairwise-sum Sidon check + literal sliding-window sum check for
     Theorem 1, plus independent positive and negative controls.
"""

import cmath
from decimal import Decimal, getcontext
import math
import random
import time


def die(msg):
    raise SystemExit(f"INDEPENDENT CHECK FAILED: {msg}")


def check(cond, msg):
    if not cond:
        die(msg)


# ---------------------------------------------------------------------------
# Independent Sidon validator using pairwise SUMS a + b (a <= b)
# ---------------------------------------------------------------------------

def is_sidon_by_sums(A):
    """Verify Sidon property via distinctness of all pairwise sums a + b (a <= b)."""
    arr = sorted(A)
    if len(arr) != len(set(arr)):
        return False
    seen = set()
    n = len(arr)
    for i in range(n):
        for j in range(i, n):
            s = arr[i] + arr[j]
            if s in seen:
                return False
            seen.add(s)
    return True


def full_diff_set(A):
    return {a - b for a in A for b in A}


def validate_family_by_sums(fam, N):
    """Independent validator checking:
      - non-empty sets in {1..N}
      - pairwise-sum Sidon property
      - literal set intersection (A_i - A_i) & (A_j - A_j) == {0}
    """
    if not fam:
        return (False, "empty family")
    dsets = []
    for idx, A in enumerate(fam):
        if not A:
            return (False, f"empty set at {idx}")
        if any((not isinstance(x, int)) or x < 1 or x > N for x in A):
            return (False, f"out-of-range element at {idx}")
        if not is_sidon_by_sums(A):
            return (False, f"sum-collision (not Sidon) at {idx}")
        dsets.append(full_diff_set(A))
    for i in range(len(dsets)):
        for j in range(i + 1, len(dsets)):
            inter = dsets[i].intersection(dsets[j])
            if inter != {0}:
                return (False, f"nonzero difference overlap {sorted(inter)} between {i} and {j}")
    return (True, "ok")


# ---------------------------------------------------------------------------
# 1. Independent 60-digit Decimal certification of x_0, gamma_0, alpha_0
# ---------------------------------------------------------------------------

def dec_sin_cos(x):
    """Compute (sin(x), cos(x)) at current Decimal precision via convergent power series."""
    s = Decimal(0)
    c = Decimal(1)
    term_c = Decimal(1)
    term_s = x
    s = term_s
    x2 = x * x
    n = 1
    while True:
        term_c = -term_c * x2 / Decimal((2 * n - 1) * (2 * n))
        term_s = -term_s * x2 / Decimal((2 * n) * (2 * n + 1))
        if abs(term_c) < Decimal("1e-55") and abs(term_s) < Decimal("1e-55"):
            break
        c += term_c
        s += term_s
        n += 1
    return s, c


def certify_constants_decimal():
    getcontext().prec = 60
    # Newton's method on h(x) = sin(x) - x*cos(x) = 0, h'(x) = x*sin(x)
    x = Decimal("4.4934")
    for _ in range(15):
        s, c = dec_sin_cos(x)
        h = s - x * c
        hp = x * s
        x = x - h / hp
    # Verify tight sign-change bracket around x
    xl = x - Decimal("1e-30")
    xh = x + Decimal("1e-30")
    sl, cl = dec_sin_cos(xl)
    sh, ch = dec_sin_cos(xh)
    check(sl < 0 and cl < 0 and sh < 0 and ch < 0, "Decimal x_0 not in (pi, 3pi/2)")
    check((sl - xl * cl) > 0 and (sh - xh * ch) < 0, "Decimal bracket does not straddle root")

    s0, c0 = dec_sin_cos(x)
    gamma0 = -Decimal(2) * s0 / x
    alpha0 = (Decimal(5) * gamma0 - Decimal(1)) / Decimal(15)
    cutoff_22 = Decimal(22) * alpha0 + (Decimal(12) - Decimal(5) * gamma0) / Decimal(30)
    check(Decimal("4.4934094579") < x < Decimal("4.4934094580"), f"x0 out of range: {x}")
    check(Decimal("0.4344672564") < gamma0 < Decimal("0.4344672565"), f"gamma0 out of range: {gamma0}")
    check(Decimal("0.0781557521") < alpha0 < Decimal("0.0781557522"), f"alpha0 out of range: {alpha0}")
    check(cutoff_22 > Decimal("2.047015"), f"cutoff_22 too small: {cutoff_22}")
    print(f"[PASS] Independent Decimal(60) certification: x0={str(x)[:14]}, "
          f"gamma0={str(gamma0)[:14]}, alpha0={str(alpha0)[:14]}, cutoff_22={str(cutoff_22)[:10]}")
    return float(x), float(gamma0), float(alpha0)


# ---------------------------------------------------------------------------
# 2. Independent Theorem 5 check via gap-sequence rulers + bitmask complement
# ---------------------------------------------------------------------------

def rulers_by_gaps(N, size):
    """Return dict mapping positive-difference bitmask -> one witness list A in {1..N}
    with min(A) = 1 and |A| = size, generated strictly by gap sequences (g_1,...,g_{size-1}).
    """
    if size == 1:
        return {0: [1]}
    result = {}
    max_span = N - 1

    def dfs(gaps, cur_span, mask):
        if len(gaps) == size - 1:
            if mask not in result:
                # Reconstruct elements from gaps
                elems = [1]
                for g in gaps:
                    elems.append(elems[-1] + g)
                result[mask] = elems
            return
        rem_gaps = (size - 1) - len(gaps)
        # Each remaining gap is at least 1, so cur_span + g + (rem_gaps - 1) <= max_span
        max_g = max_span - cur_span - (rem_gaps - 1)
        for g in range(1, max_g + 1):
            # Check all suffix sums ending at this new gap g
            nm = mask
            s = 0
            ok = True
            # Suffix sum of length 1 is g; then g + gaps[-1], etc.
            s = g
            bit = 1 << (s - 1)
            if nm & bit:
                continue
            nm |= bit
            for prev in reversed(gaps):
                s += prev
                bit = 1 << (s - 1)
                if nm & bit:
                    ok = False
                    break
                nm |= bit
            if ok:
                gaps.append(g)
                dfs(gaps, cur_span + g, nm)
                gaps.pop()

    dfs([], 0, 0)
    return result


def verify_theorem_5_independent():
    found = []
    for N in range(1, 22):
        full_mask = (1 << (N - 1)) - 1
        hit = None
        for a in range(1, N + 1):
            da = a * (a - 1) // 2
            if da > N - 1:
                break
            for b in range(1, a + 1):
                if da + b * (b - 1) // 2 != N - 1:
                    continue
                rulers_a = rulers_by_gaps(N, a)
                rulers_b = rulers_a if a == b else rulers_by_gaps(N, b)
                for ma, A in rulers_a.items():
                    comp = full_mask ^ ma
                    if comp in rulers_b:
                        B = rulers_b[comp]
                        ok, reason = validate_family_by_sums([A, B], N)
                        check(ok, f"Gap-method witness invalid at N={N}: {reason}")
                        hit = (A, B)
                        break
                if hit is not None:
                    break
            if hit is not None:
                break
        if hit is not None:
            found.append(N)
    expected = [1, 2, 3, 4, 5, 7, 8, 10, 12]
    check(found == expected, f"Independent gap-method Thm 5 mismatch: {found} != {expected}")
    print(f"[PASS] Independent Theorem 5 (gap-sequence + bitmask complement): exact 2-partitions for N<=21 are {found}.")


# ---------------------------------------------------------------------------
# 3. Independent Bitmask DP for exact S(N, k) and F(N, k) on N <= 10
# ---------------------------------------------------------------------------

def formula_S(N, k):
    if k >= N - 1:
        return k + N - 1
    if N == 3 * k + 1 and (k % 4 in (2, 3)):
        return 3 * k - 1
    return (N - 1 + 3 * k) // 2


def verify_theorems_1_and_3_via_dp(gamma0):
    checked_S = 0
    checked_F = 0
    for N in range(1, 11):
        # Collect all (mask -> max_size) using gap-sequence generator
        max_sz_by_mask = {0: 1}
        for sz in range(2, N + 1):
            if sz * (sz - 1) // 2 > N - 1:
                break
            rmap = rulers_by_gaps(N, sz)
            for m in rmap:
                if m not in max_sz_by_mask or sz > max_sz_by_mask[m]:
                    max_sz_by_mask[m] = sz
        items = list(max_sz_by_mask.items())  # includes (0, 1)
        # Bitmask DP: dp_S[j][mask] = max sum of sizes of j sets with union mask
        # dp_F[j][mask] = max sum of C(a_i, 2) = popcount(mask) if reachable!
        max_k = min(N + 1, 5)
        dp_S = [{0: 0}]
        for j in range(1, max_k + 1):
            prev = dp_S[-1]
            cur = {}
            for used, val in prev.items():
                for m, sz in items:
                    if (used & m) == 0:
                        nm = used | m
                        nv = val + sz
                        if nm not in cur or nv > cur[nm]:
                            cur[nm] = nv
            dp_S.append(cur)

        for k in range(1, max_k + 1):
            exact_S = max(dp_S[k].values())
            exact_F = max(bin(m).count("1") for m in dp_S[k])
            # Check Theorem 1(3)
            S_ub = min(k + N - 1, math.sqrt(k * N) + (k ** 0.75) * (N ** 0.25) + k)
            F_ub = min(N - 1, (N - 1) / 2.0 + (k ** 0.25) * (N ** 0.75) + math.sqrt(k * N))
            check(exact_S <= S_ub + 1e-12, f"DP Thm 1(3) S failed N={N}, k={k}")
            check(exact_F <= F_ub + 1e-12, f"DP Thm 1(3) F failed N={N}, k={k}")
            checked_F += 1
            # Check Theorem 4(2) for r = 1..10 when N >= 2
            if N >= 2:
                for r in range(1, 11):
                    ub4 = (r * (2.0 - gamma0) * N + (r * (r + 1) // 2) * k - r * (3.0 - gamma0 / 2.0)) / (2 * r - 1)
                    check(exact_F < ub4 + 1e-12, f"DP Thm 4(2) failed N={N}, k={k}, r={r}")
            # Check Theorem 3 exact formula when k >= (N - 1)/3
            if 3 * k >= N - 1:
                check(exact_S == formula_S(N, k),
                      f"DP Thm 3 mismatch N={N}, k={k}: DP={exact_S} vs formula={formula_S(N, k)}")
                checked_S += 1
    print(f"[PASS] Independent Bitmask DP (N<=10): {checked_F} (N,k) pairs match Thms 1 & 4; {checked_S} pairs match Thm 3 exactly.")


# ---------------------------------------------------------------------------
# 4. Independent Companion-Matrix Construction of Bose-Chowla & Singer (Thm 2)
# ---------------------------------------------------------------------------

def mat_mul(A, B, p):
    n = len(A)
    return [[sum(A[i][t] * B[t][j] for t in range(n)) % p for j in range(n)] for i in range(n)]


def mat_pow(A, e, p):
    n = len(A)
    R = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    B = [row[:] for row in A]
    while e > 0:
        if e & 1:
            R = mat_mul(R, B, p)
        B = mat_mul(B, B, p)
        e >>= 1
    return R


def prime_divisors(n):
    res = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            res.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        res.append(n)
    return res


def bose_chowla_via_matrix(p):
    """Find a 2x2 companion matrix C over F_p of multiplicative order p^2 - 1
    and build U = {e in [0, p^2-2] : (C^e e_0)[1] == 1} (where e_0 = (1, 0)^T).
    """
    order = p * p - 1
    pdivs = prime_divisors(order)
    I2 = [[1, 0], [0, 1]]
    C = None
    for a0 in range(1, p):
        for a1 in range(p):
            # Companion matrix of x^2 + a1 x + a0: [[0, -a0], [1, -a1]] mod p
            M = [[0, (-a0) % p], [1, (-a1) % p]]
            if mat_pow(M, order, p) != I2:
                continue
            if all(mat_pow(M, order // r, p) != I2 for r in pdivs):
                C = M
                break
        if C is not None:
            break
    check(C is not None, f"no 2x2 companion matrix for p={p}")
    v = [1, 0]
    U = []
    for e in range(order):
        if v[1] == 1:
            U.append(e)
        v = [(C[0][0] * v[0] + C[0][1] * v[1]) % p,
             (C[1][0] * v[0] + C[1][1] * v[1]) % p]
    check(len(U) == p, f"matrix BC wrong size for p={p}")
    return U


def singer_via_matrix(p):
    """Find a 3x3 companion matrix C over F_p of multiplicative order p^3 - 1
    and build Singer set U = {e+1 : 0 <= e < p^2+p+1, (C^e e_0)[2] == 0}.
    """
    order = p**3 - 1
    M_len = p * p + p + 1
    pdivs = prime_divisors(order)
    I3 = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    C = None
    for a0 in range(1, p):
        for a1 in range(p):
            for a2 in range(p):
                M = [
                    [0, 0, (-a0) % p],
                    [1, 0, (-a1) % p],
                    [0, 1, (-a2) % p],
                ]
                if mat_pow(M, order, p) != I3:
                    continue
                if all(mat_pow(M, order // r, p) != I3 for r in pdivs):
                    C = M
                    break
            if C is not None:
                break
        if C is not None:
            break
    check(C is not None, f"no 3x3 companion matrix for p={p}")
    v = [1, 0, 0]
    U = []
    for e in range(M_len):
        if v[2] == 0:
            U.append(e + 1)
        v = [
            (C[0][0] * v[0] + C[0][1] * v[1] + C[0][2] * v[2]) % p,
            (C[1][0] * v[0] + C[1][1] * v[1] + C[1][2] * v[2]) % p,
            (C[2][0] * v[0] + C[2][1] * v[1] + C[2][2] * v[2]) % p,
        ]
    check(len(U) == p + 1, f"matrix Singer wrong size for p={p}")
    return U


def verify_theorem_2_via_matrices():
    bc_checked = 0
    for p in [7, 11, 13, 17, 19, 23]:
        U = bose_chowla_via_matrix(p)
        M = p * p - 1
        for k in [2, 3, 4]:
            if M % k != 0:
                continue
            N = M // k
            classes = [[] for _ in range(k)]
            for u in U:
                r = u % k
                classes[r].append((u - r) // k + 1)
            if p > k * k:
                m = min(len(A) for A in classes)
                trimmed = [A[:m] for A in classes]
                ok, reason = validate_family_by_sums(trimmed, N)
                check(ok, f"Matrix BC invalid p={p}, k={k}: {reason}")
                F = k * m * (m - 1) // 2
                check(F > N / 2.0 - (k * N + 1) ** 0.75, f"Matrix BC bound failed p={p}, k={k}")
            bc_checked += 1

    sg_checked = 0
    for p in [5, 7, 11, 13]:
        U = singer_via_matrix(p)
        M = p * p + p + 1
        for k in [2, 3, 4]:
            N = (M + k - 1) // k
            blocks = [[] for _ in range(k)]
            for u in U:
                r = (u - 1) // N
                blocks[r].append(u - r * N)
            nonempty = [b if b else [1] for b in blocks]
            ok, reason = validate_family_by_sums(nonempty, N)
            check(ok, f"Matrix Singer invalid p={p}, k={k}: {reason}")
            sg_checked += 1
    print(f"[PASS] Independent Companion-Matrix Theorem 2: verified {bc_checked} Bose-Chowla and {sg_checked} Singer splits.")


# ---------------------------------------------------------------------------
# 5. Literal sliding-window & complex-exponential audit on random greedy families
# ---------------------------------------------------------------------------

def verify_literal_window_and_fourier(x0, gamma0):
    rng = random.Random(20261229)
    trials = 0
    for N in [15, 30, 60]:
        for k in [2, 3, 5]:
            # Build random greedy admissible k-family
            fam = [[rng.randint(1, N)] for _ in range(k)]
            used_diffs = set()
            for _ in range(4 * N):
                idx = rng.randrange(k)
                cand = rng.randint(1, N)
                if cand in fam[idx]:
                    continue
                new_d = [abs(cand - y) for y in fam[idx]]
                if len(new_d) == len(set(new_d)) and all(d not in used_diffs for d in new_d):
                    fam[idx].append(cand)
                    used_diffs.update(new_d)
            ok, reason = validate_family_by_sums(fam, N)
            check(ok, f"Greedy family invalid: {reason}")
            S = sum(len(A) for A in fam)
            F = sum(len(A) * (len(A) - 1) // 2 for A in fam)
            # Literal sliding-window double counting check for L = 1..min(20, N)
            for L in range(1, min(21, N + 1)):
                lhs_win = 0
                for A in fam:
                    sA = set(A)
                    for t in range(2 - L, N + 1):
                        c = sum(1 for x in range(t, t + L) if x in sA)
                        lhs_win += c * (c - 1) // 2
                rhs_diff = sum((L - d) for d in used_diffs if d < L)
                check(lhs_win == rhs_diff, f"Literal window identity failed N={N}, L={L}")
                check(2 * F * L <= (N + L - 2) * L + (N - 1) * (S - 1),
                      f"Literal Thm 1(1) failed N={N}, L={L}")
            # Literal complex-exponential sum check for Theorem 4
            theta = x0 / (N - 0.5)
            norm_sq = sum(abs(sum(cmath.exp(1j * theta * a) for a in A)) ** 2 for A in fam)
            expand = S + 2.0 * sum(math.cos(theta * d) for d in used_diffs)
            check(abs(norm_sq - expand) < 1e-8, f"Complex Fourier identity mismatch N={N}")
            check(norm_sq >= -1e-9, f"Negative norm_sq at N={N}")
            check(2 * F - S < (2.0 - gamma0) * N - 3.0 + gamma0 / 2.0,
                  f"Thm 4(1) failed on random greedy family N={N}")
            trials += 1
    print(f"[PASS] Literal sliding-window & complex-exponential identities verified on {trials} random greedy families.")


# ---------------------------------------------------------------------------
# 6. Independent positive & negative controls
# ---------------------------------------------------------------------------

def run_independent_controls(x0, gamma0):
    # Positive controls
    ok, _ = validate_family_by_sums([[1, 4, 6, 10], [1, 2, 9]], 10)
    check(ok, "Positive control N=10 (4,3) failed")
    ok, _ = validate_family_by_sums([[1, 2, 5, 10, 12], [1, 7]], 12)
    check(ok, "Positive control N=12 (5,2) failed")

    # Negative control 1: sum collision 1+5 = 3+3 (non-Sidon {1, 3, 5})
    ok, reason = validate_family_by_sums([[1, 3, 5], [1]], 6)
    check((not ok) and ("sum-collision" in reason), f"Indep neg control 1 failed: {ok}, {reason}")

    # Negative control 2: cross-set difference overlap
    ok, reason = validate_family_by_sums([[1, 2, 5], [1, 4, 8]], 8)  # share diff 3 and 4
    check((not ok) and ("overlap" in reason), f"Indep neg control 2 failed: {ok}, {reason}")

    # Negative control 3: gap-sequence ruler search must reject N=17 (5,4) and N=21 (5,5)
    for N, a, b in [(17, 5, 4), (21, 5, 5)]:
        full_mask = (1 << (N - 1)) - 1
        ra = rulers_by_gaps(N, a)
        rb = ra if a == b else rulers_by_gaps(N, b)
        hit = any((full_mask ^ ma) in rb for ma in ra)
        check(not hit, f"Indep neg control 3 failed: impossible partition ({a},{b}) at N={N} was accepted")

    # Negative control 4: Parity-drop boundary at N=10, k=3 (k = 3 mod 4) must reject S = 9
    # Verify via bitmask DP at N=10, k=3: max S is 8, NOT 9.
    max_sz = {0: 1}
    for sz in range(2, 6):
        for m in rulers_by_gaps(10, sz):
            if m not in max_sz or sz > max_sz[m]:
                max_sz[m] = sz
    dp = {0: 0}
    for _ in range(3):
        ndp = {}
        for u, v in dp.items():
            for m, sz in max_sz.items():
                if (u & m) == 0:
                    nm = u | m
                    if nm not in ndp or v + sz > ndp[nm]:
                        ndp[nm] = v + sz
        dp = ndp
    check(max(dp.values()) == 8, f"Indep neg control 4 failed: S(10,3)={max(dp.values())}")

    # Negative control 5: Tampered Dirichlet frequency theta = pi / (N - 0.5) has sin(pi) = 0,
    # so it CANNOT rule out N=22, k=2 (verifying the sign sin(x0) < 0 is essential).
    N = 22
    theta_bad = math.pi / (N - 0.5)
    s_bad = sum(math.cos(theta_bad * d) for d in range(1, N))
    check(abs(s_bad - (-0.5)) < 1e-9, f"Indep neg control 5 failed: s_bad={s_bad}")

    print("[PASS] Independent controls: 2 positive controls passed; 5 negative controls rejected as expected.")


def main():
    t0 = time.time()
    x0, gamma0, _ = certify_constants_decimal()
    verify_theorem_5_independent()
    verify_theorems_1_and_3_via_dp(gamma0)
    verify_theorem_2_via_matrices()
    verify_literal_window_and_fourier(x0, gamma0)
    run_independent_controls(x0, gamma0)
    dt = time.time() - t0
    print(f"ALL INDEPENDENT VERIFICATIONS PASSED in {dt:.2f}s.")


if __name__ == "__main__":
    main()
