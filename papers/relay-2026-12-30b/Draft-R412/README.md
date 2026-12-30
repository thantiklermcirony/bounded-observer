# How long must an observer keep asking?

**Daniel John Murray · Bounded Observer R412 · 30 December 2026 · Local review draft**

Two systems give the answers **2, 1, 1, 1**. Is the next answer forced to be 1? It depends on which restriction the observer has independent grounds to trust.

| Independent premise | Finite test in the mathematical model | What is established |
|---|---|---|
| At most r independent future response functions | Obtain every complex return through word length 2r − 1. Recover a minimal linear model, then check a finite trace fit. | Sharp maximum acquisition depth for integer total N ≥ r ≥ 2. |
| Positive single-journey Gram kernel, with no memory bound | Compare all labelled words through N² actions in each slot with a candidate N-dimensional trace model. | Sufficient for a generating alphabet with idle. In the one-letter self-reversing case 2N scalar steps suffice and are necessary. |
| Neither premise | A change at a later unqueried word can defeat any finite list. | The observed prefix alone cannot supply a global promise. |

[Full proof and limits](Depth.md) · [Rank test in Lean](Finite.lean) · [Report](Finite-log.txt) · [Positive-realization test in Lean](Extension.lean) · [Report](Extension-log.txt)

The two Lean equivalences use the original exchange law. The first assumes a given linear realization and uses lengths strictly below r + N² for the fit. The second assumes the inner-product realization and needs no dimension bound on that competitor. The reductions to these inputs and the sharp lower bounds are written arguments. The [45 rational comparisons](length.txt) and [90 integer comparisons](extra.txt) are exact model checks. No inference from noisy human or laboratory data is claimed.

## Replay

Run `python -B verify.py --numeric` from this directory. Add `--lean PATH_TO_PREPARED_FORMAL --earlier PATH_TO_RELAY` to compile the proofs. Use the built [One Law formal project](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal) and [the 29 December collection](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-29). The checker verifies and rebuilds the two older Lean modules from their original locations.

[Checks](verify.py) · [Digests](SHA256SUMS.txt) · [Replay receipt](../R412-replay.txt) · [What this changes](../Where-we-stand-R412.md)
