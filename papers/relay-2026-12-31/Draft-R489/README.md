# How stable can a correct answer be?

**Daniel John Murray · Bounded Observer · R489 · 31 December 2026**

[Try the four-site clock](Readout.html) · [Overview](../Where-we-stand-R489.md) · [Verification limits](Kernels.md)

One instrument reads the position of a four-site clock. A second can compare wave amplitudes across sites. Each must distinguish beginning from end. At 98% accuracy the second can cut its worst instantaneous probability drift by 10.56%. Demand certainty and the advantage disappears. This is a mathematical optimum in a finite model. Implementing the second instrument is an additional physical task.

| Question | Argument | Check |
|---|---|---|
| Can the data determine the whole optimization? | [Return reconstruction and a counterexample](Main.md) | [Moments](moments.py) · [Log](moments.txt) |
| Can a much larger apparatus change the answer? | [Two-way error bound](Errors.md) | [Norm estimates](Transfer.lean) · [Log](Transfer-log.txt) |
| What survives without a specified path? | [Two signs and the exact cutoff](Spectrum.md) | [Spectra](spectrum.py) · [Log](spectrum.txt) |
| Why does the advantage disappear at certainty? | [Endpoints and the full four-site proof](Four.md) | [Checks](readout.py) · [Log](readout.txt) · [Scalar proof](Readout.lean) |

The connection to [R488](../Draft-R488/Inside.md) uses the beginning and end of the same machine history. A pointer-only answer about different histories is a different test. The generator, tags, effect class and access to mixed returns are inputs. No spacetime law or new measurement in nature is asserted.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R489 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all three calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
