# Which laws can an observer inside the universe tell apart?

**The Bounded Observer · Daniel John Murray · R232 · Research draft for review**

[Interactive clock](index.html) · [Four readings](Four.md) · [Counterexample](Limits.md) · [One gas](Kinetic.md) · [Reproduce](Checks.md)

Imagine a clock made of the very matter that shapes an expanding universe. The clock runs while the matter thins out. Could a different law of gravity, together with some invisible material, make its readings come out exactly the same?

**Sometimes yes, even with a perfect clock.** We construct two model universes, one flat and one slightly curved. Both have exactly the same expansion at every density in a long interval. The second has a different gravitational law and an additional positive-energy scalar field. Every clock of our chosen design agrees. Send light across the interval and the inferred transverse distances differ by about **0.109%**. That value is calculated for this pair of models.

**Sometimes even four approximate readings suffice.** For a specified range of larger corrections to gravity, the competing equation forces one of two curves to bend in the wrong direction. Neither adjusting the starting conditions nor adding nonnegative unseen energy can fix it. One reading has to depart from the reference by more than **3.125%**. The two results are compatible because they apply to different parameter ranges.

## Read the argument in order

1. [The four-window theorem](Four.md) derives a comparison that holds over a whole interval. It takes a homogeneous expanding material, Einstein gravity as a reference, and the metric action $`R+\beta R^2/H_*^2`$ as the competitor. The separation holds for $1/40\le|\beta|\le1$, dimensionless spatial curvature $|K|\le1/256$ and a stated lower bound on the energy. These intervals are sufficient ranges for this proof. No experimental constraints are inferred.
2. [The finite quantum readout](Readout.md) gives a clock with 75 two-level registers. A field-equation bound prevents a slow crossing from wrapping every phase back to agreement. In the ideal product-state model a trial in that range passes with probability at most **1/256**. This is a conditional error bound for one protocol. It gives no probability that Einstein gravity or the wider programme is true.
3. [Where the clocks fail](Limits.md) constructs the exact small-coupling counterexample and the transverse light measurement. With independent calibration, a further result uses two timing averages and two signed expansion averages to bound even arbitrarily small coefficients. It identifies precisely what additional information is needed for that test.

## How the general theory changes

R231 used a family of ideal recording histories with several kinds of matter. R232 asks which of those assumptions we can remove. The following arguments use different experimental models. Their results cannot be combined by silently transferring assumptions from one apparatus to another.

| Question | Conditional finding | Price paid |
|---|---|---|
| [Can one type of invisible matter suffice?](Kinetic.md) | One smooth gas of freely falling massive particles, plus the earlier recorder, realizes all finite metric derivatives over an explicit open set. A competing smooth local metric law that reproduces **all** those records must equal Einstein's equation there if its hidden source is conserved and positive semidefinite. Forward inclusion alone fixes the normalization. | The record is an ideal history, the gas has an open range of velocities, and spatial derivatives can grow without a common bound. Some anisotropic stresses are excluded. |
| [Can a quantum field erase the distinction?](Quantum.md) | Changing the state of free quantum light leaves a common trace anomaly. In a fixed semiclassical prescription and with nonnegative-trace extra matter, two fixed spatial frequencies and a family of recorder preparations exclude a calibrated nonlinear addition $f(R)$ near zero. | Requires exact histories, a chosen reference coupling and common renormalization. It leaves other quantum sectors and curvature terms open. |
| [What does a wave cost to read?](Budget.md) | In one two-occupation model, the smallest resolvable separation between two known nearby amplitudes scales as $V^{-2/3}$ with a specially prepared Gaussian state. The fixed-width comparison gives $V^{-1/2}$. | One prescribed cell, duration and pair of alternatives. This is a different experiment from the 75-tag clock. |

## What follows for the programme

The strongest general conclusion concerns **identifying a reference law given a family of possible records**. That is a different mathematical task from deriving the existence of this reference family, its matter content and its dynamics from bounded observation. The finite test reaches only one class of rival laws. All calculations here are theoretical or synthetic. No real survey data have been fitted.

The next test should require a physical observer to calibrate distance and expansion using a finite material apparatus whose stress is included. The counterexample supplies two precise control cases that such an apparatus must distinguish. Matter selection, quantum gravity, cosmological initial data and subjective experience remain open in the larger programme.

[Verification and formal scope](Checks.md) · [Lean source](Record.lean) · [Dependency report](Record-log.txt) · [Manifest](SHA256SUMS.txt)
