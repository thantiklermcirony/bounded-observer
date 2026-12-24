[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R119/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Where is the clock?

**Bounded Observer · R119 · Daniel John Murray · 25 December 2026 · Ongoing research**

[Try three experiments](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R119/index.html) · [Reproduce the results](Checks.md) · [Main gravity test](Action/Shear.md) · [Main quantum test](Offset/README.md)

A laboratory inside the world has to build its own standards. It can be given a clock without being told where that clock sits on an energy ladder. It can carry measuring fields into a gravitational experiment, where those fields themselves change the expansion. Which answers survive when the experimenter loses an external calibration?

**The best test is to change the hidden calibration while holding the requested record fixed.** Sometimes a whole physical parameter disappears. Sometimes a difference between two records cancels every unknown contribution of one kind. Sometimes the experiment is allowed by symmetry and still fails because of the particular mechanism used to read it.

These are mathematical results for specified models. Ordinary quantum mechanics, conservation laws, and the classical Einstein equations enter as hypotheses at different stages. No single dynamics connecting those hypotheses has been derived. All numerical histories are synthetic.

## Start with the two most direct tests

### 1. How much can a second signal really buy?

A clock has three available consecutive energy levels. Two signals encode the same equally likely plus or minus sign. A single reader conserves total energy. The source may move the prepared clock upward without supplying a separate record of the move.

| What the reader knows | Smallest possible worst-case error |
|---|---:|
| Clock placement is known | 7.322330% |
| Either of two adjacent placements is possible | 9.549150% |
| Any nonnegative shift is possible | 14.644661% |
| Only one signal is supplied, at any placement | 14.644661% |

The middle case has a finite experimental prescription. Randomly choose either shift with equal probability. Withhold the shift and the true sign until the answer is committed. Count all trials. In the model, the best error is exactly $(3-\sqrt5)/8$. A hidden second clock changes the test.

For $M+1$ available levels and shifts $0,\ldots,H$, the two-copy error is of order $\min(H+1,M+2)^2/(M+2)^4$. At arbitrary displacement the second signal buys **zero** extra guaranteed accuracy. A third restores fourth-power scaling. See the [finite proof](Offset/README.md), [many-copy proof](Offset/Many.md) and [physical interaction test](Offset/Pulse.md).

### 2. Can four internal records detect an unseen source?

In one anisotropically expanding model the instrument reads four amplitudes against a scalar clock. The instrument also gravitates. The matter equation first gives an interaction ratio. Then every interval of readings must give a point on a line. The slope gives the strength of the assumed gravitational coupling in calibrated field units. A particular extra directional stress shifts the intercept. Isotropic stress drops out, even though it changes the recorded history.

One simulated run hid a directional coefficient of 0.04. Two intervals gave 0.04000086. With the inferred coefficients, the largest discrepancy in two held-out intervals was about $1.07\times10^{-7}$. Forcing the line through the origin and fitting one interval missed by up to 0.107 in the others. This tests the inversion under ideal data. Noise, alternative stresses and unknown field units can defeat identification.

The four records still cannot give an absolute scale. Two solutions differing by a factor of two in all lengths and proper times can keep identical records while multiplying the interaction by sixteen. [Four-record proof and withheld tests](Action/Shear.md) · [Classical equations and scale ambiguity](Action/README.md).

## What the other results add

| Question | Result and its scope |
|---|---|
| [Can a reader give the signal and clock back?](Offset/Return.md) | For one signal and any upward shift, one parameter gives the complete boundary of three guarantees. A decision-optimal operation can lose on the return test. |
| [What if the clock width is unknown?](Anchor/README.md) | With three or five levels and a common lowest level, even an optimal common reader falls from 89.328305% to 87.691496% mean correct-and-returned signals. A spare coherent qubit can pay for a replacement. |
| [Can a physical pulse implement the optimal reader?](Offset/Pulse.md) | For a specified resonant pulse, shifting a two-level profile gives 75%, 50% and 25% success at upper levels 1, 4 and 9. For a broad class of fixed finite polynomial pulse sequences, some arbitrarily high shifts erase every guaranteed advantage. Finite known ranges can evade this result. |
| [How costly is unequal propagation?](Field/README.md) | At 90% sign accuracy per setting and exact symmetry, a nonzero velocity split in a specified family requires at least 71 distinct occupied reference energies for eight settings, 4,518 for sixteen. The menu is chosen after clock preparation. [Rate](Field/Rate.md) · [Finite precision and rejection test](Field/Precision.md). |
| [Can a device share the wave cone it measures?](Action/README.md) | A classical interacting example records a sign while changing the source. A stronger demand for unchanged relative responses under loading can exclude the very couplings that would permit a measurement. |
| [Can a quantum reference distinguish the classical scales?](Scale/README.md) | In a reduced theory with a calibrated rotor and two ideal contacts the probability of a return to zero can distinguish the scale-related spectra. A sharp clock momentum leaves the unprobed rest stationary. A quantitative visibility bound needs a spectral cap. |

## The remaining physical step

The classical histories assume a usable internal clock. The quantum calculation assumes an extra momentum standard and controllable contacts at two readings of that clock. The pulse obstruction demonstrates why permission to mix energy sectors internally deserves a dynamical explanation.

The next test is to implement both contacts by a finite interaction in the **same constrained system**, include the reference in the energy budget and recover a changing observable between contacts. Demand an explicit preparation, an observable and a finite error bound. Check whether the new standard can actually remove the classical ambiguity without an uncounted external control. Failure under a restricted coupling is evidence about that coupling. More general dynamics remain possible.

R119 extends the calibrated readers of R118 and the classical field questions of R112–R117. The present package can be replayed independently. [Verification and proof boundaries](Checks.md).
