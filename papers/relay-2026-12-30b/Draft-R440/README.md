# Can a slightly imperfect clock still identify a laboratory?

**Daniel John Murray · Bounded Observer R440 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R440.md) · [Replay](../R440-replay.txt) · [Exact laboratory](../Draft-R439/Room.md)

An experiment that depended on perfect identities would be hard to justify with real measurements. R440 quantifies how several return errors constrain a proposed laboratory within a finite quantum world.

1. [Dimension](Threshold.md). If one control closes exactly after the specified number of steps, the best possible twisted commutation error has a sharp arithmetic threshold. Requiring the second period as well can raise it.
2. [Control repair](Repair.md). Small period and commutation errors give explicit nearby controls on a tensor factor. The construction keeps the ambient room fixed and isolates at most one incomplete group of levels.
3. [A reading](Record.md). Extra commutator measurements certify the port interaction, and a state-dependent bound propagates errors into an event probability. One exceptional block shows why an average error can conceal certain failure.

[Counts.lean](Counts.lean) · [Report](Counts-log.txt). Ten Lean statements cover cyclic counts, their variation and divisibility. [Threshold check](threshold.py) · [Output](threshold.txt). [Control repair and word tests](repair.py) · [Output](repair.txt).

The operator arguments and their application are written mathematics for review. The checks are synthetic. We assume the representation, unitary controls and calibrated errors on specified returns. These data do not identify a unique physical universe.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
