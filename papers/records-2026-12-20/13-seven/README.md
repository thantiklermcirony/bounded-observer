# What Can Seven Measurements Decide?

T13 · 2026-12-20 · Spectra and source coupling

[Read the paper](source/paper.pdf) · [Download the original kit](Seven-Measurements-Research-Kit.zip) · [Reproduction guide](source/README.md)

**How many spectra decide whether the speed limits for signals and protection against pair emission coincide?**

Seven complete, exact spectra at chosen momenta decide equality in the specified wave model. Six cannot guarantee a decision. Once equality holds, ten settings determine the boundary and nine cannot guarantee it. Separately, a rule matching the geometric response to equal flows across a surface forces either zero contrast or a common energy law and source coupling for the tested streams.

**Limits.** The spectral result assumes one irreducible, gapped wave system with a Hermitian generator linear in three momenta plus a constant and a sharp signal limit in both directions. Uncertain data can remain inconclusive. The surface rule, feasible substitutions, clock calibration and conservation are extra physical inputs. Two curved worlds with identical unlabelled matter readings illustrate why a universal coupling needs justification.

**Where to check.** Theorem 1 and the lower bound in Sections 2–7, precision and reconstruction in Sections 9 and 9A, the surface rule and Theorem 3 in Sections 11–14, and gravity and counterexamples in Sections 15–19.

## Follow the evidence

Try the [spectrum reader](source/spectra.py) on the [example inputs](source/spectra.csv) and inspect the [five verdicts](source/readings.csv). Compare the [six-setting alternatives](source/six.csv) and [two curved worlds](source/twins.tex). The latter challenge universal coupling even when the unlabelled streams agree.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Coast](source/Coast.lean) · [audit of 29](source/Coast-audit.txt)
- [Flux](source/Flux.lean) · [audit of 10](source/Flux-audit.txt)
- [Streams](source/Streams.lean) · [audit of 20](source/Streams-audit.txt)

Related reading · [Can the Next Observer Always Follow?](../12-repeatability/README.md) · [The Rare Readout After Reset](../../../experiments/2026-12-19-measurements/reset/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
