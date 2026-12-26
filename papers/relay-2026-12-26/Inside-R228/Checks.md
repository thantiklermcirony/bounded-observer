# Verification guide

[Overview](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Use Python 3.12 with assertions enabled in the extracted Inside-R228 directory. The portable check uses only the standard library. For full replay the [pinned numerical packages](requirements.txt) are required. Browser testing also needs Python Playwright 1.66.1 and a local Chromium-family executable. No downloads or network requests are made by the verifier.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

The numerical runs require Python 3.12.14 or a compatible runtime. The replay compares text at printed precision. Please inspect any platform-dependent rounding differences. The portable check validates file hashes, local Markdown targets and the structure of saved Lean reports. The ordinary check repeats all eight calculations and checks the embedded numerical data for the interactive page. Browser mode also checks 123 settings and three views of the ambiguous pair at each of four widths.

## Lean scope

Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R228/verify.py --lean
~~~

Only this mode recompiles [Record.lean](Record.lean). It can be combined with the browser flag. The replay uses Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and warnings as errors. All 16 [dependency reports](Record-log.txt) are checked against the standard dependencies propext, Classical.choice and Quot.sound.

* Six statements cover the two-event mass and count elimination, positive scale uniqueness, projected coefficient and two-moment uniqueness. They assume the scalar and tensor identities of [Count](Count.md) after projection.
* Three cover the mean energy, derivative term, nonnegative levels and signed gate range.
* Two cover constant differences and the affine conclusion from the projected laws. The zero-shear endpoint may lie on the boundary. The result requires a nonzero shear reading at each curvature value in the selected open connected interval.
* Five cover independent readout recurrences, including nonidentical click probabilities. The separate interval computation supplies the probability limits.

The mode convolution, spatial reconstruction, field equations, analytic approximations and interval programs are not formalized by this file. The 16 statements are not a machine proof of physical gravity.

## Replay map

| Calculation | Method and limits | Output |
| --- | --- | --- |
| [modes.py](modes.py) | Rational series of the ten-direction system, scalar constraint, rank, two Hessians, angles and lapse. | [Exact comparisons](modes.txt) |
| [labels.py](labels.py) | Outward integer intervals for the six-direction polynomial and an algebraic design rank. | [Roots](labels.txt) |
| [certify.py](certify.py) | Taylor enclosures using python-flint for two gravity models, two readout designs, continuous angular uncertainty and a bracketing proof of the false match. See [Experiment §6](Experiment.md). | [Certificate](certify.txt) |
| [bench.py](bench.py) | Independent full-matrix integration in the wave counter for the plot. A quadrature in that parameter checks the density switch without the two-eigenvalue Taylor reduction. | [Comparisons](bench.txt) |
| [coupled.py](coupled.py) | Original R227 wave and Einstein evolution, including the failed finest fit. | [Reference](coupled.txt) |
| [count.py](count.py) | Weighted integrals from reconstructed fields. Keeps all four rejected disturbed fits. | [Count](count.txt) |
| [gravity.py](gravity.py) | Additional scalar evolution, shear comparisons, approach to Einstein records and variation of the invisible term. | [Two laws](gravity.txt) |
| [recoil.py](recoil.py) | Independent driven quantum clock, floating-point evolution and integer check of final error amplitudes. | [Clock](recoil.txt) |

The numerical examples test models chosen in the programme. Agreement between programs does not provide evidence from an independent laboratory. The code, proofs and documentation are offered for independent review.
