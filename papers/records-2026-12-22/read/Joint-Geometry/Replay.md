[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Replay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the joint geometry edition

[Guide](README.md) · [Research context](Context.md) · [File hashes](../../collection/Joint-Geometry/SHA256SUMS.txt) · [Verifier](../../collection/Joint-Geometry/verify.py)

Extract the entire archive. Keep Joint-Geometry and Clock-Sky alongside one another. The latter contains the previous edition, including the DESI files. The figure in [index.html](../../collection/Joint-Geometry/index.html) runs offline in a browser. The research texts use Markdown with mathematical notation.

Run in Joint-Geometry with Python 3.12.14, assertions enabled, NumPy 2.3.5 and SciPy 1.17.0. No data download is needed.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py --previous

This checks file hashes for both directories, local link targets and saved Lean reports. It runs the seven new numerical programs and all seven earlier ones, comparing printed results with the saved text. The manifest paths are relative to the parent of Joint-Geometry. The manifest excludes itself. Omit the previous option to skip the earlier calculations. Different versions, platforms and floating-point implementations can change the last printed digits. Review any differences before interpreting the results.

## Formal replay

The standalone files import Mathlib. The reference run uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Use a prepared environment with those dependencies on the Lean search path. The archive contains the source and dependency reports, not the compiler or a copy of Mathlib.

    python -B verify.py --lean --previous

Alternatively place the new files in a prepared Lake project and use commands of this form for each source.

    lake env lean -DwarningAsError=true Minimum.lean

| File | Statements | Scope |
|---|---:|---|
| [Rigid](../../collection/Joint-Geometry/Rigid.lean) · [report](../../collection/Joint-Geometry/Rigid-log.txt) | 1 | Abstract six-dimensional rank dichotomy given kernel and linear identities |
| [Cofactor](../../collection/Joint-Geometry/Cofactor.lean) · [report](../../collection/Joint-Geometry/Cofactor-log.txt) | 5 | Diagonal determinant, trace inverse, axial symbol and selected scalar implications |
| [Transport](../../collection/Joint-Geometry/Transport.lean) · [report](../../collection/Joint-Geometry/Transport-log.txt) | 4 | Propagation on a connected space with local positive weights, residual and zero tests |
| [Four](../../collection/Joint-Geometry/Four.lean) · [report](../../collection/Joint-Geometry/Four-log.txt) | 7 | Spatial determinant, balanced cancellation, bend, transfer, coefficients, error and circuit algebra |
| [Expansion](../../collection/Joint-Geometry/Expansion.lean) · [report](../../collection/Joint-Geometry/Expansion-log.txt) | 6 | Pointwise cost, equality, rate and curvature identities, data interval implication |
| [Minimum](../../collection/Joint-Geometry/Minimum.lean) · [report](../../collection/Joint-Geometry/Minimum-log.txt) | 1 | Energy inequality and equality on the entire ray from the specified derivative, using monotonicity and continuity |
| [Waves](../../collection/Joint-Geometry/Waves.lean) · [report](../../collection/Joint-Geometry/Waves-log.txt) | 3 | Directional Hessian contraction, angular wave equation and longitudinal factorization |
| [Response](../../collection/Joint-Geometry/Response.lean) · [report](../../collection/Joint-Geometry/Response-log.txt) | 3 | Combined directional response recurrence and exclusion of exceptional values |

That is 30 new reported statements and [38 earlier ones](../Clock-Sky/Replay.md). The continuum constructions, functional variation, derivation of the ray derivative from the full equations, characteristic curve, cosmological application and empirical interpretation need ordinary mathematical and physical review. No compilation asserts the truth of the premises.

## Numerical replay

| Source | Results | Scope |
|---|---|---|
| [ruler.py](../../collection/Joint-Geometry/ruler.py) | [output](../../collection/Joint-Geometry/ruler.txt) | Six directions, shear, hidden scalar and 128 error corners |
| [checks.py](../../collection/Joint-Geometry/checks.py) | [output](../../collection/Joint-Geometry/checks.txt) | Rotated cofactor ranks, linear equations, curvature symbol, competing laws |
| [cells.py](../../collection/Joint-Geometry/cells.py) | [output](../../collection/Joint-Geometry/cells.txt) | Averaged and pointwise failures |
| [transport.py](../../collection/Joint-Geometry/transport.py) | [output](../../collection/Joint-Geometry/transport.txt) | Singular lapse, tetrahedral bend, momentum transfer, 512-point circuit and finite segment |
| [rods.py](../../collection/Joint-Geometry/rods.py) | [output](../../collection/Joint-Geometry/rods.txt) | Exact rational wave calculations |
| [expansion.py](../../collection/Joint-Geometry/expansion.py) | [output](../../collection/Joint-Geometry/expansion.txt) | Remaining time range, minimum shape, simultaneous radial limit and all-distance fits |
| [regularity.py](../../collection/Joint-Geometry/regularity.py) | [output](../../collection/Joint-Geometry/regularity.txt) | Analytic bound checks and 128 ten-bit simulations |

Numerical agreement checks examples and implementation. The test families and interpretations are described in the papers. Computations were performed locally. No change to a public release is implied.
