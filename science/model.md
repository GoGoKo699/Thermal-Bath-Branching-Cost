# Model: a common multilevel cooling channel

Let $`S`$ have a unique ground state and $`k\ge2`$ labelled excited states. Its Hamiltonian and excited-sector projector are

```math
H_S=\sum_{i=1}^{k}\Delta_i|i\rangle\langle i|,\qquad
\Delta_i>0,\qquad \Pi_{\rm exc}=\sum_{i=1}^{k}|i\rangle\langle i|.
```

The ground energy is zero. The positive excitation gaps may repeat or have arbitrary irrational ratios. At finite inverse temperature $`\beta>0`$ write

```math
b_i=e^{-\beta\Delta_i},\qquad q=\sum_{i=1}^{k}b_i,\qquad
\gamma_S=\frac{|0\rangle\langle0|+\sum_i b_i|i\rangle\langle i|}{1+q}.
```

We assume $`q\le1`$. Equivalently, $`\beta\ge s`$, where $`s>0`$ is the unique solution of

```math
\boxed{\displaystyle\sum_{i=1}^{k}e^{-s\Delta_i}=1.}
```

Existence and uniqueness follow because the left side decreases continuously from $`k>1`$ at zero to zero at infinite inverse temperature.

## Target channel

The **star cooling channel** is

```math
\begin{aligned}
\Phi(X)={}&\mathrm{Tr}(\Pi_{\rm exc}X)|0\rangle\langle0|\\
&+\langle0|X|0\rangle\left[(1-q)|0\rangle\langle0|+
\sum_i b_i|i\rangle\langle i|\right].
\end{aligned}
```

This is a completely positive trace-preserving map: it measures ground versus excited sector and prepares the corresponding output. It sends every state supported in the excited sector to the ground, including unknown superpositions. On ground input it permits upward transitions dictated by Gibbs preservation. Indeed, $`\Phi(\gamma_S)=\gamma_S`$. It is time-translation covariant. It is not unconditional ground-state reset: a Gibbs input still produces a Gibbs output. If $`q>1`$, the displayed ground output is not positive, so this task is not defined at such temperatures.

## Physical thermal operation

Choose an arbitrary finite-dimensional bath $`B`$ with dimension at most $`D`$ and Hermitian Hamiltonian $`H_B`$. Bath degeneracies count in the dimension. Its initially independent state is exactly

```math
\gamma_B=\frac{e^{-\beta H_B}}{Z_B},\qquad Z_B=\mathrm{Tr}e^{-\beta H_B}.
```

A single deterministic unitary $`U`$ on system and bath conserves total energy exactly. The bath is then discarded:

```math
[U,H_S\otimes I_B+I_S\otimes H_B]=0,\qquad
\mathcal{T}(X)=\mathrm{Tr}_B[U(X\otimes\gamma_B)U^\dagger].
```

Every bath eigenvector is charged, including unused modes and degeneracies. All bath spectra and degeneracies are allowed; there is no imposed bath-energy-span or interaction-time cap. Arbitrary sector-resolved coherent control is supplied. There is no work battery, nonthermal ancillary state, catalyst, postselection, measurement feedback, free bath refresh or externally supplied randomization. Several fresh independent Gibbs baths can be grouped into one Gibbs bath with additive Hamiltonian and product Hilbert-space dimension if their total dimension is charged. We do not identify that dimension with peak simultaneously active workspace.

## Error and resource objective

We measure error on the entire channel, not merely a prescribed population input:

```math
\varepsilon(\mathcal{T})=\frac12\|\mathcal{T}-\Phi\|_\diamond,\qquad
\varepsilon_D=\inf_{\dim B\le D}\varepsilon(\mathcal{T}).
```

Let $`D_{\min}(\varepsilon)`$ be the least bath dimension for which an admissible device achieves error at most $`\varepsilon`$. One can take the infimum defining $`\varepsilon_D`$ over the displayed finite-bath model; all lower bounds hold for every admissible device, and the upper bounds construct explicit admissible devices. For the difference of channels, the half-diamond norm is the maximum trace distance between their outputs on an arbitrary joint input state of $`S`$ and a reference with dimension at most that of $`S`$. The reference is untouched; no classical flags or conditioning of trials are allowed. The exact equal-gap frontier is attained in the stated dimension regime. All asymptotic conclusions fix the excitation gaps, $`k`$ and the temperature before taking the accuracy to zero.

The [converse](forest-converse.md) first tests one particular excited input to establish a lower bound that applies to every channel. The [construction](construction.md) then proves its error for all inputs, including reference-entangled ones. This distinction is essential: a weighted population bound alone is not a minimax channel guarantee.

## How to divide a bath among different gaps

At criticality with rationally independent gaps and one species of thermal spins per gap, the optimal leading cooling error is set by a vector of thermal fluctuations. The result specifies how many spins of each species to supply. See the [derivation and assumptions](resonant-species.md).
