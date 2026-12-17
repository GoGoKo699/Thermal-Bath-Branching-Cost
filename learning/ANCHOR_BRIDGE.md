# From conserved charges to finite-bath branching

## Educational anchor

Shayan Majidy, William F. Braasch Jr., Aleksander Lasek, Twesh Upadhyaya, Amir Kalev and Nicole Yunger Halpern, *Noncommuting conserved charges in quantum thermodynamics and beyond*, Nature Reviews Physics **5**, 689–698 (2023), [doi:10.1038/s42254-023-00641-9](https://doi.org/10.1038/s42254-023-00641-9). The accessible [arXiv:2306.00054v2](https://arxiv.org/abs/2306.00054v2) manuscript supplies the section labels below.

| Perspective section | Foundation | Connection to this project |
| --- | --- | --- |
| I, Introduction | Additive charges globally conserved while small system and environment exchange them; example of three spin components. | Understand the one-charge model and why conserving all spin components restricts the admissible unitary further. |
| II, Early work | Equilibrium states from expectation constraints, and the resource-theory viewpoint when charges need not commute. | Distinguish a supplied finite Gibbs state from the set of allowed conserving controls; read the star target as a fixed channel, not a general equilibration claim. |
| III, New physics | Effects of noncommuting conservation laws. | Motivate the comparison of one versus three conserved spin components for a matched critical channel. |
| Appendix A, Schur's lemma | Non-Abelian symmetry and representation decomposition constrain invariant operators. | The fixed-spin companion constructs exchanges in multiplicity spaces, common to every magnetic weight of a total-spin irrep. |

This common anchor provides the conserved-charge framework for both sister projects. The specific star-channel constraint, finite rank/forest converse, iid binomial calculation and complete-channel estimates are derived in the projects, not asserted by the Perspective. Its generalized equilibrium discussion does not change the stated bath here: for the fixed iid comparison only the longitudinal Gibbs multiplier is nonzero.

## Supporting technical reading: thermal operations

For readers who want the usual energy-only thermal-operation formalism in greater detail, the following is optional technical background, not a second educational anchor.

Matteo Lostaglio, *An introductory review of the resource theory approach to thermodynamics*, Reports on Progress in Physics **82**, 114001 (2019), [doi:10.1088/1361-6633/ab46e5](https://doi.org/10.1088/1361-6633/ab46e5). The accessible [arXiv:1807.11549](https://arxiv.org/abs/1807.11549) manuscript is v2, dated 7 October 2019; its [PDF](https://arxiv.org/pdf/1807.11549) supplies the section numbers below. The published article is dated 22 October 2019.

| Review section | Foundation | Connection to this project |
| --- | --- | --- |
| I.C, Eq. (5) | A thermal operation attaches a Gibbs bath, applies an energy-preserving joint unitary and discards the bath. | The allowed microscopic operation is the same, but its finite bath dimension is now the resource being charged. |
| II.A, Theorem 1, Eqs. (7), (10)–(14) | Thermal population maps preserve Gibbs weights; their synthesis can be decomposed into total-energy sectors with integer multiplicities. | The ground sector can accept only a finite number of mutually orthogonal excited-sector states in each energy shell. |
| II.A, Remark 7 | Broad choice of bath degeneracy in the usual approximation result. | Here degeneracy cannot be treated as free: every basis state contributes to dimension. |
| III.A.2, Eq. (45) | Time-translation symmetry of thermal operations. | The target respects that symmetry, but symmetry and Gibbs preservation alone do not quantify the finite reservoir needed to realize it. |
| III.B.2, Eq. (69) | The Gibbs-stochastic two-level population matrix. | Its fully downward transition is the one-excitation analogue of the multilevel star; the finite implementation resource changes drastically when multiple labelled excitation channels share the same ground state. |

The review's population characterization is an arbitrary-accuracy statement, and its usual population exposition uses a nondegenerate system Hamiltonian for convenience. This project admits labelled excited states with equal energies, charges finite bath size, and requires a full quantum-channel guarantee including a reference. It does not equate time averaging with diagonalization *within* a degenerate energy eigenspace.

## Translate the notation

| Supporting review notation | Project notation and meaning |
| --- | --- |
| $`H_S`$ and $`H_B`$ | System and bath Hamiltonians, with the unique system ground energy fixed to zero. |
| $`\gamma_B=e^{-\beta H_B}/Z_B`$ | The initial state of one finite bath; $`D=\dim\mathcal H_B`$ counts every orthogonal bath basis state, including degeneracies. |
| $`g(E-E_i^S)`$ | $`m(E-\Delta_i)`$, the number of bath microstates at energy $`E-\Delta_i`$. The total-energy shell has $`m(E)`$ ground-system slots and $`\sum_i m(E-\Delta_i)`$ excited-system slots. |
| $`G_{i\mid j}`$ | Population transition from the labelled input $`j`$ to labelled output $`i`$. Set $`b_i=e^{-\beta\Delta_i}`$, $`q=\sum_i b_i`$. |
| $`\mathcal T`$ | Any physical thermal operation using the charged finite bath; $`\Phi`$ denotes the specified star target, not a free physical implementation. |

Here and in the science pages, inverse temperature $`\beta`$ includes the Boltzmann constant in the usual way; energies are measured in a consistent unit.

## The new steps beyond the anchor

**First: specify the whole channel.** On every excited basis input, the desired output is the ground state. A ground input returns ground with probability $`1-q`$ and excited state $`i`$ with probability $`b_i`$. The target also removes system coherences. If $`q\leq1`$, this is a valid channel preserving the system Gibbs state. It is not a reset that cools the Gibbs state itself: the upward probabilities are required for thermal balance. See [model](../science/model.md).

For comparison, the qubit matrix in Lostaglio's Eq. (69) reduces at its full downward-transfer endpoint to the one-excitation population target. The new problem has $`k\geq2`$ distinct labels and a shared ground state.

**Second: turn shell dimensions into a price.** Take an excited input with probabilities proportional to $`b_i`$. Every excited bath-system basis vector in a given total-energy shell then has identical statistical weight. A unitary can move at most as many such orthogonal vectors into the ground sector as that sector's dimension allows. Selection of maximum shell matchings creates a directed, labelled forest over the bath's microstates. Edges increase energy by a gap; every vertex has at most one parent because every target ground slot has unit capacity. This argument covers arbitrary finite spectra and arbitrary energy-conserving unitaries, not just permutations. See [forest converse](../science/forest-converse.md).

**Third: use the boundary of a tree quantitatively.** A missing child represents a demanded cooling slot that cannot be provided among the finite internal vertices. The unique positive parameter $`s`$ solving

```math
\sum_{i=1}^{k} e^{-s\Delta_i}=1
```

makes the weights $`p_i=e^{-s\Delta_i}`$ a probability distribution over branch labels. Their products over finite boundary words sum to one. At $`\beta\gt s`$ the boundary Gibbs mass shrinks at a power in bath dimension. At $`\beta=s`$ the boundary mass stays fixed relative to the root and the internal Gibbs mass grows at most logarithmically with dimension. See [resource law](../science/resource-law.md).

**Fourth: construct the bath and control the quantum error.** Supply one bath basis state for every ordered word in the excitation labels whose gap sum is below the chosen cutoff (including equality). Pair a system excitation and its bath word with an equal-total-energy ground-system slot carrying the extended word. Use disjoint swaps, leaving unmatched slots unchanged. The exact channel estimate then treats the output for every reference-entangled input, rather than only matching a population matrix. Equal gaps permit a balanced partial last shell to reach the dimension-dependent lower bound exactly in the established regime. See [construction](../science/construction.md) and [equal-gap frontier](../science/equal-gap-frontier.md).

The result is a finite-dimensional resource law, not a statement that arbitrary Gibbs-preserving channels are thermal operations, and not a bound on gate count, cooling time, temperature-changing work, or a general law for irreversible refrigeration.

## One small example

Let the system have a unique ground state and two labelled excited states of the same positive gap $`\Delta`$. Use a bath with three basis states: one at zero energy and two at $`\Delta`$. Choose $`\beta\Delta=\log 2`$. The bath's Gibbs probabilities are $`1/2,1/4,1/4`$. Swap each excited system label with its own bath state at energy $`\Delta`$ when the bath starts at energy zero; swap the inverse pairs too. At the highest bath energy no successor exists, so an excited input fails to cool with probability $`1/2`$. Ground input has upward probabilities $`1/4`$ for each label, rather than the target $`1/2`$ for each.

A second full branching layer yields four more basis states, hence dimension seven. Each of its three bath layers has the same total Gibbs mass at this critical inverse temperature, so the highest-layer failure is $`1/3`$. A full tree of height $`L`$ yields $`1/(L+1)`$ error with $`2^{L+1}-1`$ bath states. The example shows why increasing energy range alone is not enough: a growing number of orthogonal slots must coexist at each higher layer. The exact frontier extends this example to every allowed dimension, including partially filled final shells; the scientific proof, rather than the example, establishes optimality.

## Fifth step: distinguish a designed bath from a fixed spin bath

At gaps one and two and $`r+r^2=1`$, the [iid spin-bath specialization](../science/iid-spin-bath.md) retains the same target and temperature but fixes the bath spectrum and count. The arbitrary-bath theorem gives a dimension logarithm of order inverse error; with $`n`$ independent spin halves the shell profile is binomial, and the critical rank deficit instead scales as inverse square root of the spin count. The bath dimension is $`2^n`$ and its logarithm now scales as inverse squared error. The companion's invariant multiplicity-space construction achieves the same leading term as longitudinal-only conservation. This is a consequence of the particular critical branching target, not a general permission to ignore noncommuting charges.

Continue with the [30-milestone map](MILESTONES.md).
