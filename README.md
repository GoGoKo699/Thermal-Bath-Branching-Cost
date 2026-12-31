# Thermal Bath Branching Cost

**How large must a finite thermal reservoir be to cool an entire multilevel excited subspace with one energy-conserving device?** A reservoir must accommodate every distinguishable excitation while obeying exact energy conservation. The optimal microscopic dimension cost changes from polynomial to exponential in inverse accuracy at a positive critical temperature.

## The exact critical exponent for unequal gaps

At criticality, [a word bath with two cutoffs](science/extension.md) attains the exact leading cost ln D_min(ε) ∼ H(b)/ε, where H(b) is the entropy in nats of the excitation weights. A depth limit balances the different labels, while an information limit removes words that would make the bath unnecessarily large.

[Worked exercise](learning/MILESTONES.md) · [Finite check](verification/check_extension.py)

## Main results

Consider a system with one ground level and a fixed set of $`k\geq 2`$ excited levels of positive energy gaps $`\Delta_i`$ (including degeneracies). Take a finite, initially independent bath in its Gibbs state at inverse temperature $`\beta`$, one energy-preserving joint unitary, and discard the bath. The target channel sends the whole excited subspace to the ground state and redistributes a ground input with excitation probabilities $`b_i=e^{-\beta\Delta_i}`$. It destroys ground–excited and excited-sector coherence. The target exists when $`q=\sum_i b_i\leq1`$.

Define the positive spectral branching exponent by

```math
\sum_{i=1}^k e^{-s\Delta_i}=1.
```

At fixed gaps, let the required bath dimension at half-diamond error $`\varepsilon`$ be $`D_{\min}(\varepsilon)`$. The [converse](science/forest-converse.md) and the [explicit construction](science/construction.md) give matching asymptotic laws:

| Regime | Optimal bath-dimension scale |
| --- | --- |
| Ordinary qubit, positive inverse temperature | Logarithmic in inverse error |
| Multilevel, below critical temperature | Polynomial in inverse error |
| Multilevel, at critical temperature | Exponential in inverse error |

```math
D_{\min}(\varepsilon)=
\begin{cases}
\Theta\!\left(\varepsilon^{-s/(\beta-s)}\right), & \beta>s,\\
\exp\!\left(\Theta(1/\varepsilon)\right), & \beta=s.
\end{cases}
```

The orders are for fixed system spectrum and fixed inverse temperature as accuracy increases. No commensurability of the gaps is required. The lower bound permits every finite bath spectrum, multiplicity and energy-preserving unitary.

In the [equal-gap case](science/equal-gap-frontier.md), put $`b=e^{-\beta\Delta}`$ and $`q=kb`$. For dimension $`D\geq k+1`$, write $`D=(k^{L+1}-1)/(k-1)+h`$ with $`0\leq h\lt k^{L+1}`$. The exact optimal half-diamond error is

```math
\varepsilon_D=\frac{1}{q W_D}-\frac{1-q}{q},
\qquad W_D=\sum_{j=0}^{L}q^j+h b^{L+1}.
```

For two equal excitations at $`\beta\Delta=\log 2`$, the critical formula reaches one percent error only at bath dimension $`2^{100}-1`$. This is a dimension bound, not a claim about elapsed time or the physical number of particles.

## Sister result: fixed independent spin reservoirs

The optimized dimension law above allows bath spectrum design. For the same critical star channel with spin-one gaps one and two, impose instead an independent reservoir of unit-gap Gibbs spin halves, at $`r=e^{-\beta}=(\sqrt5-1)/2`$. The [joint result](science/iid-spin-bath.md) with [Noncommuting Charge Cooling](https://github.com/GoGoKo699/Noncommuting-Charge-Cooling) fixes the bath architecture and compares longitudinal-spin conservation with conservation of all spin components.

Both optimal half-diamond errors obey $`\varepsilon_n=B_n+O(n^{-1})`$, where $`B_n=\max_t(p_t+r^2p_{t-1})`$ for binomial probabilities $`p_t=\Pr[\mathrm{Bin}(n,r^2)=t]`$. In particular,

```math
\log D_{\mathrm{iid},\min}(\varepsilon)
\sim(\ln 2)\frac{(1+r^2)^2}{2\pi r^3}\,\varepsilon^{-2}.
```

The fixed microscopic architecture costs parametrically more than the unrestricted critical $`\log D_{\min}=\Theta(1/\varepsilon)`$ law, while the two conservation models share the leading iid coefficient. The [finite invariant and longitudinal certificates](https://github.com/GoGoKo699/Noncommuting-Charge-Cooling/blob/70614f50f76ec8cc1b582ce183bec683a7d3180f/science/critical-spin-one-finite.md) exhibit a strict finite-size separation at four bath spins. This does not alter either original project's resource contract.

## Construct the bath

1. Label bath energy eigenstates by finite words over the excitation labels. Give a word the sum of its letter energies.
2. Keep every word with energy at most a chosen cutoff, including the empty word. Prepare its Gibbs state.
3. Swap the joint states $`|i,w\rangle`$ and $`|0,wi\rangle`$ whenever the longer word exists. Leave unmatched states fixed and discard the bath.

Each swap commutes with total energy. The [construction](science/construction.md) evaluates the entire output channel, including reference correlations, and gives the exact error for a specified word bath. The [resource-law proof](science/resource-law.md) explains why counting the weighted tree boundary gives the polynomial and critical exponential scales. The exact equal-gap optimum also uses a balanced partial-sector exchange.

The setting supplies arbitrary energy-conserving control but charges the whole finite Gibbs bath. Free work batteries, nonthermal ancillas, catalysts, postselection and uncharged fresh baths are not included. No gate-count or time advantage is established.

## Approaching the critical temperature during cooling

At unequal gaps, if the missing total excitation weight is asymptotic to $`\lambda\varepsilon`$, the critical coefficient of $`1/\varepsilon`$ in the log bath dimension is multiplied by $`\ln(1+\lambda)/\lambda`$. This quantifies how much a small temperature offset saves. [Proof and example](science/critical-window.md)

## Read the science

- [Scientific overview](science/README.md): connected argument and result map.
- [Model](science/model.md): channel, error, resource convention and feasibility.
- [Forest converse](science/forest-converse.md): shell rank constraints for arbitrary baths.
- [Construction](science/construction.md): word bath and complete-channel guarantee.
- [Resource law](science/resource-law.md): arbitrary gaps, critical temperature and asymptotics.
- [Exact equal-gap frontier](science/equal-gap-frontier.md): optimal finite-size error and examples.
- [Independent spin-bath comparison](science/iid-spin-bath.md): critical binomial rank loss, common leading spin law, and the cost of fixing the bath architecture.
- [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib): qubit cooling, prior bath-degeneracy obstructions, inherited counting techniques and the surviving quantitative contribution.

## Learn and reproduce

- [Learning route](learning/README.md): one verified educational anchor, a bridge and 30 project-defined milestones.
- [Reading guide](llms.txt): routes by scientific question.
- [Verification](verification/README.md): commands, finite tests and their limits. The analytical proofs establish the uniform claims.

## How to divide a bath among different gaps

At criticality with rationally independent gaps and one species of thermal spins per gap, the optimal leading cooling error is set by a vector of thermal fluctuations. The result specifies how many spins of each species to supply.

[Proof and scope](science/resonant-species.md) · [Reproduce the calculation](verification/README.md#resonant-species)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
