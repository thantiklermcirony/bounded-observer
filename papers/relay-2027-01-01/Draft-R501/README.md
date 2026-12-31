# What can one detector learn by waiting?

**Daniel John Murray · Bounded Observer · R501 · 31 December 2026 · Local research draft**

[Plain overview](../Where-we-stand-R501.md) · [Interactive comparison](Reading.html) · [Proposed experiment](Finite.md) · [Proof ledger](Kernels.md) · [Replay](../R501-replay.txt)

Three independent classical bits and a rotating spin can give exactly the same answer to every uninterrupted two-read comparison. Insert one extra read, throw away the result, and check again. In the two specified models, one keeps the correlation perfectly and the other loses it completely.

The interesting question is what a detector can recover from its own history when nobody gives it a set of axes. The first paper determines when that history forces a reversible algebra. The next asks what survives finite precision. The remaining papers identify the possible hidden sizes and what can still change between readings.

| Read in order | Conclusion under the stated conditions | Reproduce |
|---|---|---|
| 1. [One detector](Forward.md) | A singular extension of the pair table identifies a reversible sign span in a stationary finite channel. Discarded reads test its Clifford relations. A persistent signed pulse selects rank three. | [Forward trials](forward.py) · [Log](forward.txt) |
| 2. [A finite trial](Finite.md) | A sharp bound on the change in correlation and a simultaneous approximation by a pair of anticommuting signs. Requires calibrated channels and mixed input. | [Test and trial count](finite.py) · [Log](finite.txt) |
| 3. [The fourth reading](Orbit.md) | The exact set of fourth returns and variances at each carrier size, with one unitary realizing every admissible point. | [Constructions](device.py) · [Log](device.txt) · [Errors](drift.py) · [Log](drift.txt) |
| 4. [Between ticks](Intervals.md) | Continuous protection in a finite Markov semigroup. A criterion for conservation under every interpolation of one full unitary tick. | [Examples and pulse controls](resonance.py) · [Log](resonance.txt) |
| 5. [Interactions](Motion.md) | An additional short-wait test selects visible pair dynamics. For a shared proper return this yields conservation within each rotation-angle family. | [Model checks](motion.py) · [Log](motion.txt) |

These are different experimental regimes. The second paper can be used even when the first rank test never succeeds. The third uses extra word comparisons. The last two assume a continuous semigroup. A perfect instantaneous reset can pass the first test while violating that last assumption.

**Scope.** The examples are synthetic. None measures a physical device or selects the laws of our universe. The observable dimension, the Hilbert dimension and the number of spatial coordinates are three different quantities. All mathematical drafts received AI assistance and await independent review.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R501 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all six calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
