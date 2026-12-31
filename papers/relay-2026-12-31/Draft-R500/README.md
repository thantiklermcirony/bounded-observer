# The value of feedback

**Daniel John Murray · R500 · 31 December 2026 · Research draft**

[Overview](../Where-we-stand-R500.md) · [Theorem and proof](Feedback.md) · [Try both readers](Value.html) · [Formal scope](Kernels.md) · [Replay](../R500-replay.txt)

Consider a reader that can retain just one qubit and an ordinary notebook. It must lock its guess before it gets a report about the answer. How informative must the reports be to sustain its accuracy?

For this source and control model, the square root of the mean squared posterior sign sets the order of the lasting advantage. The theorem treats every fixed finite report channel, including rare truth, misleading answers and complete silence. At a finite horizon a second term accounts for the original qubit. The exact constants and the optimal policy for general channels remain open.

| Reproduce | What is checked |
|---|---|
| [Replacement](swap.py) · [Log](swap.txt) | Conserving swap, mixed inputs and sign correction |
| [Cycles](renewal.py) · [Log](renewal.txt) | Expected scores by finite recursion, independently checked using the number of starts |
| [Posterior information](order.py) · [Log](order.txt) | Exact variance lost on merging categories |

[Hidden answers](../Draft-R494/README.md) · [Perfect answers](../Draft-R495/README.md) · [Price of adaptive feedback](../Draft-R499/README.md)

The R496–R498 studies impose a different condition on reference return. This repeated reader is allowed to replace its qubit. There is no claim that repeated use with feedback provides an unchanged catalyst. No human outcomes or experimental device data enter these results.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R500 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all three calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
