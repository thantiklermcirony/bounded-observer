[All studies](../../ORDER.md) · [Original source](../../collection/Correction/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How to check this edition

[Guide](README.md) · [Main paper](Levels.md) · [Verifier](../../collection/Correction/verify.py) · [File hashes](../../collection/Correction/SHA256SUMS.txt)

Extract the full archive together. Enter the Correction folder. Open [the reader](../../collection/Correction/index.html) locally. It displays computed ranges for four times and a schematic of two preparations. No network connection or numerical solver is needed to use it.

The tested environment used Python 3.12.14 with assertions enabled. For the standard checks run

    python -m pip install python-flint==0.9.0
    python -B verify.py

To rerun the nonlinear calculation install the additional dependencies

    python -m pip install numpy==2.3.5 numba==0.63.1
    python -B verify.py --waves --previous

For the complete verification also supply Lean 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on the Lean search path.

    python -B verify.py --lean --waves --previous

The manifest covers every file except itself. The basic check compares the hashes when present, local links in this chapter, the saved Lean dependencies, the new interval calculation, the data used for the four chart rows and the archived grid results. The Lean option rebuilds the two files with warnings treated as errors. The wave option recomputes the 24 fine-grid sample values with tolerance 0.000002 against the saved output, with additional refinement and range checks. The previous option runs the [Winding verifier](../../collection/Winding/verify.py) with its default options. Older folders retain their own instructions. Checking their archived bytes does not rerun every prior calculation.

| Evidence | Coverage |
|---|---|
| [Levels.lean](../../collection/Correction/Levels.lean) and [7 reports](../../collection/Correction/Levels-log.txt) | Local energy and momentum identities under the stated current, derivative and orthogonality hypotheses. The arithmetic of two blocks given their eigenvalues, including the gaps. |
| [Feedback.lean](../../collection/Correction/Feedback.lean) and [10 reports](../../collection/Correction/Feedback-log.txt) | Wave splitting, control contrasts, risk comparisons, thresholds and optimal constant gain in the specified scalar problem. |
| [Bounds](../../collection/Correction/bounds.py) and [output](../../collection/Correction/bounds.txt) | The integral series and 256 time panels in the [experiment](Experiment.md), using 128-bit real balls. Each row after time four gives lower and upper bounds for the first remnant, later contribution, aligned score, unrelated score and reversed score in that order. Time four lists the early estimate only. |
| [Wave calculation](../../collection/Correction/waves.py) and [output](../../collection/Correction/waves.txt) | Four mesh resolutions for two internal preparations with and without a perpendicular rotation. Each score row is sampled at 4, 7, 8 and 12. This is a numerical convergence test with no validated discretization error. |
| [Geometry](Geometry.md), [propagation](Kernel.md), [expansion levels](Levels.md) and [quantum access](Quantum.md) | Written derivations. The nonlinear limit, group endpoints, characteristic compactness, continuum geometry and quantum field estimates are not fully formalized in Lean. The two quantum signal channels are treated in a fixed lift. |

The study reports no new physical experiment. The numbers in the reader belong to explicit mathematical preparations. The archive includes the preceding local edition unchanged. No claim of priority or independent review is made.
