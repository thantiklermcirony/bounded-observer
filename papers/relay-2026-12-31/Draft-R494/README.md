# How long can one qubit help?

**Daniel John Murray · Bounded Observer · R494 · 31 December 2026 · Research draft**

[Overview](../Where-we-stand-R494.md) · [Try a schedule](Readings.html) · [Verification scope](Kernels.md) · [Replay](../R494-replay.txt)

One qubit must serve for the entire sequence. The reader can keep previous answers and choose what to do next, but the true message labels remain hidden. For 100 independent messages it can expect at most 54.84 correct to two decimals. With required perfect final restoration the limit is 50. Both limits are attained at the exact values given by the recurrence.

| Question | Written argument | Reproduction |
|---|---|---|
| Does reacting to past answers help? | [The full decision problem](Turns.md) | [Adaptive instruments](adaptive.py) · [Output](adaptive.txt) |
| Can actual energy-preserving rotations attain it? | [Construction](Turns.md) | [Qubit propagation](physical.py) · [Output](physical.txt) |
| How fast does the advantage grow? | [Optimization and logarithmic correction](Rate.md) | [Schedules](schedule.py) · [Output](schedule.txt) |
| What if the final reserve changes with the horizon? | [Uniform estimate](Uniform.md) | [Grid and bounds](reserve.py) · [Output](reserve.txt) |

This continues [R493](../Draft-R493/README.md) under the same exact conservation and control assumptions. The horizon is known at the start. Reusing the qubit is mandatory. No other quantum memory, earlier signals or external phase sources are available. A score is an expectation. These are synthetic checks of an idealized quantum model.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R494 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all four calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
