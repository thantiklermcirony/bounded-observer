# Can an observer measure the interactions from inside?

**Daniel John Murray · Bounded Observer R428 · 30 December 2026 · Research draft**

[Overview](../Where-we-stand-R428.md) · [What the switches tell us](../Draft-R427/README.md) · [Replay](../R428-replay.txt)

This study separates two questions about a diagram. Which operations could we drive with a fixed budget? Which terms are actually present when we leave the machine alone? The answers need not coincide.

## Which interactions run?

* [The sign theorem](Signs.md) begins from one-site records of fixed motion. With identified spin axes in a closed qubit system and terms on at most two sites, time derivatives through order six suffice generically to recover the generator up to scalar energy and one common interaction sign per interacting component. A joint output resolves that sign. Rank-one edges can conceal even the graph. [Integer calculation](signs.py) · [Output](signs.txt).
* [A sharper reconstruction](Girth.md) removes the generic qualification when all edge matrices are invertible and the graph has no triangles or four-cycles. It gives a direct method of reading relative signs, a separation bound and a proof of failure through order five. [Exact checks](girth.py) · [Output](girth.txt).

## Which interactions are available?

* [The response order](Response.md) relates an observable small-time exponent to the number of additional vertices needed to connect a set. This uses a different experiment with bounded and independently reversible controls. [Graph enumeration](trees.py) · [Output](trees.txt).
* [Exact pulse sequences](Exact.md) give a matching order for implementing a small rotation, with explicit duration bounds. [Rotations and the path versus star test](pulses.py) · [Output](pulses.txt).

[Eight Lean statements](Sites.lean) and [axiom report](Sites-log.txt) check inversion of the three by three cofactor matrix up to sign, the support counting inequalities and the small-order parity constraints. The operator arguments, recovery from sixth derivatives, graph theorem and pulse constructions are written proofs. The numerical examples use generated data and establish no physical realization or priority.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
