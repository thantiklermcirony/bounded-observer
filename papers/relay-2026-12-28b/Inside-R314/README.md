# Which end of the signal sets the clock?

**Daniel John Murray · The Bounded Observer · R314 · 28 December 2026 · Working study for review**

[Construct the carrier](Carrier.md) · [Check the full diagonal response](Metric.md) · [Two short tests](Null.md) · [Independent rulers](Rods.md) · [Reproduce](Checks.md)

A proposed clock rule gave the right ratio between two gravitational readings. We wanted to find out whether a local transfer could actually produce those clock weights and whether they kept working beyond the original two tests.

**A reversible exchange can produce the weights. The proposed field coupling fails.** The calculation explains which extra physical choice fixes the average, how to test that choice, and why changing the clock average cannot by itself cure the gravitational response.

## A transfer with two possible answers

Take three switches that determine how a record moves. A passage requiring all three switches is controlled either by the settings where the signal arrives or by the settings where it leaves. Both laws are reversible. They agree when the surroundings are uniform. At a boundary they select different stationary states and different readings.

| In the same three-site example | Arrival controls the passage | Departure controls the passage |
| --- | ---: | ---: |
| Probability of crossing from site one to two with blank flags | 1/8 | 1/4 |
| Relative weights of sites one, two and three | 4, 2, 1 | 1, 2, 4 |
| Resulting clock reading | 11/14 | 5/8 |

[The construction](Carrier.md) uses the same local controls for signal propagation and the exchange. In the arrival version the weights are proportional to inverse volume in the supplied diagonal geometry. The energy calculation identifies a first derivative. Common calibration, the acceptance rule, preparation, boundary wiring and geometry remain premises. A change of coordinates cannot turn one predicted crossing probability into the other.

## Testing the coupling before adjusting it

Use the arrival weights to set the lapse in the fixed-link light calculation, with arithmetic mean lengths along each direction. This transfer of a clock rule to an electromagnetic Hamiltonian is itself a hypothesis. [The calculation](Metric.md) holds the coupling fixed and checks the full quadratic response to a diagonal metric varying along one axis.

| Coefficient in lattice units | Model, approximately | Required by the original fit |
| --- | ---: | ---: |
| Clock only | 0 | 0 |
| Clock and uniform squeeze | 0.5969 | 0.5969 |
| Uniform squeeze squared | −0.2985 | −0.2985 |
| Clock and longitudinal squeeze | **0.1571** | 0 |
| Longitudinal squeeze squared | **−0.1544** | 0 |
| Shear squared | **−0.1438** | +0.2985 |

The longitudinal change is a relabelling in the comparison geometry. Shear changes the shape. The model pays for a relabelling and gives the wrong sign for the shape change. These discrepancies survive the long-wavelength limit.

## Why the failure is informative

1. [The clock and shape test](Null.md) eliminates the excited-state sum without computing it. If local rescaling creates no first-order excitation and links and faces process the same vertex data in the stated symmetric way, one entire mixed response must vanish. The Einstein target is twice the fitted coefficient. The four component readings cannot all be accurate to better than one quarter of the coefficient's magnitude in the specified Hessian convention.
2. [The separate-rulers test](Rods.md) holds all clocks fixed. Even if links and faces have different clock rules, the response to changing two distinct lengths together must exceed a positive lower bound in the stated model. A coordinate change requires zero. Changing how each axis separately averages its own length cannot remove it.

These restrictions leave room for couplings that depend on the shape of a cell across directions, a change in the modes retained, or other physical sectors that contribute to the total response. They supply concrete tests for those proposals. They do not establish a universal gravitational law.

## Scope of the checks

[28 Lean statements](Checks.md) cover supporting algebra, inequalities and polarization. The microscopic construction, field response and limiting arguments are on paper. The numerical replays include finite coherent transfers, direct oscillator spectra, rational differentiation and independent quadratures. All examples are synthetic. The package records the failed gravitational fit and an initially too-tight numerical convergence estimate.
