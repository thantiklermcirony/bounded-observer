# When can a visitor trust one bit?

**Daniel John Murray · The Bounded Observer · R422 · 30 December 2026 · Local follow-up**

[Overview](../Where-we-stand-R422.md) · [Previous study](../Draft-R421/README.md) · [Replay](../R422-replay.txt)

[R421](../Draft-R421/Window.md) classified probability curves a finite instrument can make available during an interval, allowing increasingly complicated controls. This follow-up asks what has to grow.

1. [A small reader](Local.md). Even an arbitrarily large surrounding system cannot give arbitrary accuracy for two different probabilities at a fixed deadline if interactions remain bounded and the observer reads only a fixed number of sites. The proof gives a positive, often very small, error floor.
2. [A switch on one link](Chain.md). Allow more time. With a bounded energy range on the occupied subspace, there are matching upper and lower orders for the time required. Whether the reading interval occupies a fixed fraction of the experiment or only a fixed number of seconds changes that order.
3. [Uncertainty in the setting](Bands.md). What matters in a second model is the larger of the relative timing error and the setting uncertainty. The lower bound from varying the setting survives arbitrary background evolution. The matching construction lets the signal affect every link.

These are conditional statements about finite quantum models. The three sets of assumptions differ. The switch is a supplied input. No measurement, outside referee report or derivation of a fundamental constant is claimed.

## Reproduce

[Chain and interpolation checks](local.py) · [Output](local.txt) · [Tolerance checks](bands.py) · [Output](bands.txt).

[Local.lean](Local.lean) checks four supporting inequalities for support growth, launch error, propagation and a constant answer. [Report](Local-log.txt). [Bounds.lean](Bounds.lean) checks five steps for parameter bands, interpolation, the crossover and the largest link. [Report](Bounds-log.txt). The analytic and operator arguments are written proofs.

Use `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Use `--lean PATH_TO_PREPARED_FORMAL` for the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep R421, the overview and the replay receipt next to this folder. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
