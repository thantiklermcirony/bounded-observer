# How much randomness must already be inside?

**Daniel John Murray · Bounded Observer R444 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R444.md) · [Interactive comparison](index.html) · [Replay](../R444-replay.txt) · [Pure start](../Draft-R443/README.md)

A device has to imitate fresh noise until a permanent warning, using only what is inside at launch. It may start with a mixture of states. How many private dimensions does it need, and how evenly must the starting probability be spread?

| Read in order | Result |
|---|---|
| [Theorem](Main.md) | Exact asymptotic tradeoff for binary complete dephasing, input-dependent survival and a bounded catalogue of closed laboratories. |
| [One laboratory](Entropy.md) | A common set of tests constrains the whole starting spectrum and yields a finite entropy bound. |
| [Reversible construction](Encoding.md) | Store a phase first, then a shift. Use the examiner limit when that costs less. |
| [Examples](Examples.md) | Equal hazards give an explicit formula and a check on the effect of tightening the accuracy. |
| [Two visits](Probe.md) | Opposite orders balance unequal survival. A proposed correlation measurement separates two sign models. |

[Rank.lean](Rank.lean) · [13 statements](Rank-log.txt) on word ranks and type sizes. [Tail.lean](Tail.lean) · [9 statements](Tail-log.txt) on sums of spectral weights and entropy. [Register enumeration](mixed.py) · [Output](mixed.txt). [Probability and spectrum checks](trade.py) · [Output](trade.txt).

The rate theorem and operator arguments are written mathematics for review. The calculations are synthetic. The two-visit probe alone cannot validate the entropy bound.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
