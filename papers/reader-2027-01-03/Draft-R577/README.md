# R577 · How to find what ordinary observations miss

**Daniel John Murray · Bounded Observer programme · 2 January 2027 · Local research edition**

[Open the experiment](Nine.html) · [Main theorem](Sign.md) · [Formal proof](Sign.lean) · [What breaks the inference](Range.md) · [Agent 3 review](Collaboration.md)

The problem with counting what we see is that some things will be invisible under every measurement we normally make. This study changes the measurements. It separates the number of independent preparations, the number of states those preparations can reach, and the number of states in the world. They can differ.

## Three questions, three answers

**Could a fourth direction be hidden?** Start with three independent pulse directions and a launch used to calibrate lengths. Suppose every pulse attains its largest gain on that launch. Measure the signed interference of three ordered pulses and repeat after changing the preparation. If the initial signal is one, a fourth independent direction forces the signal on an orthogonal preparation down to at most **one eighth**. A four-direction model attains the bound. The [signed test](Sign.md) also gives finite-error and sampling versions. Under the specified extra conditions the system reachable from the launch has exactly four complex modes and a commuting two-state record. No upper bound on the dimension of the ambient Hilbert space enters the new calculation.

**What if more modes exist?** The [scrambling experiment](Scramble.md) uses a different set of observations. Under its hypotheses either the two sectors have two modes each and the direction count is three, or extra modes imply a measurable lower bound on the weight of a long-lived memory. A [16-mode example](scramble.txt) passes an apparent smallness test while hiding this slow memory. Rejecting that alternative needs independent information.

**Can an observer inside a finite model identify the rule of motion?** In one calibrated family there are nine possible rules with identical ordinary frequency lists. The [five-call test](Five.md) accepts the reference and rejects all eight competitors with certainty in the ideal model. Five forward calls are necessary for this yes-or-no decision with the prescribed launch. A more powerful apparatus can identify the actual label in five. A physical observer still needs the specified coherent controls, memory and readout.

## Follow the argument

| Step | Result and remaining condition |
|---|---|
| [The sign of a triple](Sign.md) | The gain and preparation tests replace the [R576 mode ceiling](../Draft-R576/Direction.md). Access to all relevant physical inputs remains open. |
| [Companion wave](Partner.md) | Starting from the [R576 family](../Observation-Lab-R576/Hidden.md), ordinary frequency matching leaves nine dynamics, an opposite wave leaves three and a matched speed metric leaves one. The marked walk is a supplied realization. |
| [One sign at a second wave](Opposite.md) | A saturated negative reading selects the reference at an unknown contact. A distinct three-call experiment bounds the discrepancy for a continuous family without isolating an unknown contact. |
| [Sharp selection](Threshold.md) and [finite errors](Approx.md) | Below −13/16 a measured signed response rules out the other eight under exact spectral calibration. The extension uses one approximate frequency and retains an exact contact hypothesis. |
| [Stay or move](Stay.md) | A local interference minimum selects the same motion given the original mode multiplicity. The size of a rest mass remains a parameter. |
| [Internal controls](Internal.md) | Three calls separate the original scalar pair using coherent scheduling. A fixed word of the same binary settings fails at every finite length. Joint spin and position readings can recover a general hidden matrix. |
| [Nine rules](Nine.md) and [five calls](Five.md) | A lower bound from the two independent phases, its implementation and the distinction between acceptance and identifying a label. |
| [Longer paths](Range.md) | A wider-range alternative can pass all quarter-turn tests and any prescribed finite number of derivative checks. At 67.5° it returns to the launch with 72.86% probability against zero. A range-dependent sampling theorem repairs this inference with stronger measurement access. |
| [Agent 3](Collaboration.md) | Four scripts replayed. A corrected [OpenQASM circuit](balanced.qasm), [bit-order audit](Branchcheck.md), [noise and null-test analysis](Readerror.md) and preserved source limitations. |

## Claims and dependencies

The direction theorem is a statement about a real family of experimentally controllable operations. The three-axis microscopic example starts with three labels. It does not follow uniquely from that theorem. No Euclidean ruler is postulated on the input space of the first argument. A positive quadratic response and linear quantum dynamics are substantive physical assumptions. A finite record of agreement cannot bound an unrestricted family of longer-range alternatives. This is why the new counterexample belongs next to the positive results.

A priority for the larger programme is to derive which pulse transformations and mark ranges are available to an observer built out of the same dynamics. The independent origin of the gain calibration, the relation to physical space and the coupling to gravity remain open. These studies do not determine the actual particle spectrum, interactions, constants, cosmological history, life or experience. No apparatus or astronomical data were used. AI assisted with the research, implementation and checking. There is no claim of independent human review.

## Reproduce

The [verifier](verify.py) checks the [file manifest](SHA256SUMS.txt) and runs 15 calculation scripts by default. From an extracted copy with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2, use the first command. Add Qiskit 2.6.3 and qiskit-qasm3-import 0.6.0 for the exported circuit. A separate interpreter can be selected by setting QISKIT_PYTHON. For the Lean checks use a built Mathlib environment with Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e.

```text
python -B verify.py --strict
python -B verify.py --strict --qiskit
lake env python -B /path/to/Draft-R577/verify.py --strict --qiskit --lean
```

Strict replay compares floating-point transcripts exactly and can depend on the numerical environment. Without the strict switch, scripts still run their own assertions and the verifier reports transcript differences. Use a clean extraction because the verifier requires the complete declared file set.

[Sign](Sign.lean) checks seven declarations, including the finite power certificate, the rank argument and the one-eighth ceiling. [FilterPath](FilterPath.lean) checks five declarations for the contraction and error transfer. Read the [first](Sign-log.txt) and [second](FilterPath-log.txt) Lean transcripts for axiom reports. The formalizations cover those statements. The model classifications, physical interpretation, implementation resources and other calculations include written arguments that still require external review.
