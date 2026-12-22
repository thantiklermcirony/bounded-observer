[All studies](../../ORDER.md) · [Original source](../../collection/Imprint/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 34

[Guide](README.md) · [Verifier](../../collection/Imprint/verify.py) · [Manifest](../../collection/Imprint/SHA256SUMS.txt) · [Prior edition](../Origin/Checks.md)

Extract all 34 folders together. Work in Imprint with Python assertions enabled. The tested environment was Windows with Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The default replay uses local files, including the stored plasma table. Printed floating point results can differ on other installations.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

To regenerate the external comparison in memory and compare its output with the saved rows, add CAMB. To recompile the new Lean statements use Lean 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -m pip install camb==1.6.6 sympy==1.14.0 mpmath==1.3.0 packaging==25.0
    python -B verify.py --lean --camb

Add --previous to replay earlier chapters recursively. The current manifest covers all files except itself. The builder checks the prior files byte for byte against the preceding archive. The verifier checks local references in the current chapter, saved Lean reports, eight calculations, 790 numbers on the interactive page and the optional ninth calculation.

| File and output | Scope |
|---|---|
| [seed.py](../../collection/Imprint/seed.py) · [numbers](../../collection/Imprint/seed.txt) | Initial constraint data in seven nonlinear trials, both signs and two spatial resolutions. |
| [ledger.py](../../collection/Imprint/ledger.py) · [numbers](../../collection/Imprint/ledger.txt) | Thermal resource and fluctuation scales. |
| [bath.py](../../collection/Imprint/bath.py) · [numbers](../../collection/Imprint/bath.txt) | Exact numerical margins for the expansion argument, acoustic quadrature and [DESI comparison](../Return-Field/Sky.md). |
| [angular.py](../../collection/Imprint/angular.py) · [numbers](../../collection/Imprint/angular.txt) | Streaming identities, energy exchange and direct forcing bound. |
| [plasma.py](../../collection/Imprint/plasma.py) · [table](../../collection/Imprint/plasma.txt) | Optional standard-model comparison with CAMB. The powers use the fiducial survey volume convention. |
| [velocity.py](../../collection/Imprint/velocity.py) · [numbers](../../collection/Imprint/velocity.txt) | Ruler, distance and velocity checks and primal and dual fits using the table and [BOSS products](../Selection/Multipoles.md). |
| [marker.py](../../collection/Imprint/marker.py) · [numbers](../../collection/Imprint/marker.txt) | Optical and motion bounds and finite-band comparison. |
| [shear.py](../../collection/Imprint/shear.py) · [numbers](../../collection/Imprint/shear.txt) | Rational checks on quadratic response estimates. |
| [coast.py](../../collection/Imprint/coast.py) · [numbers](../../collection/Imprint/coast.txt) | Relativistic trajectory example and energy requirements. |

The interactive viewer was inspected at desktop and phone width. All 91 combinations within the three independent controls were exercised, as were the two wave presets.

The [22 new Lean statements](../../collection/Imprint/Imprint.lean) bring the cumulative number of recorded dependency reports to 1,019. They check algebra for the constraint, sign change, temperature compression, expansion, stress, angular streaming, energy cancellation and velocity fit. The continuum existence argument, thermal inequalities, survey inference and simulation are separate mathematical arguments and numerical checks. The data have been used in previous chapters. Reanalysis does not turn them into an independent replication.
