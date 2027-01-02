# R591 · What a wave requires of gravity

**Local research edition · 2 January 2027 UTC · Mathematical models and simulated tests**

[Overview](../Where-we-stand-R591.md) · [Interactive tests](../R591-signals.html) · [Complete replay](../R591-replay.txt) · [R590](../Draft-R590/README.md)

**Main result.** In a specified class of local gravitational laws, two independently available weak scalar probes force the Einstein form on the tested backgrounds when the response is nonzero. This is a necessity argument under explicit assumptions. It neither proves the existence of the coupled solutions for our previous finite model nor establishes a unique fundamental dynamics.

## Reading order

| Question | Proof | Independent evidence in this package |
|---|---|---|
| What would a competing law have to give up? | [1 · The space of metric responses](Local.md) | [Coordinate and constraint counts](local.txt) |
| Can a real signal use that much freedom? | [2 · Stress of a single scalar](Probe.md) | [Seven exact finite-order controls](pulse.txt) |
| Does the argument survive changes of geometry and other matter? | [3 · Two available components](Response.md) | [Dimension lemmas](Freedom.lean) · [Both prior tensor ranks replayed](ranks.txt) |
| What can finite directed particles actually supply? | [4 · A one-mass lattice](Carriers.md) | [Transport, Fourier recovery and alias failures](carriers.txt) |
| Can all 60 patterns be present together? | [5 · A wave and a reference](Beams.md) | [Temporal spectrum and resource tests](beams.txt) |
| Can a sign survive a completely unknown common origin? | [6 · Three quanta per sign](Signs.md) | [Aer](signs.txt) · [QASM](read-sign.qasm) · [Selected Lean identities](Relative.lean) |
| Can a quantum system supply local stress and transport a record? | [7 · Two different finite constructions](Quantum.md) | [Mode calculations](modes.txt) · [Autonomous passage](train.txt) |
| How much must the observer collect? | [8 · Loss and access](Aperture.md) | [441 independent channel calculations](aperture.txt) |

The first three pieces form a single conditional argument. Pieces four through eight identify physical ingredients, tradeoffs and counterexamples. They do not by themselves discharge the preparation and response assumptions in piece three. In particular a collection of stress expectations is different from a deterministic gravitational field. A projected four-mode operation is different from a demonstrated local detector.

## Proof status and reproducibility

The geometric, wave-equation and measurement proofs are on paper. Fourteen Lean declarations cover selected finite-dimensional, arithmetic and complex identities. The [Freedom log](Freedom-log.txt) and [Relative log](Relative-log.txt) report their axioms. No proof assistant has certified the entire result. [The manifest](SHA256SUMS.txt) covers this folder except the manifest itself. The previous edition is a deliberate dependency. Keep Draft-R590 adjacent to Draft-R591. The ranks script checks the pinned bytes of both earlier calculations before running them.

In a matching Mathlib checkout with Lean 4.37.0-rc2 use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 with assertions enabled. Set QISKIT_PYTHON to an interpreter with Qiskit 2.6.3, qiskit-aer 0.18.4, qiskit-qasm3-import 0.6.0 and NumPy 2.4.6. No cloud account or hardware is needed.

    lake env python -B path/to/Draft-R591/verify.py --strict --qiskit --lean

The portable numerical subset runs from the edition folder with the main interpreter.

    python -B verify.py

The Qiskit flag adds the four-qubit ideal decoder. The Lean flag checks the declarations and compares every axiom report. Strict mode also requires exact numerical transcripts. With other numerical libraries last-decimal differences may be reported. The test scripts have the same base names as their output files. The ideal reader tests are separate from the earlier BO-QVC noise study.

## What would break the argument?

A material sector may never admit the required independent scalar preparations. An apparatus can cancel a new source if it has uncounted external control. A response may depend on additional fields, curvature derivatives or the history of the system. Trace-zero radiation can leave a nonlinear response indistinguishable on its branch. A reader may have access only to a tiny fraction of a wave. None of these alternatives is ruled out by a successful replay.
