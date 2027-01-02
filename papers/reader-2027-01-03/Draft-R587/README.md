# R587 · What observers can agree on

**Bounded Observer · 2 January 2027 · Local research draft for independent review**  
[Plain guide](../Where-we-stand-R587.md) · [Interactive comparison](../R587-common.html) · [Replay](../R587-replay.txt) · [Previous result](../Draft-R586/README.md)

Start with the [two-bit experiment](Experiment.md). A change of the middle measurement can resolve a disagreement hidden from every record made with the shared instruments. The main result concerns what remains when the observers cannot make that change.

## Three levels of identification

1. [Independent groups](Split.md). In finite complex quantum mechanics, sharp signs and forward waits suffice to identify the finest independent grouping of the signs, allowing conserved sectors, initial correlations and unseen multiplicities. A dimension cap yields a finite test of exact means. With complete one-dimensional labels and connected motion, the extra sector and multiplicity disappear.
2. [Individual links](Graph.md). For a complete binary register with all single flips enabled and no simultaneous flips in its generator, the fourth and sixth coefficients of a measured return determine an intrinsic graph. [Finite precision](Precision.md) bounds two quantities that might remain unresolved.
3. [The sharp comparison](Four.md). Every compatible Pauli description contains those links. One can choose a description where every additional link spans at most four measured steps. Some systems require four. Arbitrary compatible controls can still produce descriptions with different apparent dimensions.

The first graph records influence over arbitrary times. Its connected components matter. The second graph records interactions detected at early orders. It resolves distances under stronger assumptions. The third object is a support graph for a chosen set of controls. Confusing these objects would produce a false universality claim.

## What a finite test can still guarantee

[Bounds on a whole history](Bound.md) uses an imperfect return and a randomly timed two-read test to limit the change in a record distribution when extra measurements are inserted. This requires tracial calibration, a genuine delay distribution and a fixed observation window. It does not require a frequency bound.

## Three independent checks on the interpretation

| Question | Result and distinct premises |
|---|---|
| [What if only the endpoints are accessible?](Ports.md) | With calibrated endpoint axes, faithful preparation and pair interactions of rank at least two, the initial order gives distance. Outside this class the same endpoint law can give distances three and four. |
| [What if the groups overlap?](Glue.md) | With identified factors and a shared reset, an overlap test and a variance bound constrain compatible laws. In a rotated exchange example two compatible laws first differ in the eighth derivative of an averaged return. |
| [Does a common weighted graph imply a common speed?](Cone.md) | A two-rail exchange chain admits speeds from zero to twice the hopping scale at fixed weights. A further measured coefficient and a rank condition recover the speed. Rail access controls detection at the front. |

The exchange examples have simultaneous changes of bits. They illustrate consequences of the wider programme and do not assume the single-flip theorem. A complete microscopic law, a universal light speed, gravity and the origin of observers remain open. All experiments here are synthetic.

## Verification

| Check | Source | Transcript |
|---|---|---|
| Missed influence and record distributions | [bound.py](bound.py) | [results](bound.txt) |
| Finite two-delay tests, silent sector, random preparation | [split.py](split.py) | [results](split.txt) |
| Interrupted coefficients and 420 phase changes | [records.py](records.py) | [results](records.txt) |
| Phase differences and sharpness checks | [sharp.py](sharp.py) | [results](sharp.txt) |
| Geodesic sum and change of apparent dimension | [paths.py](paths.py) | [results](paths.txt) |
| Coefficient error intervals | [precision.py](precision.py) | [results](precision.txt) |
| Exact classification risk bounds | [decision.py](decision.py) | [results](decision.txt) |
| 80 local Aer circuits, including [OpenQASM 3](bridge.qasm) | [bridge.py](bridge.py) | [results](bridge.txt) |
| Endpoint access and tree reconstruction | [ports.py](ports.py) | [results](ports.txt) |
| Compatibility and loop sign | [glue.py](glue.py) | [results](glue.txt) |
| Propagation and receiver windows | [cone.py](cone.py) | [results](cone.txt) |
| Supporting algebra and error identities | [Signal.lean](Signal.lean) | [axioms](Signal-log.txt) |
| Graph, phase and counting lemmas | [Common.lean](Common.lean) | [axioms](Common-log.txt) |

The two Lean files cover 17 supporting statements. The full theorems are written proofs. The large example proving the sharp constant is an existence argument. The finite checks verify parts of that argument.

Unpack the directories together. Use Python 3.11.9 with NumPy 2.3.3 and assertions enabled. From a matching Mathlib project with Lean 4.37.0-rc2 use the second command for a strict comparison. Replace the example path with an absolute path.

~~~text
python -B path/to/Draft-R587/verify.py
lake env python -B path/to/Draft-R587/verify.py --strict --lean --qiskit
~~~

[Verifier](verify.py) · [SHA-256 manifest](SHA256SUMS.txt)

By default ten Python checks follow the inventory and digest checks. The full replay includes the eleventh, the ideal Aer simulation, and verifies both Lean transcripts with warnings treated as errors. QISKIT_PYTHON can specify the separate interpreter, here with Qiskit 2.6.3, qiskit-aer 0.18.4, qiskit-qasm3-import 0.6.0 and NumPy 2.4.6. Floating output can differ by platform. Run the replay in a fresh unpacked folder. No physical device, provider credentials or cloud execution are needed.
