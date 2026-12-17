"""Reproduce the critical spin-one iid shell identity and leading coefficient.

This is a scalar finite check of the rank obstruction and the comparison of
binomial and spin-multiplicity deficits, not a whole-channel optimizer.
"""
import math

R = (math.sqrt(5) - 1) / 2
Q = R * R
C = (1 + R * R) / math.sqrt(2 * math.pi * R**3)


def p(n, t):
    if not 0 <= t <= n:
        return 0.0
    return math.exp(math.log(math.comb(n, t)) + t * math.log(R)
                    - n * math.log1p(R))


def values(n):
    mass = [p(n, t) for t in range(n + 3)]
    P = lambda t: mass[t] if 0 <= t < len(mass) else 0.0
    F = [P(t) + R * R * P(t - 1) for t in range(n + 3)]
    B = max(F)
    # The critical rank shortage equals the maximum of the weighted profile.
    shortage = sum(max(0.0, R * P(t - 1) + R**2 * P(t - 2) - P(t))
                   for t in range(n + 3))
    assert math.isclose(B, shortage, abs_tol=2e-12)
    g = [(P(l) - R * P(l - 1)) / (1 - R)
         for l in range(n // 2 + 1)]
    Z = sum(g)
    W = lambda l: g[l] / Z if 0 <= l < len(g) else 0.0
    T = max(W(l) + R**2 * W(l - 1) for l in range(n // 2 + 3))
    T_shortage = sum(max(0.0, R * W(l - 1) + R**2 * W(l - 2) - W(l))
                     for l in range(n // 2 + 3))
    assert math.isclose(T, T_shortage, abs_tol=2e-12)
    return B, T


def highest_failure(n):
    return 1 - sum(
        min(math.comb(n, t), math.comb(n, t + 2))
        * R**t / (1 + R)**n for t in range(n - 1)
    )


def main():
    assert math.isclose(values(2)[0], R, abs_tol=1e-12)
    assert math.isclose(values(3)[0], 5 - 2 * math.sqrt(5), abs_tol=1e-12)
    assert math.isclose(highest_failure(3), R, abs_tol=1e-12)
    assert R > values(3)[0]
    b4, _ = values(4)
    assert math.isclose(b4, 2 * math.sqrt(5) - 4, abs_tol=1e-12)
    invariant_lower = b4 + R**2 / (25 * (1 + R)**4)
    assert b4 < invariant_lower < 0.4985
    print(f"r={R:.12f}; B2={values(2)[0]:.12f}; B3={values(3)[0]:.12f}")
    print(f"B4={b4:.12f}; invariant analytical lower={invariant_lower:.12f}")
    print(f"C={C:.12f}; log-dimension coefficient={math.log(2)*C*C:.12f}")
    for n in (16, 64, 256, 1024, 4096):
        b, t = values(n)
        print(f"n={n:4d}: sqrt(n) B_n={math.sqrt(n)*b:.9f}; "
              f"multiplicity profile={math.sqrt(n)*t:.9f}")
    assert abs(math.sqrt(4096) * values(4096)[0] - C) < 0.002
    print("PASS: scalar finite checks; analytical proofs establish scaling.")


if __name__ == "__main__":
    main()
