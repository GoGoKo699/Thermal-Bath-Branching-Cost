# Scientific account

A finite Gibbs bath does not approximate all thermodynamically admissible channels at the same dimension cost. We study a common channel which cools every state in a multilevel excited sector to a unique ground state, while remaining Gibbs preserving through its prescribed action on ground input.

For positive excitation gaps $`\Delta_i`$, $`k\ge2`$, the branching parameter $`s`$ satisfies $`\sum_i e^{-s\Delta_i}=1`$. At fixed inverse temperature $`\beta>s`$ and small half-diamond error $`\varepsilon`$, the minimum finite Gibbs-bath dimension obeys

```math
D_{\min}(\varepsilon)=\Theta(\varepsilon^{-s/(\beta-s)}).
```

At the positive critical inverse temperature $`\beta=s`$, instead $`\log D_{\min}(\varepsilon)=\Theta(1/\varepsilon)`$. The exact equal-gap half-diamond frontier holds for dimension caps at least $`k+1`$. These statements concern one deterministic energy-conserving interaction with an initially independent Gibbs bath, with every bath microstate charged.

## Read in order

1. [Model and target](model.md): precise channel, error criterion, temperature condition, and allowed resources.
2. [Energy-shell capacity and forest converse](forest-converse.md): why every finite bath, including arbitrary spectra and coherent controls, obeys the weighted-input dimension obstruction.
3. [Word-bath construction](construction.md): the resonant swaps and exact error including reference-entangled inputs.
4. [Dimension and critical law](resource-law.md): matching general-gap orders derived from the boundary probabilities of finite branching trees.
5. [Exact equal-gap frontier](equal-gap-frontier.md): balanced partial-sector swap, closed-form optimum and critical example.
6. [Fixed independent spin bath](iid-spin-bath.md): critical spin-one star channel, binomial rank deficit, matched leading error for longitudinal and all-component conservation, and the distinct dimension law for a prescribed bath architecture.

See [related work](../references/RELATED_WORK.md) for established qubit finite-bath bounds, thermal-operation bath restrictions and the distinction of the multilevel result from those antecedents. See [verification](../verification/README.md) for the finite, reproducible checks and their scope. The analytical proofs establish the arbitrary-spectrum and arbitrary-reference claims; finite checks do not substitute for those proofs.

## The exact critical exponent for unequal gaps

At criticality, [a word bath with two cutoffs](extension.md) attains the exact leading cost ln D_min(ε) ∼ H(b)/ε, where H(b) is the entropy in nats of the excitation weights. A depth limit balances the different labels, while an information limit removes words that would make the bath unnecessarily large.

## How to divide a bath among different gaps

At criticality with rationally independent gaps and one species of thermal spins per gap, the optimal leading cooling error is set by a vector of thermal fluctuations. The result specifies how many spins of each species to supply. [Proof](resonant-species.md) · [Calculation](../verification/check_resonant_species.py)
