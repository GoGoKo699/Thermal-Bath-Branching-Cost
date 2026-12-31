# How to divide a bath among different gaps

[Overview](../README.md) · [Starting result](model.md) · [Finite check](../verification/check_resonant_species.py)

Consider the [star channel](model.md) at its critical temperature, so the weights bᵢ = exp(−βΔᵢ) sum to one. Assume the k gaps are linearly independent over the rationals. Give the bath nᵢ independent Gibbs spins of gap Δᵢ, with n their total and nᵢ/n tending to αᵢ > 0. All spins count, and no other ancilla or randomization is supplied. Put pᵢ = bᵢ/(1+bᵢ), vᵢ = pᵢ(1−pᵢ). The optimal half-diamond error ε satisfies

    √n ε → (1/√(2π)) √[sum bᵢ²/(αᵢ vᵢ)].

The best limiting proportions are proportional to bᵢ/√vᵢ by Cauchy–Schwarz. For commensurate gaps several count vectors can label the same energy. The argument below would then overcharge a unitary allowed to mix them.

## A signed displacement of the thermal distribution

Write P for the law of independent binomial counts with parameters nᵢ,pᵢ, extended by zero. By independence of the gaps each energy shell has a unique total count vector t. Ground slots have rank D(t) = product binomial(nᵢ,tᵢ), and excited slots total A(t) = sum D(t−eᵢ). By the [shell converse](forest-converse.md) the error is at least

    B = sum over t of [sum bᵢ P(t−eᵢ) − P(t)]₊.

In the central box |tᵢ−nᵢpᵢ| ≤ √n log n, the incoming-to-ground ratio is

    R = sum tᵢ/(nᵢ−tᵢ+1)
      = 1 + sum bᵢ(tᵢ−nᵢpᵢ)/(nᵢ vᵢ) + O(log² n/n).

The error term follows by Taylor expansion on this box. The discarded tails of P and all its unit translates are smaller than every inverse power by binomial concentration. The scaled linear sum converges to a centered normal of variance sum bᵢ²/(αᵢ vᵢ) by independence and has bounded second moment. Its positive-part expectation gives exactly the displayed coefficient. A vanishing fraction of a species cannot improve this optimum. Marginalize the signed displacement onto that coordinate. Its positive mass is bᵢ times the largest binomial atom by unimodality, at least a constant times 1/√(nᵢ+1) by Chebyshev.

## Balancing the failure across input states

Reserve ceiling(C log n) spins of the first species to dephase the system in its energy basis before the swaps. Conditional on the reserved computational string apply a diagonal phase with powers 0 through k of a (k+1)st root of unity. Divide the Gibbs atoms among the k+1 phases by consecutive probability cutoffs. Each class misses uniform mass by at most twice the largest atom, which is exponentially small in the reserved count. With large C the induced half-diamond error from exact dephasing is O(n⁻²). The controlled operation preserves energy, and the leading proportions are unchanged.

In each remaining shell swap as many ground and excited basis slots as possible. If A exceeds D leave fraction (A−D)/A of each incoming label unswapped, rounding the counts by at most one per label with the exact total. If D exceeds A leave only ground slots unswapped. Tracing the bath after an energy-basis permutation gives diagonal outputs on diagonal inputs.

The failure probability on input i is the average of (1−1/R)₊ under the unit shift of P by eᵢ, up to negligible rounding and tails. In the central box all multiplicities are exponentially large. The shift changes the linear approximation by O(1/n), and replacing (R−1)₊ by (1−1/R)₊ costs O(log² n/n). Every input therefore has the same leading coefficient. Ground input returns to ground with probability B since the signed difference sums to zero. The probability of reaching each label is at most bᵢ by the reverse swaps. Its total variation error is B. Here B uses the remaining bath after reservation.

After exact input dephasing, the half-diamond distance is the largest column error. Indeed the joint output difference is a sum of column differences tensored with positive conditional reference blocks whose traces sum to one. Basis inputs attain the maximum. The reserved-spin approximation changes this by a lower-order term. Thus the lower bound holds at the level of the full channel and is attained to leading order.
