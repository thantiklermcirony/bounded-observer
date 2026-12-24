# When can an observer keep the answer and still change the question?

**R78 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research**

[See the two ways to keep a record](Wall/Demo/index.html) · [Try the calibration test](Demo/index.html) · [Main proof](TwoReadings.lean) · [Reproduce](Checks.md) · [R77](../../measure-2026-12-24/R77/README.md)

A meter can store which of two paths occurred. Or it can keep the paths available for a later comparison that uses their relative phase. When must these lead to different observations?

Give the meter a sign and the signal a final binary label. The reader can keep the sign, the label or their product. Measure each response by how much its mean changes between opposite inputs, divided by two. A response of one means perfect discrimination. Zero means these two inputs give the same mean.

**There is a measurable gap even with arbitrarily many recorded steps.** Suppose each step changes the log scale and phase together at unit rate about a common axis. Once the path alternatives are recorded classically, adapting future steps to the complete transcript still cannot reproduce every response of the same filters with a coherent flag.

| What is required | Largest possible equal response with recorded paths | With a coherent flag |
|---|---:|---:|
| Two specified responses equal | 0.480169 | 0.707107 |
| All three equal | 0.480017 | 0.577350 |

The bounds are calculated for these two instrument classes. [The sharp proof and counterexample](Wall/README.md) give the exact constants and specify the additional flag operation. A different physical mechanism, such as [energy exchange with a battery](Terminal/README.md), can also cross the first ceiling. Passing the ceiling excludes the stated recorded-path model. It does not uniquely identify the mechanism.

## One statement linking the branches

[TwoReadings.twoReadings](TwoReadings.lean) imports [Record](Record/Record.lean) and [Wall](Wall/Wall.lean). Assume calibrated input contrasts, nonnegative orientations, valid four-word probabilities on the unit ball, and an operation on preparations that cycles the roles of the three means. If the first contrast is at least 0.481, the phase-to-signal ratio is forced to one, a coherent implementation of the reduced response exists, and every finite recorded-path representation in the specified class is excluded.

[The same file](TwoReadings.lean) also proves all of the following.

- Every valid aligned contrast triple with nonnegative final-label contrast is attainable in the coherent scalar model, and conversely.
- The exact triple of halves is an example of the separation.
- No recorded-path representation has first contrast at most 0.51 and second at least 0.49, even without an exact cycle.

The imported hypotheses matter. The [written reconstruction](Record/README.md) explains one route from complete word probabilities, reversible encodings, a small finite motion and a joint gate to a ball of preparations and interacting qubits. It also requires sharp distinguishability, operational composition and tomography. Selected algebra is formalized. A proof of all of quantum physics from boundedness alone is not claimed. The dimensions here describe a device.

## Reading routes

| Question | Study and strongest check |
|---|---|
| Why three independent means? | [Record](Record/README.md) derives four words in a proposed elementary family. [Bounds](Record/Bounds.md) tests inaccurate cyclic controls. |
| What does a physical meter cost? | [Terminal](Terminal/README.md) compares final readout and retention of a response for arbitrary later tests. [Reuse](Reuse/README.md) shows how hidden memory can imitate a qubit. |
| Where does classical storage change the answer? | [Wall](Wall/README.md) derives the threshold and an explicit way through it. [Parity](Parity/README.md) compares two uncalibrated instruments from two tables. |
| How could a frame check its own reference? | [Frame](Frame/README.md) studies closed changes of motion. [Return](Return/README.md) parks the same pulse away from the signal to expose common drift. |
| Can the measuring clock supply the correct units? | [Current](Current/README.md) identifies a current on the moving clock. [Balance](Balance/README.md) asks what thermal readings miss. [Reference](Reference/README.md) exchanges sensor duties before the pickup. |

## Can the observer calibrate its own instrument?

Two clocks can report the same signal because one reacts twice as strongly and the other has twice as sensitive a meter. [R77](../../measure-2026-12-24/R77/Port/README.md) separates two parameters in a specified apparatus. An unmeasured extra multiplier on the active channel can still imitate a different law.

### Which assumptions still matter

| Route | What the calculation buys | What can still imitate it |
|---|---|---|
| [Frame](Frame/README.md) | A return trip tests a rule that a single direction cannot determine. Under the stated invertibility, two-way bounds and closed-trip requirements, the candidate has three directions and unit gain up to orientation. | An extra rotation proportional to every commanded step shifts the inferred gain. |
| [Current](Current/README.md) | A calibrated transfer of momentum links two contributions to a clock step. Two settings distinguish seven specified rival couplings. | An unknown conversion from the scale reading to a phase changes the numerical gain. |
| [Balance](Balance/README.md) | Equilibrium leaves the gain open. Transitions across two energy gaps give a combination predicted to be 16 at positive unit gain, under the specified reference relations. | A relative multiplier affecting only the phase response can absorb a change of gain. |
| [Terminal](Terminal/README.md) | An energy-conserving apparatus can answer a fixed final question better than it can preserve the prescribed response to every later question. For the equal-priority score this separation starts at five battery levels. | The priorities matter. In the very same five-level model, multiplying the retention score by ten before taking the minimum eliminates the gap. |

The last comparison gives a [certified model gap](Terminal/results.txt) between 0.00317661688 and 0.00317661689 in minimum contrast. It concerns two tasks for the same resources. A final bit and a correct energy reading alone cannot certify the full action on future measurements.

## A prediction across two instruments

[Lean proof](Cross.lean) · [Compiler report](Cross-log.txt) · [Numerical check](crosscheck.py) · [Results](crosscheck.txt)

**Proposed test.** Fix a common orientation and the conversion of units first. Use the thermal experiment to predict the two-arm phase of the moving frame before opening its eight directional readings. This tests the joint hypothesis that both instruments report the same gain. The equations do not force that hypothesis.

Let $D$ be the first fourth difference in [Balance, section 4](Balance/README.md), $b>0$ the rapidity from the three collinear settings in [Frame, section 5](Frame/README.md) and $P$ the signed phase of the product of the positive-arm reading and the conjugate negative-arm reading. Use the phase branch $|2bg|<\pi$ and nonzero arm amplitudes. For exact data the two reduced equations are

$$
Dg(1+g^2)=32,\qquad P=2bg.
$$

Eliminate the unknown gain. There exists one real $g$ satisfying both equations if and only if

$$
\boxed{DP(P^2+4b^2)=256b^3.}
$$

For the reverse implication set $g=P/(2b)$. This equivalence concerns the reduced equations. The full line shapes, controls, phase branch and both apparatus models require separate tests. In particular the zero-gain branch of the thermal experiment has no defined fourth difference here.

**A numerical window before fitting.** Suppose the thermal interval constrains the true $D$ to $[15.79,16.21]$. This rounds out the nominal first thermal interval for the stated $10^{-6}$ probability error and known populations. The cubic is strictly increasing, so $`0.993<g<1.007`$. If $0.690\le b\le0.697$ and the absolute error on the combined phase is at most $0.000503$ radians, the observed phase must satisfy

```math
1.369837<P_{\mathrm{obs}}<1.404261\quad\text{radians}.
```

The bounds are deterministic input conditions, with no confidence level attached. They describe a constructed example. Real intervals must be obtained from the actual calibration controls. The calculations use no measured data.

**What would defeat the inference?** Suppose the underlying gain is two. A thermal pickup factor of one half acting on the phase part alone gives effective gain one. A frame command error subtracting one unit of rotation per unit rapidity gives the same apparent gain. The two instruments now pass this test exactly. The counterexample concerns the two readout families with free nuisance controls. A separate physical law or a control that measures the nuisance factors could exclude it.

The [formal proof](Cross.lean) checks the equivalence, monotonicity, conditional numerical bounds and the arithmetic of the rival. The [Python check](crosscheck.py) tests 160 exact rational cases, simulates the two arms and constructs the rival. Reproduce with Python 3.12 and Lean 4.37.0-rc2 on the project Mathlib path.

## Switches that split the two explanations

In the [offline comparison](Demo/index.html), the ordinary measurements agree for a unit response and a doubled response obscured by a factor of one half and an extra rotation. Put the same pulse on an unoccupied site. Exchange the two sensor duties before the attenuation. These operations have different predictions depending on where the errors occur.

| Hypothesis at the chosen settings | Ordinary thermal difference | Ordinary frame phase | Parked comparison | Swapped comparison |
|---|---:|---:|---:|---:|
| Unit response | 16 | $2\log2$ | 0.769239 | 6 |
| Double response, errors in the common readout and exchangeable sensors | 16 | $2\log2$ | 0.183457 | 3 |
| Double response, errors already attached to each signal | 16 | $2\log2$ | 0.769239 | 6 |

[Return](Return/README.md) derives the parked comparison and a consistency test on all event counts. [Reference](Reference/README.md) derives a prediction across three controlled spectra. Under unit gain the comparison is 14, then 10, then 6. Use the last spectrum only for checking. Both designs specify physical interventions. Moving names around after the measurement cannot substitute for moving the controls.

## The question that joins the chapters

The gain inferred by each apparatus may have different physical units. Unity in several descriptions becomes a common physical prediction only after the maps between the instruments are fixed. Four matching numbers could otherwise result from four independent calibrations.

1. Write a single preparation, pulse, energy reference and readout as operations of one finite apparatus. Include the energy and memory used by the controls.
2. Use a control independent of the signed response to set the conversion from scale to phase. Try to construct a second apparatus with a different gain that passes every control.
3. Freeze the resulting parameters before evaluating a second gap or a reversed orientation. Include all launches. A failed prediction challenges the proposed interaction and its calibration together.
4. If a change of units or a hidden multiplier still produces exactly the same accessible records, state the equivalence explicitly. A physical measurement that separates its members would be the next result.

[Reproduce](Checks.md) the calculations, both displays and the 254 Lean statements. The numbers are predictions in specified models. The shared physical calibration and universal dynamics remain open.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
