# Can occasional corrections sustain an observer?

**Daniel John Murray · R499 · 31 December 2026 · Research draft**

[Overview](../Where-we-stand-R499.md) · [Proof](Budget.md) · [Formal scope](Kernels.md) · [Replay](../R499-replay.txt)

With one qubit, the observer can use a true answer to correct what survived its measurement. Under the [model assumptions](Budget.md), even a reader that chooses when to ask must request a linear number of answers to maintain a fixed positive advantage. The proof also bounds unreliable answers.

* [Branch account](loss.py) · [Integer checks](loss.txt)
* [Posterior variance](channels.py) · [Exact counterexample to a factor of one](channels.txt)
* [Instrument](instrument.py) · [Random conserving operations on all three useful gaps](instrument.txt)

The random checks adapt the [R494 dilation](../Draft-R494/adaptive.py). The general inequality is proved in writing. No biological or thermodynamic conclusions follow here.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R499 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all three calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
