# Reading a clock without using it up

**Daniel John Murray · Bounded Observer · R492 · 31 December 2026 · Research draft**

[Overview](../Where-we-stand-R492.md) · [Interactive calculation](Return.html) · [Proof coverage](Kernels.md) · [Replay](../R492-replay.txt)

If the reader has to give its pure reference back perfectly, it cannot distinguish the two endpoints of the four-site clock. What if it can damage that reference just a little? A fixed pair of equally occupied energies, a pair whose weights can be adjusted, and a densely spaced reference give three different answers. At small allowed loss the optimal advantages in the cases studied scale respectively with the square root, cube root and fourth root of the loss.

| Question | Written argument | Calculation |
|---|---|---|
| What if energy conservation is imperfect? | [All finite ensembles](Robust.md) | [Spectral bins](bins.py) · [Output](bins.txt) |
| What changes with each extra level? | [Sharp powers on four sites](Sharp.md) | [Rotation families](powers.py) · [Output](powers.txt) |
| When is the dimension limit essential? | [Two controls](Sharp.md) | [Fixed three-level and growing ladder](limits.py) · [Output](limits.txt) |
| Which results would contradict the model? | [Finite test](Test.md) | [Tail recurrence](tailtest.py) · [Output](tailtest.txt) |

All claims are conditional on the stated preparations and readouts. The adjustable weights may change with the loss target. The fourth-root example keeps energy spread bounded and lets the number of occupied levels grow. At fixed spread the general estimate can still be very loose. The experiment is proposed. All numerical data are synthetic.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R492 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all four calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
