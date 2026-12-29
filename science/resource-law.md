# Dimension law and positive-temperature critical point

We fix $`k\ge2`$, all positive gaps $`\Delta_i`$, and $`\beta\ge s`$, where $`s`$ is determined by

```math
\sum_i e^{-s\Delta_i}=1.
```

Write $`q=\sum_i e^{-\beta\Delta_i}`$ and $`\Delta_{\min},\Delta_{\max}`$ for the smallest and largest gaps. The [model](model.md) defines the target channel and half-diamond accuracy; the [forest converse](forest-converse.md) reduces every finite bath to rooted internal word trees, and the [permutation construction](construction.md) provides a common channel for all inputs.

**Theorem.** For fixed gaps and fixed inverse temperature $`\beta>s`$, the optimal bath dimension satisfies

```math
\boxed{D_{\min}(\varepsilon)=\Theta\!\left(\varepsilon^{-s/(\beta-s)}\right)}
\qquad (\varepsilon\to0).
```

At the positive critical inverse temperature $`\beta=s`$,

```math
\boxed{\log D_{\min}(\varepsilon)=\Theta(1/\varepsilon)}
\qquad (\varepsilon\to0).
```

The constants may depend on the fixed $`k`$, gaps and temperature. They are not claimed uniform as $`\beta`$ approaches $`s`$. Both statements allow arbitrary finite bath spectra, arbitrary bath degeneracies and arbitrary energy-conserving unitary controls. The upper guarantee holds for reference-entangled inputs. The target is undefined for $`\beta\lt s`$ because its ground-input output then has a negative coefficient.

## 1. Branching entropy and the lower bounds

Let $`\pi_i=e^{-s\Delta_i}`$; these are positive probabilities summing to one. In one rooted tree with $`n`$ internal vertices and $`M=(k-1)n+1`$ boundary leaves, assign each boundary word $`\ell`$ the probability

```math
\pi_\ell=e^{-sE_\ell}=\prod_{i\text{ along }\ell}\pi_i.
```

By splitting each internal weight among its $`k`$ children, one obtains the exact prefix-tree identity $`\sum_\ell\pi_\ell=1`$. This requires no assumption about coincidence or commensurability of word energies. It is the basic branching probability conservation underlying both regimes.

If $`\beta>s`$, then $`q\lt 1`$ and the relative bath weight is $`W\le1/(1-q)`$, since the total weight of all words at each depth $`j`$ is $`q^j`$. Convexity of $`x^{\beta/s}`$ gives

```math
R=\sum_\ell\pi_\ell^{\beta/s}\ge M^{1-\beta/s}.
```

By the forest convex-combination formula, every bath with dimension at most $`D`$ then obeys

```math
\boxed{\varepsilon_D\ge\frac{1-q}{q}[(k-1)D+1]^{1-\beta/s}.}
```

Indeed the relative ratio $`R/(qW)`$ obeys this bound in every component because $`n\le D`$. Inverting gives the required polynomial lower law.

At $`\beta=s`$ we have $`q=1`$ and $`R=1`$. Denote the natural-log Shannon entropy of the branching probabilities by $`H(\pi)=-\sum_i\pi_i\ln\pi_i>0`$. Each internal vertex $`v`$ is reached with probability $`e^{-sE_v}`$. Taking the entropy of the boundary distribution amounts to adding the conditional entropy of the next letter at every visited internal vertex. Explicitly, expanding $`-\ln\pi_\ell`$ as a sum over edges of the root-to-leaf path and interchanging the finite sums gives

```math
H(\{\pi_\ell\})=W H(\pi),\qquad
W\le\frac{\ln M}{H(\pi)}.
```

The inequality is the entropy bound for a distribution on $`M`$ outcomes. At criticality the rank-deficit ratio in each component is $`1/W`$. The global bound is

```math
\boxed{\varepsilon_D\ge\frac{H(\pi)}{\ln[(k-1)D+1]}.}
```

This forces exponential dimension in inverse accuracy. In contrast, at a fixed cooler bath temperature the bound forces a power of inverse accuracy.

## 2. Counting the energy-cutoff tree

The construction uses the tree of all words with energy at most $`T`$, with $`T\ge\Delta_{\max}`$. Every missing child has energy in $`(T,T+\Delta_{\max}]`$. Its probability $`\pi_\ell`$ thus lies between $`e^{-s(T+\Delta_{\max})}`$ and $`e^{-sT}`$. The boundary probabilities sum to one, implying

```math
 e^{sT}\le M_T\le e^{s(T+\Delta_{\max})},\qquad
D_T=\frac{M_T-1}{k-1}=\Theta(e^{sT}).
```

All word multiplicities count in the actual bath dimension $`D_T`$; the boundary words are not part of the bath. This counting is valid for repeated gaps and irrational gap ratios alike.

At $`\beta>s`$, change the boundary measure from $`\pi_\ell`$ to the Gibbs weight. The boundary energy bound yields

```math
e^{-(\beta-s)(T+\Delta_{\max})}\le
R_T=\sum_\ell\pi_\ell e^{-(\beta-s)E_\ell}
\le e^{-(\beta-s)T}.
```

The total internal Gibbs weight $`W_T`$ is at least one and at most $`1/(1-q)`$. By the exact half-diamond calculation for the word bath,

```math
\varepsilon(\mathcal T_T)\le \frac{R_T}{W_T\min_i b_i}
\le \frac{e^{-(\beta-s)T}}{\min_i b_i}.
```

Choosing $`T`$ proportional to $`\ln(1/\varepsilon)/(\beta-s)`$ with the fixed constant offset needed by this bound gives the upper polynomial dimension law with the same exponent as the converse.

At $`\beta=s`$ the relative Gibbs weight of each complete word-depth level equals one. The cutoff includes every word through depth $`\lfloor T/\Delta_{\max}\rfloor`$ and no word of depth greater than $`\lfloor T/\Delta_{\min}\rfloor`$. Therefore

```math
\lfloor T/\Delta_{\max}\rfloor+1\le W_T\le
\lfloor T/\Delta_{\min}\rfloor+1,\qquad R_T=1.
```

The channel error is at most $`1/(W_T\min_i b_i)=O(1/T)`$. A sufficiently large $`T=O(1/\varepsilon)`$, together with $`D_T=\Theta(e^{sT})`$, gives the matching critical exponential order. The exact exponent of the exponential, its possible prefactor, and exact unequal-gap minimax values at finite dimension are not claimed here.

## 3. Interpretation and single-transition comparison

A complete multilevel cooling channel requires room for the system's excitation label in the bath. Each thermally populated bath state has $`k`$ possible incoming excitation labels to absorb, while each output bath state may accommodate at most one of them. Energy increases along the matching forest, so no finite device can recycle those labels through a directed cycle. The weighted count of possible descendants grows with inverse-energy exponent $`s`$. Gibbs damping has exponent $`\beta`$. At $`\beta=s`$ these compensate, so increasing the cutoff improves accuracy only inversely in the cutoff, even though the microscopic dimension grows exponentially. For $`\beta>s`$, boundary Gibbs mass decays exponentially in cutoff, giving the dimension power law.

For equal gaps $`\Delta_i=\Delta`$, one has $`s=\ln k/\Delta`$. The cooler-bath exponent is

```math
\frac{s}{\beta-s}=\frac{\ln k}{\beta\Delta-\ln k}.
```

The critical temperature $`T_c=\Delta/(k_{\mathrm B}\ln k)`$ is strictly positive. A bath at this temperature permits the target channel in the limit of large dimension, but finite resources approximate it exceptionally slowly. This is not the zero-temperature third law itself: the initial excited sector is a supplied nonequilibrium resource, the bath is at positive temperature, and the target leaves the system Gibbs state invariant.

In contrast, for one excited state the matching structures are chains rather than branching trees. With gap $`\Delta`$ and $`b=e^{-\beta\Delta}\lt 1`$, a ladder of $`D\ge2`$ equally spaced levels achieves and optimizes the beta-swap half-diamond error

```math
\varepsilon_D=\frac{(1-b)b^{D-1}}{1-b^D}.
```

The rank/forest converse gives this same weighted-input lower bound, and the word-bath construction attains it when its first excited bath level is present. Thus fixed positive inverse temperature requires only $`\Theta(\ln(1/\varepsilon))`$ bath dimension in the qubit case. At $`\beta=0`$, the corresponding one-transition ladder gives $`\varepsilon_D=1/D`$. These single-transition population obstructions and ladder ideas are established antecedents; see [related work](../references/RELATED_WORK.md). The new regime is the spectral branching dependence for multiple simultaneous excitation directions, including the critical scaling and the [exact equal-gap channel law](equal-gap-frontier.md).

Here the bath resource is Hilbert-space dimension, not the number of independently prepared qubits in a specified local Hamiltonian architecture. We have not charged native implementation gates, spatial locality, control time, bath-state preparation time, catalysis or approximate energy conservation. The lower bound covers arbitrary controls within the declared one-use thermal-operation model, and the upper construction may use a highly structured bath Hamiltonian and nonlocal swaps.

## Unequal gaps at criticality

The [pruned tree construction](extension.md) matches the entropy converse in the leading exponential rate. The bounds above continue to apply at finite error.
