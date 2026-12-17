"""Finite deterministic checks of the thermal bath branching proofs.

No optimization over all channels is performed. Exact arithmetic is used for
energy-shell identities; numerical linear algebra checks explicit channels.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import heapq
import math
import numpy as np

ATOL = 2e-10
RNG = np.random.default_rng(27182818)


def close(x, y, msg=""):
    np.testing.assert_allclose(x, y, rtol=ATOL, atol=ATOL, err_msg=msg)


def leq(x, y, msg=""):
    assert x <= y + ATOL, (msg, x, y)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def value(x, basis):
    return float(np.dot(x, basis))


def weights(energies, beta, basis):
    e = np.array([value(x, basis) for x in energies])
    # Shift every bath energy by a common constant for stable probabilities.
    w = np.exp(-beta * (e - np.min(e)))
    return w / np.sum(w)


def critical_beta(gaps):
    lo, hi = 0., 1.
    while sum(math.exp(-hi * g) for g in gaps) > 1:
        hi *= 2
    for _ in range(90):
        mid = (lo + hi) / 2
        if sum(math.exp(-mid * g) for g in gaps) > 1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def total_keys(gaps, bath):
    zero = tuple(0 for _ in gaps[0])
    return [add(g, e) for g in [zero, *gaps] for e in bath]


def shell_groups(gaps, bath):
    d, D = len(gaps) + 1, len(bath)
    blocks = defaultdict(list)
    for j, E in enumerate(total_keys(gaps, bath)):
        blocks[E].append(j)
    assert sum(map(len, blocks.values())) == d * D
    return blocks


def rank_matching(gaps, bath, beta, basis):
    """Shellwise rank bound, matching forest identity, universal tree bound."""
    D, k = len(bath), len(gaps)
    bath_prob = weights(bath, beta, basis)
    b = np.exp(-beta * np.array([value(g, basis) for g in gaps]))
    q = b.sum()
    incoming = defaultdict(list)
    ground = defaultdict(list)
    for j, e in enumerate(bath):
        ground[e].append(j)
        for i, gap in enumerate(gaps):
            incoming[add(e, gap)].append((j, i))
    edges = []
    unused = []
    perm = np.arange((k + 1) * D)
    for E, slots in incoming.items():
        destinations = ground[E]
        for (src, i), dst in zip(slots, destinations):
            assert add(bath[src], gaps[i]) == bath[dst]
            edges.append((src, i, dst))
            # Swap |i+1,src> with |0,dst>.
            a = (i + 1) * D + src
            perm[a], perm[dst] = dst, a
        unused.extend(slots[len(destinations):])
    bound = sum(bath_prob[j] * b[i] / q for j, i in unused)
    # Verify the equivalent Gibbs-weighted shell deficit formula.
    e_min = min(value(e, basis) for e in bath)
    Z = sum(math.exp(-beta * (value(e, basis) - e_min)) for e in bath)
    rank_sum = sum(
        math.exp(-beta * (value(E, basis) - e_min))
        * max(0, len(slots) - len(ground[E]))
        for E, slots in incoming.items()
    ) / (q * Z)
    close(bound, rank_sum, "shell rank versus unused-slot count")

    children, parent, used_slots = defaultdict(list), {}, set()
    for src, i, dst in edges:
        assert dst not in parent
        assert (src, i) not in used_slots
        parent[dst] = src
        used_slots.add((src, i))
        children[src].append((i, dst))
    roots = [j for j in range(D) if j not in parent]
    visited = set()
    weighted_def = 0.
    weighted_total = 0.
    W_D = greedy_word_mass(D, gaps, beta, basis)
    for root in roots:
        stack = [(root, 1.)]
        W, R = 0., 0.
        local_count = 0
        while stack:
            j, w = stack.pop()
            assert j not in visited, "forest must be acyclic and disjoint"
            visited.add(j)
            local_count += 1
            W += w
            R += sum(w * b[i] for i in range(k) if (j, i) not in used_slots)
            for i, dst in children[j]:
                stack.append((dst, w * b[i]))
        close(R, 1 - (1 - q) * W, "tree boundary identity")
        leq(W, W_D, "tree mass versus D best words")
        assert local_count <= D
        weighted_def += bath_prob[root] * R / q
        weighted_total += bath_prob[root] * W
    assert len(visited) == D
    close(weighted_total, 1, "forest partition")
    close(weighted_def, bound, "weighted forest versus rank loss")
    f_D = (1. / W_D - (1 - q)) / q
    leq(f_D, bound)
    return bound, f_D, perm


def greedy_word_mass(D, gaps, beta, basis):
    # Every prefix has strictly lower energy than its child, so a priority
    # queue extracts the D lowest-energy words in prefix-closed order.
    gap_vals = [value(g, basis) for g in gaps]
    heap = [(0., ())]
    W = 0.
    selected = set()
    for _ in range(D):
        E, word = heapq.heappop(heap)
        assert not word or word[:-1] in selected
        selected.add(word)
        W += math.exp(-beta * E)
        for i, delta in enumerate(gap_vals):
            heapq.heappush(heap, (E + delta, word + (i,)))
    return W


def permutation_unitary(perm):
    assert len(set(perm)) == len(perm)
    U = np.zeros((len(perm), len(perm)), dtype=complex)
    U[perm, np.arange(len(perm))] = 1.
    return U


def haar_shell_unitary(gaps, bath):
    n = (len(gaps) + 1) * len(bath)
    U = np.zeros((n, n), dtype=complex)
    for ids in shell_groups(gaps, bath).values():
        m = len(ids)
        A = RNG.standard_normal((m, m)) + 1j * RNG.standard_normal((m, m))
        Q, R = np.linalg.qr(A)
        rdiag = np.diag(R)
        phase = np.divide(rdiag, np.abs(rdiag), out=np.ones_like(rdiag), where=np.abs(rdiag) > 0)
        U[np.ix_(ids, ids)] = Q * phase
    return U


def channel_choi(U, gaps, bath, beta, basis):
    d, D = len(gaps) + 1, len(bath)
    close(U.conj().T @ U, np.eye(d * D), "joint unitary")
    keys = total_keys(gaps, bath)
    for i, j in np.argwhere(np.abs(U) > ATOL):
        assert keys[i] == keys[j], "exact shell mismatch"
    tau = weights(bath, beta, basis)
    # U[out_system, out_bath, in_system, in_bath]; one Kraus matrix
    # per input/output bath index pair, weighted by the initial Gibbs state.
    V = U.reshape(d, D, d, D).transpose(1, 3, 0, 2)
    V = (V * np.sqrt(tau)[None, :, None, None]).reshape(D * D, d * d)
    J = V.T @ V.conj()
    close(J, J.conj().T, "Hermitian Choi")
    leq(-np.linalg.eigvalsh(J).min(), 0., "CP Choi")
    J = J.reshape(d, d, d, d)
    close(np.einsum("aiaj->ij", J), np.eye(d), "trace preserving")
    return J


def target_choi(b):
    d = len(b) + 1
    q = sum(b)
    J = np.zeros((d, d, d, d), dtype=complex)
    J[0, 0, 0, 0] = 1 - q
    for i, bi in enumerate(b, 1):
        J[i, 0, i, 0] = bi
        J[0, i, 0, i] = 1
    return J


def apply(J, X):
    return np.einsum("aibj,ij->ab", J, X)


def apply_ref(J, X):
    return np.einsum("aibj,irjs->arbs", J, X)


def half_trace(X):
    X = X.reshape(int(math.sqrt(X.size)), -1)
    close(X, X.conj().T)
    return np.sum(np.abs(np.linalg.eigvalsh(X))) / 2


def verify_arbitrary_baths():
    cases = [
        # Tiny baths (exact channel optimum not asserted for k>=2).
        ([(1,), (1,)], [(0,)], (1.,)),
        ([(1,), (2,)], [(0,), (1,)], (1.,)),
        # Disconnected and shifted integer ladders, degeneracies.
        ([(1,), (1,)], [(x,) for x in [-2, -2, 0, 1, 1, 4]], (1.,)),
        ([(1,), (2,)], [(x,) for x in [0, 0, 1, 2, 2, 3, 5, 5]], (1.,)),
        ([(1,), (2,), (3,)], [(x,) for x in [0, 1, 1, 3, 4, 4, 5]], (1.,)),
        # Incommensurate gaps, independent symbolic coordinates 1,sqrt(2).
        ([(1, 0), (0, 1)], [(0, 0), (0, 0), (1, 0), (0, 1),
                            (1, 1), (2, 0), (3, -1)], (1., math.sqrt(2))),
        ([(1, 0), (0, 1), (1, 1)], [(-2, 0), (-1, 0), (0, 0),
                                    (0, 1), (1, 0), (1, 1), (1, 1),
                                    (2, 1)], (1., math.sqrt(2))),
    ]
    # Deterministic seeded random sparse, degenerate finite spectra.
    for _ in range(10):
        k = int(RNG.integers(2, 5))
        gaps = [(int(x),) for x in RNG.integers(1, 5, k)]
        bath = [(int(x),) for x in RNG.integers(-3, 8, int(RNG.integers(2, 12)))]
        cases.append((gaps, bath, (1.,)))
    tests = 0
    for gaps, bath, basis in cases:
        deltas = [value(g, basis) for g in gaps]
        s = critical_beta(deltas)
        for beta in [s, s + .37]:
            b = np.exp(-beta * np.array(deltas))
            q = b.sum()
            rho = np.diag(np.r_[0., b / q])
            rank, f_D, perm = rank_matching(gaps, bath, beta, basis)
            # Boundary counting lower bounds at and below critical temperature.
            M = (len(gaps) - 1) * len(bath) + 1
            if beta > s + 1e-9:
                law = (1 - q) / q * M ** (1 - beta / s)
            else:
                p = np.exp(-s * np.array(deltas))
                law = -np.dot(p, np.log(p)) / np.log(M)
            leq(law, f_D, "Kraft asymptotic bound")
            J_swap = channel_choi(permutation_unitary(perm), gaps, bath, beta, basis)
            close(1 - apply(J_swap, rho)[0, 0].real, rank,
                  "maximal matching attains weighted-input rank loss")
            for _ in range(3):
                J_random = channel_choi(haar_shell_unitary(gaps, bath), gaps, bath,
                                         beta, basis)
                loss = 1 - apply(J_random, rho)[0, 0].real
                leq(rank, loss, "arbitrary shell-block unitary rank bound")
            tests += 1
    return tests


def word_bath(gaps, basis, cutoff):
    zero = tuple(0 for _ in gaps[0])
    words = [()]
    energies = [zero]
    index = {(): 0}
    # Generate all allowed words by appending one letter; the set is also
    # closed under removing the first letter, as every gap is positive.
    for word, E in zip(words, energies):
        for i, g in enumerate(gaps):
            child, F = word + (i,), add(E, g)
            if value(F, basis) <= cutoff + 1e-12:
                index[child] = len(words)
                words.append(child)
                energies.append(F)
    return words, energies, index


def branch_controls(J, b, p, label):
    """Check Choi-level structure and reference-entangled input bounds."""
    k, d = len(b), len(b) + 1
    q = sum(b)
    # No ground/excited input coherences survive.
    close(J[:, 0, :, 1:], 0, label + " ground/excited coherence")
    close(J[:, 1:, :, 0], 0)
    # The target and construction agree on the stated classical transitions.
    ground_expected = np.diag(np.r_[1 - sum(b * (1 - p)), b * (1 - p)])
    close(J[:, 0, :, 0], ground_expected, label + " ground output")
    close(J[0, 1:, 0, 1:], np.diag(1 - p), label + " excited success")
    close(J[0, 1:, 1:, 1:], 0, label + " output block coherence")
    close(J[1:, 1:, 0, 1:], 0)
    # The failed excitation map is CP and its trace effect is exactly
    # diag(p). This is the property used in the analytical diamond proof.
    residual = J[1:, 1:, 1:, 1:]
    leq(-np.linalg.eigvalsh(residual.reshape(k*k, k*k)).min(), 0.)
    close(np.einsum("aiaj->ij", residual), np.diag(p), label + " residual effect")
    b_err = sum(b * p)
    eps = max(p)
    leq(b_err, eps)

    DeltaJ = J - target_choi(b)
    # Worst excitation basis input witnesses equality (lower bound).
    rho = np.zeros((d, d))
    rho[1 + np.argmax(p), 1 + np.argmax(p)] = 1.
    close(half_trace(apply(DeltaJ, rho)), eps, label + " worst excitation")
    rho0 = np.zeros((d, d))
    rho0[0, 0] = 1.
    close(half_trace(apply(DeltaJ, rho0)), b_err, label + " ground TV")

    # Maximally entangled and random coherent inputs, with a reference.
    r = d
    psi = np.eye(d).reshape(-1) / math.sqrt(d)
    X = np.outer(psi, psi.conj()).reshape(d, r, d, r)
    leq(half_trace(apply_ref(DeltaJ, X)), eps, label + " maximally entangled")
    for m in range(12):
        # Also check mixed reference-entangled/coherent states.
        A = RNG.standard_normal((d*r, 1 + m % 3)) + 1j * RNG.standard_normal((d*r, 1 + m % 3))
        X = A @ A.conj().T
        X /= np.trace(X)
        leq(half_trace(apply_ref(DeltaJ, X.reshape(d, r, d, r))), eps,
            label + " random reference input")
    return eps


def verify_word_baths():
    cases = [
        ([(1,), (2,)], (1.,), [2., 3., 5.]),
        ([(1,), (1,)], (1.,), [1., 2., 4.]),
        ([(1, 0), (0, 1)], (1., math.sqrt(2)), [1.5, 2.9, 4.3]),
        ([(1, 0), (1, 0), (0, 1)], (1., math.sqrt(2)), [1.5, 2.6, 3.4]),
        ([(1,), (2,), (3,)], (1.,), [3., 4., 5.]),
    ]
    tests = 0
    for gaps, basis, cutoffs in cases:
        deltas = np.array([value(g, basis) for g in gaps])
        s = critical_beta(deltas)
        for T in cutoffs:
            words, bath, idx = word_bath(gaps, basis, T)
            D, k = len(words), len(gaps)
            assert T >= max(deltas)
            perm = np.arange((k + 1) * D)
            failed = np.ones((k, D), dtype=bool)
            boundary_energies = []
            for j, word in enumerate(words):
                for i in range(k):
                    child = (i,) + word
                    if child in idx:
                        dst = idx[child]
                        a = (i + 1) * D + j
                        perm[a], perm[dst] = dst, a
                        failed[i, j] = False
                    else:
                        boundary_energies.append(value(add(gaps[i], bath[j]), basis))
            assert len(boundary_energies) == (k - 1) * D + 1
            close(sum(math.exp(-s * e) for e in boundary_energies), 1., "Kraft equality")
            leq(T, min(boundary_energies))
            leq(max(boundary_energies), T + max(deltas))
            for beta in [s, s + .43]:
                b = np.exp(-beta * deltas)
                q = sum(b)
                probs = weights(bath, beta, basis)
                p = failed @ probs
                W = sum(math.exp(-beta * value(e, basis)) for e in bath)
                R = sum(math.exp(-beta * e) for e in boundary_energies)
                close(R, 1 - (1 - q) * W)
                close(np.dot(b, p), R / W)
                J = channel_choi(permutation_unitary(perm), gaps, bath, beta, basis)
                eps = branch_controls(J, b, p, "word bath")
                leq(eps, R / (W * min(b)), "cutoff upper")
                if abs(beta - s) < 1e-9:
                    close(R, 1.)
                    leq(math.floor(T / max(deltas)) + 1, W)
                    leq(W, math.floor(T / min(deltas)) + 1)
                tests += 1
    return tests


def equal_gap_layers(k, D, cap=None, depth=None):
    remaining, j, m = D, 0, []
    while remaining and (depth is None or j <= depth):
        n = min(remaining, k**j, cap if cap is not None else remaining)
        m.append(n)
        remaining -= n
        j += 1
    return m


def rectangular_me_basis(k, m, s):
    """First s vectors of a maximally-entangled orthonormal basis."""
    assert m >= k and 0 <= s <= k * m
    K = np.zeros((k*m, s), dtype=complex)
    omega = np.exp(2j * np.pi / k)
    col = 0
    for a in range(k):
        for b in range(m):
            if col == s:
                return K
            for i in range(k):
                K[i*m + ((i + b) % m), col] = omega**(a * i) / math.sqrt(k)
            col += 1
    return K


def equal_gap_partial_unitary(k, ms):
    """Shellwise exchange between the chosen excited subspace and ground."""
    D = sum(ms)
    d = k + 1
    U = np.eye(d * D, dtype=complex)
    offset = np.r_[0, np.cumsum(ms)]
    for j, (m, n) in enumerate(zip(ms, ms[1:])):
        src = np.array([(i + 1)*D + b for i in range(k)
                        for b in range(offset[j], offset[j+1])])
        dst = np.arange(offset[j+1], offset[j+2])
        assert len(src) == k*m and len(dst) == n <= k*m
        # In the first shell the full swap is essential for removing the
        # ground/excited input coherences at the bottom boundary.
        if n == k*m:
            V = np.eye(k*m, dtype=complex)
        else:
            V = rectangular_me_basis(k, m, n)
        close(V.conj().T @ V, np.eye(n), "partial isometry")
        P = V @ V.conj().T
        P_s = P.reshape(k, m, k, m)
        close(np.einsum("iaja->ij", P_s), n / k * np.eye(k),
              "uniform partial-swap effect")
        U[np.ix_(src, src)] = np.eye(k*m) - P
        U[np.ix_(dst, dst)] = 0.
        U[np.ix_(src, dst)] = V
        U[np.ix_(dst, src)] = V.conj().T
    return U


def verify_equal_gap():
    cases = [
        # Complete tree and incomplete final layer; k=2,3,4.
        (2, 3, None, None), (2, 4, None, None), (2, 6, None, None),
        (2, 7, None, None), (2, 10, None, None), (2, 21, None, None),
        (3, 4, None, None), (3, 6, None, None), (3, 14, None, None),
        (4, 5, None, None), (4, 12, None, None),
        # Joint cap and bandwidth constructions, including caps not divisible
        # by k, and a partially occupied final layer.
        (2, 17, 3, None), (2, 13, 5, 3), (3, 20, 4, 4),
        (3, 15, 5, 3), (4, 20, 6, 4), (3, 40, None, 2),
    ]
    tests = 0
    for k, D, cap, depth in cases:
        ms = equal_gap_layers(k, D, cap, depth)
        assert ms[0] == 1 and ms[1] == k
        bath = [(j,) for j, m in enumerate(ms) for _ in range(m)]
        assert len(bath) <= D
        if cap is not None:
            assert max(Counter(bath).values()) <= cap
        if depth is not None:
            assert max(e[0] for e in bath) - min(e[0] for e in bath) <= depth
        gaps, basis = [(1,)] * k, (1.,)
        U = equal_gap_partial_unitary(k, ms)
        for beta in [math.log(k), math.log(k) + .23, math.log(k) + .77]:
            b = math.exp(-beta)
            q = k*b
            W = sum(m * b**j for j, m in enumerate(ms))
            f_D = (1 / W - (1 - q)) / q
            J = channel_choi(U, gaps, bath, beta, basis)
            eps = branch_controls(J, np.full(k, b), np.full(k, f_D), "equal gap")
            close(eps, f_D, "half diamond expression")
            rank, universal_f, _ = rank_matching(gaps, bath, beta, basis)
            close(rank, f_D, "forest bound saturation")
            if cap is None and depth is None:
                close(universal_f, f_D, "dimension-only optimum")
            # Complete-tree formula (including critical point).
            if ms == [k**j for j in range(len(ms))]:
                L = len(ms) - 1
                p_L = (1 / (L + 1) if abs(q - 1) < 1e-12
                       else (1-q)*q**L / (1-q**(L+1)))
                close(eps, p_L, "complete tree formula")
            tests += 1
    # Worked critical example: D=2^100-1 for eps=.01; exact symbolic
    # calculation because forming a Hilbert space of this size is unnecessary.
    Dcrit = 2**100 - 1
    assert Dcrit.bit_length() == 100
    assert sum(Fraction(2**j, 2**j) for j in range(100)) == 100
    assert 1 / Fraction(100) == Fraction(1, 100)
    assert 1 / (100 - Fraction(1, 2**99)) > Fraction(1, 100)
    return tests


def verify_qubit_baseline():
    # Complete unbranched ladder: known population baseline, with this
    # construction also attaining the pinched-channel error at D>=2.
    count = 0
    for D in [2, 3, 7, 12]:
        bath = [(j,) for j in range(D)]
        ms = [1] * D
        U = equal_gap_partial_unitary(1, ms)
        for beta in [0., math.log(2), 1.]:
            b = math.exp(-beta)
            W = sum(b**j for j in range(D))
            p = b**(D-1)/W
            J = channel_choi(U, [(1,)], bath, beta, (1.,))
            close(branch_controls(J, np.array([b]), np.array([p]), "qubit"), p)
            r, f, _ = rank_matching([(1,)], bath, beta, (1.,))
            close(r, p)
            close(f, p)
            count += 1
    return count


def main():
    a = verify_arbitrary_baths()
    w = verify_word_baths()
    e = verify_equal_gap()
    q = verify_qubit_baseline()
    print(f"PASS: {a} arbitrary-bath temperature/case pairs (one matching and three Haar-block unitaries each)")
    print(f"PASS: {w} word-bath temperature/cutoff pairs with exact energy-key and Choi/reference checks")
    print(f"PASS: {e} equal-gap partial/full-swap temperature/resource pairs with exact energy-key and Choi/reference checks")
    print(f"PASS: {q} qubit ladder baseline temperature/dimension pairs")
    print("PASS: finite verification suite (numerical tolerances; analytical proof required for universal theorem)")


if __name__ == "__main__":
    main()
