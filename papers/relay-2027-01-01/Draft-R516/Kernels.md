# Proof scope and reproduction

[Guide](README.md) · [Lean source](Inside.lean) · [Axiom report](Inside-log.txt) · [Statement list](Questions.in) · [Comparator settings](comparator.json)

The source contains 56 theorems in nine namespaces. Each axiom report uses a subset of propext, Classical.choice and Quot.sound. AI tools assisted with mathematical development, writing, data analysis and internal checks. The project has no independent experimental replication or external referee report for these claims.

| Inside516 namespace | Count | Checked scope |
|---|---:|---|
| Fiber | 6 | Zero average residual in finite positive mixtures, basis extension, and injective preservation of product and weight under the stated tests |
| Paths | 7 | Preservation through comparison trees, the encoded policies, mixtures and transport paths, assuming intertwining on each step |
| Support | 2 | Kernel and range splitting and the deficit identity under the supplied operator equations |
| Center | 3 | Sharpness and equality arguments in finite mixtures |
| Six | 5 | From six specified square equations to zero mixed products, the spin factor product, independence and injectivity with a nonzero unit |
| Line | 12 | Squared displacement and kernel tests, perturbation inequalities and the two half turns |
| Phase | 10 | Affine calibration and conjugation identities for a secondary complex feature that performed poorly on the data |
| Accuracy | 5 | Spectral cutoff inequalities, signed-center scalar budget, inversion of the four sums with an error bound, and a two-component mixture calculation |
| Selection | 6 | Associative triangle inequality for weighted coordinates, binary constraint, both necessary selection radii from the mean bounds and the score ceiling with selection |

The earlier R514 record theorem belongs to its own edition. This file does not import that development or link all hypotheses into an end-to-end Lean theorem. In particular the face applications, general probability measures, full identification and minimality, arbitrary-size extension, stability induction, network and alignment conclusions, statistical reasoning and physical interpretation are written arguments or computations. The comparison tools check the submitted formal statements. Missing hypotheses or incorrect links to a physical device could survive both tools.

## Replay

Use a trusted working copy with Python assertions enabled. The checked environment used Python 3.11, NumPy 2.3.3 and SciPy 1.16.2. Keep the original line endings. The first command checks digests, links, declaration lists and saved reports. The second repeats the standalone calculations, including analysis from the derived CSV files.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --archive PATH_TO_ORIGINAL_ZIP
python -B verify.py --numeric --archive PATH_TO_ORIGINAL_ZIP --lean PATH_TO_FORMAL --compare
~~~

Use the [Quantum Space Memory release](https://doi.org/10.5281/zenodo.24350658) identified by the hash in [Kingston](Kingston.md). The archive option rederives and compares the three CSV files, runs [two](check_data.py) [cross-checks](check_transfer.py), repeats the sensitivity checks, and reproduces the [all-pairs analysis](concordance.txt). No script fetches external data. Floating-point and seeded simulation transcripts may require matching library versions.

The Lean option needs a prepared Lake environment with Lean 4.37.0-rc2 and Mathlib built at revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Warnings count as errors. The comparison option runs leanexport and the toolchain's con-leche and con-ron against the frozen targets. The temporary target holes in the question file are never imported by the proof file. The negative control changes the first vanishing product in Six.sixOrthogonal to a nonvanishing one. Con-leche must reject that change.

[Verification driver](verify.py) · [Comparison driver](compare.py) · [File digests](SHA256SUMS.txt) · [Rational tests](six.txt) · [Motion and error checks](motion.txt) · [Independent binary summary](check_data.txt) · [Independent transfer summary](check_transfer.txt)
