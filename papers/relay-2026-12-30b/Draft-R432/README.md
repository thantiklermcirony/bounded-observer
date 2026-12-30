# How much can a timed record certify?

**Daniel John Murray · Bounded Observer R432 · 30 December 2026 · Research draft**

[Overview](../Where-we-stand-R432.md) · [Previous study](../Draft-R431/README.md) · [Replay](../R432-replay.txt)

A proposed pair law predicts what a collection of identified spins will do. Could the observer check those predictions using short waits and measurements of at most two spins at a time, even when there is no upper bound on how fast a hidden system could move?

**Yes under a calibrated continuous timing and normalized trace contract.** A signed score assembled from the readings controls every later trace response of the observed system. The score can be estimated statistically. The calculation includes a counterexample for fixed lists of waits and a family where exact weighting becomes expensive.

| Read in order | What to check | Calculation |
|---|---|---|
| [A finite-time test](Filter.md) | A zero mean is equivalent to exact active agreement. A copy-and-swap argument bounds prediction error from a small mean. | [Source](filter.py) · [Output](filter.txt) |
| [Cost of exact interpolation](Cost.md) | Exponential amplification for one bounded star, small weights for identical uncoupled spins. | [Source](cost.py) · [Output](cost.txt) |
| [A test at finite accuracy](Pulse.md) | Polynomial moments replace the frequency list. The sufficient trial count is polynomial but can be prohibitive. | [Source](pulse.py) · [Output](pulse.txt) |
| [An alternative with two waiting distributions](Average.md) | Uniform and ramp waits, an auxiliary static model and two pooled means. An aliasing example shows why estimating a continuous average differs from checking fixed delays. | [Source](average.py) · [Output](average.txt) |

The device must remain fixed. The proposal is selected before validation. Fresh preparations and independent timing are supplied. The tests give no bound on the actual generator from a small score, and no guarantee for an arbitrary hidden preparation. A mathematical copy in the proof requires no physical duplicate.

[Score.lean](Score.lean) and [its report](Score-log.txt) cover eight statements on positivity, the pooled equality case and scalar inequalities used in the prediction and delay estimates. [Pulse.lean](Pulse.lean) and [its report](Pulse-log.txt) cover six statements on the coefficient recurrence and error budget. The operator identities, interpolation, continuous integrals, probability statements and physical interpretation are written proofs. The numerical checks use specified matrices and distributions. No experimental validation is claimed.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
