# Reproduce R280

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R280. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R280/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Result |
|---|---|
| [Record.lean](Record.lean) | [29 dependency reports](Record-log.txt) for the minor identity, reconstruction in a nonzero chart, leakage, a Schmidt-vector witness, normality criterion and selected scalar steps |
| [edge.py](edge.py) | [400 passive mixtures, 10,000 simulated isometry corners](edge.txt) and limiting controls |
| [complete.py](complete.py) | [400 spin-flip minima and 2,400 reconstructed mixtures](complete.txt) |
| [paired.py](paired.py) | [1,200 boundary completions](paired.txt), a paired control and 200 mixtures |
| [five.py](five.py) | [Five-count statistical controls](five.txt) with two upper tails |
| [protocol.py](protocol.py) | [100 witness comparisons and synthetic trials](protocol.txt), including a boundary state |
| [floor_bounds.py](floor_bounds.py) | [Rational spectrum check](floor_bounds.txt), six-mode multiplicities and mean event rate |
| [prefix.py](prefix.py) | [Three earlier-memory examples](prefix.txt) with isometry tests and exact bounds in the source notes |
| [pairs.py](pairs.py) | [Pair limits and shot counts](pairs.txt), including rational tests for four complex histories and two residual dimensions |
| [swap.py](swap.py) | [Fermionic mixing](swap.txt), phase errors and number blocks |
| [chart.py](chart.py) | Matrix comparisons for the [interactive display](index.html) |

### Reading the numerical evidence

The edge calculation samples a four-row, two-column corner of a complex Haar frame. Start with a complex Gaussian matrix, split off four rows, and use the Cholesky factor of the total column Gram matrix to normalize columns. A two-dimensional complex Wishart draw replaces the sum from the other 2,460 rows. This follows by orthogonalizing two independent Gaussian columns. The two successive squared perpendicular lengths have gamma shapes 2,460 and 2,459. Their projected coefficient is an independent standard circular Gaussian. The sampler uses no trajectory integration or precomputed collaborator data.

The profile uses a declared integer rounding rule. The rank arithmetic uses exact counts and fractions where shown. Eigenvalues, random frames, fitted witnesses, rotations, matrix factorizations, trigonometric comparisons and binomial quantiles are numerical. The complete-data construction tests generic matrices by singular-value decomposition. Its paper proof covers degeneracies. The three validation sample sizes illustrate separate hypothetical tests. They are not observed frequencies.

The offline experiment uses a conditional middle matrix made from a fraction of the standard Bell state and the remaining fraction of the product state 01. For Bell fraction t, the exact cost per unit middle probability is t/2. The simpler witness gives half the difference between the square root of the sum of squares of t and 1−t and the number 1−t. For ratios a and b per hundred middle events the allowance is the square root of ab divided by 100. The display classifies exact population data. Sampling error is handled separately in [the trial design](Protocol.md).

The formalization does not cover the entire spin-flip minimization, projection of arbitrary ancillas, Haar measure, time-dependent realization, confidence coverage or physical applicability. Source notes give the additional proofs. No private communications, experimental measurements or externally produced trajectories enter this package.
