# One clock, two probes and the original bounded law

**R76 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research**

[Interactive experiment](Demo/index.html) · [Test protocol](Test.md) · [Reproduction](Checks.md) · [R75](../R75/README.md)

The [previous detector](../R75/Test.md) was blind to a proposed phase response because it read two sites where the relevant motion had already stopped. We attached a probe to the transition itself, then asked what would happen if a second identical probe joined it.

**If the first probe flips on one fifth of completed trials, the two-probe x and z correlations must agree** under the proposed shared coupling. The gain of the detector and exact time of the query cancel in this comparison. With other flip rates we obtain the same bounded addition law used at the foundation of the programme. An ordinary quantum mechanism can also produce this relation. R76 gives a concrete test of the phase dependence and a precise limit on interpreting it.

## Try it

1. Open the [offline experiment](Demo/index.html) at the default 20%. The two readings are both 0.500 in the ideal calculation. Leave the flip rate fixed and change the query time. The two bars stay equal.
2. Switch to the bare linear coupling. The equality survives but the timing curve changes. Choose phase rotation only. The paired contrast now disagrees with the forecast.
3. Return to feedback and randomize the probe signs independently. Readiness stays fixed. The x correlation vanishes. This control deliberately removes the shared reference required by the forecast.

## What connects to what?

| Chapter | Main result | Assumption or boundary |
|---|---|---|
| [Bounded addition](Bridge/README.md) | A fourfold change of odds gives an additive shift of $-\log 2$. The proof imports the earlier composition theorem. | The active amplitudes have a common gain and a specified dependence on strength. |
| [Moving meter](Meter/README.md) | Solving for the energy of the coupled clock transition fixes both its spin rotation and its reduced magnitude. | The probe is assumed to sense its own contribution to the transition. |
| [Paired probes](Pair/README.md) | Under matched queries, twice the joint probability of completion and the chosen Bell projection equals the unprobed completion probability. | A coherent canceling sector must be preserved. A direct parity interaction can mimic the entire law. |
| [Linear relay](Relay/README.md) | Two temporary states reproduce the phase exactly and approximate the timing with a rigorous error. | Uses a slow, prepared clock and imposes no gravitational interpretation. |
| [Reflecting contact](Contact/README.md) | Lossless transmission with a specified transparent channel gives the same active factor by summing reflected paths. | Stationary scattering has different premises from clock evolution. |
| [Selecting the gain](Selection/README.md) | Reversibility on the full range of binary tests after two passes forces unit gain in magnitude. | Requires the same memoryless rule. A stored sign can hide the one-pass response. |
| [Direction reference](Symmetry/README.md) | In a local reference extension 34 signs must agree. Perfect unbiased alignment from product inputs takes exactly 17 nearest-neighbor preparation layers. | Conserved sign sectors, a specified symmetry and restricted gates are extra premises. |
| [Histories](Flat/README.md) | Reversible tags with consistent independent operations retain no route information on the entire cut graph. | A modified interaction can violate independence. The fourth spectral moment detects this change. |

## How far the result reaches

The [single-probe design](Meter/README.md) leaves the old field reader intact on completion, while allowing the meter to change the probability of finishing. In a calibrated two-probe run we predict between 90.996% and 91.68% readiness at the specified time and a conditional Bell fidelity above 0.5453. These are consequences of a finite quantum model. The controller is slower than R75 and the rates must be held fixed when comparing probes. The displayed curves use the ideal clock. The paper separately bounds the small momentum tilt.

The new measurements select among some proposed mechanisms. At the level of input and output data, any two mechanisms implementing the same generator and observables have identical predictions. The linear relay also shows how the same phase can arise from fewer direct interactions. Establishing the source law requires an independent connection between the price of a transition and a physical scale measurement.

The original bounded law is used here as an exact composition of **measured contrasts**. This does not identify the curvature of physical space. Quantum mechanics, the circuit geometry, coupling and preparation remain inputs. The derivation of a single universal dynamics, observed matter and constants, cosmological history and the origin and experience of observers remain open. No experimental findings are claimed.

---

[Reading order](../README.md) · [Run the original checks](../CHECKS.md) · [Complete replay archive](../../Bounded-Observer-R77.zip)

This reading copy has short links. The replay archive preserves the nested paths and original checksums.
