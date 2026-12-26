# R200 · What fixes the energy of a moving particle?

**Daniel John Murray · The Bounded Observer · Main physics · 26 December 2026 · Research in progress**

[Try the collision test](index.html) · [Main paper](Collision.md) · [Lean endpoint](Transfer.lean) · [Reproduce the results](Checks.md)

Put two identical particles in motion. Keep their total energy and momentum fixed, but change how they share the motion. If you receive the field record of only one member of the pair, how easily could you tell which member it came from?

The proposed condition is that, for pairs moving nearly together, changing direction leaves that ability unchanged to leading order. This asks about the information that the surrounding field carries about the two different motions. It requires more than conservation of energy and momentum.

## The main result

**In a specified class of smooth particle laws and transverse field records, this single comparison condition selects the relativistic energy law.** The mass emerges as one constant on a connected open range of momenta. In units set by the radiation and with the energy and momentum origins chosen accordingly,

$$
 E^2=m^2+|p|^2,\qquad E>0 .
$$

The argument starts with no prescribed formula for the particle energy and assumes no Lorentz transformation of particle momenta. It uses three spatial dimensions, a calibrated radiation cone, a specified form of the field response, positive curvature of the energy, motion given by its derivative, and access to the relevant comparisons. The physical reason for a universal comparison condition remains open.

[The proof](Collision.md) first converts the comparison into a local matrix equation. The equation permits a different mass at each momentum if taken point by point. The symmetry of mixed derivatives then forces a single mass. [The formal chain](Checks.md) runs from the stated limiting comparison data through the derivatives to the energy formula.

## Three ways this could have failed

| Question | What the analysis found |
|---|---|
| Could a directional bias secretly produce this result? | [Angular weights](Weight.md) shows that the local condition forces a continuous angular weight to be constant. A bounded weight can jump once across a circle and still pass. A fourth-order comparison detects that exception. |
| Could all observers agree on motion and collisions while retaining a preferred direction? | [Frame changes](Anisotropy.md) gives such a family and classifies it under global assumptions. Two extra elastic comparisons at one speed remove the freedom in that class. |
| Could a charge leave a reliable record yet fail the new condition? | [Finite test](Finite.md) proves that the R199 example can give over **21.2%** greater record contrast for one sharing of momentum at identical total energy and momentum. The two particle preparations are kinematically allowed. A physical transition connecting them has yet to be shown. |

## What nature has already been asked

[Measurements](Evidence.md) revisits three historical electron lines. Using one to calibrate a momentum scale, the relativistic formula predicts the other two electric readings within 0.29%. Under the specified assumptions the enlarged error ranges exclude the classical mixture and the particular R199 counterexample at the radiation speed. Releasing the speed calibration allows a fit. The paper also identifies a blind direction in a separate moving-ion clock comparison and proposes a reversal test.

Those measurements constrain momentum and clock rates. They do not measure the information in the two field records. [Unresolved radiation](Soft.md) investigates when real scattering events could supply a second route to the comparison geometry and to collision constraints. It specifies the different precision requirements and a failure involving unresolved mixtures.

## Where the argument stops

A reversible collision can let an apparatus read both particles. That alone does not make the information in **one** record reversibly transferable. The difference is testable in a specified model. The missing physical step is to derive the required comparison from how charges, waves and instruments actually interact, or to find a weaker condition that still excludes the alternative.

The result leaves the spectrum of species, numerical masses, the interaction law and the connection to gravity unresolved. It narrows one link between observation and matter. The proof here is conditional and has not undergone independent scientific peer review.

[Verification guide with all six programs, the 22 formal statements and their scope](Checks.md)
