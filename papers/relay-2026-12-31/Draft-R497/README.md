# How nearly can a reader give back its reference?

**Daniel John Murray · Bounded Observer · R497 · 31 December 2026 · Research draft**

[Overview](../Where-we-stand-R497.md) · [Try the example](Rare.html) · [Verification scope](Kernels.md) · [Replay](../R497-replay.txt)

A finite reference can reveal a phase absent from the source average. As the reference comes closer to being restored on that average, how quickly must the extra information disappear? We derive an explicit bound from finite quantum mechanics and exact time-translation covariance. It controls the change in a whole table of probabilities and remains valid with quantum side information.

The key distinction is between **how big the effect is on average** and **how big it can be on a rare message**. In [the example](Rare.html) the answer probability changes by 25 percentage points on either rare message. The change averaged over all messages can be arbitrarily small.

| Question | Written argument | Reproduction |
|---|---|---|
| Can the power be independent of signal size? | [Direct estimate](Direct.md) | [Spectral scales](scales.py) · [Output](scales.txt) |
| Can the frequencies be almost equal? | [Finite differences in Section 7](Direct.md) | [Exact rational tests](interpolate.py) · [Output](interpolate.txt) |
| What if the reference is mixed? | [Rotations and compression](Direct.md) | [Energy-conserving dilations](channel.py) · [Output](channel.txt) |
| What survives with a quantum spectator? | [Records and rare messages](Records.md) | [Extensions and ensembles](spectator.py) · [Output](spectator.txt) |

The proof addresses the [fixed-dimension rate question of Lai and Zhang](https://arxiv.org/pdf/2612.29838#page=5) directly. The exponent uses only the reference dimension. The coefficient still depends on the number of distinct signal energies. For a two-dimensional reference and four signal energies, the estimate needs a return error below roughly ten to the power minus 330 million to guarantee a change of at most five percentage points. This is an asymptotic result with little practical precision. No optimality or priority is claimed.

This continues the [decision problem in R491](../Draft-R491/Main.md). The exact-return closure there allows varying finite reference dimensions. Here the dimension is fixed as the return error tends to zero. Perfect control, exact symmetries and the quantum dynamics are assumptions.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R497 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all four calculation transcripts. The recorded environment used Python 3.12.14, NumPy 2.3.5 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
