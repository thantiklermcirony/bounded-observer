[All studies](../../../ORDER.md) · [Original source](../../../collection/Rescue-Window/Commands/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Where a bounded observer should see hyperbolic geometry

**Research extension · 21 December 2026 · Local working edition**  
[Particle and exchange study](../Exchange/README.md) · [Interactive comparison](../../../collection/Rescue-Window/Commands/index.html) · [Average readout cost](Average.md) · [Undoing a filter](Undo.md) · [Measurement and geometry](Filters.md) · [Branching memory](History.md) · [Ion data](Ion.md) · [Parent timing study](../README.md)

## In plain language

One reading can be bounded between two endpoints even if the number of repeatable changes needed to reach an endpoint is infinite. For one dial that gives a long scale. A single line has no measurable sectional curvature. **The revealing test is what happens when we have a second direction.** Make a move, turn, make another move, close the path and see whether a reference frame comes back turned. Or measure which standing wave appears first. Or check how many equally separated alternatives fit at a fixed radius.

A new result in this folder connects two proposals the [capstone](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/capstone/Bounded_Composition_and_Its_Horizons_v2.1.md#L632) kept separate. A specific quantum measurement process creates a branching history inside its own hyperbolic state geometry. The uncertainty of an individual measurement still matters. Two histories can remain **exactly the same distance apart on that map** while becoming exponentially harder to distinguish from the final record alone. [Derivation and limits](History.md)

The [average reading bound](Average.md) removes the sibling and tree assumptions. Even the best choice of labels with a fixed minimum separation in the likelihood metric has an extra cost compared with labels whose separation may shrink. The [reversal experiment](Undo.md) asks whether the surviving contrast of one old bit can be predicted by counting how often a physical filter can be undone.

## What can be checked now

| Domain | Observable and result | What was tested |
|---|---|---|
| Relativistic clocks | The opposite Doppler factors multiply to one after normalization. I get a square-root residual of **1.474 ± 2.300 parts per billion** from four published frequencies. | An actual boost and clock check, shared with special relativity. One line of motion cannot establish the curvature of all velocity space. |
| Circuit propagation | The second circular mode comes **sixth**, versus fourth for a flat disk. I reproduced both rankings from the indicated radius and boundary condition. | Published observation in a deliberately hyperbolic circuit. The circuit layout implements the geometry. |
| Two-level records | Under the conditions in [Filters](Filters.md), one sharp intervening measurement predicts the order dependence of two partial filters. For strengths 0.6 and 0.8 with zero residual, the two outputs are **(0.36, 0.80)** and **(0.60, 0.64)**. | Conditional prediction. The historical ion runs test only some of the component operations. |
| Branching histories | Every fixed-scale separated binary tree in the specified qubit metric contains a sibling pair needing at least order $4^n$ copies in the disk, or $2^n$ in the ball, at fixed readout error. | Analytic result with an explicit instrument and partial Lean checks. The restriction to copies of a single final qubit is crucial. |
| Biological representation | Published work reports fits of hyperbolic models to hippocampal activity and environmental odor relationships. | Inference about representation and similarity. The tests below would probe mechanisms independently. |
| Cosmic space | DESI DR2 with CMB in the curved cosmological-constant model gives $\Omega_K=+0.0023\pm0.0011$. The collaboration reports no significant preference for nonflat space. | A different curvature parameter. The internal qubit geometry gives no prediction for its sign or size by itself. |

## What the equations say

**Velocity.** With $\beta=v/c=\tanh\eta$, the time factor is $\gamma=\cosh\eta$ and the opposite one-way Doppler factors are $e^{\pm\eta}$. For two velocities the relative rapidity satisfies

$$\cosh d=\gamma_1\gamma_2(1-\boldsymbol\beta_1\cdot\boldsymbol\beta_2).$$

Perpendicular boosts therefore obey a hyperbolic right-triangle law. A rotation after a noncollinear loop is a stronger geometric test than collinear time dilation. The values in [geometry-results.txt](../../../collection/Rescue-Window/Commands/geometry-results.txt) use Table I of [Botermann et al.](https://arxiv.org/pdf/1409.7951#page=4). Their observable is $\sqrt{\nu_a\nu_p/(\nu_1\nu_2)}-1$ at nominal $\beta=0.338$. The four tabulated uncertainties propagated independently give the stated rounding. A no-time-dilation calculation with the same longitudinal Doppler kinematics would miss by about 6.25%. This does not distinguish the observer proposal from established relativity.

**Waves.** In a plane of curvature $-1$, circles have circumference $2\pi\sinh R$ and area $2\pi(\cosh R-1)$. More perimeter is available for angular modes. At the disk radius $\rho=0.94$ of the [85-site experiment by Lenggenhager et al.](https://arxiv.org/pdf/2109.01148#page=3), the geodesic radius in these units is $`R=2\mathrm{artanh}\,\rho=3.47610`$. The researchers observed four intervening resonances before the second circular mode. The [published study](https://www.nature.com/articles/s41467-022-32042-4) also reports propagation along the effective geodesics.

I computed the continuum spectrum with a Dirichlet edge independently. For angular index $m\ge0$ write the radial wave as $r^m\sum a_j r^{2j}$ in the Poincaré disk. The radial equation yields $a_0=1$ and

$$a_{j+1}=\frac{-\lambda}{(j+1)(j+1+m)}\sum_{k=0}^j(j+1-k)a_k.$$

The boundary sum must vanish. For a unit flat disk the Bessel series has $a_{j+1}=-\lambda a_j/[4(j+1)(j+1+m)]$. Counting equal clockwise and anticlockwise modes once, the flat ranking begins $0,1,2,0,3,4$. The hyperbolic one begins $0,1,2,3,4,0$. A second check uses the radial raising recurrence in [drum.py](../../../collection/Rescue-Window/Commands/drum.py). At a zero of the radial mode normalize the first raised mode to one. Then $P_0=0$, $P_1=1$, $P_{m+1}=-2m\coth(R)P_m-(\lambda+m(m-1))P_{m-1}$. This follows by differentiating the radial equation and applying $\partial_R-m\coth R$ at each step. At the second circular zero each nonzero angular sector has at most one earlier eigenvalue by radial comparison.

**A further prediction.** The first $|m|=3$ and $|m|=4$ modes pass the second circular mode at Poincaré radii approximately **0.80820 and 0.93176** respectively. Comparing devices on both sides gives a more selective test than one ranking. These are numerical continuum calculations with known published targets. A finite graph requires its own discretization analysis, and our calculation did not reprocess the raw laboratory traces. [Numerical output](../../../collection/Rescue-Window/Commands/drum.txt)

**Internal records.** The [filter derivation](Filters.md) identifies what has to be supplied to obtain the Lorentz interval and a hyperbolic ruler. The cancellation of a cross term can itself be tested by inserting a question and forgetting the result. This gives a conditional route to the interval used in the gravity library, while the physical mapping of that interval to rods and clocks remains open. In the [ion archive](Ion.md), the earliest run has detectable residuals, and the ideal law fails at long times. There is no completed two-filter test in these files.

**Neural and sensory data.** [Zhang et al.](https://www.nature.com/articles/s41593-022-01212-4) infer a three-dimensional hyperbolic representation of rat hippocampal activity and logarithmic expansion with experience. [Zhou et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6114987/) compare geometries of natural odor mixtures and human descriptors. [Wu et al.](https://arxiv.org/abs/2606.10238) study a theoretical link with neural coding and associative memory. Their resources and metrics differ from this qubit example. Earlier work on [representation precision](https://proceedings.mlr.press/v80/sala18a.html) already established important costs of hyperbolic embeddings.

For archived data a stronger comparison would hold out sessions, fit flat, spherical, hyperbolic, tree and variable-curvature alternatives at matched dimension and model complexity, and predict held-out correlations and decoding errors. Test the radius separately from how many examples are sampled. A larger fitted map at later times alone is weak evidence because any method can reveal rarer states with more observations. For the memory hypothesis, compare retrieval of remote and recent differences at matched present-state separation. The numerical qubit exponents cannot be transferred directly to brains or language models.

**Cosmology.** A spatial slice of constant negative curvature and radius $R_K$ would have transverse comoving distance $D_M=R_K\sinh(\chi/R_K)$ at radial comoving distance $\chi$. Curvature of velocity space already exists in ordinary Minkowski spacetime with flat spatial slices. The [DESI DR2 analysis, Table V and equation 6](https://arxiv.org/pdf/2503.14738) gives the model-dependent value above. If its central value and $H_0=68.50$ km/s/Mpc were taken literally, $R_K=c/(H_0\sqrt{\Omega_K})$ would be about 91 Gpc. At $\chi=14$ Gpc the excess in transverse distance would be about 0.39%. This is an illustration conditional on the fit, not a detection or a derived constant. A physical prediction requires the dynamics and initial conditions that determine the spatial curvature.

## Two places to tighten the project language

* The [geometry guide](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/docs/5-geometry.md) compresses Proposition 8. The full proposition assumes smoothness, symmetry under orthogonal changes, the axial law, inverses and distance-preserving reassociation defects. One instance of order dependence alone is insufficient. Noncommutativity and nonassociativity are different. The present route replaces the round-ball starting point by sharp questions, an intervening measurement and a declared likelihood comparison, within a complex matrix model.
* Forward-only positive maps need not converge to one ray. On positive triples $(x,y,z)\mapsto(y,x,(x+y+z)/3)$ is positive and not onto. For $(1,2,1.5)$ it alternates between two rays. A strict contraction conclusion requires additional hypotheses such as finite projective diameter. A positive result on one representation cannot be exported to every bounded system.

## Reproduction

The five Lean files are local additions. With the parent [Lean environment](../REPLAY.md), compile Delayed, Questions, FilterGeometry, Tree and ReadBudget in that order, emitting the corresponding .olean files in the same search directory as SharedRecord. Use the parent's strict warning setting. Their individual logs list 29 axiom checks. The program files use Python 3.10 or later without any third-party dependencies. Run geometry_check.py, drum.py, tree_check.py and read_check.py with assertions enabled. The [ion instructions](Ion.md) cover the external data. No new experiment was run. No source data or paper is attributed to a model evaluation.
