# Can the same observer measure all three?

**20 December 2026 · Research map · [Papers and checks](README.md)**

Can one dynamics tell an observer **where a signal travelled, what the boundary retained and how much the clock advanced**? A useful test would predict the third from the other two using the same preparation, time budget and instrument.

## The first disagreement is exact

Take a pulse and a layer one link wide around every place it has visited. In the [square model](18-boundary/Square.md), one can assign each entire site in this layer to the inside or the outside. Alternatively one can rearrange the quantum information in the layer before making the division.

| Time in ticks | Best whole sites, bits | All purifications, bits | Minimum reach for any saving, links |
| ---: | ---: | ---: | ---: |
| 3 | 12 | 11 | 1 |
| 7 | 28 | 26 | 2 |
| 15 | 60 | 57 | 4 |
| 31 | 124 | 120 | 8 |

**[D]** At time $t=2^j-1$, $j\ge 2$, the first cost is $4t$, the second $4t-(j-1)$. A strip circuit of depth $d$ and gate diameter at most $R$ cannot improve the first cost if $dR<(t+1)/4$. The bound assumes pure product ancillas and retention of every output. Meeting the bound need not suffice. See [unrestricted optimization](18-boundary/Room.md) and [finite speed](18-boundary/Locality.md). The state carrying the entropy is supplied separately from the pulse.

**[F]** [Local probabilities alone](CORRECTION.md) leave signs free. With the same probabilities for all complete link configurations one state has zero entropy across the cut and another has arbitrarily many entangled bits. The proposed repair checks amplitudes inside each occupied sector. This qualifies Theorems 1 and 2 of *The area rule with echoes* wherever only premise L is given. It leaves stronger hypotheses and the original computations with positive amplitudes intact.

**[F]** [A smooth isolated evolution](18-boundary/Clock.md) can have a minimum with two different one-sided rates. In a second evolution, every measurement confined to the inside stays unchanged while the optimized cost moves. Either result defeats an unrestricted identification of the minimum with a smooth inside clock. A proposal restricted to a specified vacuum and state variations needs a separate test.

## A comparison that changed the question

A parallel working calculation used a finite free scalar chain, distance 20 and strip width 8. A candidate Gaussian division was held fixed for the first variation. Each column is a ratio of sums on the same twelve mass nodes. “Sharp” denotes the derivative of the sharp-cut entropy. “Weighted energy” uses a distance-weighted sum of local energy changes.

| Sites | Candidate / sharp | Weighted energy / sharp | Candidate / weighted energy |
| ---: | ---: | ---: | ---: |
| 320 | 0.96979 | 1.08410 | 0.89456 |
| 1,280 | 0.9742 | 1.0126 | 0.9621 |

The table records two **provisional draft observations**. Eleven of twelve searches in the finite-difference comparison at 320 sites reported success. The [independent 320-site calculation](clocks/Strip.md) included here uses analytic derivatives and reproduces all three ratios to within 0.00002. The longer row is reported from the parallel draft and lies outside the replay. No search certifies a global minimum.

**[D] An operational limit.** For the [twelve fitted divisions](clocks/Table.md), a device acting on neighbouring sites in the specified grid needs at least nine layers. Finishing in nine would require a gate with gain above 41 in the chosen units. [A concrete construction](clocks/Build.md) takes 2,170 layers with local auxiliary oscillators and unrestricted gain. This is a bound on a particular choice of modes. A different division might deliver almost the same entropy more cheaply.

For a differentiable normalized finite state on fixed support, differentiating $-\mathrm{Tr}(\rho\log\rho)$ gives $`\mathrm{Tr}(\delta\rho\,[-\log\rho])`$. Equality with this state-defined generator follows from normalization. A separately chosen distance weighting must be justified for the actual walls, modes and matter. Removing long waves changes the experiment. Neither comparison implies that geometry responds to energy.

**[D] A calculation beyond the finite rows.** For this scalar model the [wall-limit argument](clocks/Limit.md) controls the sum over modes down to zero mass with the specified integration weight. The sharp cut and the distance weighting retain a small difference on a lattice. The limiting weighted-to-sharp ratio for the stated Gaussian is approximately 1.00006936. The [single-site calculation](clocks/Distance.md) predicts that tripling a sufficiently large distance divides the leading excess by nine at a fixed mass cutoff. Neither result sets the response across an optimized strip. That is the next quantity to bound.

## The next test can lose

1. **Choose the allowed operations before computing the optimum.** Specify the signal speed, retained outputs, ancillary states and the clock time available for a gate. Derive the state and propagation from one evolution. A supplied square grid already fixes a geometry. Counting on it cannot establish that physical space has that geometry.
2. **Apply both signs of one perturbation.** Report the frozen and reoptimized response, the two one-sided derivatives, direct energy readings and error bounds. Reject a proposed linear clock if the slopes disagree beyond the bound. Test translation, motion and a change of wall distance separately.
3. **[H] Change the radius without changing the source.** The [two-radius test](18-boundary/Radii.md) assumes a common linear source, registered positions, calibrated detector response and the same normalized quadratic radial weight at both sizes. Smoothing each measured map with the other radius should give equal maps. A residual beyond the predeclared joint error rejects this combination. No measurable common signal leaves the comparison unresolved. Two synthetic profiles agree on central height, rim slope, total weight and second moment yet at dimensionless frequency 5.8 they predict **opposite signs**. That frequency was chosen for separation.
4. **Measure the source independently.** The preceding comparison cancels a shared error in the source as well. [Recoil](13-recoil/README.md), [moving references](14-target/README.md), [collisions](15-collision/README.md), [energy](16-energy/README.md) and [two weak transfers](17-signals/README.md) expose which assumptions enter a choice of local stress. Recover its conservation, coupling and geometric response in the same construction. Show what bounds the neglected terms before using the result at a finite resolution.

## What the other subjects contribute

* [Records](10-record/README.md), [timing](11-ninth/README.md) and [interacting packets](12-answer/README.md) give operational questions about recovery and response. Their choices of clocks and dynamics differ. An explicit equivalence or a common model is still required.
* [Memory](04-matter/README.md), [readout](05-reader/README.md), [motion](06-motion/README.md), [collective records](07-three/README.md) and [planetary forcing](08-planet/README.md) ask whether an earlier trace can be necessary under a stated persistence criterion. To connect to life, identify a carrier, change the trace without changing current inputs, and test loss and rescue against a resource-matched alternative. Necessity for an already supplied carrier leaves its spontaneous origin open.
* In [the emotion study](02-emotion/README.md), 31 of 40 eligible people reported higher average ratings for escaping a loss than missing a gain at equal payout. In [the sleep study](03-tide/README.md) phase scrambling reproduced a 10-of-11 sign count. Agreement can survive removal of the proposed mechanism. Neither outcome identifies subjective experience with a mathematical record.
* [The sky study](01-sky/README.md) missed its evidence threshold. [The measurement study](09-measure/README.md) retains a failed mixing comparison. Any cosmic extrapolation must first specify a ruler and calibration independent of the quantity being inferred. Even convergence of an information count can leave its entropy or response divergent, as [the species example](18-boundary/Threshold.md) illustrates.

**Release status.** The [statement index](PROOFS.md) records what the compiler reports cover. The written derivations marked [D] await review. The scoped failures marked [F] are retained. The physical test marked [H] is open. A complete account still needs common dynamics, matter content, a controlled large-scale limit and quantitative comparisons with independent measurements.
