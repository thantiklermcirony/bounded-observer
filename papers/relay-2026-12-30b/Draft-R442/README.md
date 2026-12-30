# When is the strongest test?

**Daniel John Murray · Bounded Observer R442 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R442.md) · [Change the test time](index.html) · [Replay](../R442-replay.txt) · [Fixed hazard](../Draft-R441/README.md)

An examiner can wait to collect a longer history. Each extra visit also risks ending the run. In a finite quantum model we can solve for the most revealing time and the cost of imitating every permitted experiment.

1. [The theorem](Main.md). At warning probability of order one over the horizon, the maximum entropy per visit is weighted by the fraction of the run the examiner can use before the surviving branch falls below the error budget.
2. [The optimization](Dual.md). A single choice of weights covers every adaptive user at a rate above the threshold. Some endpoint limits require arbitrarily large slopes.
3. [The binary example](Model.md). Two unequal survival factors yield a Fibonacci count and three precision regimes. [Code](model.py) · [Results](model.txt).
4. [Physical time](Time.md). Bounded interaction strength during shorter visits can make a large memory unnecessary. Two instruments with identical warning times can have very different quiet outputs. [Code](time_scale.py) · [Results](time_scale.txt).

[Budget.lean](Budget.lean) · [Report](Budget-log.txt). Seven Lean statements cover finite scalar bounds, strict feasibility, elimination of the prefix variable and the constant-hazard optimum. The quantum construction, convex separation, limits and physical examples are written mathematics. The calculations are synthetic. A natural source of the assumed dynamics remains to be established.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
