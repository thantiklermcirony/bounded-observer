# Which relationships can an observer keep?

**Daniel John Murray · Bounded Observer R542 · 1 January 2027 · Local research edition**

Three physical readers can jointly encode a stable answer even when every pair has exactly the same quantum state for all three possible answers. What determines the rule for combining the readings? What can three separated laboratories recover without a shared clock? What could an ordinary lookup table reproduce?

This edition builds on the R541 balanced counting ring. The papers here restate the local assumptions. Start with the first three if you are assessing the direction of the programme.

| Paper | Main result | Check |
|---|---|---|
| [1. The surviving relationship](Relation.md) | Selection of the sum modulo three, complete perfect-state classification, stability and failure on detuning | [Matrices and enumeration](relation.py) |
| [2. What separated readers can compare](Bank.md) | Exact graph optimum, local protocol, cyclic closed form and first counterexample to its unrestricted use | [Integer and rational certificates](bank.py) |
| [3. Could a lookup table do it?](Witness.md) | A proposed two-setting test with sharp bounds and a finite-sample rule | [Witness and tail calculations](witness.py) |
| [4. Repairing the record](Transfer.md) | Three-reader transfer and two-reader energy thresholds | [Transfers](relation.py) |
| [5. Keeping a single site](Modes.md) | Shift and energy groups, optimal retention on every odd ring and a detuning control | [Rings](modes.py) |
| [6. The cost of an unknown arrival time](Clock.md) | Sharp interaction width and memory for autonomous correction at consecutive ticks | [Hamiltonians](autonomous.py) |
| [7. Spending a coherent reference](Reference.md) | A six-level reversal, rational bounds and asymptotic losses | [Optimization](reference.py) |
| [8. Repeating a repair](Reuse.md) | A $5^n$ archive, reduction to exponential base three with withdrawals and a coherent-history failure | [Routing](reuse.py) |

## Scope of the argument

The finite quantum representation, decomposition into counters, phase convention, free generator, admissible corrections and read operations are inputs. No ambient spatial metric is needed for the calculation. Independent time origins impose a different conservation rule from a single laboratory clock. The nature of a shared fact cannot be inferred from its position histogram alone. This edition does not establish a selected fundamental dynamics, a particular spectrum for nature, biological necessity or subjective experience.

**Evidence.** These are AI-assisted mathematical arguments and computations. No experimental result, attribution of priority or independent peer review is claimed. Different scripts use different precision. Integer comparisons in the bank threshold and rational bounds in the coherent reference calculation are distinct from floating-point matrix checks. The polynomial factor for sequential storage with withdrawals remains unresolved. The wider reference family has a finite spectral prescription, with no general elementary expression claimed.

## Formal scope

[Repair.lean](Repair.lean) has [25 explicit statements](Questions.in) and an [axiom log](Repair-log.txt). They cover the small spectra, stationary frequencies and shift orbits, reduction of a Fourier sum under the two support restrictions, the fixed-weight inequality, several energy and clock bounds, and a general finite symmetric matrix upper bound using a positive test vector. The hypotheses in these statements matter. The derivation of the Fourier support conditions from physical measurements, the full state classifications, the local protocols, asymptotics and experimental interpretation remain paper arguments. The target file was extracted from the implementation. Two comparison tools check the target types and reject a control that raises the spare-reader supply requirement from 3 to 4. That comparison cannot certify the choice of definitions.

## Reproduce

Use Python 3.11 with NumPy 2.3.3, with assertions enabled, in a trusted extracted copy. All seven calculations run offline.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The second command uses the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal), Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. The placeholder proofs used for question export and the negative control do not occur in the solution.

[Verifier](verify.py) · [Kernel comparison](compare.py) · [Manifest](SHA256SUMS.txt)
