# R140 · Reproduction

Run commands from this directory in a clean extraction. A sibling archive or earlier paper is unnecessary.

| Command | Checks |
|---|---|
| python -B verify.py --portable | File inventory and hashes, local Markdown links, math delimiters, saved Lean dependency reports |
| python -B verify.py | Also replays six Python calculations and matches their printed transcripts |
| python -B verify.py --lean | Adds compilation with warnings treated as errors |
| python -B verify.py --lean --browser "path to Chromium executable" | Also checks the two interactive examples at four widths |

Use Python 3.12 with NumPy and SciPy. The reference environment used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Browser checks require Playwright and the specified Chromium-family browser. Lean used 4.37.0-rc2 and mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e available on the Lean search path. Keep assertions enabled. Floating output can differ in the last place between platforms. Do not overwrite a mismatch without review.

* [Ten Lean statements](Cost/PairCost.lean) · [Dependency report](Cost/PairCost-log.txt). The scalar proof covers the charge identity, sign inference, depletion factors and moment algebra. It does not formalize the dynamics, continuum analysis, numerical certificates or experimental interpretation.
* [Transport](Transport/check.txt) · [Pair](Pair/check.txt) · [Memory](Memory/check.txt) · [Window](Window/check.txt) · [Signs](Signs/check.txt) · [Laboratory comparisons](Evidence/check.txt). The rational sign certificates are separate from the floating simulations.
* [Interactive page](index.html). The first plot uses the five positive-frequency cosine weights obtained by diagonalizing the 19-state generator. Browser checks compare displayed results to selected times including the bracket. The second panel uses constructed balanced counts. The page has no external assets.

The [inventory](SHA256SUMS.txt) covers every file except itself. It checks consistency, not authorship or physical validity.
