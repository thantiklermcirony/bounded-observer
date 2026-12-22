[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the return experiments

[Guide](README.md) · [Interactive page](../../collection/00-RETURN.html) · [Verifier](../../collection/Inside-Returns/verify.py) · [Manifest](../../collection/Inside-Returns/SHA256SUMS.txt) · [Earlier checks](../Inside-Branches/Checks.md)

Extract the full archive to a short directory. Keep the directory structure. Open 00-RETURN.html locally. It has no network dependencies. From Inside-Returns run

    python -B verify.py

The verifier checks the SHA-256 list, local document links and nine transcripts. It covers all other archived files. Compare the archive hash with a trusted value before relying on the manifest. Each of the 2,089 files of Bounded-Observer-Inside-Branches.zip was compared byte for byte on assembly. The SHA-256 of the preceding archive is 3881306439813ae448fe143dd56602892d8adfbe2bf83a35b572e9ad1098792e.

## Calculations

Use Python 3.12.14 with assertions enabled and NumPy 2.3.5 as tested on Windows. The last printed digits in floating-point checks can be platform-dependent. If text differs inspect both the difference and the tolerances in the script.

| Program | Output | Scope |
|---|---|---|
| [device](../../collection/Inside-Returns/device.py) | [values](../../collection/Inside-Returns/device.txt) | Explicit permutation, quiet preparation, all effects, blanks and reflection |
| [challenge](../../collection/Inside-Returns/challenge.py) | [values](../../collection/Inside-Returns/challenge.txt) | Alternative complex gates that pass ordinary and real input experiments |
| [modes](../../collection/Inside-Returns/modes.py) | [values](../../collection/Inside-Returns/modes.txt) | Exact spin compression, missing dimensions, first discrepancies and cancellations |
| [controls](../../collection/Inside-Returns/controls.py) | [values](../../collection/Inside-Returns/controls.txt) | Directed endpoint experiments, conditioned sign statistics and waiting costs |
| [driver](../../collection/Inside-Returns/driver.py) | [values](../../collection/Inside-Returns/driver.txt) | Static generator, competing evolution, Gaussian and Poisson averaging, joint test probability |
| [maptest](../../collection/Inside-Returns/maptest.py) | [values](../../collection/Inside-Returns/maptest.txt) | Exact adjacency and distance decoding for 79 graphs using 470 distinct pairs |
| [times](../../collection/Inside-Returns/times.py) | [values](../../collection/Inside-Returns/times.txt) | Full and restricted return tests through 16 steps, interpolation and failed controls |
| [selection](../../collection/Inside-Returns/selection.py) | [values](../../collection/Inside-Returns/selection.txt) | Four unitaries with the same initial action, isolating the three conditions and a second reset example |
| [krylov](../../collection/Inside-Returns/krylov.py) | [values](../../collection/Inside-Returns/krylov.txt) | Nonzero determinants and matching analytic upper bounds for fixed uniform updates |

The web page embeds the four six-site outputs of maptest.examples(), using differences evaluated before rounding. The second panel shows the unnormalized gap, equal to the dimension times the excess in [Two times](TwoTimes.md). The third shows the step-two contrast for the four devices in [Selection](Selection.md). The fourth uses the specified input and uniform average from [the generator test](Test.md). Changing the number of trials changes the ideal probability of zero events, calculated as the independent single-trial miss probability raised to that power.

## Machine-checked mathematics

Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See [original setup](../One-Proof/Checks.md) and [license](../../collection/One-Proof/LICENSE). To recursively build the proof dependencies use

    python -B verify.py --rebuild

This requests the 17 published modules, WholeLaw, ten Internal-Paths modules, twelve Inside-Matter modules, nine Inside-Cycles modules, eleven Inside-Comparison modules, eight Inside-Collisions modules, ten Inside-Branches modules and the fourteen additions below. Use --lean for the last fourteen with the previous chain already on LEAN_PATH. Use --previous for earlier numerical suites, which require [additional dependencies](../Inside-Comparison/Checks.md). Keep unrelated supplementary module directories off LEAN_PATH.

| Module | Axiom audit | Statements | What Lean checks |
|---|---|---:|---|
| [QuietLift](../../collection/Inside-Returns/QuietLift.lean) | [log](../../collection/Inside-Returns/QuietLift-log.txt) | 5 | Quiet equilibrium and all-input calibration fix the compressed collision and imply balance |
| [ReadBack](../../collection/Inside-Returns/ReadBack.lean) | [log](../../collection/Inside-Returns/ReadBack-log.txt) | 6 | Unitarity and projected polynomial recurrence |
| [Passage](../../collection/Inside-Returns/Passage.lean) | [log](../../collection/Inside-Returns/Passage-log.txt) | 7 | Propagation of dependence and strict positive response |
| [Delay](../../collection/Inside-Returns/Delay.lean) | [log](../../collection/Inside-Returns/Delay-log.txt) | 7 | Equilibrium lag and first strict change |
| [WaveTrace](../../collection/Inside-Returns/WaveTrace.lean) | [log](../../collection/Inside-Returns/WaveTrace-log.txt) | 4 | Transfer of the first change to Chebyshev moments |
| [ConeTime](../../collection/Inside-Returns/ConeTime.lean) | [log](../../collection/Inside-Returns/ConeTime-log.txt) | 4 | Pulse identities, first-drop time and multiplier |
| [HeatSpace](../../collection/Inside-Returns/HeatSpace.lean) | [log](../../collection/Inside-Returns/HeatSpace-log.txt) | 12 | Normalized Gibbs weights and conditional probabilities on finite graphs |
| [WeightedRun](../../collection/Inside-Returns/WeightedRun.lean) | [log](../../collection/Inside-Returns/WeightedRun-log.txt) | 7 | Stochastic matrix, observable evolution and detailed balance |
| [TwinGate](../../collection/Inside-Returns/TwinGate.lean) | [log](../../collection/Inside-Returns/TwinGate-log.txt) | 8 | Explicit transition-amplitude preparation, swap and readout |
| [FixedFlow](../../collection/Inside-Returns/FixedFlow.lean) | [log](../../collection/Inside-Returns/FixedFlow-log.txt) | 7 | Fixed generator powers, detuning and square relation |
| [PortMoment](../../collection/Inside-Returns/PortMoment.lean) | [log](../../collection/Inside-Returns/PortMoment-log.txt) | 5 | Trace criterion for all even and odd compressed powers |
| [ReturnTest](../../collection/Inside-Returns/ReturnTest.lean) | [log](../../collection/Inside-Returns/ReturnTest-log.txt) | 9 | Squared error identity, recurrence and exact two-time equivalence for rival unitaries |
| [MemoryLaw](../../collection/Inside-Returns/MemoryLaw.lean) | [log](../../collection/Inside-Returns/MemoryLaw-log.txt) | 9 | Joint equivalence of memory, reciprocity and stationary projection with the complete reference return law |
| [SignalLaw](../../collection/Inside-Returns/SignalLaw.lean) | [log](../../collection/Inside-Returns/SignalLaw-log.txt) | 7 | Edge recovery, existence for every specified graph, [combined theorem](../../collection/Inside-Returns/SignalLaw.lean#L111) |

The 97 checked declarations include intermediate lemmas. Lean recompiled the ten preceding branch modules and thirteen initial additions against the already built earlier chain. The final build recompiled all fourteen additions from a fresh copy against the prior dependencies. Warnings were treated as errors. The verifier rejects proof placeholders, checks every theorem against the stored axiom reports and allows only the usual Lean foundations propext, Classical.choice and Quot.sound. The archive was checked against the final build inputs. The recursive option is supplied for independent rebuilding from the earlier sources.

The formal claims are in the theorem statements and the definitions they use. In particular Calibrated includes a measurement equation for every input and a coherent equilibrium equation. TwinGate builds a specific sensor. The generic conclusions use only the indicated identities. Tests of the six-bit construction, smaller-observer classification, exact finite ranks, continuous-time interpolation and statistical error bounds appear in separate calculations or written proofs. None of the scripts collect physical measurements.
