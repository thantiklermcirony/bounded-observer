[All studies](../../ORDER.md) · [Original source](../../collection/Flow/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 36

[Guide](README.md) · [Verifier](../../collection/Flow/verify.py) · [Archive manifest](../../collection/Flow/SHA256SUMS.txt) · [Chapter 35 dependencies](../Departure/Checks.md)

Extract all 36 folders together and work in Flow. Use Python with assertions enabled. The tested environment was Windows with Python 3.12.14 and the following dependencies.

    python -m pip install numpy==2.3.5 scipy==1.17.0 numba==0.63.1 llvmlite==0.46.0
    python -B verify.py

This checks the checksums and relative links, reads the formal dependency reports, regenerates the counterflow, flux, history, survey, bias, summary, matter and ratio tables, then compares 199 numbers with the interactive page. It uses the preserved microwave and lensing calculations and public data. The viewer works offline.

## Slow checks and formal verification

    python -m pip install camb==1.6.6 sympy==1.14.0 mpmath==1.3.0 packaging==25.0
    python -B verify.py --lean --camb --full

* --lean recompiles [Flow](../../collection/Flow/Flow.lean) and [Interpolate](../../collection/Flow/Interpolate.lean) with warnings as errors and compares the [21](../../collection/Flow/Flow-log.txt) and [17](../../collection/Flow/Interpolate-log.txt) dependency reports. Use Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path. Only statements in those sources are formally checked.
* --camb regenerates the [extended primary control](../../collection/Flow/control.py) and [linear and nonlinear lensing controls](../../collection/Flow/lenscontrol.py). They are external comparisons.
* --sky runs [the primary replay](../../collection/Flow/replay.py) with coefficients, independent comparison bands, costs and refits. --full includes it and adds [the independent projection audit](../../collection/Flow/audit.py) and [lensing reconstruction comparison](../../collection/Flow/lensing.py). Allow several minutes, five workers and ample free memory. Use the individual commands in separate processes if desired. The numerical comparisons are strict text matches. Small cross-platform differences need inspection.
* --previous recursively invokes earlier default checks, forwarding the Lean flag. The archive builder also checks that every earlier file is byte-identical to its entry in the preceding edition. Each new SHA-256 manifest excludes itself.

## Evidence map

| Question | Paper | Implementation and output |
|---|---|---|
| Exact moving inputs | [Gravitational constraints](Counterflow.md) | [counterflow](../../collection/Flow/counterflow.py) · [checks](../../collection/Flow/counterflow.txt) |
| Composite phase flux | [Phase flux](PhaseFlux.md) | [flux](../../collection/Flow/flux.py) · [checks](../../collection/Flow/flux.txt) |
| Finite frequency information | [Interpolation](Interpolate.md) · [Gain](Range.md) | [range cost](../../collection/Flow/range_cost.py) · [numbers](../../collection/Flow/range_cost.txt) |
| Memory of an earlier state | [History](History.md) | [history](../../collection/Flow/history.py) · [local comparisons](../../collection/Flow/history.txt) · [angular cutoffs](../../collection/Flow/transport.py) |
| Fixed input families | [Preparation](Preparation.md) | [basis](../../collection/Flow/basis.py) · [fit](../../collection/Flow/parameters.py) · [coefficients](../../collection/Flow/parameters.txt) · [bands](../../collection/Flow/detail.py) · [predictions](../../collection/Flow/detail.txt) |
| Refits after looking | [Preparation](Preparation.md) | [wider projection](../../collection/Flow/wider.py) · [refit](../../collection/Flow/refit.py) · [weights](../../collection/Flow/refit.txt) · [extension](../../collection/Flow/longer.py) · [weights](../../collection/Flow/longer.txt) · [bands](../../collection/Flow/extra.txt) |
| Galaxy motion | [Survey](Survey.md) · [Bias](Bias.md) | [survey](../../collection/Flow/survey.py) · [columns](../../collection/Flow/survey.txt) · [bias](../../collection/Flow/bias.py) · [fits](../../collection/Flow/bias.txt) |
| Shared comparison | [Forecast](Shape.md) | [summary](../../collection/Flow/summary.py) · [results](../../collection/Flow/summary.txt) · [audit](../../collection/Flow/audit.txt) · [conventional bands](../../collection/Flow/control.txt) |
| Gravitational bending | [Projection](Lensing.md) · [PR4 source](LensData.md) | [Weyl evolution](../../collection/Flow/weyl.py) · [lensing bands](../../collection/Flow/lensing.txt) · [controls](../../collection/Flow/lenscontrol.txt) |
| Matter power | [Shape](Shape.md) | [contrast](../../collection/Flow/contrast.py) · [powers](../../collection/Flow/contrast.txt) · [statistic](../../collection/Flow/ratio.py) · [numbers](../../collection/Flow/ratio.txt) |

All data required for these comparisons are local. The [optional PR4 extractor](../../collection/Flow/get_lens.py) documents the pinned upstream files. [The earlier data guide](../Departure/Checks.md) identifies the Planck primary spectra and BOSS inputs.
