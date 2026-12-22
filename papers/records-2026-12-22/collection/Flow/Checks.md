# Reproduce chapter 36

[Guide](README.md) · [Verifier](verify.py) · [Archive manifest](SHA256SUMS.txt) · [Chapter 35 dependencies](../Departure/Checks.md)

Extract all 36 folders together and work in Flow. Use Python with assertions enabled. The tested environment was Windows with Python 3.12.14 and the following dependencies.

    python -m pip install numpy==2.3.5 scipy==1.17.0 numba==0.63.1 llvmlite==0.46.0
    python -B verify.py

This checks the checksums and relative links, reads the formal dependency reports, regenerates the counterflow, flux, history, survey, bias, summary, matter and ratio tables, then compares 199 numbers with the interactive page. It uses the preserved microwave and lensing calculations and public data. The viewer works offline.

## Slow checks and formal verification

    python -m pip install camb==1.6.6 sympy==1.14.0 mpmath==1.3.0 packaging==25.0
    python -B verify.py --lean --camb --full

* --lean recompiles [Flow](Flow.lean) and [Interpolate](Interpolate.lean) with warnings as errors and compares the [21](Flow-log.txt) and [17](Interpolate-log.txt) dependency reports. Use Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path. Only statements in those sources are formally checked.
* --camb regenerates the [extended primary control](control.py) and [linear and nonlinear lensing controls](lenscontrol.py). They are external comparisons.
* --sky runs [the primary replay](replay.py) with coefficients, independent comparison bands, costs and refits. --full includes it and adds [the independent projection audit](audit.py) and [lensing reconstruction comparison](lensing.py). Allow several minutes, five workers and ample free memory. Use the individual commands in separate processes if desired. The numerical comparisons are strict text matches. Small cross-platform differences need inspection.
* --previous recursively invokes earlier default checks, forwarding the Lean flag. The archive builder also checks that every earlier file is byte-identical to its entry in the preceding edition. Each new SHA-256 manifest excludes itself.

## Evidence map

| Question | Paper | Implementation and output |
|---|---|---|
| Exact moving inputs | [Gravitational constraints](Counterflow.md) | [counterflow](counterflow.py) · [checks](counterflow.txt) |
| Composite phase flux | [Phase flux](PhaseFlux.md) | [flux](flux.py) · [checks](flux.txt) |
| Finite frequency information | [Interpolation](Interpolate.md) · [Gain](Range.md) | [range cost](range_cost.py) · [numbers](range_cost.txt) |
| Memory of an earlier state | [History](History.md) | [history](history.py) · [local comparisons](history.txt) · [angular cutoffs](transport.py) |
| Fixed input families | [Preparation](Preparation.md) | [basis](basis.py) · [fit](parameters.py) · [coefficients](parameters.txt) · [bands](detail.py) · [predictions](detail.txt) |
| Refits after looking | [Preparation](Preparation.md) | [wider projection](wider.py) · [refit](refit.py) · [weights](refit.txt) · [extension](longer.py) · [weights](longer.txt) · [bands](extra.txt) |
| Galaxy motion | [Survey](Survey.md) · [Bias](Bias.md) | [survey](survey.py) · [columns](survey.txt) · [bias](bias.py) · [fits](bias.txt) |
| Shared comparison | [Forecast](Shape.md) | [summary](summary.py) · [results](summary.txt) · [audit](audit.txt) · [conventional bands](control.txt) |
| Gravitational bending | [Projection](Lensing.md) · [PR4 source](LensData.md) | [Weyl evolution](weyl.py) · [lensing bands](lensing.txt) · [controls](lenscontrol.txt) |
| Matter power | [Shape](Shape.md) | [contrast](contrast.py) · [powers](contrast.txt) · [statistic](ratio.py) · [numbers](ratio.txt) |

All data required for these comparisons are local. The [optional PR4 extractor](get_lens.py) documents the pinned upstream files. [The earlier data guide](../Departure/Checks.md) identifies the Planck primary spectra and BOSS inputs.
