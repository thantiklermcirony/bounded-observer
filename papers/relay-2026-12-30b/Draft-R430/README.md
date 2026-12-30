# Testing a proposed interaction law on a forest

**Daniel John Murray · Bounded Observer R430 · 30 December 2026 · Local research draft**

[Overview](../Where-we-stand-R430.md) · [Previous study](../Draft-R429/README.md) · [Replay](../R430-replay.txt)

[The main paper](Forest.md) compares a proposed law on a graph without cycles to an arbitrary finite Hamiltonian, including possible hidden sites. It uses exact one-spin trace derivatives and one additional signed coefficient per proposed link. Section 5 explains why the first attempt to omit the joint check failed.

* [Calculation](forest.py) and [output](forest.txt) test the equality case on 19,683 integer matrices, 29 exact families of slices, a four-spin counterexample and two spectator controls.
* [Leaf.lean](Leaf.lean) and [the axiom report](Leaf-log.txt) cover the three by three sum of squares, its equality case, finite saturation and cancellation of one nonzero tested entry. These five statements do not formalize the full argument on a graph. The operator decompositions, inductive proof and measurement interpretation are written arguments.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
