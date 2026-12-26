# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R227 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used NumPy 2.3.5, SciPy 1.17.0 and Playwright 1.66.1 for the browser check. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R227/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Formal scope

[Recorder.lean](Recorder.lean) has 27 checked statements with [dependency reports](Recorder-log.txt). The principal result is **Recorder227.single_factor**. It takes two differentiable coefficient matrices on an open connected patch in four real coordinates. It assumes an invertible first matrix and pointwise proportionality of the two matrices and their column divergences with a common factor at each point. It derives a single constant factor on the entire patch. Differentiability of a globally chosen proportionality factor is proved locally from the data. The proof uses the product rule and the zero-derivative theorem.

The separate kernel_ratio statement takes injectivity of a thirteen-column minor as input. Other statements concern the determinant multiplier, the wave potential cancellation, the window force, clock and pressure identities, sound separation, the passive ambiguity, the numerical bound for the bit and elementary steps of the standing-wave inverse. The bound in Lean is the arithmetic at the end of the analytical estimate. The full adiabatic estimate is on paper.

There is no Lean formalization here of the Einstein system, stress conservation, the rank of every physical experiment, PDE existence, the whole inverse theorem from observed data or a theory of nature. The analytical and numerical steps need independent checking.

## Calculation inventory

| Program and saved result | Scope |
| --- | --- |
| [coupled.py](coupled.py) · [output](coupled.txt) | Joint gravitating evolution, separate time-equation and constraint checks, stored phases, inference of mode dyads and metric history, perturbations, rejected fit and wider stencil. |
| [windows.py](windows.py) · [output](windows.txt) | Local inverse from simulated phase data in an independent prescribed conformal geometry, including off-diagonal entries and noise. |
| [pointers.py](pointers.py) · [output](pointers.txt) | Initial scalar jets, density, fourteen-component principal rank, drift and log-scale recovery with independent metric-derivative inputs. |
| [probes.py](probes.py) · [output](probes.txt) | Separate wave and dust construction, constraints, accelerations, rank nineteen, controlled weak-field comparisons. |
| [rates.py](rates.py) · [output](rates.txt) | Exact passive rate-matrix identification, ambiguity, four-value and held-out tests. |
| [memory.py](memory.py) · [output](memory.txt) | Exact identities, numerical two-level write and hold, two shifted clock assignments and acoustic contrast. |
| [fluid.py](fluid.py) · [output](fluid.txt) | Exact pressure-law and reciprocal examples plus local series tests. |
| [gas.py](gas.py) · [output](gas.txt) | Bounded-velocity reconstruction, histogram intervals and charged counterexamples. |

The nonportable replay also regenerates all embedded numerical curves in the [interactive comparison](index.html), including the negative-eigenvalue case, and the stored pointer state. Browser mode exercises forty geometry settings and 101 sound settings at each of four widths. It checks the displayed endpoint values, errors, rejection and recovery, and page width. The UI is a viewer of precalculated examples. The Python files provide the computations.

## Reading the numerical claims

* These simulations use the same model family to generate and interpret data. The inverse does not take the metric as an input. Testing two integration step limits is a consistency check, not a validated enclosure of the continuum solution.
* The high precision used for perturbed ensemble means is illustrative. The sampling estimate in [Windows](Windows.md) makes its cost explicit. There is no claim that such measurements are feasible on a single finite device.
* The clean and perturbed archives in the illustration are different records. The wider comparison uses the same underlying perturbed bank, including margins. The perturbation is deterministic. Other errors can behave differently.
* The four R226 papers included as background have local navigation changes. Their prior scripts and Lean checks remain in the separate R226 edition.
