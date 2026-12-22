[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can two identical averages hide different worlds of measurements?

**Bounded Observer · Local gravity · Ongoing research · 21 December 2026**  
[Interactive comparison](../../collection/Local-Gravity/index.html) · [One-port test](OnePort.md) · [Mathematical argument](Linear.md) · [Reproduce the results](Replay.md)

Put one quantum of excitation into a signal and one into an idle field. Now compare that with flipping a coin to decide which field gets both. The two recipes have identical average fields and identical two-point correlations at preparation. They also give the same expected energy density at every point. They differ in how the signal varies from run to run.

**What can an observer inside the experiment learn?** A theory that gives the observer just a precise average fails a basic test of mixing preparations. A different model predicts how often a register will click. We found another mechanism that makes it click just as often. The most discriminating result in this chapter comes from asking what happens if we reverse the input.

## One readout can test two explanations

**[Read the proposed test](OnePort.md) · [Try the count calculator](../../collection/Local-Gravity/index.html#one-port)**

Keep the receiver fixed. Compare click rates for the two equal-mean recipes. Then compare opposite displacements, changing the register phase by a quarter turn. We can match the initial total stress in expectation across all four preparations. The observer gets no information from the idle field.

| Explanation | First difference | Second difference |
|---|---:|---:|
| Direct linear transfer at unit gain, same independent additive noise | $C$ | Exactly $2C$ |
| Clock responding only to the quadratic source, ideal limit | 20.06 percentage points | Zero |

The linear relation allows an arbitrary common noise distribution, including one that shifts or erases the signal. The zero for the clock model follows from symmetry. A [decision rule](OnePort.md) works even with a fixed gain anywhere from 0.9 to 1.1. For 700 independent trials in each of four groups its probability of falsely rejecting the specified linear model is under 0.8%. Under the ideal quadratic prediction its power exceeds 98%. These are conditional calculations. There are **no physical trials** in this chapter. Rejection could also indicate an unaccounted nonlinear sensor. The test does not uniquely identify gravity.

## Why we also kept the earlier two-port design

[The two-port test](Reversal.md) requires access to both the final record and the receiving degree of freedom before any downstream squaring. With two opposite displacements of equal energy, the clock that responds only to quadratic sources must have unchanged statistics. A raw field that carries the sign directly need not. For the specified pulse, displacement and independent Gaussian noise the competing channel gives the following results.

| Added variance at the direct receiver | Sign gap after squaring for the two equal-mean preparations | Raw reversal gap for the two displaced preparations |
|---:|---:|---:|
| 0, limiting case | 24.20 points | 73.46 points |
| 0.10 | 16.80 points | 69.07 points |
| 0.50 | 6.05 points | 53.96 points |
| 1.00 | 2.69 points | 39.64 points |

[Change the added noise](../../collection/Local-Gravity/index.html#reversal). All differences are in percentage points. The clock-only prediction for the last column is **zero** by symmetry. The direct receiver has to fit both columns with the same noise level. Equation (3) in [Reversal](Reversal.md) removes that unknown parameter. Other even channels can also pass the zero test. If only the final squared output is available, the distinction can disappear.

[The illustrative joint plan](Reversal.md) uses four groups of 400 independent trials. A [separate one-bit test](Power.md) uses two groups of 200. These earlier protocols use different readouts from the one-port test. Neither has been run. There is no demonstrated laboratory implementation of the proposed gravitational clocks. These calculations concern particular field models and measurement protocols.

## What the observer requirement actually selects

1. **Keep the instrument fixed.** [Excess](Excess.md) constructs matched initial gravity for quantum states of a signal and idle field, with a local stress difference on the actual geometry. [Fluctuations](Fluctuations.md) explains why the full continuum commutator matters. The [previous chapter](../Clock-Tail/README.md) compared two different instruments.
2. **Try to give each observer the exact average.** [Mixtures](Mixtures.md) shows the resulting contradiction with preparation-independent quantum measurement statistics. Even two different decompositions into pure inputs expose it. Under the separate causal assumptions in [Locality](Locality.md) the best one-run decision between the endpoint preparations is bounded by 88.43% with both fields. This is a limit for a specified pair of inputs while their conjugate modes are out of reach.
3. **Ask how little noise is possible.** [Calibration](Calibration.md) proves that a calibrated signal-only observer reaching the minimum spread at the middle input must have the limiting law $Q^2-1/2$. Giving the observer access to the idle field changes the optimization. [Finite](Finite.md) gives a sharper bound at positive noise. [Preparation](Preparation.md) finds a different way to spend the same mean occupation budget.
4. **Derive the response independently.** [Record](Record.md) computes a quantum source observable. [Linear](Linear.md) obtains the same limiting law for the sourced part of a clock on a curved background under a specified first-order equation. Its normalized variance differs by exactly $3/2$ between the equal-mean preparations. [Ramsey](Ramsey.md) turns that difference into a one-bit prediction, 56.69% versus 36.63% clicks in the ideal limit.
5. **Challenge the interpretation.** [Causality](Causality.md) gives a counterexample to treating a retarded source by itself as a complete local field. [Receiver](Receiver.md) includes both directions of wave coupling, the incoming fluctuations and detector back action. It reproduces the limiting contrast on a prescribed metric. This is why the additional sign reversal matters.

## Assumptions that cost the most

| Problem | What has been established | What remains |
|---|---|---|
| Local conservation | [Leak](Leak.md) shows how total conservation can hide a local defect. [Excess](Excess.md) gives a conserved two-state prescription. | Justify what gravitates, including the reference contribution. [Order](Order.md) treats absolute renormalization only to first order. |
| Physical recording | [Fluid](Fluid.md) includes a material carrier with pressure, internal states and weak back reaction for classical clock inputs. | Prove a reciprocal quantum clock measurement with controlled gain, disturbance and local stress. |
| Causal access | [Patch](Patch.md) shows why a global quadrature cannot simply be supplied to the observer. A local estimate approaches the limiting law. | A postprocessed estimate alone does not make a correlated gravitating apparatus. |
| Selection of dynamics | Two independent arguments lead to one record law under explicit restrictions. | The bounds do not force minimum noise, a unique field content, the Einstein equation or the particular detector coupling. |

The central unsolved step is to recover the response with a complete clock and detector whose own fluctuations and forces enter the same locally conserved dynamics. The [selection counterexample](../Quantum-Trace/Selection.md) still applies. Particle species and constants, the necessity of life, subjective experience and physical confirmation of a unified theory remain open.

## Read the nine connected chapters in order

[1 · Clock and sky](../Clock-Sky/README.md) · [2 · Joint geometry](../Joint-Geometry/README.md) · [3 · Record law](../Record-Law/README.md) · [4 · Quantum slice](../Quantum-Slice/README.md) · [5 · Physical reader](../Physical-Reader/README.md) · [6 · Autonomous reader](../Autonomous-Reader/README.md) · [7 · Quantum trace](../Quantum-Trace/README.md) · [8 · Clock tail](../Clock-Tail/README.md) · [9 · Local gravity checks](Replay.md)
