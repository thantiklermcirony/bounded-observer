[All studies](../../ORDER.md) · [Original source](../../collection/Common-Cone/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the common-cone chapter

[Guide](README.md) · [Verifier](../../collection/Common-Cone/verify.py) · [File hashes](../../collection/Common-Cone/SHA256SUMS.txt) · [Prior edition](../Material-Time/Replay.md)

Extract all eleven folders together. From Common-Cone run

    python -B verify.py

This chapter uses the Python standard library, tested with Python 3.12.14 with assertions enabled. To compile the Lean checks as well, use Lean 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

The verifier checks all hashes in the outer manifest, local document targets in this chapter, the saved proof report and eight program outputs. The manifest excludes itself. The separate interactive [figure](../../collection/Common-Cone/index.html) works offline. Its display logic was tested at all 181 angle settings with a simulated document interface. Browser layout and appearance were not part of that check.

| Calculation | Check |
|---|---|
| [Shape](../../collection/Common-Cone/shape.py) · [output](../../collection/Common-Cone/shape.txt) | Rational rank calculations and 52 matrix identities on noncommuting examples, including nonlinear reparametrizations and a failing extra term. This tests the derivative identity, independent of the residual flux test. |
| [Tilt](../../collection/Common-Cone/tilt_test.py) · [output](../../collection/Common-Cone/tilt_test.txt) | Two kinds of clock, the uncompensated control and a smooth transition with ranks 6, 1, 6. |
| [Scalars](../../collection/Common-Cone/scalar_test.py) · [output](../../collection/Common-Cone/scalar_test.txt) | Five scalar fields, an active four-form, symbol and flux, a singular model, a loaded wave and an incomplete repeated root. |
| [Gauge](../../collection/Common-Cone/gauge_test.py) · [output](../../collection/Common-Cone/gauge_test.txt) | Mixed quadratic gauge families and two controls, including a cubic passing a first-order check. |
| [Joint waves](../../collection/Common-Cone/mixed_test.py) · [output](../../collection/Common-Cone/mixed_test.txt) | Four scalar fields, two gauge pairs, rotated and coordinate directions, and a missing-half control. |
| [Coefficient count](../../collection/Common-Cone/count.py) · [output](../../collection/Common-Cone/count.txt) | Integer witnesses and finite-field lower bounds on real rank in the two-scalar and one-gauge case. |
| [Angle](../../collection/Common-Cone/angles.py) · [output](../../collection/Common-Cone/angles.txt) | Synthetic signed calibrations and 30 predictions for two laws with the same calibration. The extra quartic term is detected at all 18 nonparallel settings. |
| [Released loads](../../collection/Common-Cone/relax.py) · [output](../../collection/Common-Cone/relax.txt) | Exact affine minimization and numerical integration of flat, spherical and hyperbolic shell formulas. The printed integrals use floating point. |

## What Lean verifies

[Cone.lean](../../collection/Common-Cone/Cone.lean) and its [axiom report](../../collection/Common-Cone/Cone-log.txt) contain 31 selected statements. In particular **twoDirections** extends the nonzero response across a connected, locally connected patch given a continuous Hessian with a surviving two-by-two minor and the separated form on the starting component. This includes the topological continuation argument. The separated form itself is derived in prose. Other statements cover tensor symmetries, normalization, charge algebra, translations, the fold, the angular formula, a convexity obstruction, preservation of the symbol equation and coefficients in the energy bounds.

Lean does not verify the continuum variational setup, the local PDE solver, the entire classification of the gravitational or mixed field laws, the physical access assumptions or the empirical relevance of the models. Numerical examples test candidate formulas and failure modes. They are not independent experiments.

## Earlier chapters

To include earlier calculations, follow the [prior environment notes](../Material-Time/Replay.md), install the stated numerical dependencies and allow several gigabytes of memory. Then run

    python -B verify.py --previous --lean

The current archive carries the ten earlier chapters byte for byte. They contributed 261 selected Lean statements and 75 calculation replays. The combined index therefore contains **292 selected statements and 83 replays**. These totals describe the archive's contents. The release check here freshly compiles this chapter and replays its eight calculations, with file identity checks for the earlier edition.
