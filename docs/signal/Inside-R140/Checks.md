[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R140/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# R140 · Reproduction

Run commands from this directory in a clean extraction. A sibling archive or earlier paper is unnecessary.

| Command | Checks |
|---|---|
| python -B verify.py --portable | File inventory and hashes, local Markdown links, math delimiters, saved Lean dependency reports |
| python -B verify.py | Also replays six Python calculations and matches their printed transcripts |
| python -B verify.py --lean | Adds compilation with warnings treated as errors |
| python -B verify.py --lean --browser "path to Chromium executable" | Also checks the two interactive examples at four widths |

Use Python 3.12 with NumPy and SciPy. The reference environment used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Browser checks require Playwright and the specified Chromium-family browser. Lean used 4.37.0-rc2 and mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e available on the Lean search path. Keep assertions enabled. Floating output can differ in the last place between platforms. Do not overwrite a mismatch without review.

* [Ten Lean statements](../../../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean) · [Dependency report](../../../papers/signal-2026-12-25/Inside-R140/Cost/PairCost-log.txt). The scalar proof covers the charge identity, sign inference, depletion factors and moment algebra. It does not formalize the dynamics, continuum analysis, numerical certificates or experimental interpretation.
* [Transport](../../../papers/signal-2026-12-25/Inside-R140/Transport/check.txt) · [Pair](../../../papers/signal-2026-12-25/Inside-R140/Pair/check.txt) · [Memory](../../../papers/signal-2026-12-25/Inside-R140/Memory/check.txt) · [Window](../../../papers/signal-2026-12-25/Inside-R140/Window/check.txt) · [Signs](../../../papers/signal-2026-12-25/Inside-R140/Signs/check.txt) · [Laboratory comparisons](../../../papers/signal-2026-12-25/Inside-R140/Evidence/check.txt). The rational sign certificates are separate from the floating simulations.
* [Interactive page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R140/index.html). The first plot uses the five positive-frequency cosine weights obtained by diagonalizing the 19-state generator. Browser checks compare displayed results to selected times including the bracket. The second panel uses constructed balanced counts. The page has no external assets.

The [inventory](../../../papers/signal-2026-12-25/Inside-R140/SHA256SUMS.txt) covers every file except itself. It checks consistency, not authorship or physical validity.
