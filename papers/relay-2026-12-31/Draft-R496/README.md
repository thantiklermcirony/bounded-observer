# How much coherence can a nearly returned reference lend?

**Daniel John Murray · Bounded Observer · R496 · 31 December 2026 · Research draft**

[Overview](../Where-we-stand-R496.md) · [Try the short observation test](Window.html) · [Verification scope](Kernels.md) · [Replay](../R496-replay.txt)

A finite quantum reference may end a task almost unchanged. Can it still supply a fixed amount of coherence at a frequency that the input signal cannot generate? At fixed dimensions the answer is no. Lai and Zhang proved the limiting statement for a fixed signal and posed the [rate question](https://arxiv.org/pdf/2612.29838#page=5). Their [exact theorem](https://arxiv.org/pdf/2612.29838#page=2) is an input to this proof.

We obtain an explicit upper bound uniform in both spectra and both input states, including mixed references. Its exponent is so small that even for two qubits the estimate is useless at laboratory precision. A second result shows why a device can appear to obey a symmetry for an arbitrarily long test and still violate the conclusion maximally.

| Question | Written argument | Check |
|---|---|---|
| Can a whole forbidden block be measured in one entry? | [Two-level compression](Uniform.md) | [96 complex examples](compression.py) · [Output](compression.txt) |
| Where does the power come from? | [Polynomial minimum](Uniform.md) | [Exact toy determinant](critical.py) · [Output](critical.txt) |
| Why average over phases? | [Last step](Uniform.md) | [Exact coefficient and aliasing checks](frequency.py) · [Output](frequency.txt) |
| What is the size of the guarantee? | [Dimension dependence](Uniform.md) | [Logarithms](scale.py) · [Output](scale.txt) |
| How much symmetry must a test establish? | [Tolerance and counterexample](Tolerance.md) | [Direct comparison](window.py) · [Output](window.txt) |

The model assumes finite quantum dynamics, independent preparation and covariance for all times. Correlations at the end are allowed. The result complements [R491](../Draft-R491/README.md) on exact return and [R492](../Draft-R492/README.md) on a different, pure-reference promise. The disturbance here is trace distance on the catalyst marginal.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R496 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all five transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3 and one BLAS thread. The scripts use synthetic data. The interactive page works offline.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat the export comparisons and negative control.
