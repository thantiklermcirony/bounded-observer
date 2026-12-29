# Can four journeys answer a question that random visits miss?

**Daniel John Murray · R410 · 30 December 2026 · Research draft for review**

A fixed limit on the size of a device helps if the observer can reuse parts of a journey. Even with a size limit, independently jittered visits can miss a whole family of discrepancies.

1. [The bound and a reconstruction](Routes.md) apply to correlated comparisons, including a return which has probability zero under independent sampling. [Classical and complex tests](routes.py) · [Transcript](routes.txt)
2. [The obstruction](Blind.md) hides an order-one change between fixed knots using one extra qubit and increasingly rapid oscillations. [Hamiltonian checks](oscillator.py) · [Output](oscillator.txt)
3. [The experiment](Interval.md) uses four distinct ages with the same sum across the diagonals. Shared timing restores a nonzero signal. [Checks](timing.py) · [Output](timing.txt)
4. [Lean](Routes.lean) proves the fourth-power test directly from the original One Law. [Seven compiler reports](Routes-log.txt). The timing, reconstruction and statistical arguments are on paper.

Run `python -B verify.py --numeric` with Python 3.11 and NumPy 2.3.3. Add `--lean PATH` for the prepared One Law formal directory. [Manifest](SHA256SUMS.txt) · [Replay](../R410-replay.txt) · [Programme](../Where-we-stand-R410.md). All data are synthetic.
