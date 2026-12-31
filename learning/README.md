# Learning route

The question is not whether a thermodynamically permitted population transformation exists in a limiting model, but how large a finite Gibbs bath must be to realize **one specified quantum channel** accurately for every input.

Begin with the single [educational anchor and bridge](ANCHOR_BRIDGE.md). It relates the Perspective by Majidy et al. on noncommuting conserved charges to the finite-dimensional, channel-level problem studied here. Then follow the [30-milestone map](MILESTONES.md) from thermodynamic preliminaries through the shell converse, branching construction, dimension law and its comparison with a fixed spin reservoir.

For a direct scientific route:

- [Physical model and target](../science/model.md)
- [Shell counting and forest converse](../science/forest-converse.md)
- [Constructive word-bath implementation](../science/construction.md)
- [Dimension scaling and criticality](../science/resource-law.md)
- [Exact equal-gap frontier](../science/equal-gap-frontier.md)
- [Fixed independent spin-bath comparison](../science/iid-spin-bath.md)

The anchor teaches the general framework. The finite-bath bounds and constructive proofs are supplied by the scientific account, not by the review.

## Approaching the critical temperature during cooling

Take a depth-limited tree before trimming unlikely words. Increase the inverse temperature just enough to lose one unit of excitation weight per inverse accuracy. Which layer first meets the error target? The geometric mass changes the answer from one to about 0.693 in scaled depth.

[Work through the argument](../science/critical-window.md) · [Check a finite case](../verification/check_critical_window.py)

## How to divide a bath among different gaps

Draw the count lattice for two species. Why are states of equal total excitation number no longer interchangeable? Vary the allocation and compare the two directional variances.

[Starting result](../science/model.md) · [Solution](../science/resonant-species.md) · [Finite example](../verification/check_resonant_species.py)
