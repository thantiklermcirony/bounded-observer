# R585 · How much can a local observer infer about a whole system?

**Bounded Observer · 2 January 2027 · Local research draft**  
[Plain guide](../Where-we-stand-R585.md) · [Interactive experiments](../R585-five.html) · [Strict replay](../R585-replay.txt) · [Previous edition](../Draft-R584/README.md)

Start with [the fifth visit](Five.md). Two stationary five-qubit preparations have the same energy and give identical records in every allowed experiment with up to four visits to one end. A fifth visit at the right time separates them. The reason can be seen by counting the independent modes touched by the instrument. [Contact](Contact.md) derives the exact optimum with a single pointer for fixed visits, then relates it to the leading signal from a continuously coupled sensor.

For the main identification argument read [Balance](Balance.md) alongside [Switches](Switches.md). This pair separates what the absence of extractable work implies locally from the additional preparation assumption that makes it a global law. The graph of interactions is an output in the positive result. The subsystem labels and a common evolution remain inputs.

## Reading order and tests

| Question | Written argument | Calculation | Output |
|---|---|---|---|
| When do all the local clocks determine the interactions? | [Balance](Balance.md) | [measurement test](measure.py) | [values](measure.txt) |
| Can this be tested at positive times with finite error? | [Measure](Measure.md) | [signs and bounds](measure.py) | [values](measure.txt) |
| Can joining two switches reverse the energy prediction? | [Switches](Switches.md) | [cycles](switches.py) | [values](switches.txt) |
| How many controls force one rate? | [Reach](Reach.md) | [cut sets](reach.py) | [values](reach.txt) |
| How much work can the hidden correlations store? | [Size](Size.md) | [moments](sizes.py) | [values](sizes.txt) |
| What can one switch detect in a connected array? | [Ports](Ports.md) | [arrays](ports.py) | [values](ports.txt) |
| Can every short experiment miss extensive work? | [Horizon](Horizon.md) | [histories](horizon.py) | [values](horizon.txt) |
| How fast can one end transfer a whole state? | [Chain](Chain.md) | [transfer](chain.py) | [values](chain.txt) |
| When does one more visit make a difference? | [Five](Five.md) | [records](five.py) | [values](five.txt) |
| What is the best signal through a bounded sensor? | [Contact](Contact.md) | [pulse and continuous calculations](contact.py) | [values](contact.txt) |
| Do circuit and matrix calculations agree? | [Six-switch circuit](joined.qasm) | [both experiments in Aer](joined.py) | [values](joined.txt) |
| What must a closed supply of fresh calls contain? | [Supply](Supply.md) | [sectors](supply.py) | [values](supply.txt) |
| How long can a recoverable record grow? | [History](History.md) | [lifetimes](history.py) | [values](history.txt) |
| Can a reversible observer keep up? | [Tape](Tape.md) | [overflow records](tape.py) | [values](tape.txt) |
| Can an internal clock operate an unknown instrument? | [Autonomy](Autonomy.md) | [finite clock](autonomy.py) | [values](autonomy.txt) |
| How strong must the observer be? | [Spectral](Spectral.md) | [strength](spectral.py) | [values](spectral.txt) |

The last five notes develop distinct resource models from [R584](../Draft-R584/README.md). In particular, the unknown instrument in the finite clock calculation has different dynamics from the five-qubit chain. Its bounds cannot simply be transferred.

## Formal scope

These are supporting scalar reductions. The matrix, control, combinatorial and asymptotic arguments in the notes are written proofs offered for review. The calculations check examples and limiting cases. They do not formalize the written proofs.

| Subject | Lean | Dependencies |
|---|---|---|
| Thermal cancellation, common scale and inequalities | [Balance](Balance.lean) | [log](Balance-log.txt) |
| Work sign, probabilities and recurrence | [Switches](Switches.lean) | [log](Switches-log.txt) |
| Approximation and energy bounds | [Horizon](Horizon.lean) | [log](Horizon-log.txt) |
| Parity and timing margins | [Visits](Visits.lean) | [log](Visits-log.txt) |
| Time exponents and contact coefficients | [Contact](Contact.lean) | [log](Contact-log.txt) |

## Reproduce

Unpack all directories together. Run Python with assertions enabled. For the second command, work in a Mathlib environment matching Lean 4.37.0-rc2 and use an absolute path to the verifier.

~~~text
python -B path/to/Draft-R585/verify.py
lake env python -B path/to/Draft-R585/verify.py --strict --qiskit --lean
~~~

The [verifier](verify.py) checks the [file manifest](SHA256SUMS.txt) and runs 14 calculations by default. The full run adds the fifteenth calculation in local Qiskit Aer and checks all five Lean transcripts with warnings as errors. Strict mode requires matching numerical transcripts. Recheck any platform-dependent floating-point differences. The original environment used Python 3.11.9 and NumPy 2.3.3. The optional QISKIT_PYTHON environment variable points to an interpreter with Qiskit 2.6.3, Aer 0.18.4, qiskit-qasm3-import 0.6.0 and NumPy 2.4.6. Otherwise the current interpreter is used.

The Aer calculation uses ideal states and gates. It includes no device run or physical calibration. The separate BO-QVC audit of folded noisy circuits has its own results and acceptance criteria.
