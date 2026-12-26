# Reproducing R201

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all six calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R201/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.


## The formal chain

| Source and dependency record | Declarations | What is checked |
|---|---:|---|
| [ReturnTest.lean](ReturnTest.lean) · [log](ReturnTest-log.txt) | 9 | Complex identity theorem on a connected set, interior and endpoint contradictions, reflected root, conversion of unit phase to real frequency. |
| [Buried.lean](Buried.lean) · [log](Buried-log.txt) | 3 | Analytic identity on a dense set of mass slices, constancy of the squared mass and the energy relation. |
| [Average.lean](Average.lean) · [log](Average-log.txt) | 9 | Recurrences, cancellation, positive sum, quantitative bounds and vanishing for every contributor. |
| [Network.lean](Network.lean) · [log](Network-log.txt) | 5 | Two ways to initialize the argument, zero variance, induction on the comparison evidence for each species, universal conclusion when every species is reached. |

**Network.connected** quantifies over a type of species and a real exponent function. The goal is that all the exponents are zero, given the specified derivations for each one. It uses the following inputs.

* A wave supplies an analytic *composition* on the whole complex plane, zeros accumulating at a point and a real-root property. The first part of [Return](Return.md) derives these conditions in two physical models on paper. The assignment of waves, finite rank, determinant construction, extension from an open patch to the axis, matrix algebra and the underlying R200 classification are outside Lean.
* [Buried](Buried.md) is a separate theorem about analytic total and background representatives for pointwise data on a dense set of slices. It uses the identity theorem on a connected open set. The measure argument and the smooth-background variant are outside Lean. Identifying this onset as the summed energy minimum and deriving the supporting averages are analytical steps between this result and the next.
* An edge supplies four angular averages of the scalar support function. In the notation of [Threshold](Threshold.md), use $C=\cosh r$, $L=r^3/(6\sinh r)$, $t_i=\phi(b_i)$, $w_i=c_i q_i^{b_i}$, $d_i=(C-t_i)/(1-b_i)$ with the stated derivative at the endpoint. The function h at j is the j-fold spherical average. The angular integration, series comparisons and field-theory hypotheses are external. The recurrence and scalar inequalities are arguments to the combined theorem. The separate Average lemmas derive them from the indicated power data and first-term estimates.
* Equal exponents and the three sets of reaction moments are inputs, justified in [Offsets](Offsets.md) under explicit hypotheses. The induction uses $r=\log s$ for these reactions. The physical incidence comparisons, the annihilation determinant, offsets and the interpretation of a zero exponent as a mass shell are on paper. Lean requires no assertion that observed reactions actually have the specified coverage.

The link between the formal statements and laboratory quantities is a scientific claim to be tested. The dependency logs permit only propext, Classical.choice and Quot.sound.

## Calculations

| Script | Replay | Checks |
|---|---|---|
| [returns.py](returns.py) | [Results](returns.txt) | Return points, two matrix pencils and convergence of tangent envelopes |
| [finite.py](finite.py) | [Results](finite.txt) | Exact interpolation identities and rational exclusion bound, higher-rank counterexample |
| [buried.py](buried.py) | [Results](buried.txt) | Four-reading interpolation bound, moving onset inside a smooth background, cancellation and degree controls |
| [threshold.py](threshold.py) | [Results](threshold.txt) | Mixed exponents, positive averaging and concealment outside the family |
| [offsets.py](offsets.py) | [Results](offsets.txt) | Two-photon comparisons, degenerate events and reaction-network ranks |
| [interference.py](interference.py) | [Results](interference.txt) | Fourth-harmonic inversion, finite bias and opposite-charge subtraction |

The optional browser run opens [the interactive example](index.html) at widths 320, 390, 800 and 1280. It compares 199 interior values and the logarithmic endpoint at eleven positions each with an independent calculation using complex exponentials. It checks presets, returned phase magnitudes, links, layout width and script errors. The path parameter goes from zero to one. The logarithmic branch follows a separate path. All plots are dimensionless mathematical examples.
