# Approaching the critical temperature during cooling

Keep the [star channel and half-diamond criterion](model.md) with fixed gaps. Allow the inverse temperature $`\beta\ge s`$ to approach the critical value $`s`$ while $`\varepsilon\downarrow0`$. Put

```math
b_i=e^{-\beta\Delta_i},\quad q=\sum_i b_i,\quad
p_i=b_i/q,\quad h(p)=-\sum_i p_i\ln p_i .
```

For $`(1-q)/\varepsilon\to\lambda`$ finite and nonnegative,

```math
\lim_{\varepsilon\downarrow0}\varepsilon\ln D_{\min}
=h(p_*)\frac{\ln(1+\lambda)}{\lambda},
\qquad p_{*,i}=e^{-s\Delta_i},
```

using the continuous value one for the ratio at zero. In terms of temperature, $`1-q\sim(\beta-s)\sum_i p_{*,i}\Delta_i`$ whenever the temperature differs from criticality. The [fixed critical proof](extension.md) treats the endpoint. Its undiscounted expected stopping depth alone does not control the off-critical coefficient.

## Discounted stopping gives the converse

Follow letters drawn independently with probabilities $`p_i`$ until the first missing child in a component of the [matching forest](forest-converse.md). Call this exit depth $`T`$. The internal Gibbs weight relative to the root is

```math
W=\mathbb E\sum_{j=0}^{T-1}q^j.
```

The shell-rank converse gives a component with $`[1-(1-q)W]/(qW)\le\varepsilon`$. For $`q\lt1`$ its exit moment therefore obeys

```math
q^{\mathbb E T}\le\mathbb E q^T
\le\frac{q\varepsilon}{1-q+q\varepsilon}.
```

Thus $`\mathbb E T\ge L_*=\ln(1+(1-q)/(q\varepsilon))/(-\ln q)`$. At $`q=1`$ take $`L_*=1/\varepsilon`$ directly. Exit-word entropy is $`h(p)\mathbb E T`$ by adding the information of each independent letter conditional on reaching that step. The number of boundary words is at most $`kD`$ for $`k`$ excitation labels. Consequently $`\ln D\ge h(p)L_*-\ln k`$. Since $`\varepsilon L_*\to\ln(1+\lambda)/\lambda`$, this proves the lower limit.

## A common final layer

Fix any $`u\gt0`$. Choose integer $`L=\lceil(1+u)L_*\rceil`$, keeping words of length below $`L`$ and total information under $`p`$ at most $`Lh(p)+C\sqrt{L\ln L}`$. As in the [two-cut construction](extension.md), the probability of exceeding this information cap in $`L`$ letters is $`O(L^{-6})`$ by Hoeffding's bound. The estimate is uniform because the probabilities stay bounded below. The tree has

```math
\ln D\le Lh(p)+C\sqrt{L\ln L}+\ln L.
```

The Gibbs mass retained at depth $`j`$ is $`q^j`$ times the probability retained there. Information increments are positive. Hence $`W\ge(1-O(L^{-6}))\sum_{j=0}^{L-1}q^j`$. For label $`i`$ the missing-parent weight is at most $`q^{L-1}+O(L^{-5})`$. The last layer contributes the first term. At every earlier layer a missing child implies a final exceedance after conditioning the next letter to be $`i`$, at cost at most $`1/p_i`$. All one-letter words are present for large $`L`$.

The [energy-preserving swap channel](construction.md) has error equal to the maximum missing-parent weight divided by $`W`$, including on reference-entangled inputs. Its error divided by $`\varepsilon`$ thus has upper limit

```math
\frac{\lambda}{(1+\lambda)^{1+u}-1}
```

for positive $`\lambda`$, and $`1/(1+u)`$ at zero. Both are strictly below one. Taking $`u\downarrow0`$ after the accuracy limit proves the matching dimension coefficient.

For example, choosing $`q=1-\varepsilon`$ makes the ratio to the critical log cost tend to $`\ln 2`$ even for gaps 1 and 2. For equal gaps the full depth tree gives error $`q^{L-1}/\sum_{j=0}^{L-1}q^j`$ exactly, which independently checks the crossover. The result concerns unrestricted finite Gibbs spectra as in the [finite-bath literature](https://arxiv.org/abs/1605.06092). A prescribed product reservoir and a gate budget impose other constraints.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_critical_window.py) with `python3 verification/check_critical_window.py`. Its final line ends in `OK`. The first feasible depth tests the discount law. The entropy argument is needed for the dimension of a trimmed unequal-gap tree.

[Learning route](../learning/README.md) · [Project overview](../README.md)
