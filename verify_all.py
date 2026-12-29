#!/usr/bin/env python3
"""Primary verification suite for Erdős Problem #43 (multi-set generalization).

Pure Python 3 standard library ONLY. Zero `assert` statements.
Includes certified rational interval arithmetic for (x_0, gamma_0, alpha_0),
constructive audits of Theorems 1-5, exhaustive finite checks, positive
controls, and negative controls.
"""

from fractions import Fraction
import math
import sys
import time


def fail(msg):
    raise SystemExit(f"VERIFICATION FAILED: {msg}")


def require(cond, msg):
    if not cond:
        fail(msg)


# ---------------------------------------------------------------------------
# Basic admissibility validators (from definitions)
# ---------------------------------------------------------------------------

def positive_diffs(A):
    """Return sorted list of positive differences if A is a Sidon set, else None."""
    s = sorted(A)
    if len(s) != len(set(s)):
        return None
    diffs = set()
    n = len(s)
    for i in range(n):
        for j in range(i + 1, n):
            d = s[j] - s[i]
            if d in diffs:
                return None
            diffs.add(d)
    return sorted(diffs)


def check_admissible(family, N):
    """Validate that `family` is an admissible k-family in {1..N}.
    Returns (ok, reason, S, F).
    """
    if not family:
        return (False, "empty family", 0, 0)
    used_diffs = set()
    S = 0
    F = 0
    for idx, A in enumerate(family):
        if len(A) == 0:
            return (False, f"set {idx} is empty", 0, 0)
        for x in A:
            if not isinstance(x, int) or x < 1 or x > N:
                return (False, f"element {x} out of range [1, {N}]", 0, 0)
        pd = positive_diffs(A)
        if pd is None:
            return (False, f"set {idx} is not Sidon", 0, 0)
        for d in pd:
            if d in used_diffs:
                return (False, f"shared nonzero difference {d}", 0, 0)
            used_diffs.add(d)
        S += len(A)
        F += len(A) * (len(A) - 1) // 2
    return (True, "ok", S, F)


# ---------------------------------------------------------------------------
# Certified exact-rational interval arithmetic for sin, cos, x_0, gamma_0, alpha_0
# ---------------------------------------------------------------------------

def sin_cos_bounds(x, terms=20):
    """Return rigorous exact-Fraction intervals (sin_lo, sin_hi), (cos_lo, cos_hi)
    for rational x > 0 using Taylor series with exact Lagrange remainder bound.
    Requires x <= 6 and terms >= 16 so the series is alternating and decreasing
    past the truncation point.
    """
    x = Fraction(x)
    # sin(x) = sum_{n=0}^{terms-1} (-1)^n x^{2n+1}/(2n+1)!
    # Remainder after N terms is bounded by |x|^{2N+1}/(2N+1)!
    s_sum = Fraction(0)
    c_sum = Fraction(0)
    fact = 1
    x_pow = Fraction(1)
    for n in range(terms):
        # cos term: (-1)^n x^{2n} / (2n)!
        c_term = x_pow / fact
        if n % 2 == 1:
            c_sum -= c_term
        else:
            c_sum += c_term
        # advance to 2n+1
        x_pow *= x
        fact *= (2 * n + 1)
        s_term = x_pow / fact
        if n % 2 == 1:
            s_sum -= s_term
        else:
            s_sum += s_term
        # advance to 2n+2
        x_pow *= x
        fact *= (2 * n + 2)
    c_rem = x_pow / fact
    s_rem = (x_pow * x) / (fact * (2 * terms + 1))
    return (s_sum - s_rem, s_sum + s_rem), (c_sum - c_rem, c_sum + c_rem)


def certify_constants():
    """Certify x_0 in (4.493409457, 4.493409458),
    gamma_0 in (0.434467256, 0.434467257),
    alpha_0 in (0.078155752, 0.078155753) using exact Fraction arithmetic.
    """
    x_lo = Fraction(4493409457, 10**9)
    x_hi = Fraction(4493409458, 10**9)
    # Verify pi < x_lo < x_hi < 3*pi/2: since pi < 3.15 < 4.49 < 4.50 < 4.71 < 3*pi/2,
    # check cos < 0 and sin < 0 at both endpoints (which certifies (pi, 3pi/2)
    # together with x in (4, 5)!).
    (slo_l, shi_l), (clo_l, chi_l) = sin_cos_bounds(x_lo, terms=22)
    (slo_h, shi_h), (clo_h, chi_h) = sin_cos_bounds(x_hi, terms=22)
    require(shi_l < 0 and chi_l < 0, "x_lo not in (pi, 3pi/2)")
    require(shi_h < 0 and chi_h < 0, "x_hi not in (pi, 3pi/2)")

    # Since cos(x) < 0 on [x_lo, x_hi]:
    # tan(x) - x < 0 <=> sin(x) - x*cos(x) > 0 (multiply by cos(x) < 0!)
    # tan(x) - x > 0 <=> sin(x) - x*cos(x) < 0
    # At x_lo we want tan(x_lo) < x_lo <=> sin(x_lo) - x_lo*cos(x_lo) > 0.
    f_lo_min = slo_l - x_lo * chi_l  # since cos < 0, -x_lo*cos >= -x_lo*chi_l
    require(f_lo_min > 0, f"failed sign check at x_lo: {float(f_lo_min)}")
    # At x_hi we want tan(x_hi) > x_hi <=> sin(x_hi) - x_hi*cos(x_hi) < 0.
    f_hi_max = shi_h - x_hi * clo_h
    require(f_hi_max < 0, f"failed sign check at x_hi: {float(f_hi_max)}")

    # On [x_lo, x_hi], sin(x) is decreasing (since cos(x) < 0),
    # wait: in (pi, 3pi/2), sin(x) is DECREASING (from 0 to -1), so
    # sin(x_hi) <= sin(x_0) <= sin(x_lo) < 0.
    # Thus -sin(x_lo) <= -sin(x_0) <= -sin(x_hi), and x_lo <= x_0 <= x_hi:
    # gamma_0 = -2*sin(x_0)/x_0 satisfies:
    g_lo = (-2 * shi_l) / x_hi
    g_hi = (-2 * slo_h) / x_lo
    require(g_lo > Fraction(434467256, 10**9), f"g_lo too small: {float(g_lo)}")
    require(g_hi < Fraction(434467257, 10**9), f"g_hi too large: {float(g_hi)}")

    a_lo = (5 * g_lo - 1) / 15
    a_hi = (5 * g_hi - 1) / 15
    require(a_lo > Fraction(78155752, 10**9), f"a_lo too small: {float(a_lo)}")
    require(a_hi < Fraction(78155753, 10**9), f"a_hi too large: {float(a_hi)}")

    # Check Theorem 5 hand cutoff at N = 22: alpha_0 * 22 + (12 - 5*gamma_0)/30 > 2
    cutoff_22_lo = 22 * a_lo + (12 - 5 * g_hi) / 30
    require(cutoff_22_lo > 2, f"N=22 cutoff failed: {float(cutoff_22_lo)}")

    # Check Theorem 5 hand exclusions at N = 16 and N = 19:
    # 2F - S < (2 - gamma_0)*N - 3 + gamma_0/2
    rhs_16_hi = (2 - g_lo) * 16 - 3 + g_hi / 2
    require(rhs_16_hi < 23, f"N=16 exclusion failed: {float(rhs_16_hi)}")
    rhs_19_hi = (2 - g_lo) * 19 - 3 + g_hi / 2
    require(rhs_19_hi < 27, f"N=19 exclusion failed: {float(rhs_19_hi)}")

    print(f"[PASS] Certified constants: x0 in ({float(x_lo):.10f}, {float(x_hi):.10f}), "
          f"gamma0 in ({float(g_lo):.10f}, {float(g_hi):.10f}), "
          f"alpha0 in ({float(a_lo):.11f}, {float(a_hi):.11f}), "
          f"N=22 bound > {float(cutoff_22_lo):.6f} > 2")
    return x_lo, x_hi, g_lo, g_hi, a_lo, a_hi


# ---------------------------------------------------------------------------
# Theorem 1 verification (exact sliding-window + closed-form checks)
# ---------------------------------------------------------------------------

def verify_theorem_1():
    # 1. Verify sliding-window and closed-form bounds on exact brute-force optima for N=1..11, k=1..4
    for N in range(1, 12):
        # Generate all non-empty Sidon subsets of {1..N} with min element 1
        by_mask = {}
        def gen(cur, mask, start):
            sz = len(cur)
            if mask not in by_mask or sz > by_mask[mask]:
                by_mask[mask] = sz
            for x in range(start, N + 1):
                nm = mask
                ok = True
                for y in cur:
                    bit = 1 << (x - y - 1)
                    if nm & bit:
                        ok = False
                        break
                    nm |= bit
                if ok:
                    cur.append(x)
                    gen(cur, nm, x + 1)
                    cur.pop()
        gen([1], 0, 2)
        pos_items = [(sz, m) for m, sz in by_mask.items() if m != 0]
        pos_items.sort(key=lambda t: (-t[0], t[1]))

        for k in range(1, 5):
            best_S = [k]
            best_F = [0]
            def bt(idx, used, cnt, cur_S, cur_F):
                rem = k - cnt
                tot_S = cur_S + rem
                if tot_S > best_S[0]:
                    best_S[0] = tot_S
                if cur_F > best_F[0]:
                    best_F[0] = cur_F
                # Verify Theorem 1(1) for every integer L in 1..2N+2 on this admissible tuple
                for L in range(1, 2 * N + 2):
                    lhs = 2 * cur_F * L
                    rhs = (N + L - 2) * L + (N - 1) * (tot_S - 1)
                    if lhs > rhs:
                        fail(f"Thm 1(1) failed at N={N}, k={k}, L={L}, F={cur_F}, S={tot_S}")
                if rem == 0:
                    return
                for i in range(idx, len(pos_items)):
                    sz, m = pos_items[i]
                    if (used & m) == 0:
                        bt(i + 1, used | m, cnt + 1, cur_S + sz, cur_F + sz * (sz - 1) // 2)
            bt(0, 0, 0, 0, 0)
            S_ub = min(k + N - 1, math.sqrt(k * N) + (k**0.75) * (N**0.25) + k)
            F_ub = min(N - 1, (N - 1) / 2.0 + (k**0.25) * (N**0.75) + math.sqrt(k * N))
            require(best_S[0] <= S_ub + 1e-12, f"Thm 1(3) S bound failed at N={N}, k={k}")
            require(best_F[0] <= F_ub + 1e-12, f"Thm 1(3) F bound failed at N={N}, k={k}")

    # 2. Verify algebraic derivation steps over wide (N, k) grid
    test_vals = [1, 2, 3, 5, 10, 50, 1000, 10**6, 10**9]
    for N in test_vals:
        for k in [1, 2, 3, 7, 25, 100, 10000]:
            # Check that S_max = sqrt(kN) + k^(3/4)N^(1/4) + k satisfies S_max >= exact root of S <= sqrt(k)*(sqrt(N)+sqrt(S))
            root_sqrt_S = (math.sqrt(k) + math.sqrt(k + 4.0 * math.sqrt(k * N))) / 2.0
            root_S = root_sqrt_S * root_sqrt_S
            closed_S = math.sqrt(k * N) + (k**0.75) * (N**0.25) + k
            require(root_S <= closed_S + 1e-6 * closed_S,
                    f"Algebraic S step failed for N={N}, k={k}: {root_S} > {closed_S}")
            require(root_sqrt_S <= (k * N)**0.25 + math.sqrt(k) + 1e-9,
                    f"Algebraic sqrt(S) step failed for N={N}, k={k}")
    print("[PASS] Theorem 1: exact sliding-window and closed-form bounds verified.")


# ---------------------------------------------------------------------------
# Theorem 2 verification: Bose-Chowla modular split & Singer interval split
# ---------------------------------------------------------------------------

def poly_mul_mod(a, b, mod_poly, p):
    deg = len(mod_poly) - 1
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
    for i in range(len(res) - 1, deg - 1, -1):
        c = res[i]
        if c:
            for j in range(deg + 1):
                res[i - deg + j] = (res[i - deg + j] - c * mod_poly[j]) % p
    return tuple(res[:deg])


def poly_pow_mod(base, exp, mod_poly, p):
    deg = len(mod_poly) - 1
    res = tuple([1] + [0] * (deg - 1))
    b = base
    while exp > 0:
        if exp & 1:
            res = poly_mul_mod(res, b, mod_poly, p)
        b = poly_mul_mod(b, b, mod_poly, p)
        exp >>= 1
    return res


def prime_factors(n):
    facs = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            facs.add(d)
            n //= d
        d += 1
    if n > 1:
        facs.add(n)
    return facs


def find_primitive_poly(p, deg):
    """Find a monic primitive polynomial of degree `deg` (2 or 3) over F_p."""
    order = p**deg - 1
    pf = prime_factors(order)
    x = tuple([0, 1] + [0] * (deg - 2))
    one = tuple([1] + [0] * (deg - 1))
    if deg == 2:
        for a0 in range(1, p):
            for a1 in range(p):
                mod_poly = (a0, a1, 1)
                if poly_pow_mod(x, order, mod_poly, p) != one:
                    continue
                if all(poly_pow_mod(x, order // r, mod_poly, p) != one for r in pf):
                    return mod_poly
    elif deg == 3:
        for a0 in range(1, p):
            for a1 in range(p):
                for a2 in range(p):
                    mod_poly = (a0, a1, a2, 1)
                    if poly_pow_mod(x, order, mod_poly, p) != one:
                        continue
                    if all(poly_pow_mod(x, order // r, mod_poly, p) != one for r in pf):
                        return mod_poly
    fail(f"no primitive poly found for p={p}, deg={deg}")


def bose_chowla_set(p):
    """Build Bose-Chowla modular Sidon set U subset {0..p^2-2} of size p."""
    mod_poly = find_primitive_poly(p, 2)
    M = p * p - 1
    x = (0, 1)
    cur = (1, 0)
    U = []
    for e in range(M):
        # cur is theta^e; check if cur = (a, 1) = a + theta for some a in F_p
        if cur[1] == 1:
            U.append(e)
        cur = poly_mul_mod(cur, x, mod_poly, p)
    require(len(U) == p, f"Bose-Chowla size mismatch for p={p}: {len(U)}")
    return U


def singer_set(p):
    """Build Singer Sidon set U subset {1..p^2+p+1} of size p+1."""
    mod_poly = find_primitive_poly(p, 3)
    M = p * p + p + 1
    x = (0, 1, 0)
    cur = (1, 0, 0)
    U = []
    for e in range(M):
        # Hyperplane: coefficient of x^2 equals 0 (linear form on F_{p^3}/F_p)
        if cur[2] == 0:
            U.append(e + 1)
        cur = poly_mul_mod(cur, x, mod_poly, p)
    require(len(U) == p + 1, f"Singer size mismatch for p={p}: {len(U)}")
    return U


def verify_theorem_2():
    # 1. Bose-Chowla modular k-residue-class split
    bc_cases = 0
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        U = bose_chowla_set(p)
        M = p * p - 1
        for k in [2, 3, 4, 5, 6, 8]:
            if M % k != 0:
                continue
            N = M // k
            classes = [[] for _ in range(k)]
            for u in U:
                r = u % k
                classes[r].append((u - r) // k + 1)
            # Check modular Sidon and pairwise modular disjointness
            mod_diffs = set()
            for r in range(k):
                A = classes[r]
                for i in range(len(A)):
                    for j in range(len(A)):
                        if i == j:
                            continue
                        d = (A[i] - A[j]) % N
                        require(d != 0 and d not in mod_diffs,
                                f"BC modular collision p={p}, k={k}")
                        mod_diffs.add(d)
            sizes = [len(A) for A in classes]
            var_sum = sum((a - p / k) ** 2 for a in sizes)
            require(var_sum <= p - 1 - 1.0 / k + 1e-9,
                    f"BC variance bound violated p={p}, k={k}: {var_sum}")
            if p > k * k:
                m = min(sizes)
                require(m >= 1, f"BC min size < 1 for p={p} > k^2={k*k}")
                trimmed = [A[:m] for A in classes]
                ok, reason, S, F = check_admissible(trimmed, N)
                require(ok, f"BC trimmed inadmissible: {reason}")
                lb = N / 2.0 - (k * N + 1) ** 0.75
                require(F > lb, f"BC Theorem 2(2) lower bound failed p={p}, k={k}: {F} <= {lb}")
            bc_cases += 1

    # 2. Singer interval-partition construction (both exact scales and arbitrary N)
    sg_cases = 0
    for p in [3, 5, 7, 11, 13, 17, 19, 23]:
        U = singer_set(p)
        M = p * p + p + 1
        for k in [2, 3, 4, 5]:
            # Exact scale N = ceil(M / k)
            N = (M + k - 1) // k
            blocks = [[] for _ in range(k)]
            for u in U:
                r = (u - 1) // N
                blocks[r].append(u - r * N)
            sizes = [len(b) for b in blocks]
            # Validate pairwise disjoint positive differences
            used = set()
            for b in blocks:
                pd = positive_diffs(b)
                require(pd is not None, f"Singer block not Sidon p={p}, k={k}")
                for d in pd:
                    require(d not in used, f"Singer cross-block collision p={p}, k={k}")
                    used.add(d)
            # Check exact variance bound of Theorem 2(3)
            Delta = max(0.0, math.sqrt(k * N) - (p + 1))
            require(Delta <= math.sqrt(k / N) + 1e-12, f"Delta bound failed p={p}, k={k}")
            var_sum = sum((a - (p + 1) / k) ** 2 for a in sizes)
            var_ub = 2.0 * math.sqrt(N / k) * Delta + (p + 1) + 2.0 * math.sqrt((N - 1) * p)
            require(var_sum <= var_ub + 1e-9,
                    f"Singer variance bound violated p={p}, k={k}: {var_sum} > {var_ub}")
            sg_cases += 1

    # Arbitrary non-Singer N check with k = 2, 3, 4
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    singer_cache = {p: singer_set(p) for p in primes}
    for N in [40, 75, 120, 180]:
        for k in [2, 3]:
            p = max(q for q in primes if q * q + q + 1 <= k * N)
            U = singer_cache[p]
            blocks = [[] for _ in range(k)]
            for u in U:
                r = (u - 1) // N
                blocks[r].append(u - r * N)
            sizes = [len(b) for b in blocks]
            Delta = max(0.0, math.sqrt(k * N) - (p + 1))
            var_sum = sum((a - (p + 1) / k) ** 2 for a in sizes)
            var_ub = 2.0 * math.sqrt(N / k) * Delta + (p + 1) + 2.0 * math.sqrt((N - 1) * p)
            require(var_sum <= var_ub + 1e-9, f"Arbitrary N={N}, k={k} variance failed")
            nonempty = [b if b else [1] for b in blocks]
            ok, reason, S, F = check_admissible(nonempty, N)
            require(ok and S >= p + 1, f"Arbitrary N={N}, k={k} inadmissible: {reason}")
            sg_cases += 1

    print(f"[PASS] Theorem 2: verified {bc_cases} Bose-Chowla modular splits and {sg_cases} Singer interval partitions.")


# ---------------------------------------------------------------------------
# Theorem 3 verification: explicit Skolem / hooked Skolem + exact S(N, k)
# ---------------------------------------------------------------------------

def skolem_or_hooked(m):
    """Exact closed-form construction from Lemma 3.1 of PROOF.md."""
    if m == 0:
        return []
    if m == 1:
        return [(1, 2)]
    if m == 2:
        return [(1, 2), (3, 5)]
    if m == 3:
        return [(1, 4), (2, 3), (5, 7)]
    if m == 4:
        return [(1, 2), (3, 6), (4, 8), (5, 7)]
    if m == 5:
        return [(1, 6), (2, 4), (3, 7), (5, 8), (9, 10)]
    r = m % 4
    s = m // 4
    P = []
    if r == 0:
        for i in range(1, 2 * s + 1):
            P.append((4 * s + i - 1, 8 * s - i + 1))
        P.append((2 * s + 1, 6 * s))
        for i in range(1, s):
            P.append((i, 4 * s - 1 - i))
        P.append((2 * s, 4 * s - 1))
        P.append((s, s + 1))
        for j in range(0, s - 2):
            P.append((s + 2 + j, 3 * s - 1 - j))
    elif r == 1:
        for i in range(1, 2 * s + 1):
            P.append((4 * s + 1 + i, 8 * s + 3 - i))
        P.append((2 * s + 1, 6 * s + 2))
        for i in range(1, s + 1):
            P.append((i, 4 * s + 1 - i))
        P.append((2 * s + 2, 4 * s + 1))
        P.append((s + 1, s + 2))
        for j in range(0, s - 2):
            P.append((s + 3 + j, 3 * s - j))
    elif r == 2:
        for i in range(1, 2 * s + 1):
            P.append((i, 4 * s + 2 - i))
        P.append((2 * s + 1, 6 * s + 3))
        c = 4 * s + 1
        for j in range(1, s + 1):
            P.append((c + j, c + 4 * s + 3 - j))
        P.append((c + 2 * s + 3, c + 4 * s + 4))
        P.append((c + s + 1, c + s + 2))
        for j in range(0, s - 1):
            P.append((c + s + 3 + j, c + 3 * s + 2 - j))
    else:  # r == 3
        for i in range(1, 2 * s + 2):
            P.append((i, 4 * s + 4 - i))
        P.append((2 * s + 2, 6 * s + 5))
        c = 4 * s + 3
        for j in range(1, s + 1):
            P.append((c + j, c + 4 * s + 3 - j))
        P.append((c + 2 * s + 3, c + 4 * s + 4))
        P.append((c + s + 1, c + s + 2))
        for j in range(0, s - 1):
            P.append((c + s + 3 + j, c + 3 * s + 2 - j))
    return P


def formula_S(N, k):
    if k >= N - 1:
        return k + N - 1
    if N == 3 * k + 1 and (k % 4 in (2, 3)):
        return 3 * k - 1
    return (N - 1 + 3 * k) // 2


def construct_optimal_S_family(N, k):
    """Explicit witness construction from Theorem 3 for k >= (N - 1) / 3."""
    if k >= N - 1:
        fam = [[1, 1 + d] for d in range(1, N)]
        fam.extend([[1]] * (k - (N - 1)))
        return fam
    if N == 3 * k + 1 and (k % 4 in (2, 3)):
        m = k - 1
    else:
        m = (N - 1 - k) // 2
    pairs = skolem_or_hooked(m)
    fam = []
    used = set()
    for u, v in pairs:
        d1 = v - u
        d2 = u + m
        d3 = v + m
        fam.append([1, 1 + d1, 1 + d3])
        used.update((d1, d2, d3))
    rem_diffs = [d for d in range(1, N) if d not in used]
    need_pairs = k - m
    require(len(rem_diffs) >= need_pairs, f"not enough unused diffs at N={N}, k={k}")
    for d in rem_diffs[:need_pairs]:
        fam.append([1, 1 + d])
    return fam


def exact_S_backtrack(N, k):
    by_mask = {}
    def gen(cur, mask, start):
        sz = len(cur)
        if mask not in by_mask or sz > by_mask[mask]:
            by_mask[mask] = sz
        for x in range(start, N + 1):
            nm = mask
            ok = True
            for y in cur:
                bit = 1 << (x - y - 1)
                if nm & bit:
                    ok = False
                    break
                nm |= bit
            if ok:
                cur.append(x)
                gen(cur, nm, x + 1)
                cur.pop()
    gen([1], 0, 2)
    pos_items = sorted([(sz, m) for m, sz in by_mask.items() if m != 0], key=lambda t: (-t[0], t[1]))
    best = [k]
    max_sz = pos_items[0][0] if pos_items else 1
    def bt(idx, used, cnt, tot):
        rem = k - cnt
        if tot + rem * max_sz <= best[0]:
            return
        if tot + rem > best[0]:
            best[0] = tot + rem
        if rem == 0:
            return
        for i in range(idx, len(pos_items)):
            sz, m = pos_items[i]
            if tot + rem * sz <= best[0]:
                break
            if (used & m) == 0:
                bt(i + 1, used | m, cnt + 1, tot + sz)
    bt(0, 0, 0, 0)
    return best[0]


def verify_theorem_3():
    # 1. Lemma 3.1 up to m = 300
    for m in range(1, 301):
        P = skolem_or_hooked(m)
        require(len(P) == m, f"Skolem length mismatch at m={m}")
        pts = [x for pair in P for x in pair]
        diffs = [v - u for u, v in P]
        exp_pts = set(range(1, 2 * m + 1)) if (m % 4 in (0, 1)) else (set(range(1, 2 * m + 2)) - {2 * m})
        require(len(pts) == 2 * m and set(pts) == exp_pts, f"Skolem points mismatch at m={m}")
        require(set(diffs) == set(range(1, m + 1)), f"Skolem diffs mismatch at m={m}")

    # 2. Constructive witnesses for ALL 1 <= N <= 60 and ceil((N-1)/3) <= k <= N+2
    w_cnt = 0
    for N in range(1, 61):
        k_min = max(1, (N - 1 + 2) // 3)
        for k in range(k_min, N + 3):
            fam = construct_optimal_S_family(N, k)
            ok, reason, S, F = check_admissible(fam, N)
            require(ok, f"Theorem 3 witness inadmissible N={N}, k={k}: {reason}")
            require(len(fam) == k, f"Theorem 3 witness wrong k at N={N}, k={k}")
            require(S == formula_S(N, k), f"Theorem 3 witness S={S} != {formula_S(N, k)} at N={N}, k={k}")
            w_cnt += 1

    # 3. Exhaustive exact optimality for ALL 1 <= N <= 12 and k >= ceil((N-1)/3)
    ex_cnt = 0
    for N in range(1, 13):
        k_min = max(1, (N - 1 + 2) // 3)
        for k in range(k_min, N + 2):
            e = exact_S_backtrack(N, k)
            f = formula_S(N, k)
            require(e == f, f"Theorem 3 exhaustive mismatch N={N}, k={k}: exact={e}, formula={f}")
            ex_cnt += 1

    print(f"[PASS] Theorem 3: Lemma 3.1 verified for m=1..300; {w_cnt} witnesses verified (N<=60); {ex_cnt} exhaustive matches (N<=12).")


# ---------------------------------------------------------------------------
# Theorem 4 & Theorem 5 verification
# ---------------------------------------------------------------------------

def verify_theorems_4_and_5(x_lo, x_hi, g_lo, g_hi):
    x0 = float((x_lo + x_hi) / 2)
    gamma0 = float((g_lo + g_hi) / 2)

    # 1. Verify Dirichlet identity and strict inequality for ALL N = 2..500
    for N in range(2, 501):
        theta = x0 / (N - 0.5)
        s_direct = sum(math.cos(theta * d) for d in range(1, N))
        s_closed = math.sin(x0) / (2.0 * math.sin(theta / 2.0)) - 0.5
        ub = -(gamma0 / 4.0) * (2 * N - 1) - 0.5
        require(abs(s_direct - s_closed) < 1e-9, f"Dirichlet identity mismatch at N={N}")
        require(s_closed < ub, f"Dirichlet upper bound failed at N={N}")

    # 2. Verify integer convex-hull inequality for all 0 <= a <= 100, 1 <= r <= 30
    for r in range(1, 31):
        for a in range(0, 101):
            val = a * (a - 1) // 2 - r * a + r * (r + 1) // 2
            require(val >= 0, f"Convex-hull inequality failed at a={a}, r={r}")
            if a in (r, r + 1):
                require(val == 0, f"Convex-hull equality failed at a={a}, r={r}")

    # 3. Verify Theorem 5: exact 2-Sidon difference partitions for ALL 1 <= N <= 21
    positive_witnesses = {
        1: [[1], [1]],
        2: [[1, 2], [1]],
        3: [[1, 2], [1, 3]],
        4: [[1, 2, 4], [1]],
        5: [[1, 2, 4], [1, 5]],
        7: [[1, 2, 5, 7], [1]],
        8: [[1, 2, 4, 8], [1, 6]],
        10: [[1, 4, 6, 10], [1, 2, 9]],
        12: [[1, 2, 5, 10, 12], [1, 7]],
    }
    for N, fam in positive_witnesses.items():
        ok, reason, S, F = check_admissible(fam, N)
        require(ok and F == N - 1, f"Thm 5 witness failed at N={N}: {reason}, F={F}")
        if N >= 2:
            rhs = (2.0 - gamma0) * N - 3.0 + gamma0 / 2.0
            require(2 * F - S < rhs, f"Thm 4(1) failed on witness N={N}")

    # Exhaustive search by element backtracking for ALL 1 <= N <= 21
    found_N = []
    for N in range(1, 22):
        # Enumerate candidate (a, b) with a >= b >= 1 and C(a,2)+C(b,2) == N-1
        cands = []
        for a in range(1, N + 1):
            da = a * (a - 1) // 2
            if da > N - 1:
                break
            for b in range(1, a + 1):
                if da + b * (b - 1) // 2 == N - 1:
                    cands.append((a, b))
        exists = False
        for a, b in cands:
            used = [False] * N
            def bt(idx, cur, start):
                sz = a if idx == 0 else b
                if len(cur) == sz:
                    if idx == 1:
                        return True
                    return bt(1, [1], 2)
                for x in range(start, N - (sz - len(cur)) + 2):
                    diffs = []
                    ok_step = True
                    for y in cur:
                        d = x - y
                        if used[d]:
                            ok_step = False
                            break
                        diffs.append(d)
                    if ok_step:
                        for d in diffs:
                            used[d] = True
                        cur.append(x)
                        if bt(idx, cur, x + 1):
                            return True
                        cur.pop()
                        for d in diffs:
                            used[d] = False
                return False
            if bt(0, [1], 2):
                exists = True
                break
        if exists:
            found_N.append(N)
    require(found_N == sorted(positive_witnesses.keys()),
            f"Thm 5 classification mismatch: got {found_N}")
    print(f"[PASS] Theorems 4 & 5: Dirichlet bound verified (N=2..500); exact 2-partitions for N<=21 are {found_N}.")


# ---------------------------------------------------------------------------
# Positive and negative controls
# ---------------------------------------------------------------------------

def run_controls(g_lo, g_hi):
    # Positive controls (must pass)
    pos_cases = [
        ("N=7 (4,1)", 7, [[1, 2, 5, 7], [1]]),
        ("N=12 (5,2)", 12, [[1, 2, 5, 10, 12], [1, 7]]),
        ("N=13 Skolem k=4", 13, construct_optimal_S_family(13, 4)),
    ]
    for label, N, fam in pos_cases:
        ok, reason, S, F = check_admissible(fam, N)
        require(ok, f"Positive control '{label}' unexpectedly failed: {reason}")

    # Negative control 1: non-Sidon set must be rejected
    ok, reason, _, _ = check_admissible([[1, 2, 3, 5], [1]], 7)
    require((not ok) and ("not Sidon" in reason), f"Neg control 1 failed: ok={ok}, reason={reason}")

    # Negative control 2: shared nonzero difference must be rejected
    ok, reason, _, _ = check_admissible([[1, 2, 4], [1, 3, 6]], 7)
    require((not ok) and ("shared nonzero difference" in reason), f"Neg control 2 failed: ok={ok}, reason={reason}")

    # Negative control 3: out-of-range element must be rejected
    ok, reason, _, _ = check_admissible([[1, 2, 8], [1]], 7)
    require((not ok) and ("out of range" in reason), f"Neg control 3 failed: ok={ok}, reason={reason}")

    # Negative control 4: empty set must be rejected
    ok, reason, _, _ = check_admissible([[1, 2, 4], []], 5)
    require((not ok) and ("empty" in reason), f"Neg control 4 failed: ok={ok}, reason={reason}")

    # Negative control 5: ignoring mod-4 parity drop at N=7, k=2 (claiming S(7,2) = 6) must fail
    exact_7_2 = exact_S_backtrack(7, 2)
    require(exact_7_2 == 5 and exact_7_2 < 6, f"Neg control 5 failed: exact S(7,2)={exact_7_2}")

    # Negative control 6: tampered Fourier constant gamma_fake = 0.65 must fail on valid witness N=12 (5,2)
    N = 12
    ok, _, S, F = check_admissible([[1, 2, 5, 10, 12], [1, 7]], N)
    require(ok, "Neg control 6 setup failed")
    gamma_fake = Fraction(65, 100)
    fake_rhs = (2 - gamma_fake) * N - 3 + gamma_fake / 2
    require(not (2 * F - S < fake_rhs), f"Neg control 6 failed: tampered bound did not break ({2*F-S} vs {float(fake_rhs)})")

    # Negative control 7: claiming an exact (6,4) partition at N=22 must violate Theorem 4(1)
    rhs_22_hi = (2 - g_lo) * 22 - 3 + g_hi / 2
    require(2 * 21 - 10 > rhs_22_hi, f"Neg control 7 failed: 32 <= {float(rhs_22_hi)}")

    print("[PASS] Controls: 3 positive controls passed; 7 negative controls rejected for the exact expected reasons.")


def main():
    t0 = time.time()
    x_lo, x_hi, g_lo, g_hi, a_lo, a_hi = certify_constants()
    verify_theorem_1()
    verify_theorem_2()
    verify_theorem_3()
    verify_theorems_4_and_5(x_lo, x_hi, g_lo, g_hi)
    run_controls(g_lo, g_hi)
    dt = time.time() - t0
    print(f"ALL PRIMARY VERIFICATIONS PASSED in {dt:.2f}s.")


if __name__ == "__main__":
    main()
