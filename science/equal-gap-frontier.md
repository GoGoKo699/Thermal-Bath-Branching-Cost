# Exact finite-dimension frontier for equal gaps

Suppose all $`k\ge2`$ excitations have the same gap $`\Delta`$. Let $`b=e^{-\beta\Delta}`$ and $`q=kb\le1`$. For every dimension cap $`D\ge k+1`$, there is an exact optimum for the half-diamond error, including reference-entangled inputs. The [forest bound](forest-converse.md) yields a lower bound on a single weighted population test. A balanced final-sector swap makes it sharp on the entire channel.

## Exact formula

Write $`D=N_L+h`$, where

```math
N_L=\sum_{j=0}^L k^j=\frac{k^{L+1}-1}{k-1},\qquad
L\ge1,\qquad 0\le h\lt k^{L+1}.
```

The $`D`$ heaviest words consist of every word through depth $`L`$ and $`h`$ words at depth $`L+1`$. The exact greedy partition weight is

```math
W_D=\sum_{j=0}^L q^j+h b^{L+1}.
```

The result is

```math
\boxed{\displaystyle
\varepsilon_D=\frac{1/W_D-(1-q)}q.}
```

The lower bound follows directly from the arbitrary-bath forest converse. We prove attainment below, including when a final level is only partially filled.

## Bath and saturated full-swap sectors

Choose bath levels $`j\Delta`$ for $`0\le j\le L`$, with multiplicities $`m_j=k^j`$, and an additional level at $`(L+1)\Delta`$ with multiplicity $`h`$ if $`h>0`$. Each bath microstate at level $`j`$ has Gibbs weight $`b^j/W_D`$.

For every $`j\lt L`$, the joint excited sector with bath level $`j`$ has dimension $`k m_j=m_{j+1}`$. It has the same total energy as the joint ground sector with bath level $`j+1`$. Unitarily swap those entire subspaces using any fixed basis identification. On excited input and those bath levels, cooling is certain. On ground input and bath levels $`1,\ldots,L`$, the reverse swaps produce the identity on the joint excited subspace divided by its dimension, and hence uniform excitations on the system.

On the top partially filled sector, the excited space $`\mathcal{E}\otimes\mathcal{B}_L`$ has dimension $`k m_L=k^{L+1}`$, but the ground space at bath level $`L+1`$ has only dimension $`h`$. A permutation choosing $`h`$ individual incoming basis states might favor specific excitation labels. Instead, take a rank-$`h`$ projection $`P`$ on $`\mathcal{E}\otimes\mathcal{B}_L`$ satisfying

```math
\operatorname{Tr}_{\mathcal{B}_L}P=\frac hk I_{\mathcal E}.
```

Such a projection exists for any $`h`$ in the above range. Since $`m_L\ge k`$, choose an orthonormal basis of $`k m_L`$ maximally entangled vectors with uniform reduced density on the $`k`$-dimensional excitation sector. For example, using labels $`j=0,\ldots,k-1`$ and $`\omega=e^{2\pi i/k}`$, the basis is

```math
|u_{a,c}\rangle=\frac1{\sqrt k}\sum_{j=0}^{k-1}
\omega^{aj}|j\rangle_{\mathcal E}
|j+c\bmod m_L\rangle_{\mathcal{B}_L},
\quad 0\le a\lt k,\quad 0\le c\lt m_L.
```

The vectors are orthonormal: if the excitation labels agree the bath-label inner product forces equal $`c`$, and then the phase sum forces equal $`a`$. The $`k`$ bath labels within each vector are distinct, so each excitation marginal is $`I_{\mathcal E}/k`$. Project onto any $`h`$ of these vectors (or $`P=0`$ when $`h=0`$).

Swap the range of $`P`$ with the $`h`$-dimensional ground sector at bath level $`L+1`$ using any fixed isometry between equal-dimensional subspaces, acting as identity on the complementary excited subspace $`Q=I-P`$. These subspaces share one total energy, so the swap is exactly energy conserving. No additional entanglement resource is supplied: the balanced projection specifies the unitary, acting on the same Gibbs bath. All remaining joint states are fixed. The full protocol is the product of the mutually disjoint sector swaps.

## Failure probability is uniform, even on coherent excitation inputs

Define the failure effect $`F`$ on the entire excitation sector so that an excited state $`\sigma`$ fails to cool with probability $`\operatorname{Tr}(F\sigma)`$. The full lower swaps contribute no failure. On bath level $`L`$, the complement $`Q`$ stays excited; since $`\operatorname{Tr}_{\mathcal{B}_L}Q=(m_L-h/k)I_{\mathcal E}`$, its contribution to the failure effect is a scalar. If the extra level exists, all excited inputs there remain excited and contribute its full Gibbs mass. Thus

```math
F=\frac{b^L(k^L-h/k)+h b^{L+1}}{W_D}\,I_{\mathcal E}
=f_D I_{\mathcal E},\qquad
f_D=\frac{1/W_D-(1-q)}q.
```

The scalar equality follows on substituting the displayed geometric sum for $`W_D`$. This remains true at $`q=1`$ without dividing by $`1-q`$.

For ground input, lower reverse swaps and the balanced partial reverse swap populate only the excitation sector with uniform system marginal; the unique root bath state stays in the ground. The total ground-input excitation probability is $`(W_D-1)/W_D=q(1-f_D)`$, so its trace distance from the target is $`q f_D`$.

We also check cross-sector input coherences. On any common initial bath level $`j\ge1`$, ground input sends the bath down to level $`j-1`$, while excited input sends it up to level $`j+1`$ upon successful cooling or keeps it at level $`j`$ upon failure. This holds for the balanced partial swap as well: those branches belong to the indicated energy eigenspaces. For initial bath level zero, ground input stays at zero while every excitation is fully swapped to level one, because $`L\ge1`$. Bath levels are orthogonal; tracing them out eliminates all ground–excited input cross terms. This is why the exact construction is stated for $`D\ge k+1`$.

For an arbitrary reference-entangled positive input excited block $`\sigma_{\mathcal E R}`$, the residual excited output is a completely positive, trace-nonincreasing map on that block; its trace is $`f_D\operatorname{Tr}\sigma_{\mathcal E R}`$. There are no output ground–excited coherences: successful and failed pieces of each incoming excited bath sector emerge at distinct bath levels. The ground-output reference operator is the initial reference marginal minus the reference marginal of the residual excited output, by trace preservation with the reference untouched. Consequently, relative to the ideal target, the output difference is a positive excited block and its negative ground-sector marginal. Its half trace norm is exactly $`f_D\operatorname{Tr}\sigma_{\mathcal E R}`$. On the ground input block, the analogous contribution is $`q f_D\operatorname{Tr}\rho_{00}`$. The cross sectors vanish, so the triangle inequality yields

```math
\tfrac12\|[(\mathcal T-\Phi)\otimes\operatorname{id}_R](\rho_{SR})\|_1
\le f_D\operatorname{Tr}\sigma_{\mathcal E R}
+q f_D\operatorname{Tr}\rho_{00}\le f_D.
```

An excited input attains $`f_D`$ exactly. Hence the half-diamond guarantee equals the arbitrary-bath lower bound, proving the exact optimum.

## Complete levels and a critical example

For a fully filled final level $`h=0`$, the formula simplifies to

```math
\begin{aligned}
\varepsilon_{N_L}&=\frac{(1-q)q^L}{1-q^{L+1}}&& (q\lt 1),\\
\varepsilon_{N_L}&=\frac1{L+1}&& (q=1).
\end{aligned}
```

At $`k=2`$ and $`\beta\Delta=\ln2`$, the critical value is $`q=1`$. For an allowed error $`0.01`$ the exact minimum bath dimension is

```math
D_{\min}(0.01)=2^{100}-1.
```

Indeed, $`L=99`$ gives $`W_D=100`$ at that dimension, and every smaller dimension has strictly smaller greedy partition weight. This exclusion follows from the lower bound even for the small dimensions outside the exact-attainment regime. For comparison, one excitation with the same $`\beta\Delta=\ln2`$ has a seven-level ladder sufficient and necessary for the same error. These are Hilbert-space dimensions, not claims about the cost of a physical local many-body reservoir.

The exact expression for unequal gaps is not inferred from this balanced construction. For $`D\lt k+1`$ the general converse still holds, but exact half-diamond attainment is not established here. Joint optimizations with additional spectral-span or per-level-multiplicity caps are also not asserted as exact frontiers in this account.
