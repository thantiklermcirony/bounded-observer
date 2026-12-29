# What can parts of a world learn by exchanging places?

**Daniel John Murray · Bounded Observer · R388 · 29 December 2026 · Local research edition**

[Start with the two clocks](Twins.md) · [Central theorem](Motion.md) · [Previous problem](../Draft-R387/Boundary.md)

The question is how an observer can infer the parts of a system, their interactions and the law by which they move, without choosing local coordinate axes in advance. This edition gives a single route through those three questions under explicit finite quantum assumptions. It also gives tests using fewer resources in special cases.

**Main result.** Under the exchange identifications and coherent comparisons of [Motion](Motion.md), the same predictions arise precisely from a common change of local bases and a computable set of hidden fields shared by every kind of carrier. After removing scalar energies, if that set is zero, all generators are determined up to a common product basis. Interactions between parts survive the ambiguity. Which parts exchange, what constitutes a copy and how the time intervals are defined all matter. The theorem classifies what can be inferred about a supplied family of systems. Deriving the particular laws of nature is a further question.

## Reading and verification

| Question | Written result | Calculation and output |
|---|---|---|
| Can two clocks distinguish a line from a triangle? | [Twins](Twins.md) uses two middle exchanges or a permanent link. | [twins.py](twins.py) · [Output](twins.txt) |
| What establishes the individual parts? | [Parts](Parts.md) turns exact exchange-channel comparisons on overlapping copies into tensor factors. | [parts.py](parts.py) · [Output](parts.txt) |
| Which groups interact? | [Contacts](Contacts.md) extracts support weights, including many-body interactions, from two sets of exchange readings. | [contacts.py](contacts.py) · [Output](contacts.txt) |
| What of the generators is recoverable? | [Motion](Motion.md) classifies all indistinguishable finite families for the stated coherent controls. | [motion.py](motion.py) · [Output](motion.txt) |
| When can one clock calibrate another? | [Three](Three.md) recovers two nonparallel qubit generators with three carriers and sign readings. | [three.py](three.py) · [Output](three.txt) |
| What if every mark requires a conserved charge? | [Bank](Bank.md) forces a common supplier under pairwise coupling and quantifies a chain's cost. | [bank.py](bank.py) · [Output](bank.txt) |

The comparison contracts differ. The line test needs specified physical access to the middle bits, even when the words stay legal before and after the test. The structural theorem about parts assumes the ability to verify full quantum channels. The contact and three-carrier tests assume repeatable projective readings of the exchange sectors. The full motion theorem uses path interference, arbitrarily many finite copies and calibrated controlled permutations. The charge calculation concerns particular hardware for one clock. There is no assumption that the simpler tests can verify every premise of the stronger ones.

## What is machine checked

* [Orbit.lean](Orbit.lean) derives the equivalence between agreement of iterated commutators of a family of observations and commutation with the successive brackets of the generator difference. It works for every finite order in an associative ring. [Five named statements](Orbit-log.txt)
* [Shared.lean](Shared.lean) verifies the largest invariant subspace construction, the orthogonal projection argument and the strict minimum given its hypotheses. [Four statements](Shared-log.txt)
* [Score.lean](Score.lean) verifies parity cancellation, the local sign algebra, nonnegative contact and gap implications and two-point moment identities. [Seven statements](Score-log.txt)

These steps do not mechanize the full proofs. In particular the tensor factorization, orbit separation, operational implementations, charge arguments and physical interpretation are written mathematics. The three-carrier orientation coefficient uses an exhaustive integer polynomial calculation justified in the paper. Other scripts include numerical checks. All comparisons are synthetic. No laboratory validation or independent scientific review is represented.

## Reproduce

Extract the complete archive. Keep the sibling directories referenced in the papers, including Draft-R370, Draft-R373, Draft-R374, Draft-R383, Draft-R386 and Draft-R387. Use Python 3.11.9 with NumPy 2.3.3, assertions enabled, and the [pinned Lean and Mathlib environment](../Draft-R383/README.md) for the final command. In Draft-R388 run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
~~~

[Verifier](verify.py) · [Digests](SHA256SUMS.txt). The first command checks the saved reports, files and local links. The second repeats the six calculation logs, including exact tests. The last recompiles the three Lean modules in a fresh temporary directory. The earlier kernel sources are checked against their reference digest as an environment check. These three modules import Mathlib alone.
