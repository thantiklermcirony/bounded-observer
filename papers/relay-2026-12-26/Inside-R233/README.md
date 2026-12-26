# What does a moving observer force gravity to do?

**Daniel John Murray · The Bounded Observer · R233 · Ongoing research draft**

[Try the five-station experiment](index.html) · [Main argument](Intrinsic.md) · [Shared material](Bridge.md) · [How to reproduce](Checks.md)

Imagine taking a snapshot of space that records both its shape and how fast that shape is changing. Rearrange the motion of the material without changing its total energy or net momentum. Pressure can still change. An observer moving through the same events will see some of that pressure in their energy and momentum measurements.

**How must geometry respond so that all those snapshots remain consistent?**

## The main result

[The spatial argument](Intrinsic.md) starts with a four-dimensional Lorentzian spacetime and a fixed definition of the material stress tensor, including the apparatus. It asks for three properties.

1. Observers can describe the same events using nearby spacelike slices.
2. The local shape of each slice and its first rate of change determine the material energy and momentum passing through it by one common smooth rule. The rule may consult an arbitrarily small spatial neighborhood.
3. Six independent changes of spatial stress are possible while those geometric data stay fixed on a neighborhood. This freedom applies again on nearby slices of each alternative history.

Under the precise regularity and preparation assumptions in the draft, all the admitted histories obey

$$
 T_{ab}=aG_{ab}+b g_{ab},\qquad a\ne0 .
$$

This is the Einstein form with two constants still to be fixed. The claim is local on connected families. It does not establish the converse that every Einstein solution is possible.

**What changed from R232?** The earlier argument started with a family of Einstein histories and asked what other law could reproduce all their records. Here the derivation starts from the three properties above. Einstein histories appear later to check that the assumptions are jointly consistent. The change matters because it identifies a specific physical question behind the equations. Can there be an additional gravitational state that affects matter energy while escaping the spatial record?

The [two counterexamples](Intrinsic.md) show the price of both main assumptions. A model with a quadratic correction can put 3 or 3.5 energy units on exactly the same spatial geometry and rate. Another family makes energy and momentum readable from the geometry but lacks the freedom to change the pressure. Both evade the argument.

## Building and testing a universe with those ingredients

[One material construction](Bridge.md) combines a fluid, twelve beams of lightlike matter, a little resting dust and an already gravitating bath of messengers. Opposite beams keep momentum fixed. The dust allows total beam energy to change without changing total material energy. This gives the six pressure changes. Three separated density timings in a homogeneous sector can then calibrate the two constants and the spatial curvature **if the total source is known**. An exact counterexample shows why unseen energy matters.

The following finite tests are separate claims. They test specific alternatives to a chosen reference in a homogeneous universe. They do not verify the full spatial-readout assumption for arbitrary histories.

| Question | Finding in the model | Required input |
|---|---|---|
| [Could curved space look exactly flat?](Geometry.md) | Four sites can exchange six correct flat-square delays in a positively curved space. A fifth site and four more links give a bound on curvature even if every site can move to a different position in the rival description. | Constant curvature, common spatial lift, comoving sites and calibrated delays. |
| [Can the signals gravitate?](Light.md) | A massless population already in the source can carry labels while preserving its mean energy and momentum distribution. | Ideal degenerate labels, a continuum source and a separate counting model. |
| [Can finite observers run the comparison?](Clock.md) | The timing network and the [94-register expansion meter](Expansion.md) together limit a false pass to below 0.71% in the worked comparison. | Specified detection, bias and noise budgets, a source floor and a carrier responding to expansion. |
| [Can we drop that expansion response?](Density.md) | Eight short timing windows controlled by density alone work at any chosen positive lower cutoff with finite upper cutoff and sufficiently tight curvature and source allowances. The worked case needs 376 registers for this part. | Increasingly fine density gates, phase calibration and control energy. |

The worked joint comparison targets metric actions $`R+\beta R^2/H_*^2`$ with $1/4096\le|\beta|\le1$. The coefficient is dimensionless in the reference apparatus units. The idealized 94-register meter is only one part of the apparatus. Its ten-link timing network also uses 3,150 phase registers and 10,240 one-use flags. The stated probabilities belong to the designed detector model. They are not confidence levels for the theory.

## Where the argument stops

The general proof uses smooth spatial data and repeatable preparation freedoms. A finite observer cannot simply be granted access to every derivative because a proof uses that assumption. [The formal scope](Checks.md) separates the 20 Lean declarations from the remaining analytical arguments and synthetic checks. These results await outside review and physical tests.

The next central problem is to decide whether independent requirements on finite experiments imply the geometric readout of material flux, or whether a stable additional gravitational state survives them. A resolution must also explain how the relevant matter can be prepared. The current work leaves particle selection, universal quantum dynamics, the origin of life and subjective experience open.
