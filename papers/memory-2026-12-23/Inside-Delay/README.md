# One reading, three futures

**Daniel John Murray · Bounded Observer · R20 · 23 December 2026 · Research in progress**

[Try the model](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Delay/index.html) · [R19 timer study](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/memory-2026-12-23/Memory-Timers/README.md) · [Main derivation](Room.md) · [Lean and reproduction](Checks.md) · [Exact counts](room.txt) · [Three-qubit test](Trial.md)

Three groups give identical odds when you sample one member. Let the members of each group interact. In one preparation about a third eventually occupy a level that was empty. In another **the level stays empty forever**. How could an observer have known which future to expect?

In this finite three-level model the missing information can be estimated by sampling **two different members of the same group**. That reveals how much the conserved amount per member varies between groups. The calculation gives an exact criterion. After mixing, the error of the prediction from the mean alone tends to zero with increasing group size if and only if that variance tends to zero. At a fixed total the absolute probability error is at most $2/n$ for $n\ge8$ members.

## How the pieces fit

| Question | Result | Where to check |
|---|---|---|
| Where could the reference probabilities in R17–R18 come from? | One exchange fixes equal spacing of a conserved local quantity and geometric stationary product probabilities. A specified preparation generates the earlier ratio 25:20:16. | [Contact and entropy](Source.md) · [Combined Lean result](Prepare.lean) |
| Can the same population be reused? | Random contact with dephasing gives two finite-size bounds and a measurable obstruction to pooling groups. | [Finite model](Room.md) · [Lean](Room.lean) · [4,161 exact cases](room.txt) |
| Can the laboratory identify the interaction? | Two ideal experiments agree on the reachable part of a finite system. One uses calibrated fields, the other a specified random clock. | [Argument](Law.md) · [Equivalence](Agreement.lean) · [Reconstruction](source.txt) |
| What happens to the stronger imitation of R15? | The old reading was 18.75% for both writers. A different timer score exceeds 0.230 for the direct writer and is zero for every fixed pair law on the same three qubits. Incorrect timing can invalidate the test. | [Derivation and trial plans](Trial.md) · [Exact elimination and simulations](delay.txt) |

## What remains supplied

We assume finite quantum dynamics, a decomposition into systems, a particular interaction, and access to the stated controls. Choosing the initial mean to match the earlier example was deliberate. The full interacting thermal state differs from the stationary product even in that example. A local logarithmic rule cannot, on its own, determine the interacting generator. The finite population also needs a mixing mechanism. Its random choices and suppression of coherence are physical inputs.

This is a conditional calculation with proposed tests. There are no laboratory observations in this study. The most direct next question is whether an autonomous system, including the degrees of freedom that supply mixing and store the record, can produce the same bound on a specified time window.

[Earlier clock and memory studies](https://github.com/thantiklermcirony/bounded-observer/tree/45f7fcb7d82ac498b1d0f46e1cc5905a28d626a8/papers/memory-2026-12-23) · [Reading order](https://thantiklermcirony.github.io/bounded-observer/records.html)
