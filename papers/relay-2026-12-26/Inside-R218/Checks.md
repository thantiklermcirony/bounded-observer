# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R218 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used mpmath 1.3.0. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R218/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Scope of formal verification

| Lean source | Statements | Checked ingredients |
|---|---|---|
| [Echo](Echo.lean) · [log](Echo-log.txt) | 8 | Diagonal response, cubic factor, sign and rescattering bounds, energy identity |
| [Plane](Plane.lean) · [log](Plane-log.txt) | 8 | Uniform slope and curvature bounds, determinant sign, two-interval uniqueness, positivity of weighted sums, polarization and cancellation |
| [Combine](Combine.lean) · [log](Combine-log.txt) | 6 | Choice and combination of fixed weights given the triangular inequalities, exact and stable consequences |

These are partial proofs. Their count happens to equal the number of measurements in the compact-range theorem. The PDE analysis, cosine zero count, dimension and inverse results, uniform approximation estimates and physical premises are written arguments. They have not been formalized end to end.

## Replay map

- [front.py](front.py) · [output](front.txt) compares two inversions of the retarded response using the standard library. It also checks coefficients by rational arithmetic.
- [moments.py](moments.py) · [output](moments.txt) uses mpmath for generated observations, numerical recovery and countermodels.
- [diagnose.py](diagnose.py) · [output](diagnose.txt) uses moments.py for stability examples, near-zero mass failure and rotation checks.
- Browser mode tests the [offline display](index.html) against the computed diagonal excess and its angular dependence. The two models, all 181 angles and four tolerances are checked at each of four viewport widths.

The scripts use generated data. The verification does not simulate an autonomous device, validate a physical experiment, determine practical sensitivity, compute universal compression weights or guarantee a numerical solver for arbitrary input.
