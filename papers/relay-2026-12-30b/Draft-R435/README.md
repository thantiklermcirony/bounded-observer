# The cost of finding out that a law is wrong

**Daniel John Murray · Bounded Observer R435 · 30 December 2026 · Local research draft**

[Plain-language overview](../Where-we-stand-R435.md) · [Theorem](Window.md) · [Construction](Label.md) · [Checks](../R435-replay.txt) · [Try the preceding detector](../Draft-R434/index.html)

An instrument can carry very little initial order while containing many physical parts. In a finite quantum model we determine the limiting initial entropy deficit needed to reject a bad prediction reliably throughout a long interval, with no false signal for exact agreement. For a 5% miss ceiling the limiting infimum is **4.321928 bits**. Initial order and total experimental resources differ dramatically.

| Read | What this resolves | Reproduce |
|---|---|---|
| [Window theorem](Window.md) | The limiting cost and a tighter finite lower bound for uniform occupied states | [Checks](window.py) · [Output](window.txt) |
| [Exponential average](Sharpen.md) | A forward-time lower bound independent of the size of the apparatus. An external reset can defeat it | [Checks](sharpen.py) · [Output](sharpen.txt) |
| [A common label](Label.md) | One prepared condition and one final decision, with the number of replicas exposed | [Exact enumeration](label.py) · [Output](label.txt) |
| [A single cell](Cell.md) | How a mixed pointer supplies many rates and how a reverse test trades sensitivity for preparation | [Matrices](matrix.py) · [Output](matrix.txt) · [Reverse](reverse.py) · [Output](reverse.txt) |
| [Nine coefficients](Small.md) | A continuous window up to 65,535 minimum waits, checked by integer arithmetic | [Certificate](small.py) · [Output](small.txt) |
| [As the window grows](Scale.md) | Sharp leading number of pointer spins for this particular family of rates | [Construction](scale.py) · [Output](scale.txt) |
| [One chosen visit](Contrast.md) | The optimal deficit for changing one probability under unrestricted unitary comparison | [Checks](window.txt) |

## Exactly what Lean checks

* [Deficit.lean](Deficit.lean) · [Report](Deficit-log.txt). Ten statements prove the finite weighted entropy inequality, including zero entries and the complementary event.
* [Parity.lean](Parity.lean) · [Report](Parity-log.txt). Seven statements check identities and bounds for averages over independent fair signs.
* [Returns.lean](Returns.lean) · [Report](Returns-log.txt). Five statements check the finite inner product bound on returns, including a version with two families of vectors.

The physical identification of these quantities, matrix and exponential average proofs, asymptotic result and joint preparation are written arguments. The construction depends on [R434](../Draft-R434/Selector.md). It assumes a fixed proposal, static dynamics, specified control and readout, hidden systems initially maximally mixed and access to replicas. It is a test design within quantum mechanics, awaiting independent review and any physical test.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
