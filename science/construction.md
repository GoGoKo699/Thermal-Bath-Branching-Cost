# Energy-conserving word baths

The [forest converse](forest-converse.md) motivates an explicit finite bath with one eigenvector per internal vertex of a prefix-closed tree of words. The construction uses no extra storage or nonthermal state. In particular, words are bath basis labels, not externally stored classical records.

## 1. Build the bath and the permutation

Take a finite prefix-closed set $`\mathcal{A}`$ of words in the $`k`$-letter alphabet, including the empty word. The basis vector of a word has energy

```math
E_w=\sum_{i\text{ appearing in }w}\Delta_i,
```

counting all letters with multiplicity. Distinct words at the same energy are distinct eigenvectors. The bath Hamiltonian has these energies, and the full Gibbs distribution is

```math
\gamma_B=\frac1W\sum_{w\in\mathcal A}e^{-\beta E_w}|w\rangle\langle w|,
\qquad W=\sum_{w\in\mathcal A}e^{-\beta E_w}.
```

If the child word $`wi`$ obtained by appending label $`i`$ is present, swap the two joint states

```math
|i\rangle_S|w\rangle_B\quad\longleftrightarrow\quad
|0\rangle_S|wi\rangle_B.
```

Their total energies agree. All these swaps are disjoint: a joint excited state determines its child uniquely, and a nonempty ground-associated word determines its unique parent and last letter. Leave every unmatched joint basis state fixed. The prescribed permutation is one deterministic energy-conserving unitary. Trace out the bath after the unitary.

For each excitation, define the Gibbs probability that its child is missing,

```math
p_i=\frac1W\sum_{w:\,wi\notin\mathcal A}e^{-\beta E_w}.
```

The boundary weight $`R`$ from the forest proof is $`R=W\sum_i b_i p_i`$. The input $`\rho_{\rm exc}=\sum_i (b_i/q)|i\rangle\langle i|`$ remains excited with exactly this weighted failure:

```math
\sum_i \frac{b_i}q p_i=\frac{R}{qW}.
```

Thus a bath comprising the $`D`$ lowest-energy words (including multiplicities) attains the exact weighted-input bound $`f_D`$. We next establish the full channel error for any such tree containing all one-letter words.

## 2. Ground input and cross-sector coherences

A nonempty word $`wi`$ on ground input is swapped into excitation $`i`$ and bath word $`w`$. The empty word stays in the ground. The ground-output transition probability to $`i`$ is

```math
\frac1W\sum_{w:\,wi\in\mathcal A}e^{-\beta(E_w+\Delta_i)}
=b_i(1-p_i).
```

Compared with the target ground-input output, the total deficit of excitation probability is $`\sum_i b_i p_i`$, which increases the ground probability by the same amount. There are no off-diagonal output elements for ground input.

For a fixed nonempty initial bath word, ground input sends the bath to its shorter parent. An excited input sends the bath either to a longer child or leaves it at the original word. These bath outputs are mutually orthogonal, so all ground-to-excited input cross terms vanish on tracing out the bath. For the initial empty word, ground input leaves the empty word unchanged, while every excitation produces a one-letter word because all those words are present. The same orthogonality holds. The target also discards these cross terms. This argument covers equal excitation energies, since orthogonality of words and not inequality between different gap values is decisive.

## 3. Excited input, including a reference

Let $`\rho_{SR}`$ be any input state, with $`R`$ a reference on which the device acts trivially. Write $`\rho_{\rm exc}`$ for its positive excited-sector block and use $`\rho_{ii}`$ for the positive operator on the reference obtained by conditioning algebraically on system basis label $`i`$. This block notation does not imply a physical measurement.

For a fixed initial word $`w`$, let $`C(w)`$ be the labels with a present child, and let $`P_F(w)`$ project onto the span of excitation labels with a missing child. On the excited block, the reduced output of the unitary is

```math
|0\rangle\langle0|\otimes\sum_{i\in C(w)}\rho_{ii}
+(P_F(w)\otimes I_R)\rho_{\rm exc}(P_F(w)\otimes I_R).
```

Coherences between two successful labels vanish because their child words differ. Coherences between a successful and failed label vanish because one leaves a child word and the other the original word. Coherences between two failed labels are preserved. The target maps the entire block to ground with reference operator $`\sum_i\rho_{ii}`$.

The output difference for each word is therefore a positive block in the excited sector and a negative block in the ground sector, with equal trace magnitudes. Averaging over words preserves these signs and orthogonal supports. Its half trace norm is exactly

```math
\sum_i p_i\operatorname{Tr}(\rho_{ii}).
```

The ground input block contributes half trace norm $`\operatorname{Tr}(\rho_{00})\sum_i b_i p_i`$. Ground–excited input cross terms vanish as shown above. Taking the triangle inequality on the two blocks and using $`q\le1`$ gives the uniform trace-distance bound

```math
\begin{aligned}
\tfrac12\|[(\mathcal{T}-\Phi)\otimes\operatorname{id}_R](\rho_{SR})\|_1
&\le \sum_i p_i\operatorname{Tr}(\rho_{ii})
+\left(\sum_i b_i p_i\right)\operatorname{Tr}(\rho_{00})\\
&\le \max_i p_i.
\end{aligned}
```

Conversely, choose the excited basis state with largest $`p_i`$. Its output failure probability, and trace distance from the target ground output, is exactly $`p_i`$. We have proved the full reference-safe equality

```math
\boxed{\tfrac12\|\mathcal{T}-\Phi\|_\diamond=\max_i p_i
\le \frac{R}{W\min_i b_i}.}
```

The all-one-letter premise ensures ground–excited cross terms vanish; the weighted-population result in section 1 holds without it. No equal-gap or gap-commensurability premise enters this channel proof.

## 4. Select the cutoff by accuracy

For a simple constructive family, keep exactly all words of energy at most $`T`$, taking $`T\ge\max_i\Delta_i`$. Positivity of the gaps ensures the set is finite and prefix closed. The missing children all lie just beyond $`T`$, within $`T+\max_i\Delta_i`$. The [resource law](resource-law.md) bounds their weights and shows how to choose $`T`$ for the desired accuracy, obtaining sharp growth of the charged bath dimension. For equal gaps, partially filling the final level with a balanced entangled subspace yields the [exact finite-dimensional frontier](equal-gap-frontier.md), rather than just this cutoff-family bound.
