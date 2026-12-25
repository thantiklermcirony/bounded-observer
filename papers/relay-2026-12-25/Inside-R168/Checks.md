# R168 verification and scope

[Overview](README.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt)

All examples are constructed. No experimental records or medical data enter this package. The derivations in the papers include steps outside Lean. Mathematical consistency of these models does not establish their physical selection.

## Formal coverage

The verifier checks the complete list of theorem names against the saved dependency reports, rejects admissions and checks that dependencies are contained in propext, Classical.choice and Quot.sound. The count includes supporting lemmas. Compiling the sources is a separate option.

| Source | Statements | Scope | Output |
| --- | ---: | --- | --- |
| [Tilt](Tilt.lean) | 9 | Real inner product estimates for the weighted step, including the symmetric and skew comparison | [Report](Tilt-log.txt) |
| [Echo](Echo.lean) | 5 | Dilation identities, insertion estimates and the paired norm estimate under the specified premises | [Report](Echo-log.txt) |
| [Front](Front.lean) | 6 | Composing weighted bounds, converting to a detected signal, scalar exclusion and lower bounds for the constructed path | [Report](Front-log.txt) |
| [Memory](Memory.lean) | 4 | Return defect identity, exact zero criterion, switching induction and error accumulation from the recurrences | [Report](Memory-log.txt) |
| [Future](Future.lean) | 5 | Scalar polynomials on the unit interval, finite spectral sums, the contrast gap and the factor six for measurement error | [Report](Future-log.txt) |

The setup of the physical instruments and contact layers, the spectral theorem, quadrature and moment arguments, infinite-time limits, transport asymptotics and the other channel and wave proofs are given on paper. The exact numerical checks are programs outside Lean. The verifier checks reproducibility of the saved results.

## Replays

| Source | Calculation | Output |
| --- | --- | --- |
| [propagate](propagate.py) | Block bounds, local echo controls and rational swap schedules | [Results](propagate.txt) |
| [reader](reader.py) | Local blank-state instrument, proposal enumeration and diffusive arrival | [Results](reader.txt) |
| [wire](wire.py) | Full small-system checks against one-body propagation and uniform-bath transport | [Results](wire.txt) |
| [noise](noise.py) | Energy estimates, retention bound and examples of phase loss | [Results](noise.txt) |
| [five](five.py) | Rational gate and coin averaging, two-tick returns, strict integer comparisons and tail certificate | [Results](five.txt) |
| [forecast](forecast.py) | Rational extremal forecasts, recurrences, finite-error failure and the sparse decision | [Results](forecast.txt) |
| [bath](bath.py) | Hidden slot, tagging, biased bath and first arrival | [Results](bath.txt) |
| [carrier](carrier.py) | Reversal, Bell transfer, contact counts and survival | [Results](carrier.txt) |
| [wavecheck](wavecheck.py) | Spectral, packet, receiver and finite-region comparisons | [Results](wavecheck.txt) |

## Running the checks

Run from a clean extracted copy. Extra files change the manifest. The first command uses Python alone to check integrity and reports. The second runs all nine calculations and requires NumPy. The third adds browser checks with Python Playwright and a local Chromium-family browser. The page itself opens offline. It needs no installation. The two scripts five.py and forecast.py can also run directly with standard Python.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/browser"
```

At four widths the [figure](index.html) is checked for layout overflow, script errors, local links and controls. Both displayed success probabilities and raw contrasts at all 1,401 positions are compared with integer calculations. Each of 15 forecast cutoffs is checked against a fresh evaluation of both intervals.

For recompilation use the Mathlib environment from the [pinned One Law Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal). R168 imports Mathlib and its own local modules. From that formal directory with its dependencies built, run

```text
lake env python -B "/absolute/path/to/Inside-R168/verify.py" --lean
```

The binary on PATH and compiled dependencies on LEAN_PATH must match. Resolve relative library paths against the formal directory first. The verifier compiles Tilt before the other files into a temporary directory, treats warnings as errors and checks the output against the reports. The browser option can be combined with the Lean option.

Reference environment used Python 3.12.14, NumPy 2.3.5, Playwright 1.66.1 with Edge, Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Matrix calculations use floating point unless the study specifies exact arithmetic. If a transcript differs on another platform inspect rounding and tolerances before interpreting the difference.
