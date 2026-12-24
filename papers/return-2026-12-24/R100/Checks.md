# Reproduce R100

[Research map](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [R99 verification](../R99/Checks.md)

Extract to a short path. Open the Inside-R100 folder. Run with assertions enabled. All built-in checks are offline.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --display --browser /path/to/chromium
python -B verify.py --source --joined
python -B verify.py --source --lean
~~~

Portable mode uses the Python standard library to check file hashes, a pinned manifest for all 277 R99 files, the three added library source digests, relative links and the saved axiom reports. It does not recompile Lean. The default also runs ten calculations and compares their complete standard output. Display mode checks the archive numbers against the computational transcripts. The optional browser run uses Playwright with a local Chromium-family executable at five widths, including all twelve positions of the charge control.

## Lean

Use Lean 4.37.0-rc2, mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. The source option removes project library paths and rebuilds [17 original sources](../R96/Origin/modules.txt), then [Twist](Chance/InsideKernel/Twist.lean), [Roads](Chance/InsideKernel/Roads.lean) and [Skeleton](Chance/InsideKernel/Skeleton.lean) in a temporary directory. Those 20 modules are pre-existing project work. Some older modules emit linter diagnostics. Without the source option supply the compiled InsideKernel library on LEAN_PATH.

Joined mode imports Skeleton and compiles the seven new source bodies as a single file. Lean mode compiles them separately. All new files are built with warnings treated as errors. Every new theorem has a printed dependency report checked against the standard axioms of propositional extensionality, classical choice and quotient soundness. There are no admitted steps in these seven source files. A joined compilation is a consistency check. It does not join the scientific conclusions into a theorem about the universe.

| Source | Reports | Checked scope |
|---|---:|---|
| [Chance](Chance/Chance.lean) · [log](Chance/Lean-log.txt) | 5 | Library range, transfer inequalities, finite-path and residual certificates |
| [Select](Select/Select.lean) · [log](Select/Lean-log.txt) | 5 | Likelihood coordinates, inverse, boundary identity and one-effect optimum |
| [Delay](Delay/Delay.lean) · [log](Delay/Lean-log.txt) | 7 | Clue identity, dual bound, example, disk inequality and advantage |
| [Cost](Cost/Cost.lean) · [log](Cost/Lean-log.txt) | 3 | Two-level inequality and three-level arithmetic |
| [Reuse](Reuse/Reuse.lean) · [log](Reuse/Lean-log.txt) | 4 | Scalar word inequality, tolerance bound, ceiling and classical simulation given the likelihood inequalities |
| [Game](Game/Game.lean) · [log](Game/Lean-log.txt) | 3 | Final geometric inequalities for the two games |
| [Matching](Matching/Matching.lean) · [log](Matching/Lean-log.txt) | 3 | Rank-two determinant, nonnegative score and mean from moments |

The physical models, quantum reductions, operator arguments, measurements and sampling assumptions are not automated by these checks. In particular the spectral argument for exact return, the full memory theorem and the archive analysis have written proofs and separately identified calculations.

## Computations

| Replay | Result |
|---|---|
| [Finite network](Chance/check.py) · [76 splits](Chance/splits.csv) | [Exact weights](Chance/results.txt) |
| [Optimal record](Select/check.py) | [Risk and controls](Select/results.txt) |
| [Three meters](Delay/check.py) · [future scoring tool](Delay/score.py) | [Grid and synthetic counts](Delay/results.txt) |
| [Charge blocks](Cost/check.py) | [Single-use scores](Cost/results.txt) |
| [Return test](Reuse/check.py) | [Power traces and parity](Reuse/results.txt) |
| [Phase reference](Reference/check.py) | [Repeated-use scores](Reference/results.txt) |
| [Closed device](Clock/check.py) | [Spectrum, energy and timing](Clock/results.txt) |
| [Hardware](Evidence/check.py) · [derived counts](Evidence/counts.json) · [local archive plan](Evidence/Archive-plan.txt) | [All distances and forecasts](Evidence/results.txt) |
| [Future question](Game/check.py) | [Counterfactual score tables](Game/results.txt) |
| [Within-block analysis](Matching/check.py) | [All pairings and counterexample](Matching/results.txt) |
| [Interactive figures](Explore/check.py) | [Data check](Explore/results.txt) · [layout](Explore/layout.txt) |

For the optional raw replay see [Evidence](Evidence/README.md). Use the original Google Quantum AI archive or the named extracted directory. The packaged counts include non-overlapping groups of 50 shots for the matching sensitivity analysis. The archive is external. Its records and derived counts are attributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The release environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Playwright 1.66.1 and Microsoft Edge. Review floating-point or random sampling differences on other stacks. The prior edition is pinned byte for byte. Its own checks remain available separately.
