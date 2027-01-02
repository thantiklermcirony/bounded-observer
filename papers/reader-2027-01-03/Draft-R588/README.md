# R588 · From comparisons to a law of motion

**Bounded Observer · 2 January 2027 · Local research draft for review**  
[Plain guide](../Where-we-stand-R588.md) · [Interactive experiments](../R588-comparisons.html) · [Strict replay](../R588-replay.txt) · [R587](../Draft-R587/README.md)

Begin with [the two-spin experiment](Experiment.md). Every sequence of individual readings agrees for two laws. At a calibrated wait a single coherent comparison gives opposite, certain predictions. The two circuits, control, derivation, simulator and exact finite Lean calculation are included.

## The main result

[Which questions determine the law?](Law.md) gives a necessary and sufficient criterion for the proposed instruments to identify **every** finite Hamiltonian on a complete set of rank-one labels. The generator can change multiple bits simultaneously. Arbitrary missing transitions, degeneracy, complex phases and diagonal energies are allowed. A collision between signatures of two unordered pairs of records defeats the universal guarantee. Conversely distinct signatures allow reconstruction from interrupted probabilities up to exactly described equivalences. This is an inverse problem in quantum mechanics. It does not select a unique law of nature from boundedness.

| What can be recovered? | Evidence and limits |
|---|---|
| [Sufficient questions](Readers.md) | A Lean-checked equivalence for parity readers. Four bits require nine masks in the universal problem. The necessity direction allows disconnected motion. |
| [Relative orientation](Chain.md) | In an independent-spin model a path of comparisons can link the senses of two local motions across intermediate sites. A deterministic product illuminates the difference between measurement links and free propagation. |
| [The initial state](State.md) | Either full tomography or precisely the real symmetric part in a suitable basis. A below-average energy promise can orient a nonreal law. Two distinct passive preparations agree on every accessible effect in the exceptional class. |
| [Interaction distances](Maps.md) | On connected configuration graphs the cost of changing one bit and restoring the rest controls the quality of a selected interaction map. A linear dependence is necessary. A family reaches the bound for the stated procedure. |
| [Particle exchange](Exchange.md) | In one fixed-filling family the available occupation readings already suffice. A weighted junction gives a probability-one versus probability-zero experiment. A conditional phase can imitate the exchange sign. |

## When can this law support an observer?

The following three studies address different, explicit extra premises. They can be joined on their common model, as in the last row. They are not successive deductions from the signature criterion.

| Question | Result |
|---|---|
| [What selects a common speed?](Metric.md) | A proposed equilibrium rule on a cubical hopping system selects destructive interference and staggered rest terms at high temperature. With a common hopping budget and specified scaling it gives a common limiting cone. It leaves the graph, objective and mass inputs unexplained. |
| [Was an earlier record necessary?](Memory.md) | Nine interventions per cue determine the best performance over local qubit operations erasing that cue. A common cause defeats the simpler blank-replacement test. A physical relay makes continued transmission depend on record quality. |
| [Can a necessary record reach its decision in time?](Horizon.md) | A channel singular value fixes the exact surviving distinguishability needed to meet a specified operational threshold, including loss. Under the wave model the same cone bounds that task. A 364-trial calibration can also decline to decide. |

## Reproducibility

| Calculation | Source | Output |
|---|---|---|
| 120 local Aer circuits and analytic controls | [wheel.py](wheel.py) | [transcript](wheel.txt) |
| Parity chain | [chain.py](chain.py) | [transcript](chain.txt) |
| Mixed-derivative inversion | [restore.py](restore.py) | [transcript](restore.txt) |
| Reader catalogues and pair filters | [readers.py](readers.py) | [transcript](readers.txt) |
| Real and complex effect spaces | [state.py](state.py) | [transcript](state.txt) |
| Sharp distance examples | [maps.py](maps.py) | [transcript](maps.txt) |
| Exchange and pulse controls | [exchange.py](exchange.py) | [transcript](exchange.txt) |
| Position measurements and variational checks | [metric.py](metric.py) | [transcript](metric.txt) |
| Erasures, partial information and relay | [memory.py](memory.py) | [transcript](memory.txt) |
| Channel optimum and propagation | [horizon.py](horizon.py) | [transcript](horizon.txt) |
| Integer Taylor bounds and binomial decisions | [arrival.py](arrival.py) | [transcript](arrival.txt) |
| Parity catalogue criterion | [Readers.lean](Readers.lean) | [axioms](Readers-log.txt) |
| Two-spin prediction and threshold algebra | [Perfect.lean](Perfect.lean) | [axioms](Perfect-log.txt) |
| Shell count and range lemmas | [Radius.lean](Radius.lean) | [axioms](Radius-log.txt) |

The 18 Lean declarations cover specified parts of the arguments. The full inverse, local geometry, exchange, equilibrium and observer results are written proofs. Tests use synthetic systems. No biological, cosmological or hardware observations are reported here.

Unpack the directories together. From Python 3.11.9 with NumPy 2.3.3 and assertions enabled, run the first command for the ten ordinary checks. For strict replay from a matching Mathlib project use the second, replacing the example path with the absolute verifier path. The QISKIT_PYTHON variable can select a separate interpreter. The replay used Qiskit 2.6.3, qiskit-aer 0.18.4, qiskit-qasm3-import 0.6.0 and NumPy 2.4.6 for wheel.py, and Lean 4.37.0-rc2. Different platforms can change floating-point output. No hardware or provider access is needed.

~~~text
python -B path/to/Draft-R588/verify.py
lake env python -B path/to/Draft-R588/verify.py --strict --qiskit --lean
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Plus circuit](plus.qasm) · [Minus circuit](minus.qasm)
