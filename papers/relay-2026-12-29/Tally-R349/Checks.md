# Tests and assumptions for the R349 supplement

[One bit and reset](Answer.pdf) · [Mathematical source](Answer.md) · [Universal counter](README.md) · [Main study](../Inside-R349/README.md) · [Manifest](SHA256SUMS.txt)

Run **python -B verify.py** in Tally-R349 with the [same dependencies as the main study](../Inside-R349/Checks.md). From the reference Lean workspace use **lake env python -B PATH/verify.py --lean**, replacing PATH with the absolute Tally-R349 directory. This checks the local file hashes, the original study manifest and its listed files, markdown links, all three calculations and stored Lean dependencies. Lean mode also compiles each of the three independent formal files from source. The original study has its own [verifier](../Inside-R349/verify.py).

| Replay | Scope |
|---|---|
| [answer.py](answer.py) · [report](answer.txt) | Exact rational survey of all 216 timing triples. The 25-tick question and 54-tick recovery use direct propagation of the two ten-dimensional devices with a bit. Three phase offsets tested per layout. |
| [arithmetic.py](arithmetic.py) · [report](arithmetic.txt) | Integer calculation of the bond identity, state norm and modular relation across 2,500 prefixes. Direct long sign-only programs checked against the exact rotation recurrence. |
| [tally.py](tally.py) · [report](tally.txt) | 65 unitary examples at every stage through 32, a failure after leaking one bit, rational lower bounds and both layouts with one 17-state register and 144 physical propagation steps. |

| Formal module | What is checked |
|---|---|
| [Answer.lean](Answer.lean) · [6 statements](Answer-log.txt) | The calibrated phase, expansion of the experiment, and the restored signal and bit on the two promises. The assumptions include a normalized input functional, inverse relations on the specified vectors, one of the two overlaps, and reversal of the unrecorded circuit on the initial state. |
| [Congruence.lean](Congruence.lean) · [5 statements](Congruence-log.txt) | All entries of the integer incidence identity, propagation under the abstract signed relation, and the integer obstruction. The derivation of the reduced recurrence and its application to the physical state are on paper. |
| [Mix.lean](Mix.lean) · [6 statements](Mix-log.txt) | Orthogonal rotation and binomial merge. The circuit induction, dimension lower bound and approximate decoding guarantee are on paper. |

The 17 statements supplement the 69 in the main R349 study. No claim of formalizing every physical or algorithmic step is made. All calculations refer to mathematical models. Ordinary amplitude amplification, alternating projections and symmetric compression have substantial prior work. See the references in both notes. The new analysis here concerns this specified network, apparatus and readout question.
