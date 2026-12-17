# Critical branching with an independent spin-half bath

The arbitrary-bath theorem optimizes both the bath dimension and its spectrum. Fixing the microscopic architecture is a different resource problem, even at the same temperature and for the same target channel. This page specializes the [shell converse](forest-converse.md) to an independent spin-half reservoir and combines it with the [invariant construction in Noncommuting-Charge-Cooling](https://github.com/GoGoKo699/Noncommuting-Charge-Cooling/blob/1df2b5c9a490518fd4e5b3f4307d50bb139b0706/science/critical-spin-one.md).

## 1. A matched task and resource contract

Take the spin-one target with energy levels zero, one and two, in descending magnetic order. Fix the Boltzmann ratio at critical branching:

```math
r=e^{-\beta}=\frac{\sqrt5-1}{2},\qquad r+r^2=1.
```

The target sends either excited state to ground, redistributes ground input between the two excited states with probabilities $`r,r^2`$, and erases all coherences. It is the star channel of the [model](model.md) at its critical temperature for gaps one and two. In this comparison supply exactly $`n`$ independent unit-gap Gibbs spin halves. One joint unitary and bath discard are allowed, with no additional resources. All bath microstates are charged: $`D=2^n`$. Compare exact conservation of total longitudinal spin (equivalently total energy) with exact conservation of every total spin component. Write the optimal half-diamond errors as $`\varepsilon_Z(n)`$ and $`\varepsilon_{\mathrm{SU}(2)}(n)`$.

## 2. The binomial branching obstruction

Put $`q_* = r/(1+r)=r^2`$ (the probability of one bath excitation; not the general-model sum of target weights), and set

```math
d_t=\binom nt,\qquad
p_t=d_t\frac{r^t}{(1+r)^n}=\Pr[\operatorname{Bin}(n,q_*)=t].
```

Set both sequences to zero outside zero through $`n`$. The total-energy shell $`t`$ has ground-slot rank $`d_t`$ and incoming excited rank $`d_{t-1}+d_{t-2}`$. The universal [shell converse](forest-converse.md), applied to the input mixture of the two excited labels with weights $`r,r^2`$, gives

```math
\varepsilon_Z(n)\ge
\sum_t\frac{r^t}{(1+r)^n}
\left(d_{t-1}+d_{t-2}-d_t\right)_+.
```

An equivalent witness is ground input and its excess ground-output capacity: its lower bound is the same because the signed Gibbs-weighted rank difference sums to zero. Define $`F_t=p_t+r^2p_{t-1}`$. The signed rank difference telescopes:

```math
F_t-F_{t-1}=\frac{r^t}{(1+r)^n}
\bigl(d_t-d_{t-1}-d_{t-2}\bigr).
```

In the binomial support, the ratios $`d_{t-1}/d_t`$ and $`d_{t-2}/d_t`$ are nondecreasing, so the sign changes at most once, from nonnegative to nonpositive; the remaining shells have no ground slots. Both tails of $`F_t`$ vanish. Thus the positive and negative total variations of this sequence are each its maximum, and the lower bound is exactly the rank deficit

```math
B_n=\max_t(p_t+r^2p_{t-1}),\qquad
\varepsilon_{\mathrm{SU}(2)}(n)\ge\varepsilon_Z(n)\ge B_n.
```

This step is merely a rank-based lower bound on the full channel error; it cannot, by itself, justify achievability when coherences and both distinct excitation branches are present.

## 3. Matched leading error for the two conservation laws

The companion [complete proof](https://github.com/GoGoKo699/Noncommuting-Charge-Cooling/blob/1df2b5c9a490518fd4e5b3f4307d50bb139b0706/science/critical-spin-one.md) establishes the upper bound

```math
B_n\le\varepsilon_Z(n)\le\varepsilon_{\mathrm{SU}(2)}(n)
\le B_n+O(n^{-1}).
```

Here is the constructive mechanism. For the longitudinal model, balanced shell swaps allocate cooling rank to both excitation labels in proportion to their respective input degeneracies. Rounding the counts in each shell costs exponentially small thermal weight. Their failure probabilities differ by only $`O(n^{-1})`$ because the exchanged fraction varies by that amount from one typical binomial shell to the next. Fixed column signs suppress unwanted coherences; those signs are part of the single unitary and require no extra resource.

For all-component conservation, write the bath spin as $`j=n/2-l`$, where its representation multiplicity is

```math
g_l=\binom nl-\binom n{l-1},
\qquad 0\le l\le\lfloor n/2\rfloor .
```

The bath Gibbs state has a truncated geometric distribution in the magnetic deficit below the top weight in each spin irrep. Extending that distribution in a bookkeeping model incurs exponentially small tail loss. Its normalized effective multiplicity weights obey

```math
W_l=\frac{p_l-rp_{l-1}}{(1-r) Z_n},
\qquad Z_n=1+O(e^{-cn})
```

on the multiplicity support, for some constant $`c>0`$. Their difference from the binomial weights is uniformly $`O(n^{-1})`$, since the binomial first difference is uniformly $`O(n^{-1})`$. The ratio of consecutive multiplicities has the same required monotonicity, so the effective shell deficit is $`\max_l(W_l+r^2W_{l-1})=B_n+O(n^{-1})`$. Balanced swaps now act on multiplicity branches at fixed total spin, with identical action for every magnetic weight. The spin decomposition need not be measured.

The lift from the effective model to the physical spin-one channel is a complete-channel estimate: the dominant Clebsch–Gordan transition preserves the magnetic deficit, with weight loss of order the reciprocal typical bath spin. Terms coupling to different branches contribute to channel matrix elements through products of transition amplitudes. For a fixed coherence transfer the two transitions have the same magnetic shift; on a nondominant branch both amplitudes are small. Thus the Gram products have order $`O(n^{-1})`$ error after averaging the bounded geometric moments and discarding exponentially rare atypical bath spins, not merely order $`O(n^{-1/2})`$. Fixed sign choices suppress the effective off-diagonal entries without externally supplied randomization. This argument controls both gap-one coherence transfers, their cross transfers, and gap two; the fixed target dimension converts the entrywise channel estimate to a half-diamond estimate. The companion proof supplies the detailed sector construction, tail estimates and deterministic dephasing.

## 4. Dimension cost: the architecture matters

The local central limit estimate for the binomial sequence gives

```math
B_n\sim\frac{1+r^2}{\sqrt{2\pi q_*(1-q_*)n}}
=\frac{C}{\sqrt n},
\qquad
C=\frac{1+r^2}{\sqrt{2\pi r^3}}=1.134720466\ldots .
```

The upper estimate follows from bounding both summands by the peak binomial mass; the matching lower estimate follows by evaluating near the binomial mean, where neighboring probabilities have the same asymptotic peak value. Since the optimal errors are nonincreasing under padding with untouched Gibbs spins, inversion of the common leading law gives the minimum spin count and its associated dimension in either conservation model:

```math
n_{\min}(\varepsilon)\sim C^2\varepsilon^{-2},
\qquad
\log D_{\mathrm{iid},\min}(\varepsilon)
\sim(\ln 2)C^2\varepsilon^{-2}.
```

Compare this with the [general arbitrary-spectrum critical law](resource-law.md), evaluated for exactly the same target and temperature:

| Bath architecture | Optimal dimension at criticality |
| --- | --- |
| Arbitrary finite Gibbs bath, with spectrum design | $`\exp(\Theta(1/\varepsilon))`$ |
| Independent unit-gap Gibbs spin halves, longitudinal conservation | $`\exp(((\ln 2)C^2+o(1))\varepsilon^{-2})`$ |
| Same independent spins, all-component conservation | $`\exp(((\ln 2)C^2+o(1))\varepsilon^{-2})`$ |

The iid bath cannot choose a word-tree spectrum. The binomial rank profile is imposed by the microscopic constituents, leading to a parametrically larger dimension cost than the arbitrary-spectrum optimum. The two conservation laws have the same leading iid coefficient: the branching deficit dominates the recoupling penalty. This is not a claim of equal finite-size or subleading errors, nor a statement about efficient synthesis.

## 5. Finite checks and boundaries

The [finite certificates](https://github.com/GoGoKo699/Noncommuting-Charge-Cooling/blob/1df2b5c9a490518fd4e5b3f4307d50bb139b0706/science/critical-spin-one-finite.md) show:

| Bath spins | Rank bound | Longitudinal optimal error | All-component optimal error |
| ---: | ---: | ---: | ---: |
| 2 | 0.618034 | 0.618034 | 0.618034 |
| 3 | 0.527864 | 0.618034 | 0.618034 |
| 4 | 0.472136 | 0.472136 | between 0.474365 and 0.498500 |

For two spins the triplet swap is invariant and attains $`r`$. For three spins the highest excited input alone forces error at least $`r`$, and ignoring the third bath spin attains it. Four spins admit a longitudinal channel attaining the rank bound, but a highest-spin invariant-vector obstruction yields a strictly larger all-component lower bound, $`B_4+r^2/[25(1+r)^4]`$. A distinct invariant witness's complete positivity residual certifies the upper bound 0.4985; it is not an optimum. The exact all-component four-spin optimum remains undetermined.

The local [verification](../verification/README.md) checks the algebraic shell identity and the asymptotic coefficient, while the companion verifies finite complete-channel witnesses including all coherence transfers. The asymptotic statements follow from the analytical proofs, not numerical extrapolation. Both projects retain their own original models: the optimized arbitrary-spectrum dimension result and the single-spin beta-swap law are not replaced by this shared critical spin-one example.
