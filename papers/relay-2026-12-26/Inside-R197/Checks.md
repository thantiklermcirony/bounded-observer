# Reproducing R197

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all seven calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R197/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.


## What the 22 Lean declarations cover

| Formal source | Count | Verified implication |
|---|---:|---|
| [Continuation.lean](Continuation.lean) · [dependencies](Continuation-log.txt) | 3 | Analytic identity through a limiting sequence, a complex linear kernel obstruction and their combination. |
| [Profiles.lean](Profiles.lean) · [dependencies](Profiles-log.txt) | 5 | Necessary cancellation, independent rows of the Vandermonde matrix, the combined dimension bound and the two integer cases. |
| [Common.lean](Common.lean) · [dependencies](Common-log.txt) | 6 | The two continuation contradictions, directional and signed comparisons, three-dimensional recovery and finite error algebra. |
| [Reading.lean](Reading.lean) · [dependencies](Reading-log.txt) | 5 | Scalar response bound, mass comparison, propagation of location error and the three-point test. |
| [Imitation.lean](Imitation.lean) · [dependencies](Imitation-log.txt) | 3 | Nonnegative correction, simultaneous exact interpolation on any finite set and existence of a nearby root under the integral bound. |

These include intermediate lemmas, with no imported theorem files from earlier packages. The verifier checks for incomplete declarations and compares the printed dependencies with the standard set of propositional extensionality, choice and quotient soundness.

### Read the interfaces before using a result

**Continuation.boundary** starts with analyticity on a connected set, zeros accumulating inside it and a convergent sequence of determinant values. **Profiles.Boundary** supplies the finite linear equations when the limit vanishes. **Profiles.needed** also requires the shape of a vanishing interaction on the shell. Deriving these premises for the physical integral and proving irreducibility of the polynomial are analytical parts of [Continuation](Continuation.md) and [Polynomial](Polynomial.md).

**Common.Compare** connects a hypothesized speed difference to specific continuation data. Its forward branch requires the negative imaginary boundary value calculated in [Common](Common.md). The reverse branch needs a second analytic function reaching the nonzero diagonal charge and a link between shell cancellation and zeros of that function, justified in [Current](Current.md). Lean proves incompatibility with an exact low interval from these hypotheses. It does not establish that a real current has these properties.

The continuum estimates, self-adjointness, construction of the apparatus, detector timing, physical currents, angular integrations, interpolation error bounds and calibration assumptions need separate analytical and experimental scrutiny. No formal claim about all physical observers is made.

## Numerical replays

The reference environment uses Python 3.12.14 and NumPy 2.3.5. Run the extracted verifier with assertions enabled. All scripts work offline.

| Source | Saved output | What is tested |
|---|---|---|
| [soft.py](soft.py) | [angular check](soft.txt) | Complex continuation of one normalized current, direct angular quadratures and the emitted surface integral. |
| [current.py](current.py) | [current checks](current.txt) | Angular and anisotropic constraints, exceptional polarizations, long-wavelength failure, calibrated reverse bound. |
| [algebra.py](algebra.py) | [polynomial checks](algebra.txt) | Exact factor identities, points on physical energy curves and sharp finite exceptions. |
| [five.py](five.py) | [protected branches](five.txt) | Exact rank tests, 66 finite Hamiltonians, retained negative-energy failure and constants in continuum bounds. |
| [device.py](device.py) | [detector tests](device.txt) | Transmission, dressed sectors, waves, phase records and bare interrogation. |
| [reading.py](reading.py) | [finite bounds](reading.txt) | Curvature and resolution checks, independent disk integration and calibration examples. |
| [imitate.py](imitate.py) | [false positives](imitate.txt) | Analytic finite mimic, positivity samples, low-interval approximation and the smooth patch. |

The interactive calculation uses common group velocity as its optimization variable. Browser verification independently minimizes in recoil momentum. It compares 221 positions at each of three widths and checks the presets on four screen sizes. Numerical quadrature is illustrative where no certified error is given. File integrity and numerical checks alone do not validate the underlying physical hypotheses.
