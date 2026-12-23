# Which clock can a distant experiment trust?

**Bounded Observer · Daniel John Murray · R56 · 23 December 2026 · Working research**  
[Try two separated regions](Selection/index.html) · [Derive the rate law](Selection/README.md) · [Follow a stored bit](Branch.md) · [Check the proofs](Checks.md)

Suppose Alice changes a setting and Bob, too far away for a signal to arrive, sees his clock respond immediately. An explanation based on a single average can make exactly that mistake. The question here is what the average has to leave out, and how the missing information constrains the dynamics.

## What an observer can rule out

**Three weighted readings on one spatial slice can exclude a flat geometry within a finite region.** The [curvature test](Shear/Local.md) combines local expansion, shear and a spatial pattern. A score above one implies negative spatial Ricci curvature along some direction somewhere in the patch under the stated momentum constraint. A constructed hyperbolic example scores 2.9794 and still passes with 25% uncertainty in each of the three integrals and the stated small residual. The calculation needs simultaneous spatial data and a metric. We have no observational detection.

**Even an entire volume history can miss a physical difference.** In [an exact dust spacetime](Shear/README.md), expansion varies while the change in shape cancels the variance term. [Change the dust profile](Shear/index.html) and see what happens to the estimate. The reference example gives a squared rate 6.25% too low if shear is omitted. This is a counterexample to extending the material compensation below to a general theory of gravity.

## What averaging assumes

**Which reading should one representative clock preserve?** [Compare two different ways to average clocks](Selection/Pooling.md). With phase slope calibrated to the inverse expansion rate, if a single homogeneous replacement must keep both the additive phase and the instantaneous volume growth of any mixture, its squared expansion rate must depend linearly on density up to a constant. Demand that it keep phase and elapsed time per unit expansion instead, and an exponential rate law results. If the rates vary, one representative clock cannot keep both time comparisons. In an equal mixture of rates one and two, even its best compromise has an error of at least 5.72% in one of them.

**A local response law can determine how a whole space expands.** Under a specific scaling assumption on the instantaneous response to spatial variation, the requirement that separated tests be independent forces
$$
 h(E)^2=h(0)^2+\kappa E .
$$
Here $h$ is an expansion rate, $E$ a homogeneous change in energy density, and $\kappa$ a coupling the argument leaves free. The inference works across backgrounds. It starts with weighted regions, without assuming their shapes or dimension. The [proof and countermodel](Selection/README.md) isolate the assumption doing the work. Other laws pass if the local response changes with background. The earlier gravity calculation provides one coefficient under Einstein–fluid assumptions. It is not an independent measurement of that coefficient.

**There is a trap one order higher.** An expansion rule with the usual quadratic compensation still lets the remote setting matter at third order. In the [two-region example](Selection/index.html), the false response is about −0.080891 with the mean alone and +0.041095 with the quadratic repair. The exact compensation reduces it to zero. The missing number is the variance of local rate factors. The result is unique for the stated class of instantaneous material contacts. A full interacting law also has waves, stresses and constraints.

## Can the same world contain a clock, a wave and the thing that reads it?

The [main calculation](Branch.md) puts the wave, carriers, memory, controls and a recoiling support in one reduced quantum constraint. Its time variable is expansion. Each input can be launched with zero total momentum, with the support compensating even for momentum fluctuations. In the specified family the probability of storing either sign exceeds **99.95256%**. The [proof](Bounds.md) also shows convergence of that one probability to the ideal wave calculation as the scales and spectral cutoffs grow together.

| What could spoil this conclusion? | What was checked |
|---|---|
| Opposite moving bodies have the right average momentum but still fluctuate | [Carrier overlaps, momentum and tails](Spread/README.md) |
| The wave itself pushes the device | [Wave momentum, including the cross term](Field/README.md) |
| Taking a root of the entire quantum energy changes the detector's phase | [Shifted spectral bound and complete budget](Bounds.md) |
| A prescribed operation can hide work or rely on a perfect timer | [Separate autonomous clock experiment](Time/README.md) |

In the last experiment a positive-energy clock advances through a fixed program and carries away work. The final reading gives both a correct bit and a large clock momentum with probability over 99.9524%. Its geometry and stationary ports are prescribed. Its clock is **not** the gravitating clock of the main calculation. A naive coupling fails to follow the intended intermediate state. That failure does not imply that every final reading is wrong.

## What is still missing?

The result uses a chosen interaction and an extreme sequence of scales. At fixed Newton constant the first physical box is $10^{22}$ times larger than [the baseline](Base/README.md). The controllers are programmed, the supporting body has a global degree of freedom, and the spectral projections are nonlocal. The signed Dirac guide retains negative energies within a finite band. The translation constraint has been dealt with globally. Local conservation of the apparatus stress and the full local gravitational constraints remain open. Neither the proof nor its numerical examples establishes the law of our universe.

The next discriminating question is whether the spatial susceptibility follows from a microscopic dynamics independently of an assumed gravitational law. Its variation across backgrounds would distinguish candidates that agree at one density. At the same time a claim of complete causality requires testing the mixed field and matter terms beyond the pure contact.

[Reproduce the nine calculations and 51 new Lean statements](Checks.md) · [Baseline with 48 earlier statements](Base/Checks.md)
