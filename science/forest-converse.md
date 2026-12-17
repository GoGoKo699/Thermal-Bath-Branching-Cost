# From energy conservation to a finite forest

The dimension bound applies to all deterministic energy-conserving unitaries, not just permutations or ladder-shaped baths. We use the [channel and resource model](model.md) and its notation.

## 1. Capacity of an energy shell

Consider the excited input

```math
\rho_{\rm exc}=\frac1q\sum_i b_i|i\rangle\langle i|.
```

Its target output is the ground state. For an arbitrary bath, let $`m(E)`$ be the multiplicity of bath energy $`E`$, extended by zero outside the finite spectrum, and write $`Z_B=\sum_E m(E)e^{-\beta E}`$. In total-energy shell $`E`$ the incoming excited subspace has dimension

```math
a(E)=\sum_i m(E-\Delta_i),
```

whereas the available ground-output subspace has dimension $`m(E)`$. The input $`\rho_{\rm exc}\otimes\gamma_B`$ is proportional to identity on the incoming subspace: each of its basis vectors has weight $`e^{-\beta E}/(qZ_B)`$. This is why the test input uses the Gibbs weights of the excited levels.

An energy-preserving unitary preserves each total-energy shell and takes the incoming excited subspace to one of the same dimension. Its overlap trace with the ground-output projection is at most $`\min\{a(E),m(E)\}`$. This follows from the trace overlap inequality for two orthogonal projections. At least

```math
r(E)=(a(E)-m(E))_+
```

units of incoming rank therefore fail to reach the ground. Every allowed channel obeys

```math
\varepsilon(\mathcal{T})\ge
\Pr(\text{excited output}\mid\rho_{\rm exc})\ge\frac{R_B}{qZ_B},
\qquad R_B=\sum_E e^{-\beta E}r(E).
```

The first inequality uses the excited-output measurement, whose probability under the target is zero. The rank bound is valid even for coherent, nonpermutation operations and any finite bath spectrum. The sum includes all bath energies and their shifted energies, so unmatched slots at missing shells are counted.

## 2. A rooted forest representation

Choose an orthonormal bath energy eigenbasis. At each total energy $`E`$, construct any maximal injection from incoming pairs $`(i,w)`$, with $`E=E_w+\Delta_i`$, into distinct bath eigenvectors of energy $`E`$. Exactly $`r(E)`$ pairs remain unmatched. This is a combinatorial construction on the shell dimensions, not a restriction of the physical unitary assumed in the converse.

Represent a matched pair by an edge $`w\to w'`$ labelled $`i`$. Each bath vertex has at most one incoming edge and at most one outgoing edge of each label. Along every edge the bath energy increases strictly by $`\Delta_i>0`$. Thus there are no directed cycles, and each connected component is a rooted tree. In a component, each vertex is encoded uniquely by its path of edge labels from the root. Its relative energy is the sum of gaps along that path. Missing outgoing slots are the boundary leaves of the associated finite prefix tree. Distinct words remain distinct bath eigenvectors even if their energies coincide.

For one tree, shift its root to zero energy. Define its relative internal and boundary Gibbs weights by

```math
W=\sum_{v\in\text{internal}}e^{-\beta E_v},\qquad
R=\sum_{\ell\in\text{boundary}}e^{-\beta E_\ell}.
```

The root is included among the internal vertices. Complete every missing labelled edge by a formal boundary leaf. Each internal vertex has exactly one child per label in this completed tree. The weight of all the children equals $`qW`$; internal non-root vertices contribute $`W-1`$. Consequently

```math
\boxed{R=1-(1-q)W.}
```

A tree with $`n`$ internal vertices has $`M=(k-1)n+1`$ boundary leaves, by counting its $`kn`$ outgoing edges and $`n-1`$ internal edges.

If component roots have energies $`e_t`$, then the total bath partition function and rank-deficit mass are

```math
Z_B=\sum_t e^{-\beta e_t}W_t,\qquad
R_B=\sum_t e^{-\beta e_t}R_t.
```

The ratio $`R_B/(qZ_B)`$ is a Gibbs-weighted convex combination of component ratios $`R_t/(qW_t)`$. The root offsets and arbitrary nonresonant bath pieces therefore cannot improve on the best single tree with the same dimension cap. This reduction also covers degeneracies: each degenerate microstate is a separate vertex.

## 3. An exact weighted-input optimum

Over the infinite alphabet tree, list every finite word, including the empty word, by nondecreasing energy, retaining multiplicity. Define $`W_D`$ as the sum of the Gibbs weights of the first $`D`$ words. Every prefix of a word has strictly smaller energy. The first $`D`$ words form a prefix-closed tree, with ties among equal-energy words broken arbitrarily; this holds for all positive gaps.

Every component with at most $`D`$ bath vertices has $`W\le W_D`$. Since $`R/(qW)=[1/W-(1-q)]/q`$ decreases with $`W`$, we have the dimension converse

```math
\boxed{\varepsilon_D\ge f_D:=\frac{1/W_D-(1-q)}q.}
```

This is also the exact optimum of the excited-output probability for the single weighted test input: take the first-$`D`$-word bath and apply the permutation in the [construction](construction.md). In each tree every matched slot is cooled and each missing boundary slot fails, attaining $`R/(qW_D)=f_D`$. Equivalently, the matched slots can be realized as pairwise disjoint system–bath swaps. This conclusion concerns the weighted-input objective, including small $`D`$. It is not generally a claim that $`f_D`$ equals the half-diamond optimum for unequal gaps. For equal gaps and $`D\ge k+1`$ the [balanced construction](equal-gap-frontier.md) closes that minimax gap exactly.

The [resource law](resource-law.md) controls these tree weights independently of arithmetic relations between the gaps. This is the source of the sharp all-gap asymptotics.
