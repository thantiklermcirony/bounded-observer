# R580 · When does communication require a common speed?

**Daniel John Murray · Bounded Observer · 2 January 2027 · Local research edition**

[Overview](../Where-we-stand-R580.md) · [Interactive experiment](../R580-experiment.html) · [Previous question](../Where-we-stand-R579.md) · [Full replay](../R580-replay.txt)

A finite observer can learn to live with two speeds. A stronger task, keeping a signal localized when its conversion time is unknown, determines considerably more. This edition separates that test from the different question of transferring a qubit under a stated conservation law.

## Start with the counterexample

[Two stations and a clock](Web.md) give a working finite system. It exchanges a protected payload at two speeds and detects the difference. It preserves its prescribed function for fixed matched faults. Varying faults break it. This excludes a direct inference from reliable communication of that kind to a common speed.

## The result without a spatial model

[Three delays](Labels.md) remove the translation grid entirely. When the only observables that stay within the receiver's labels for one tick are scalars, exact label preservation at delays 0, 1 and 2 forces the converter to be a unitary handover up to a constant acceptance rate. The free evolutions agree up to an overall phase and a change of basis within each label. No fixed pair of delays suffices across this class. The [one-qubit example](onebit.txt) is a simulated control.

## The delay experiment

1. [Delay](Delay.md) derives equality of whole two-band frequency diagrams up to a shift from finitely many position tests. It assumes finite-range unitary walks on the same translation grid, an irreducible receiver polynomial, a resolved grid and a fixed conversion procedure across settings. A two-direction crossing is sufficient for irreducibility. There is no required measurement of the hidden apparatus.
2. [Pulse](Pulse.md) gives a sharp **43/128** hit ceiling for a specified pair of unequal walks on 64 sites. It also gives a test when initial locality is unknown. [Direct simulation](attain.txt) and [integer certificate](eighth.txt) check different parts of the claim.
3. [Recoil](Recoil.md) bounds the cost of maintaining the hidden shift under additional total translation and tick conservation. A finite apparatus can genuinely move a crossing. [Sense](Sense.md) identifies the remaining orientation ambiguity even for a successful converter.

## The quantum information comparison

1. [Channel](Channel.md) classifies exact transfer of an unknown qubit under simultaneous charge conservation, identifies a hidden extra factor and bounds the error at large dimension. This tests a quantum channel using an entangled reference.
2. [Finite](Finite.md) solves the finite optimization through dimension 29 for two invariant qubits of unequal centred forms, each having at least two independent directions. The upper bound on Bell fidelity is 0 through 3 memory states, 1/4 for 4–9, 1/3 for 10–13 and 1/2 for 14–29. This is an optimum over idealized devices with the specified exact charges. [Weights](Weight.md) checks the representation calculation independently.
3. [Stability](Stability.md) gives tolerances for the related contact tests, including approximate conservation. Neither the ideal finite table nor a raw count can substitute for experimental calibration.

## Reproduce

The [verifier](verify.py) checks [file digests](SHA256SUMS.txt), runs each script and optionally compares all six Lean logs. Keep the extracted files unchanged. The numerical environment was Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. The optional onebit check uses Qiskit 2.6.3, qiskit-qasm3-import 0.6.0 and Aer 0.18.4. Use QISKIT_PYTHON for a separate executable if needed. Strict mode requires identical printed transcripts. Omit it for numerical assertions with differences displayed.

~~~text
python -B verify.py --strict
lake env python -B /path/to/Draft-R580/verify.py --strict --qiskit --lean
~~~

Use a built Mathlib environment with Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. No network access or device account is required. The formal work checks 26 declarations.

| Lean source | Scope |
|---|---|
| [Labels](Labels.lean) | Cross products at adjacent times, cancellation and the three-delay matrix implication |
| [Orbit](Orbit.lean) | A finite list of linear iterates suffices for permanent subspace membership |
| [Port](Port.lean) | Scalar grid interpolation and the characteristic identities for a nonzero two-state intertwiner |
| [Return](Return.lean) | Memory paths, repeated labels, order bounds and the coprime case |
| [Ceilings](Ceilings.lean) | Minimum cost of an edge and the exceptional scalar Gram inequalities |
| [Witness](Witness.lean) | Scalar mixture and repeated-trial probability bounds |

The physical reductions and full theorems remain written proofs, accompanied by numerical examples and exact finite arithmetic. No laboratory measurement is claimed. The programme still needs to show why the stronger delay or conservation requirements should arise in a world that supports observers. It also needs a derivation of the network and field content. This work does not close universal dynamics, matter, gravity, cosmology, life or experience.
