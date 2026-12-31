# The memory cost of a quantum noise law

**Daniel John Murray · Bounded Observer R453 · 30 December 2026 · Local draft for review**

[Plain-language summary](../Where-we-stand-R453.md) · [Main theorem](Main.md) · [Earlier phase source](../Draft-R452/README.md) · [Verification log](../R453-replay.txt)

| Question | Argument | Calculation and saved output |
|---|---|---|
| Which rate can be defined directly from the observed law? | [Rate and centering](Rate.md) | [250 random representations](rate.py) · [Output](rate.txt) |
| Why does the naive stopping rule fail? | [Two finite counterexamples](Failure.md) | [Rational inequalities](ratio.py) · [Output](ratio.txt) |
| What should happen at the last slot? | [Cauchy average and positive common part](Cap.md) | [Channel tests](cap.py) · [Output](cap.txt) |
| Can a single finite Hamiltonian implement the construction? | [Ordered source extension](Cap.md) | [Driven decay with a reference](finite.py) · [Output](finite.txt) |
| Can an observer reach the rate without scheduled interventions? | [Alternating departure and return](Reset.md) | [Decay and reverse transitions](reset.py) · [Output](reset.txt) |
| Where does the work overlap prior research? | [Primary literature](Context.md) | [R452 comparison](../Draft-R452/Context.md) |

## Reading the tests

The finite calculation uses an entangled initial state, a two-level port with one lowering jump, a noncommuting laboratory Hamiltonian, a one-slot ordered source and 15 discrete offsets. Its count sectors are zero, one and more than one. The last sector is empty for this simulator. The reported trace distances are for that input with that count resolution. They are neither a supremum over laboratories nor tests of every possible arrival-time question. The separate reset calculations describe a laboratory attached to the effective Markov law. The two calculations do not constitute a single physical experiment.

[Rate.lean](Rate.lean) and its [seven reports](Rate-log.txt) check the scalar centering argument, uniqueness of a minimizing shift given its squared-distance cost, real and complex finite second-moment inequalities, the common-part probability estimate and two trajectory error estimates. They do not formalize the operator identities, Cauchy integral, finite source approximation, sharp asymptotic orders or empirical claims. R452 supplies separate [proofs and limitations](../Draft-R452/README.md).

## Reproduce

Keep the two study folders and their sibling guides and replay logs together. In this directory use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, and optionally the prepared Lean and Mathlib environment specified by [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

Saved output is checked at the printed precision. Different numerical-library versions can change the last digits. The [verifier](verify.py) and [manifest](SHA256SUMS.txt) cover this directory. Run the corresponding verifier in R452 to reproduce its separate calculations.
