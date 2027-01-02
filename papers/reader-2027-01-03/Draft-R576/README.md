# R576 · What survives a change of direction?

**Daniel John Murray · Bounded Observer programme · 2 January 2027 · Research draft**

A walker can return to the same place with exactly the expected probability yet carry a different phase. A measuring device that keeps this distinction can ask a sharper question. Which laws of motion let an internal record survive a change of direction?

[Main theorem](Direction.md) · [Mass test](Mass.md) · [Measurement experiment](Pairs.md) · [Lean](Direction.lean) · [Reproduction](#reproduce)

## The central result

Begin with a real space of at least two directions and a finite set of slow quantum modes. Supply no ruler on that real space. Assume motion is linear in direction at first order and preserves a yes-or-no record. Assume every mode propagates to first order in every nonzero direction, the total mode count is at most the number of directions plus one, and one launch returns to its line under the squared directional operator in a record sector.

**Then there are exactly three directions and four complex slow modes.** Each record value has two. [The proof](Direction.md) identifies the precise conditions and gives counterexamples. The [Lean theorem](Direction.lean) checks the dimension count. This does not establish those assumptions for physical space.

Add the common straight-response and zero-mean observations for the whole launch. The resulting two-state blocks have the Pauli form. Their handedness decides whether a symmetric mass term can fit in the same four modes. If one insists on a separate record conserved by both the massive motion and the rest term, at least eight modes are required in the stated Clifford model. A [finite walk](Realize.md) supplies an opposite-handed partner at a different twist. [A local coupling](Mass.md) uses that partner while retaining the record.

These statements use different levels of the model. The four modes are the slow space **at one twist**. The partner uses another part of the spectrum. The massive construction uses both. Its lattice, unitary family, reference and strength of coupling are explicit inputs.

## Follow one argument

| Stage | What can be established | What is still supplied |
|---|---|---|
| [1 · Returns](Echo.md) | A nonnegative two-tick defect vanishes exactly when a matrix recurrence holds at every tick. | Calibrated launches, unitary dynamics and an idle reference. |
| [2 · Timing](Poles.md) | One, two or three timing scales test a single visible speed depending on prior calibration. | Accessible phases, gap and knowledge of which modes are visible. |
| [3 · Dimension](Direction.md) | A surviving binary record, propagation, a mode bound and one straight response force three directions. | Physical origin of these conditions and identification with spatial directions. |
| [4 · Spin and mass](Hand.md) | Ordered responses reveal handedness. Two pulses can expose a rest shift invisible to a straight launch. | Common scalar speed, access to the launch and pulse order. |
| [5 · Finite construction](Realize.md) | A three-port model passes every untwisted amplitude check. A marked twist separates the forecasts by 1/2 after two ticks. | Eight marked steps, a branch and a spectator qubit. |
| [6 · Rest](Mass.md) | In the specified model unitarity fixes a common travel amplitude. Saturating a two-tick test fixes the entire real recurrence and gives a massive low-frequency dispersion. | Proportional moving blocks, local stay term and a full-support test. The mass scale is free. |

**Limits worth keeping.** [Other dimensions](Span.md) survive weaker premises. [Why a companion mode appears](NoGo.md) uses the full torus and exact finite Fourier range. A [proposed extension to hidden modes](Module.md) uses homological arguments requiring further review. No conclusion in the main chain depends on that extension.

## What must the instrument retain?

This is the experimental branch of the same question. Agent 3's Modular Geometry Engineering studies motivated a stricter comparison. In a blinded five-spin experiment even the best measurement on three copies gives exactly chance. Four copies reveal a small signal. The inputs are fully separable. The measuring device itself can benefit from coherent processing.

| At strength 0.4 | Best score or stated circuit |
|---|---:|
| Through three copies | 50.00% |
| Four copies kept quantum mechanically separate | 50.36% |
| [Two fixed CNOTs](Pairs.md) | 50.48% |
| [Best possible joint readout](Observe.md) | 50.64% |

The four-copy optimum is an analytical calculation. [Qiskit](bellcheck.py) checks the ordering of every Bell-pair label for the fixed readout. Both ideal circuits and analytical bounds precede hardware testing. The signal concerns access to correlations. It is not evidence for engineered spacetime.

## Companion studies

* [The clock](Clock.md) and [two hidden sites](Pair.md) show what periodic returns can say about the large-scale coefficients and which observations fail to identify a local timing rule.
* [A switch](Switching.md), [fixed clock settings](Static.md) and [reversing a schedule](Arrow.md) test when a single visible return signal reconstructs a finite walk or exposes time asymmetry.
* [Different cuts of the same room](Cut.md) and [a dilation test](Sixth.md) separate what a trajectory reveals from how frequently geometry is prepared. These assume a four-dimensional background in the examples. The dimension result above does not prove the gravitational measure.

## Formal scope

| File | Declarations | Checked content |
|---|---:|---|
| [Echo](Echo.lean) | 8 | Matrix defect, positivity, exact all-time consequence and converse |
| [Direction](Direction.lean) | 9 | Dimension and sector sizes under the stated hypotheses |
| [RestStep](RestStep.lean) | 11 | Matrix criterion, commuting record, saturation and all-tick recurrence |
| [Clock](Clock.lean) | 9 | Supporting identities for the clock calculations |
| [CutPort](CutPort.lean) | 6 | Supporting identities for the cut comparison |

There are 43 declarations across five files. They are separate checked components. The connections to experiments, analytic limits, topology, site classification and interpretation include written proofs and calculations. The programme has no single proof of universal physics or empirical confirmation of this model.

## Reproduce

Run `python -B verify.py --strict` in this folder with assertions enabled, Python 3.11.9 and NumPy 2.3.3. The main replay compares 13 calculation transcripts including the two fixed gates. For the 14th, optional circuit check install Qiskit 2.6.3 and qiskit-qasm3-import 0.6.0 and add `--qiskit`. To check Lean use `lake env python -B /path/to/Draft-R576/verify.py --strict --lean` in a built Mathlib environment with Lean 4.37.0-rc2 and Mathlib commit `6ab08a033f29692d52a38863426c26b85ddbd89e`. [Manifest](SHA256SUMS.txt) covers all study files except itself. The strict transcript comparison is environment sensitive. See the previous [return-time study](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/returns-2027-01-02/Draft-R574).

Research and checking were assisted by AI. The proposed experiments use calculated inputs. No human trial, astronomical measurement or quantum hardware run is reported.
