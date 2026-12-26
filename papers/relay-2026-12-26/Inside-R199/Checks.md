# Reproducing R199

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all seven calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R199/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.


## What Lean checked

The package has 28 statements, including intermediate lemmas. The verifier matches declarations to dependency logs and allows only propositional extensionality, choice and quotient soundness. No additional project axioms or proof placeholders are used.

| Module and log | Count | Scope |
|---|---:|---|
| [Velocity](Velocity.lean) · [log](Velocity-log.txt) | 7 | From quadratic energy bounds to a slope error. The final theorem rejects a simultaneous fit to six signed velocities in certified intervals. |
| [Witness](Witness.lean) · [log](Witness-log.txt) | 8 | Removing drift, eliminating mass and speed at both tolerances, interval arithmetic for the moderate test, and two classical identities or inequalities. |
| [Window](Window.lean) · [log](Window-log.txt) | 7 | Displacement cancellation, absorption, spectral weight reduction, scale choice, rate contradiction, ordered-band recurrence and exponent comparison. |
| [Threshold](Threshold.lean) · [log](Threshold-log.txt) | 6 | Charged and neutral contact algebra, two-sided finite and unbounded implications and finite reading errors. |

The formal statements take analytic bounds and model equations as premises. The operator identities, domains, angular integrals, convergence of shell states, spectral estimates, detector model and physical interpretation remain paper arguments. The formalization covers selected deductions. It does not certify the physical premises or the whole programme.

## What ran

The reference environment uses Python 3.12.14 and NumPy 2.3.5. The programs require no network access.

| Program and recorded run | Check |
|---|---|
| [velocity.py](velocity.py) · [output](velocity.txt) | Exact rational enclosures for three speed windows and incompatible line slopes. |
| [witness.py](witness.py) · [output](witness.txt) | Exact rational bounds for two energy tests and independent angular quadrature at 99 speeds. |
| [distance.py](distance.py) · [output](distance.txt) | Pairwise angular integrals, calibration from unknown spacings and predictions from four anchors. |
| [window.py](window.py) · [output](window.txt) | Low spectral subspaces, finite commutator defects, independent-boson integrals and 100 dyadic order tests. |
| [recoil.py](recoil.py) · [output](recoil.txt) | Finite recoil Hamiltonian and inverse angular readout at five scales, plus a larger basis check. |
| [threshold.py](threshold.py) · [output](threshold.txt) | Sharp limiting cases, off-axis support, countermodels, composition and continuous spectral edges. |
| [inclusive.py](inclusive.py) · [output](inclusive.txt) | Seeded synthetic emission counts, energy cuts, directional bias and a held-out band. |

The [interactive test](index.html) is an offline sensitivity calculation. The browser replay checks the displayed slope intervals and verdict at every one of 391 tolerances on four screen widths, the three presets, the diagram centers and local links. The slider adds a possible fit allowance to the conservative velocity bound of 110 millionths. The rectangular ranges for squared momenta and transformed velocities deliberately ignore their correlation. When these ranges overlap, this particular exclusion loses force. A fit is not thereby established.
