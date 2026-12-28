# Reproduce R343

[Reader guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Input sources and licenses](../Inside-R341/Sources.md)

Extract the archive with Inside-R341, Inside-R342 and Inside-R343 alongside one another. From Inside-R343 run the following with assertions enabled. No downloads are needed for the checks if dependencies are installed. The numerical reference uses Python 3.11.9, NumPy 2.3.3 and, for the optional search, SciPy 1.16.2.

| Command | Coverage |
|---|---|
| **python -B verify.py --portable** | Standard library only. Manifests, links, stored Lean reports, R341 phase certificate, R342 harmonic margin, both new copy certificates, the correlated construction, three settings and both sphere enumerations. |
| **python -B verify.py** | Also runs the alternate numerical reconstruction and checks the counter and reset examples with NumPy. |
| **python -B verify.py --browser PATH** | Adds the [offline display tests](check_view.py) in Playwright with a Chromium executable. Set BROWSER_PYTHON for a separate interpreter if needed. [Results](view.txt). |
| **lake env python -B PATH/verify.py --lean** | From the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal) with Mathlib built, replace PATH with the absolute Inside-R343 directory. Adds rebuilding the six proof files with warnings as errors. Use Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. This environment is separate. |

## What was formalized

* [Program.lean](Program.lean) and [13 axiom reports](Program-log.txt) cover isometric inner products, exact programming and return, dimension bounds and approximate inequalities in joint vector norm. Scalar mean fits do not verify the vector hypotheses.
* [Dual.lean](Dual.lean) and [four reports](Dual-log.txt) prove trace positivity, separation, the weighted error inequality and the resulting bound for real matrices satisfying the stated hypotheses.
* [Counter.lean](Counter.lean) and [four reports](Counter-log.txt) concern powers of a unitary, orthogonality, required dimension and a return with a phase.

* [Depth.lean](Depth.lean) and [seven reports](Depth-log.txt) check bounds on matrix entries, products and mixtures for the depth exclusion. [Banks.lean](Banks.lean) and [five reports](Banks-log.txt) check the phase and convolution inequalities and contradiction given the numerical limits. The identification of the extreme coefficient, the partial transpose argument, local measurement and preparation constructions are paper steps in [Depth.md](Depth.md).
* [depth.py](depth.py) uses exact intervals for the angle means, four-term fit, mixture bounds and vacuum separation. Separate sparse numerical checks directly apply each measurement to its own 120-spin states. See [the replay](depth.txt). The four-term coefficients arose through an exploratory linear optimization over bands, with a grid of directions bounding each amplitude. No optimizer is needed to certify them.

* [Locate.lean](Locate.lean) and [five reports](Locate-log.txt) check the scalar product budget and the disjoint bounds used by the [four-launch test](Locate.md). [locate.py](locate.py) checks the numerical separation and binomial tails from those limits. [Report](locate.txt).

The verifier matches every theorem name to its stored report, rejects proof placeholders and checks the listed axiom dependencies against the usual three. A rebuilt proof is stronger evidence than inspecting a stored report. The correspondence of the physical models to those hypotheses, the matrix entries, the data, the return constructions and the curvature enumeration have separate checks. There is no single formal derivation of the programme here.

## How to inspect the evidence

1. [copies.py](copies.py) and [relative.py](relative.py) use rational data and integer interval checks. The [reports for independent inputs](copies.txt) and [relative inputs](relative.txt) give outward bounds. The CSV matrices in the witness directory contain the lower triangle row by row. The weights are one column. Selection of the matrices was informed by the data.
2. [audit.py](audit.py) uses another implementation with the same witnesses. [Report](audit.txt) and [method](Audit.md). This floating-point check has different rounding and a slightly wider sector window. It is an internal cross-check. Neither it nor the search constitutes outside review.
3. [three.py](three.py) verifies the [prospective inequalities](three.txt) on the retrospective choices. [counter.py](counter.py) and [reset.py](reset.py) use the R341 schedules, with [counter](counter.txt) and [reset](reset.txt) results. Simulations of stages and coefficient identities have finite numerical precision.
4. [curvature.py](curvature.py) runs a separate integer and rational enumeration of small sphere models. The verifier checks the [short](curvature.txt) and [extended](curvature-extra.txt) forms. The completeness argument is in [Curvature.md](Curvature.md).

## Optional witness search

Run **python -B search.py ../Inside-R341 NEW_DIRECTORY**. Use a new directory outside this study. [The search](search.py) proposes fourteen files by floating-point optimization. Its output can vary across environments. Give the directory as the final optional argument to **python -B copies.py ../Inside-R341**, **python -B relative.py ../Inside-R341** and **python -B audit.py ../Inside-R341** to check a fresh set. The reference rerun regenerated all fourteen files byte for byte. The primary certificates depend only on the supplied witnesses and interval checks, irrespective of how they were found.

The display embeds all 122 rows and the 1,035-copy fitted probabilities. [check_view.py](check_view.py) compares them with the original CSV and the diagonal of the witness, and exercises the interactive controls at nine widths. The page can be opened directly from disk.
