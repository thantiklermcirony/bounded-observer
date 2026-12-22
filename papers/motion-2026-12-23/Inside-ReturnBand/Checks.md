# How to audit R38

[Guide](README.md) · [Paper](Inside-return-band.pdf) · [Typesetting source](Paper.tex) · [Build script](print_paper.py) · [Verifier](verify.py)

## Formal scope

| Source and saved compiler reports | Statements | What they establish |
|---|---:|---|
| [CommonMoments](CommonMoments.lean) · [log](CommonMoments-log.txt) | 8 | Monic polynomial degree, forced roots and the general lower count for shifted finite rows given matching polynomial tests |
| [SplitPath](SplitPath.lean) · [log](SplitPath-log.txt) | 7 | Positive normalized splits and the resulting product polynomial under the stated interval condition on the roots |
| [ReturnTest](ReturnTest.lean) · [log](ReturnTest-log.txt) | 5 | Comparison of endpoint factors, two group identities and the final probability inequality given the amplitude bounds |
| [Menu](Menu.lean) · [log](Menu-log.txt) | 5 | Bound after extraction of a rational coordinate, contradiction for a larger load, diagonal arithmetic of the five projections, cancellation of a lift and the scalar stage identities |
| [Swap](Swap.lean) · [log](Swap-log.txt) | 4 | Counting determinant splits, an injective cardinality bound and equal group sizes. The antisymmetric sector construction and rank argument remain written mathematics. |

The reports use only propext, Classical.choice and Quot.sound or a subset. The general necessity and construction in the first two files start from different inputs. The grid geometry connecting them is written on pages 4–5. The Lean code does not formalize the full operator identities, classification of blind returns, projection construction, logarithm of a symmetric product, determinant reduction, implementation costs or physical relevance. In particular Menu assumes the coefficient representation derived on page 18.

## Recalculation

| Calculation | Scope |
|---|---|
| [Bands](bands.py) · [results](bands.txt) | Rational widths and splits over 2,304 windows, 49 equally spaced controls and the seventh-turn example |
| [Independent elimination](independent.py) · [results](independent.txt) | 329 linear systems, including comparison with the split method, removal controls and the six-energy counterexample |
| [Privacy at the minimum](blind.py) · [results](blind.txt) | 2,040 nontrivial windows, 45 binary cases of each parity, two copies and a quarter turn |
| [Cost above the minimum](price.py) · [results](price.txt) | 64 exact equally spaced phase sets at order three and a degenerate counterexample distinguishing the two checks |
| [Stability](dual.py) · [results](dual.txt) | Exact dual polynomials, derivative bounds and interval arithmetic for page 13 |
| [Apparatus](apparatus.py) · [results](apparatus.txt) | Numerical matrix test of a 144-dimensional generator at 101 times and all nine logical columns, with exact recurrence inputs |
| [Programs](program.py) · [results](program.txt) | Boolean programs for one to five links, the two-link spectra and program-dependent coherent readings |
| [Copy counts](multiplicity.py) · [results](multiplicity.txt) | Exact type and tilt checks, numerical projections, Taylor errors before rescaling, all Fourier lags and the failed cubic control |
| [Time grid](grid.py) · [results](grid.txt) | Independent scalar formula against matrix amplitudes and Fourier reconstruction of the fourth interactive panel |
| [Swaps](exchangeable.py) · [results](exchangeable.txt) | Six exact phase-class examples, 36 numerical binary constructions and the direct swap control on a two-string block |

Tests overlap. Case counts describe calculations, not independent observations. The small-block example on page 24 verifies the block with a smaller spacing than the sufficient bound. No general claim uses that smaller spacing. The ten transcripts and all five compiler logs are compared line for line on a full replay.

## Environment

Recorded with Python 3.12, NumPy 2.3.5, Lean v4.37.0-rc2 and [Mathlib at 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e). Make the compiled libraries and dependencies available on LEAN_PATH. Use an unmodified extraction, including the original line endings. Last digits may vary on a different numerical platform. Investigate differences separately from failed assertions.

To typeset a fresh copy, use pdfLaTeX with ReportLab and pypdf and run `python -B print_paper.py`. The default target is outside the checked directory. To inspect the interactive examples open [index.html](index.html) locally. They make no network requests.
