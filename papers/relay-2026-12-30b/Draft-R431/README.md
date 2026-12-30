# How to test a proposed network of interactions

**Daniel John Murray · Bounded Observer R431 · 30 December 2026 · Research draft**

[Overview](../Where-we-stand-R431.md) · [Previous study](../Draft-R430/README.md) · [Replay](../R431-replay.txt)

Assume calibrated qubits, a normalized trace, a common clock and a finite static Hamiltonian. A proposed law has fields and pair interactions. Its rival may couple any number of the qubits to each other and to an arbitrary finite hidden system. Compare the signed singleton responses through second order, then ask how few additional directional first derivatives could certify the proposed active law.

| Question | Result | Check |
|---|---|---|
| Will any large entry work? | [A triangle where the largest entry fails on every link](Triangle.md) | [Source](triangle.py) · [Log](triangle.txt) |
| What if the graph has loops? | [One reading per link for invertible couplings in any 4-degenerate graph](Directions.md) | [Source](axes.py) · [Log](axes.txt) |
| Is the degree bound necessary? | [A fixed-axis criterion and dense examples](Condition.md) | [Source](condition.py) · [Log](condition.txt) |
| What if some couplings are singular? | [At most two readings per link for every graph and rank](Universal.md) | [Source](axes.py) · [Log](axes.txt) |
| What if the readings have errors? | [A square-root bound and sharp example for the invertible design](Stability.md) | [Source](stability.py) · [Log](stability.txt) |
| Is every exact test equally reliable? | [A different two-ended design has sharp fourth-root error. A singular-value test avoids it.](Tolerances.md) | [Source](tolerances.py) · [Log](tolerances.txt) |

[Row.lean](Row.lean) and [the axiom report](Row-log.txt) cover seven supporting results on the finite row error, saturation, orthogonal directions, column cost, cancellation and two triangle identities. The proofs for whole graphs, cofactor tests, noise bounds and experimental interpretation are written mathematics. All calculations use constructed examples.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
