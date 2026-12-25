# Replaying R164

[Main paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Lean](Turn.lean) · [Dependency report](Turn-log.txt)

Run from a freshly extracted directory with assertions enabled.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
```

The portable check uses only standard Python. It checks file hashes, local Markdown links and saved dependency reports. The second adds numerical replays, comparing the text outputs. The last also compiles the Lean file with warnings treated as errors. Tested on Python 3.12.14, NumPy 2.3.5, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on the import path.

## What each test covers

* [Turn.lean](Turn.lean) checks 15 statements. Turn.measurement gives the probability difference from cyclic normalized additive trace, a squared generator and anticommutation assumptions. The variables are the spatial matrices multiplied by the imaginary unit. The two words in Lean have a factor two that the measurement divides out. Turn.anticommute and Turn.cancellation show why an invertible reversing operator erases the signal. Count, error and variance identities are individual proof steps.
* [Turn calculations](turn.py) and [output](turn.txt) test the [pulse model](README.md), [pooled means](Response.md) and [four-direction error bounds](Residual.md) using explicit finite matrices. Examples include 54 orientation counts, 648 finite-resolution checks and two sampling times that miss a split.
* [Exchange calculations](exchange.py) and [output](exchange.txt) check ranks for three sites and recovery of signed couplings in 24 synthetic networks. [Read the assumptions](Exchange.md).
* [Profile calculations](profiles.py) and [output](profiles.txt) check the six-site example, multiplicities, components, commutator bounds, quadrature and a two-site distinction. [Read the proof](Profiles.md).

These calculations mix exact arithmetic and floating-point assertions. They test examples and implementation. The geometry, orientation argument beyond the pulse algebra, rank and spectral arguments, exchange inverse, analytic identifiability and statistical consequences are written mathematics. No experiment on physical systems, general machine verification or independent peer review is claimed.
