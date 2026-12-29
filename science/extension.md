# The exact critical exponent for unequal gaps

## What the channel norm charges

In the [multilevel model](../README.md) take k ≥ 2 fixed excitation labels with positive gaps Δ_i, including any degeneracies. Set β = s at the unique critical point Σ exp(−sΔ_i) = 1. Write b_i = exp(−sΔ_i), h = −Σ b_i ln b_i and b_min = min b_i. All logarithms here are natural. The cost counts microscopic bath eigenvectors, including multiplicities. The operation is one energy-conserving unitary on the system and an initially independent Gibbs bath, followed by tracing out the bath.

The dimension D_min(ε) needed to approximate the target channel within half-diamond error ε obeys

    lim_(ε→0) ε ln D_min(ε) = h.

More precisely the lower bound on ln D_min is h/ε − ln k. The construction below gives h/ε + O(√(ln(1/ε)/ε)) for the upper bound. Constants can depend on the fixed spectrum. No uniformity as a Boltzmann weight tends to zero is assumed.

A complete k-ary tree has rate ln k. When h < ln k, it pays for many words that carry almost no thermal weight. Cutting off energy alone introduces a different problem. The excitation with the largest gap loses its last available children sooner. The two cuts below separate the two issues.

## The lower bound from a stopped string

By the [matching-forest reduction](forest-converse.md), the weighted excitation failure of any D-dimensional device is bounded below by an average of tree deficits. At criticality the deficit of a tree with total internal Gibbs weight W relative to its root is 1/W. The leaf reached by following independent letters b has entropy W h. Indeed, a vertex is visited with probability equal to its word weight, and each visited internal vertex contributes h to the expected information at exit. There are at most (k−1)D+1 boundary leaves. Hence W h ≤ ln((k−1)D+1) and

    ε ≥ h / ln((k−1)D+1) ≥ h / ln(kD).

This is the [critical converse](resource-law.md). It suffices to use a weighted input for the obstruction. The construction must control every input, including entangled ones.

## Keep likely words, with a common final generation

For integer L ≥ 2 define X_i = −ln b_i, R = max X_i − min X_i and

    A_L = Lh + R √(3 L ln L).

For a word w set I(w) = Σ X_i along that word, including repeated letters. Use one bath state of energy I(w)/s for each word satisfying **both** |w| < L and I(w) ≤ A_L. The set is prefix closed since every X_i is positive. For large enough L it includes every one-letter word. The empty word is present. At each depth the retained words have individual weight at least exp(−A_L), and the sum of weights at that depth is at most one. Thus D ≤ L exp(A_L). Distinct words with the same energy require separate states.

Under independent sampling of the letters with law b, let δ_L be the probability that information after L steps exceeds A_L. Hoeffding's inequality for bounded independent variables gives δ_L ≤ L⁻⁶ when R > 0. If R = 0 the probability is zero. Positivity of the increments makes **every** earlier exceedance a subset of this final event on the same sampled path. Consequently

    L(1−δ_L) ≤ W = Σ_(retained w) exp(−I(w)) ≤ L.

For each fixed i, let F_i be the total weight of retained parents w for which wi is absent. Depth L−1 contributes at most one. At each earlier depth j, the event that w is present and wi is missing has probability at most δ_L/b_i. To see this, append a random letter conditioned to equal i, and then finish the L-letter string independently. The first j letters are unaffected by conditioning, and a missing child implies a final exceedance. Therefore

    F_i ≤ 1 + (L−1) δ_L / b_i.

The depth cap is common to every i. Only the rare premature losses require the factor 1/b_i.

## From missing children to channel accuracy

Swap the joint states (i,w) and (0,wi) for every available child. These disjoint swaps preserve energy, and all other joint states stay fixed. The [word-bath channel calculation](construction.md) gives half-diamond error exactly max_i F_i/W. In brief, successful labels leave distinct longer words, failures leave the original word, and a ground input leaves its parent or, at the root, the empty word. The availability of every one-letter word removes the only possible ground–excited cross term at the root. On any excited block with a reference, the retained failure block is positive and the missing ground block has the same trace. On a ground block the error is the weighted mean of the failure probabilities. A worst excited basis vector attains the maximum.

It follows that the error is at most

    [1 + (L−1) δ_L / b_min] / [L(1−δ_L)] ≤ 1/(L−1)

for all sufficiently large L, since δ_L [L + (L−1)²/b_min] ≤ 1. Take L = ceil(1/ε)+1. The rounding contributes a bounded amount to Lh. Taking logs of the dimension bound completes the proof. At a finite requested accuracy one can increase L until the one-letter and displayed slack conditions hold. The unitary may involve exponentially many disjoint swaps, and gate count is outside this dimension calculation.

## Why a pure energy cutoff can lose the coefficient

Take gaps 1 and 2 and weights r and r², r = (√5−1)/2. For an integer energy cap J the number of words at energy j is the Fibonacci number F_(j+1), with F₁ = F₂ = 1. The shell weight F_(j+1) rʲ approaches a positive constant. At the cap the first excitation misses only shell J, whereas the second misses shells J and J−1. Thus the two missing-parent probabilities are asymptotic to 1/J and 2/J. The dimension has ln D ∼ J ln(1/r), so this family pays coefficient 2 ln(1/r) at worst-label error. The optimum is (r+2r²) ln(1/r), strictly smaller.

The counting and concentration ingredients are the elementary typical-set bound and Hoeffding's bounded-sum inequality (W. Hoeffding, *Probability inequalities for sums of bounded random variables*, 1963, Theorem 2). The [finite-bath framework](https://arxiv.org/abs/1605.06092) supplies broader context. The essential channel-specific step is controlling all conditional endpoints while retaining the full reference guarantee. The [equal-gap finite frontier](equal-gap-frontier.md) addresses a stronger finite-dimensional question in its symmetric regime. Exact finite unequal-gap optima and the subleading term remain separate questions.

Run `python verification/check_extension.py` with Python 3. It compares explicit enumeration with a recursion on type counts, then tests the label imbalance of the one-cut bath.
