# What an honest return costs

**Daniel John Murray · Bounded Observer · R493 · 31 December 2026 · Research draft**

[Overview](../Where-we-stand-R493.md) · [Interactive curve](Cost.html) · [Proof coverage](Kernels.md) · [Replay](../R493-replay.txt)

For a message on the four-site clock and a single reference qubit, we can now ask both directions. How well can the reader do for a given allowed change in the reference? What is the least change required by a given accuracy? The proof supplies an upper bound and the rotations that attain it, including when the constraint is imposed separately on the two inputs.

| Question | Written argument | Reproduction |
|---|---|---|
| Why is the answer optimal? | [The full curve](Qubit.md) | [Scalar proof components](Curve.lean) · [Gap comparisons](frontier.py) · [Output](frontier.txt) |
| Is the bound achievable? | [Two rotation pairs](Qubit.md) | [Device matrices](device.py) · [Output](device.txt) |
| Could a different readout beat it? | [Energy and overlap constraints](Qubit.md) | [Other conserved isometries](channels.py) · [Output](channels.txt) |
| What happens when the guess is wrong? | [Conditional distances](Outcomes.md) | [Conditional states](branch.py) · [Output](branch.txt) |

The result assumes exact energy conservation and trace-distance return of a two-dimensional reference, allowing mixed states. A larger reference or a test using only the projection onto the initial pure state defines another problem. The [R492 comparison](../Draft-R492/Test.md) and its sources explain the distinction. This is a model calculation with no claim of experimental validation or priority.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R493 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all four calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. This module imports Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
