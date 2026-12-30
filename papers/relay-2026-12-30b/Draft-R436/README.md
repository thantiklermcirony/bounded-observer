# How much evidence does repeating a test add?

**Daniel John Murray · Bounded Observer R436 · 30 December 2026 · Local research draft**

[Interactive comparison](index.html) · [Plain-language overview](../Where-we-stand-R436.md) · [Previous result](../Draft-R435/Window.md) · [Replay](../R436-replay.txt)

One system can give the same wrong impression again and again. [The theorem](One.md) gives the exact worst-case chance of missing a specified error after a fixed number of visits when an inaccessible part of the system can retain information. Both the strategy and the matching obstruction are explicit. The result concerns a scheduled test, with different resources from the long-window problem in R435.

| Read | What is established | Reproduce |
|---|---|---|
| [One system, many visits](One.md) | Optimal worst-case risk with hidden memory, a fixed known duration and controlled access | [Counts](reuse.py) · [Transcript](reuse.txt) |
| [How one quiet result changes the next](Chain.md) | A bound for a persistent quantum state and for several distinct ways of passing a test | [Simulations](refresh.py) · [Transcript](refresh.txt) |
| [A small joint record](Label.md) | Combine the decision with a prepared correlation. Extend the earlier unknown-time design to repeated visits with extra controls | [Bell labels](bell.py) · [Transcript](bell.txt) |
| [A finite record](Prefix.md) | Two systems can agree on every short experiment. A dimension bound can determine the future of one repeated test | [Exact comparisons](prefix.py) · [Transcript](prefix.txt) |
| [Prior results and limits](Context.md) | Classical precedent, relation to entanglement fidelity and why eigenvalues alone can fail | [One example](refresh.txt) |

## What Lean establishes

* [Copies.lean](Copies.lean) · [Compiler report](Copies-log.txt). Eleven statements check the projection bound, repetition estimates, missed mass, label threshold and independent binary flag lower bound under explicit assumptions.
* [Mixing.lean](Mixing.lean) · [Compiler report](Mixing-log.txt). Eleven statements include the repeated contraction bound for a real Hilbert space after specifying the compression, identity direction and norm conditions.

The identification with accessible quantum operations, the adversarial model, adaptive lower bound, several-outcome extension and resource interpretation remain written proofs. The checks use synthetic finite systems. We assume a hidden state initially at normalized identity, intervening memoryless channels with the stated contraction, and trusted preparations and operations. These assumptions need separate physical justification.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
