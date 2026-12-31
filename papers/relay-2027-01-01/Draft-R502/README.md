# Can an observer check its own clock?

**Daniel John Murray · Bounded Observer · R502 · 31 December 2026 · Local research draft**

[Plain overview](../Where-we-stand-R502.md) · [Proof scope](Kernels.md) · [Replay](../R502-replay.txt)

Two experiments ask how much timing information an observer really needs. Both start from finite time-homogeneous quantum Markov dynamics, independent fresh trials in a faithful state and trusted sharp binary measurements. Neither requires equilibrium. Both require a clock independent of the system and suitable controls for the proposed law.

| What the observer has | What the mathematics can test | Calculation |
|---|---|---|
| Up to three independent marks drawn from one unknown atomless distribution. Their order is visible. | [The clock and the generator together](Order.md). Zero error identifies uniform spacing in quantile coordinates up to whole common periods and the overall time unit. | [Ordered correlations](ordered.py) · [Log](ordered.txt) · [Clock shapes](forecast.py) · [Log](forecast.txt) |
| A clock with independent exponential intervals of unknown common rate. | [A quadratic fit with one or two rings](Rings.md). Identify visible couplings in units of the ring rate. With extra settings, bound future error in a specified state. | [Sign tables and fit](two_waits.py) · [Log](two_waits.txt) |

[The error bound](Stability.md) controls the combined forecast at random marks even with imperfect agreement. [Phase checks](stability.py) · [Log](stability.txt).

The designs use different timing assumptions. A zero in the first test selects a uniform mark law in the absence of aliases. The second uses a specified exponential law. The single-interval assumptions of [R462](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R462/README.md) remain relevant. The advance over R501 is a route around the infinitesimal waiting-time test, with explicit timing and intervention requirements.

The numerical records are synthetic and the proofs are conditional mathematical arguments prepared with AI assistance. Independent scientific review, direct measurements and a derivation of the assumed dynamics remain open.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R502 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all four calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
