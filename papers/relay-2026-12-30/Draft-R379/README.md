# Can one observer ask the same question of every device?

**Daniel John Murray · Bounded Observer · R379 local review · 29 December 2026**

[Six-call theorem](Six.md) · [Five-call counterexamples and reset](Parity.md) · [Earlier paper](../Draft-R378/Memory.pdf) · [Mathematical background](../Draft-R378/README.md)

## The finding

A finite device promises to give a fresh answer on every use. It has just enough hidden memory to look perfect for four uses in either of the two calibrated qubit models. The fifth use must reveal a discrepancy to someone who knows how it works. Yet **any one yes-or-no test chosen in advance can be fooled on the fifth use** by some device in the class.

At six uses there is a test that gives a different probability for every such mechanism compared with the ideal, without knowing which one was built. Compare six records with the same six records shifted by one. The finite device stops losing overlap. The ideal keeps losing it. A second version tolerates a small error in the initial four uses.

The distinction concerns probabilities. A person observing one answer cannot confidently decide between the two explanations. The 14-call construction in the longer note explains how four interventions can reset the reservoir and isolate an earlier record. The six-call construction reaches the minimum horizon using a different calculation.

## The assumptions that carry the result

A two-level port, the same joint unitary every time, a specified minimal maximally mixed reservoir, independent feeding of the port, a strong initial guarantee on the first four calls and a fixed-order tester. The chosen target is real-basis dephasing or complete replacement by the maximally mixed state. The observer has calibrated controls. A larger hidden system or an observer restricted to fewer measurements changes the problem.

## How to inspect this copy

Extract the whole directory before opening the notes. In each of the two study folders run `python -B verify.py --numeric` from a trusted copy with NumPy installed. For a fresh Lean compile add `--lean PATH_TO_BUILT_FORMAL_WORKSPACE`. See the [R378 build instructions](../Draft-R378/README.md). The checks are independent of a network once the toolchain and formal workspace are present.

The R379 modules cover selected arguments in the [binary test](Order.lean), [reset](Reset.lean) and [cycle calculation](Cycle.lean). [Simulation source](parity.py) · [Recorded output](parity.txt). The complete experimental interpretation and proofs require independent review. These are mathematical models. No hardware experiment is reported.

The public edition through R362 is [on GitHub](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md).
