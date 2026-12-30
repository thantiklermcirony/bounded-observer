# What kind of clock could give opposite answers?

**Daniel John Murray · The Bounded Observer · R416 · 30 December 2026 · Local research for review**

[Whole programme](../Where-we-stand-R416.md) · [R415 record](../Draft-R415/Record.md) · [Replay](../R416-replay.txt)

Two people watch the same device at random times. Their clocks pass a surprising number of checks against each other. The average delays match. The variances match. Even the first seven moments can match. Yet one observer can see a change every time and the other can see none.

There is a converse. If the delays are integer ticks from zero to eight and all seven moments match, perfect disagreement under the stationary binary model forces a flip at one tick and a return at two. **Only the frequencies visible to this measurement are constrained.** No shape of space or velocity is used. The time step, dynamics and measurement rule are supplied.

| Read in order | What to test |
|---|---|
| [1. A step, a clock and a calibration](Context.md) | Two timing distributions can agree to 1% on every rising step and give opposite predictions on a rotating bit. See the established precedents. |
| [2. Work backwards from the disagreement](Clock.md) | A finite formula for every allowed lag set, a common flip criterion on occupied frequencies, and a bound for imperfect contrast. [Rational checks](calibration.py) · [Output](calibration.txt) |
| [3. Which clock errors matter?](Jitter.md) | Run-wide and fresh errors with identical one-tick distributions can give contrast zero or 0.925763 under the specified timing models. A possible 48-run test is set out in advance. [Code](jitter.py) · [Output](jitter.txt) |

The calculations are synthetic and the experiments are proposals. The six results in [Calibration.lean](Calibration.lean) address the mixture, variation and stability inequalities. [Lean report](Calibration-log.txt). The full clock characterization and noise analysis are written arguments.

## Reproduce

Run `python -B verify.py --numeric` in this folder with Python 3.11.9 and the standard library. Add `--lean PATH_TO_PREPARED_FORMAL` for the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Preserve the relative locations of the study, the overview, receipt and R415. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
