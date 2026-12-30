# Testing whether interactions come in pairs

**Daniel John Murray · Bounded Observer R429 · 30 December 2026 · Research draft**

[Overview](../Where-we-stand-R429.md) · [Previous study](../Draft-R428/README.md) · [Replay](../R429-replay.txt)

[Read the proof](Order.md). One additional average over two-part measurements suffices to test the pair assumption using the singleton records of R428, provided those qubits are the whole system and the other preparation and dynamics assumptions hold. A hidden spectator can create a false pass. The paper gives both a counterexample and the stronger tests required in that situation.

[Dense numerical experiment](order.py) · [Output](order.txt) · [Lean](Pair.lean) · [Axiom report](Pair-log.txt)

The six formal statements check the elimination of the two averages, the polynomial coefficient, finite nonnegative bounds, the zero criterion and propagation of aggregate error. The matrix identities, physical interpretation of the measurements and noise model are on paper. The numerical test uses generated matrices.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
