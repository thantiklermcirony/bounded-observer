# Reproducing R198

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all five calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R198/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.


## Which statements were checked?

There are 16 new Lean declarations, plus 14 from R197 included unchanged so the archive builds independently. These counts include intermediate lemmas.

| File | Count | Content |
|---|---:|---|
| [Edge.lean](Edge.lean) · [report](Edge-log.txt) | 4 | Uniqueness of the zero inverse limit, transfer to analytic zeros, incompatibility with a negative boundary value and disappearance of the atom given divergent inverse response. |
| [Recover.lean](Recover.lean) · [report](Recover-log.txt) | 7 | Opposite-ray ratio, interval propagation, drift, two-magnitude inversion and polarization. |
| [Four.lean](Four.lean) · [report](Four-log.txt) | 5 | Adaptive energy ratio, strict separation, rest parameter and image of an additional basis direction. |
| [Continuation.lean](Continuation.lean) · [report](Continuation-log.txt) | 3 reused | Analytic identity and boundary equations. |
| [Profiles.lean](Profiles.lean) · [report](Profiles-log.txt) | 5 reused | Cancellation and profile counts. |
| [Common.lean](Common.lean) · [report](Common-log.txt) | 6 reused | Charge comparison, signed directions and common quadratic form given continuation data. |

The verifier compares the dependency list with the standard set of propositional extensionality, choice and quotient soundness. It checks the count against the declarations in each source.

**Scope.** The logarithmic asymptotic, integral transformations and analytic boundary values, reconstruction of the full matrix from a basis, detector design, calibration proofs and experimental interpretations are mathematical arguments outside Lean. The earlier common-geometry theorem takes transformed analytic data as hypotheses. The new edge result supplies a sufficient implication for zeros of the analytic function. Deriving the physical data from a full underlying theory remains open.

## Numerical checks

The reference environment uses Python 3.12.14 and NumPy 2.3.5. No network access is required for replay.

| Code | Output | Scope |
|---|---|---|
| [edge.py](edge.py) | [edge.txt](edge.txt) | Flat density, finite kernels, directional recoil integrals and rapidity dependence. |
| [recover.py](recover.py) | [recover.txt](recover.txt) | Four-setting reconstruction, blind directions, ambiguity and noise. |
| [calibrate.py](calibrate.py) | [calibrate.txt](calibrate.txt) | Two and three states, unknown gains, matrix inversion and stability. |
| [detector.py](detector.py) | [detector.txt](detector.txt) | Coherent filter, paired counts, timing bounds and scalar twins. |
| [evidence.py](evidence.py) | [evidence.txt](evidence.txt) | Fixed published numbers, photon-band calculations and synthetic angular test. |

The browser replay checks both angular coefficients, the reconstructed projection and blind cases for 555 configurations at each of four screen widths. The interactive graphic is a planar section, with radius normalized by the maximum for that speed. The printed coefficients retain the chosen gain. Numerical checks are at displayed precision. The data comparison uses published summary values. It does not analyze individual events.
