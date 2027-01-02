# R593 · What a probe can reveal by changing its world

**Bounded Observer research programme · 2 January 2027 UTC · Local mathematical review**

[Overview](../Where-we-stand-R593.md) · [Explore three tests](../R593-light.html) · [Strict replay](../R593-replay.txt) · [Previous edition](../Draft-R592/README.md)

**Start with [Hidden directions](Moments.md).** Imagine two collisionless gases whose angular distributions differ. They have the same total energy, momentum and pressure. In the specified homogeneous Einstein system even their entire unprobed spacetime histories can agree. A calibrated pair of opposite, gravitating light beams makes the angular distribution partly recoverable. The recoverable part is the distribution of unoriented lines. The sign bias along the lines can stay invisible.

The second result works in the opposite direction. [The record theorem](Fork.md) starts without a formula connecting stress and curvature. Subject to the preparation, smoothness, frame and conservation assumptions there, either the tested solutions have the Einstein form or two independent trace-free stress readings can vary at exactly fixed curvature. The proof identifies a place to look for a missing state variable. It does not prove that a hidden pair is absent.

## The chain of evidence

| Question | Argument | Check |
|---|---|---|
| What could force an Einstein response? | [1 · The fork in the observable records](Fork.md) | [Rank controls and counterexample](fork.txt) |
| What precision is needed? | [2 · Direct test at regular curvature](Limits.md) | [Conditioning and counterexamples](limits.txt) |
| Can identical particles vary every pressure? | [3 · Eleven momenta and seven settings](Elastic.md) | [14,336 local transitions and two cycles](elastic.txt) |
| Can a continuous gas do it without changing its density histogram? | [4 · Momentum rearrangement and a passive obstruction](Gas.md) | [39 exact determinants](gas.txt) |
| Can one later frequency separate all seven initial preparations? | [5 · Gravity of the apparatus and the beam](Seven.md) | [Direction search](tidal.txt) · [Enclosures](closed.txt) · [Independent comparison](independent.txt) |
| What remains hidden even after adding the beam? | [6 · Angular reconstruction](Moments.md) | [Taylor checks](moments.txt) · [Inverse recovery](recover.txt) |
| How precisely can a finite quantum device set pressure? | [7 · Pressure and information](Weights.md) | [Program and covariance checks](weights.txt) |
| Can a controller reset while an external record survives? | [8 · Seven alternatives](Return.md) | [17-qubit Aer test](machine.txt) |
| Can a local observer return what it probed? | [9 · Autonomous ring reader](Reader.md) | [Hamiltonian and energy tests](reader.txt) |

## Inputs that cannot be interchanged

1. The constitutive question in [Fork](Fork.md) assumes a four-dimensional Lorentzian stage and smooth, repeatable controls including the response of the device. It replaces a prescribed algebraic stress law by a restriction on what can vary at fixed curvature. That restriction is itself open. Nonresolving orientations are handled in the proof. The separate [finite accuracy test](Limits.md) needs a calibrated vertical space and a rank condition.
2. The finite collision controller has discrete occupations. Its stress is a kinetic flux in a specified frame. The gas calculation is a separate proof about smooth Cauchy data. Neither shows that the controlled finite device realizes those continuous parameters in a single world.
3. The seven homogeneous evolutions use general relativity with freely streaming matter. Each branch is a distinct classical initial state. The massive controller and the beam gravitate. Launch, absorption, timing precision and an autonomous stress-coupled quantum detector are outside that calculation.
4. The quantum tests use finite unitary dynamics. Neither coupling a classical metric to a quantum expectation nor coupling it separately to each branch has been derived. An ideal coherent reversal is a diagnostic for proposals that specify such dynamics. It is not a reversal of an actual gravitational field.

## Verification

Use Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Set the environment variable QISKIT_PYTHON to the Python interpreter with Qiskit 2.6.3, Aer 0.18.4 and NumPy 2.4.6. For Lean use a matching Mathlib environment with Lean 4.37.0-rc2. Keep the adjacent Draft-R592 folder for two pinned modules.

    python -B verify.py
    python -B verify.py --strict --qiskit --lean

The basic command checks the manifest and runs eleven scripts. The second runs all twelve, requires exact transcript agreement, checks that the fourteen frequency intervals are the ones read by Lean and compares the axiom reports. The numerical files have same-named text outputs. The Aer calculation is local. Unpinned numerical environments may differ in rounding.

| Formal file | Declarations | Scope |
|---|---:|---|
| [Records.lean](Records.lean) | 8 | Rank and resolution algebra, stress inversion, constraint propagation and record endpoints |
| [Bands.lean](Bands.lean) | 5 | Decoding and error bounds conditional on the supplied integer intervals |
| [Angular.lean](Angular.lean) | 7 | Selected Taylor-factor algebra, tetrahedral recovery and resolution inequalities |

The interval integrator, differentiable geometry, analytic inverse argument, and physical accessibility are outside these Lean proofs. The independent integration uses another numerical formulation, with no external peer review. All measurements here are mathematical or simulated.

## Next test

Can the angular and sign information be recovered with a **single finite reader and source evolving together**, while charging all energy, momentum, timing and memory to the equations that determine the signal? A useful adverse test is the family of distinct sign biases that the present frequency channel provably cannot separate. A proposed additional reading must identify a physical coupling sensitive to that bias and account for its own stress. Without it, the indistinguishability remains.
