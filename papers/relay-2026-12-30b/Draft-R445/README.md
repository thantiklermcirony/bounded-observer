# What happens when a record is only partial?

**Daniel John Murray · Bounded Observer R445 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R445.md) · [Replay](../R445-replay.txt) · [Fully distinguishable records](../Draft-R444/README.md)

A stopping rule can reproduce survival on every input string and still lose interference. The construction here stores a sparse selection of basis outcomes. Other visits preserve some coherence. Both behaviors must fit in one closed experiment.

| Read in order | Result |
|---|---|
| [A failed stopping rule](Limit.md) | A two-visit event has a sharp discrepancy even with the most favorable allowed corrections. |
| [Main theorem](Main.md) | Dimension and initial entropy trade off according to a single record entropy curve for this qubit model. |
| [One laboratory](Lower.md) | A finite family of tests constrains the starting spectrum even when the records overlap. |
| [Sparse marks](Laboratory.md) | A finite threshold table and a laboratory size estimate. |
| [Two phase lists](Sampling.md) | A second construction when the entropy of the surviving records is the tighter constraint. |
| [Test the gate](Circuit.md) | Skipping the Fourier step breaks the two-list simulation. |

[Marker.lean](Marker.lean) · [Six statements](Marker-log.txt) on scalar weights and budgets. [Exact arithmetic](limit.py) · [Results](limit.txt). [Register simulation](fourier.py) · [Results](fourier.txt).

The full rate theorem is a written argument for review. Numerical examples are synthetic. We assume the channel family and available tests.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
