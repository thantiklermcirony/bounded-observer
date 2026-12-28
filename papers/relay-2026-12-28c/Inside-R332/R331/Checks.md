# Replaying R331

[Overview](README.md) · [File hashes](SHA256SUMS.txt) · [Verifier](verify.py)

Run from the extracted study directory with assertions enabled.

```sh
python -B verify.py --portable
python -B verify.py
```

The portable mode checks local file integrity, links and the saved list of supporting statements using only Python. The second adds all three numerical replays. Reference environment was Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 with single-thread numerical libraries. Report comparison is textual. Other triangulation, eigensolver or rounding conventions may change printed numbers. Review the assertions and the individual results if a report differs.

* [Web generation and harmonic solver](web.py) constructs periodic triangulations, lifts the edge labels, checks the crossing identity and compares a reduced positive Laplacian determinant to the harmonic form result on both graphs. The random construction checks paired edges, distinct directed edges, period closure and triangle count on the reported seeds. No claim is made for general point sets or small sample sizes.
* [Small rooms](tones.py) compares exact integer cofactors on three rooms, periodic tones, finite-difference Bloch slopes in four directions, a misregistered example and a joint finite Hermitian generator. [Output](tones.txt)
* [Disordered rooms](survey.py) compares the winding calculation with the first four nonconstant modes on each field. [Output](survey.txt)
* [Angle solver](packing.py) checks the stationary equations, the derivative in one direction, the weighted determinant, two forms and two partitions of area. [Output](packing.txt)

## Formal scope

[Angle.lean](Angle.lean) · [Eight axiom reports](Angle-log.txt)

Use Lean 4.37.0-rc2 in the prepared [project environment](https://github.com/thantiklermcirony/bounded-observer/tree/065563740ce7f47e6f6043f13812611d0a21fc14/formal). Run **lake env lean -j4 -DwarningAsError=true PATH_TO_FILE** with the full file path. Alternatively run **python -B verify.py --lean** with the toolchain and Mathlib paths already active.

These statements check the triangle excess, its equality case and finite sum, the scalar speed ratio, and the local elimination and determinant arithmetic for subdivision. The finite sum assumes the area and cost identities. The winding, topological, spectral and equilibrium proofs are written arguments for review. Numerical checks are floating point except for the explicitly indicated integer calculations.
