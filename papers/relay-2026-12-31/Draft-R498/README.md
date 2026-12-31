# How little can a three-level signal disturb a reference?

**Daniel John Murray · Bounded Observer · R498 · 31 December 2026 · Research draft**

[Overview](../Where-we-stand-R498.md) · [Main result](Power.md) · [Explore the two readouts](Escape.html) · [Verification scope](Kernels.md) · [Replay](../R498-replay.txt)

A signal can carry a detectable trace of a phase reference even when the reference changes much less. In one finite example, cutting the interaction strength in half approximately halves the response while the disturbance scales as the sixth power. A larger construction rules out any one positive power of the disturbance that would bound the response at every reference size, even if each size gets its own multiplier. The signal in that construction stays the same.

| Question | Written argument | Reproduction |
|---|---|---|
| How can this happen with just 48 reference states? | [Small example](Small.md) | [Matrices](device.py) · [Output](device.txt) |
| Why can the disturbance vanish to higher orders? | [Directed votes and a positive state](Graph.md) | [Finite graphs](graph.py) · [Output](graph.txt) |
| Can the controls conserve energy? | [Local corrections](Graph.md) | [Local maps](local.py) · [Output](local.txt) |
| What if only the signal grows? | [Two ladders](Ladder.md) | [Qubit control](ladder.py) · [Output](ladder.txt) |

The exact-return restriction in [R491](../Draft-R491/README.md) stands. Here the returned marginal can have a nonzero error, the initial reference can be mixed and vary with the interaction, and its preparation cost is unpriced. The paper gives upper limits on possible exponents. Determining the optimum at each reference size remains open. All checks use synthetic data.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R498 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all four calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
