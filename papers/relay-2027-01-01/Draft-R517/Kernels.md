# What was checked?

[Guide](README.md) · [Verification driver](verify.py) · [Digests](SHA256SUMS.txt) · [Target statements](Questions.in) · [Settings](comparator.json) · [Comparison driver](compare.py)

## A direct theorem

The declaration **Inside517.Return.cycle** in [Return.lean](Return.lean) takes an R514 device, a positive weight-preserving linear transformation $T$ on its space, a normalized record $x$ and one scalar equality. It concludes the three-source multiplication table and the three facts $T^3x=x$, $Tx\ne x$, $T^2x\ne x$. The preceding Trine.signProduct lemma identifies the scalar as the weighted difference of the second sign means on the two first branches. The interpretation of bilinear weights as independent trials is a physical assumption.

The proof calls Trine.singleTrial and Clock.clock. Those proofs use the original Device and its record law from R514, whose proof uses the R510 file. The two earlier sources and their saved reports were copied intact. No dimension such as two or three is prescribed for the ambient space. The finite version assumes finite real dimension. The norm on this space supplies topology for closedness and is distinct from the derived comparison pairing.

| Module | Declarations | Scope |
|---|---:|---|
| [Base510](Base510.lean) · [log](Base510-log.txt) | 27 inherited | Faces, Jordan structure and positivity from the earlier finite theorem |
| [Inside](Inside.lean) · [log](Inside-log.txt) | 50 inherited | R514 device assumptions, arithmetic return, positivity and related lemmas |
| [Trine](Trine.lean) · [log](Trine-log.txt) | 15 new | Sign expectation, deficit identity, both directions of the sharp table criterion, and finite derivation of the quadratic inequalities |
| [Clock](Clock.lean) · [log](Clock-log.txt) | 6 new | Diameter endpoints by closedness and plus returns, fixed center and third step |
| [Return](Return.lean) · [log](Return-log.txt) | 4 new | Associative bound, idempotent cap, midpoint and the full period-three implication |
| [Arc](Arc.lean) · [log](Arc-log.txt) | 8 new | Sine-weighted path inequality, angular range, gap, uniqueness under the given recurrence and device specialization |

The new comparator challenge has 33 targets. It imports the prior Inside library. Both comparison tools inspect the new solution against those target types. A deliberately altered conclusion replaces the required third return by its negation. Con-leche must reject it. Target placeholders are only used to state questions for comparison and are never imported by the proof source. All 110 reported declarations are checked against the permitted axiom lists. A formal check cannot establish that any apparatus satisfies the device hypotheses.

The full disk interpretation, unrestricted-history reduction, approximate-law errors, continuous refinement, off-plane sharpness, statistical design, numerical examples and data interpretation are written arguments or calculations. The general path proof checks a recurrence with cap and center inequalities supplied. Its trigonometric substitution for the proposed path is on paper. The midpoint bound is directly connected to the trine table in Lean.

## Reproduction

In a trusted copy of this folder, keep assertions enabled. The local numerical replay used Python 3.11 and NumPy 2.3.3. The last command uses a prepared Lake environment with Lean 4.37.0-rc2, Mathlib built at revision 6ab08a033f29692d52a38863426c26b85ddbd89e and the toolchain's leanexport, con-leche and con-ron. The base sources are compiled first, then the dependent files, with warnings treated as errors.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

| Run | Saved result |
|---|---|
| [trials.py](trials.py) | [Exact sign laws, partition checks and prospective binomial cutoffs](trials.txt) |
| [clock_test.py](clock_test.py) | [State-vector test of the five-qubit circuit and exact classical rival](clock_test.txt) |
| [path_test.py](path_test.py) | [Off-plane paths, hidden blocks and perturbed trines](path_test.txt) |
| [optics.py](optics.py) | [Arithmetic on published central values](optics.txt) |

The [OpenQASM 2 example](trine.qasm) uses three data qubits and two independent ancillas. An ancilla in the zero state, a Hadamard, controlled swap, second Hadamard and Z readout implement a swap projection, with zero indicating plus. After the first controlled swap the second data register is never touched again. Deferring both ancilla readouts leaves the same joint probabilities because the first ancilla does not interact again. The replay script interprets the particular gates in this file using a direct state vector. It is a simulator, with no deployment, hardware noise or certification of a general QASM toolchain. Replacing the two positive-step rotations in the third register by a single inverse rotation would use foreknowledge of the ideal period and would weaken a test of actual step reuse.

AI tools assisted with derivations, internal checks and writing. There was no outside review or physical run of the proposed protocol.
