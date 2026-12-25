# Which echo came back?

**Daniel John Murray · Bounded Observer R144 · 25 December 2026 · Research in progress**

[Interactive model](index.html) · [Spin derivation](Echo/README.md) · [What the background changes](Background/README.md) · [Reproduce](Checks.md)

How long must a laboratory wait to learn the setting of a distant switch? Two experiments give different answers even when the number of links and the bound on each interaction agree.

| Allowed preparation and dynamics | Best leading round-trip time | What makes the readout possible |
|---|---:|---|
| [R143](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/relay-2026-12-25/Inside-R143), a single excitation with a norm limit on each transfer block | $d/J$ | Four paths and calibrated terminal energies |
| [R144](Echo/README.md), a local density perturbation on a maximally mixed background with a subexponential norm budget | $d/(2J)$ | A reflected pattern of spin correlations reverses sign when the end moves one step |

Here $d$ counts layers, $J$ is the interaction limit in each model and $\hbar=1$. The written proofs bound the difference of unconditional probabilities before the stated scale and give families approaching reliable readout at that scale for increasing distances. They assume prepared inputs and available readouts. A comparison of real apparatus would also have to price calibration, timing, noise, preparation and decoding.

At 1,024 links the spin calculation gives more than **99.74%** correct for either switch setting at $JT=576.75$. The analytic estimate guarantees more than 98.33% for either at that time. The [21 sampled times](Echo/check.txt) near it include lower values. A clock matters.

## A second source of ambiguity

If something was already near the switch it can bring news back sooner. In a [separate exchange model](Background/README.md), the first nonzero power in a local probability difference moves from $d+1$ to $2d+1$ as the initial excitation moves from the switch to the laboratory. The distance and the pair of Hamiltonians stay fixed. A bound for general correlated states separates a contribution from an evolving background and a contribution that needs a round trip. Merely checking the background at the starting instant can miss the first contribution.

**What this changes.** Inferring a physical ruler from a return time requires specifying what propagates, how it was prepared and what was already present. The next question is which preparations and clocks a single interacting medium can support. The sharp spin time has not been established for arbitrary correlated backgrounds. No universal signal speed, biological effect or physical law of our universe follows from these models.

[Six Lean statements and their limits](Checks.md) · [Source and related work](Echo/README.md)
