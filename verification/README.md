# Verification

Run this deterministic finite verification suite from the repository root
with Python 3.10 or newer and NumPy:

```sh
python -m pip install -r verification/requirements.txt
python verification/verify_branching.py
```

The script constructs the joint system–bath unitary, extracts its Kraus
operators using the prepared Gibbs bath, and forms the channel Choi matrix. The
checks are reproducible (fixed random seed) and do not require a solver.
The absolute and relative numerical tolerances are both `2e-10`.
Energy conservation here is tested using exact integer-coordinate shell
labels, not a numerical near-resonance threshold.

## What is checked

| Group | Coverage | Checks |
|---|---:|---|
| Arbitrary finite bath | 34 temperature/case pairs | Small, disconnected, randomly generated, degenerate and shifted spectra; commensurate and incommensurate gaps; shell rank-deficit counting, its weighted rooted-forest identity, greedy word-mass bound and entropy/Kraft lower bounds. One maximizing matching swap and three random unitary shell blocks per pair. |
| Cutoff word bath | 30 temperature/cutoff pairs | Explicit prefix exchanges, Gibbs weights, boundary counting, Kraft equality, critical-temperature and lower-temperature bounds. Exact energy keys, unitary, positive and trace-preserving Choi matrix, transition and coherence identities. |
| Equal-gap frontier | 51 temperature/resource pairs | Complete and incomplete final levels, rectangular maximally entangled basis partial swaps, uniform reduced projector and excitation-success effect, and matching rank bound. Includes joint per-energy multiplicity and spectral-span limits, with caps not necessarily divisible by the excitation multiplicity. |
| Qubit baseline | 12 temperature/dimension pairs | Unbranched ladder, including positive inverse temperature and the infinite-temperature endpoint. |

For the word and equal-gap channels, the verifier additionally checks the
pinching of ground/excited input coherences, the residual completely positive
excited-output block and its trace effect, the claimed error on a worst
excitation input, and the error of reference-entangled and random coherent
inputs (one maximally entangled input plus twelve random pure or mixed joint
states per case). It verifies the finite algebraic expression at the critical
worked example without allocating an astronomically large Hilbert space.

The arbitrary-bath tests use exact energy-coordinate keys. For an irrational
example, the keys are pairs of integers in the independent basis
(1, √2), so distinct keys cannot represent the same energy. The Gibbs
weights and the resulting matrix computations are floating point. The
symbolic shell labels certify which blocks of the test unitary may mix;
unitarity and all probability and Choi identities are checked numerically.

## Verification boundary

These checks test the constructions and finite instances of the inequalities.
They are **not** a numerical optimization over all finite baths, a diamond-norm
semidefinite program, or a proof of the asymptotic exponents. The arbitrary
reference-sensitive diamond bound follows analytically from the tested
completely positive block decomposition and trace effects; the random inputs
are checks of that bound, not a replacement for its proof.

In particular, the dimension-only exact channel frontier concerns equal gaps
and baths large enough to perform the complete first swap. The general
unequal-gap word construction gives the stated matching asymptotic orders; its
finite-dimensional error need not equal the universal weighted-input lower
bound. The suite does not test additional uncharged catalysts, work sources,
approximate energy conservation, or peak bath occupancy in a sequential
refresh model.

## Fixed independent spin-half reservoir

The local scalar check for the [critical spin-one comparison](../science/iid-spin-bath.md) needs only the Python standard library:

```sh
python verification/verify_iid_spin_branching.py
```

It reproduces the rank deficit at two, three and four spins, the highest-excitation bound at three spins, the strict analytical invariant four-spin lower bound, the telescoping rank identity for both the binomial and effective multiplicity profiles, and their common asymptotic coefficient on selected finite sizes. It is not a whole-channel optimization or a proof of the asymptotic limit. The companion project [finite certificates](https://github.com/GoGoKo699/Noncommuting-Charge-Cooling/blob/70614f50f76ec8cc1b582ce183bec683a7d3180f/science/critical-spin-one-finite.md) supply the explicit conserving unitaries, their exact or interval-certified complete-channel guarantees, and both gap-one coherence transfers. The [analytical proof](https://github.com/GoGoKo699/Noncommuting-Charge-Cooling/blob/70614f50f76ec8cc1b582ce183bec683a7d3180f/science/critical-spin-one.md) establishes matched asymptotics for all-component and longitudinal conservation. The exact finite four-spin all-component optimum remains open.

## The exact critical exponent for unequal gaps

From the repository root run `python3 verification/check_extension.py`. The [script](check_extension.py) checks finite instances of the [argument](../science/extension.md). Its assertions do not certify the general theorem.

## resonant-species

[Proof](../science/resonant-species.md) · [Script](check_resonant_species.py)

Independent binomial counts with critical weights one third and two thirds. Their gap logarithms are rationally independent by unique factorization. Form both full shifted count arrays at n=1200, including the outer boundary. Sum positive entries after subtraction. Compare four fractions to the projected normal coefficient. The 0.003 absolute band on the scaled deficit allows integer allocation and finite binomial effects of several inverse sizes. It is a diagnostic threshold, not a proved remainder.

Run with Python 3.11 or later and NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_resonant_species.py
```

Expected output follows.

```text
fraction 0.25 scaled deficit 0.87755968 limit 0.87762824
fraction 0.5 scaled deficit 0.88191669 limit 0.88209457
fraction 0.361302 scaled deficit 0.84999971 limit 0.84999759
fraction 0.75 scaled deficit 1.14094825 limit 1.14222483
```

Checks the shell deficit and the optimum fraction on two species. The full channel argument additionally uses input dephasing and the uniform column bound.
