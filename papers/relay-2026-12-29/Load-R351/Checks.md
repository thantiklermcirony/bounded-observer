# Reproduction and proof boundaries

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Main study verification](../Inside-R351/Checks.md)

Extract the complete archive, keeping the sibling folders. Use Python 3.11 with assertions enabled. The numerical checks used NumPy 2.3.3. No network connection is needed once dependencies are installed.

- **python -B verify.py --portable** checks file hashes and references, saved Lean reports, four standard-library replays and the rational filter bounds.
- **python -B verify.py** also runs the ten-coordinate calculation and the finite filter on rounded data.
- **lake env python -B PATH/verify.py --lean** from the [same workspace as R349](../Inside-R349/Checks.md) additionally rebuilds both modules from source, with warnings treated as errors.

## Formal proof boundaries

[Load.lean](Load.lean) · [13 statements](Load-log.txt). Given the four response formulas, **schedule** proves the quarter-gap bound for all integers $n\ge229$. **delay** requires a wait of at least $2/\delta-2$ for the star and end-path probability gap to reach a quarter. **continuum** proves the upper bound below seven sixteenths for positive loading. The spectral derivation, strictness at the finite-load envelope, generic density, cubic asymptotic and loss model are paper arguments.

[Ratio.lean](Ratio.lean) · [15 statements](Ratio-log.txt). The module proves two limiting ratios under explicit expansions and remainder conditions, eventual nonzero denominators, common affine invariance, a signature table, and a separately loaded coefficient identity. Passing from a physical Hamiltonian to the expansions, the nonlinear response argument, the graph algorithm and the finite filter are outside the module.

**The graph recognition theorem and sharp order in [Recognize](Recognize.md) are on paper.** No Lean result is claimed for the full test or the complete programme. All new data are generated. A simulation of a stipulated model does not validate that model as a law of nature.

## What was run

| Calculation | Coverage |
|---|---|
| [recognize.py](recognize.py) · [results](recognize.txt) | Exact Gaussian integer and rational tables for 71 weighted graph examples with hidden basis changes. Two twists on cycles of size 3 to 9, including a sign-twisted triangle equivalent to a star. A weighted trace check on three overlapping four-cycles. |
| [rebuild.py](rebuild.py) · [results](rebuild.txt) | Exact Taylor coefficients with unequal positive additions, varying row orientation, nonlinear readout and launch-dependent time scales. All 1,099 labelled simple graphs on one through five vertices and eight larger examples. Isolated sites excluded from the target. |
| [ratio.py](ratio.py) · [results](ratio.txt) | Exact equal-load signatures on four-, six- and eleven-site examples. Excludes 1,140 zero denominators and keeps the unequal-load failure. |
| [contrast.py](contrast.py) · [results](contrast.txt) | Rational schedules and phase reduction with 85 and 130 decimal digits, followed by ordinary floating-point cosine. The computed examples test the formulas. The asymptotic proof is analytic. |
| [filter.py](filter.py) · [results](filter.txt) | Rational Taylor weight and error checks via **--exact**. A separate simulation uses 49 times per curve and probabilities rounded to six decimal places. The detector must have calibrated probabilities here. |
| [physical.py](physical.py) · [results](physical.txt) | Full Hamiltonian evolution on 720 cases and a three-load control table of 6,939 entries with an independent arithmetic error budget. See [the stability note](Stability.md). |

No search for priority or independent physical replication is claimed. The primary literature linked in the papers identifies related questions and methods.
