# How to reproduce R231

[Overview](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the archive, then from Inside-R231 with Python assertions enabled run one of the following. Python 3.12 was used locally. The calculations use the standard library. The figure check adds Python Playwright and an installed Chromium-family browser.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Portable mode checks the hash manifest, saved Lean reports, local Markdown links and formula delimiters. The normal run recomputes the eight saved calculation outputs and compares them, including the data in the [interactive figure](index.html). Browser mode tests presets, slider values, graph coordinates, energy arithmetic, verdicts and horizontal fit at four page widths. The two numerical integrations and the weak quadrature use floating-point arithmetic. A printed rounding mismatch on a different platform requires inspection.

For the fresh formal replay use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) after building its dependencies. Run from that project directory.

~~~console
lake env python -B /absolute/path/to/Inside-R231/verify.py --lean
~~~

The reference run used Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The --lean option can be combined with --browser. Allow several minutes and several GB of memory for the 84-dimensional certificate. The script treats Lean warnings as errors and checks the [ten dependency reports](Record-log.txt). The only permitted dependencies in these reports are propext, Classical.choice and Quot.sound. The proof uses kernel reduction of integer equalities. No additional axioms, sorry, admit or native_decide are used.

## What [Record.lean](Record.lean) proves

| Declarations | Scope |
| --- | --- |
| hd, tl, step_sum | List indexing and the conversion of the recursive dot product into an ordinary finite sum. |
| onto | An integer right inverse up to a nonzero common denominator implies a surjection over the reals. |
| stream_order_0, stream_order_1, stream_order_2 | The concrete selected 10, 36 and 84 dimensional matrices pass that test. |
| calibration | Two distinct density values with the stated common scaling relations fix both scale factors. |
| remove_direction | An affine energy that stays nonnegative for every real parameter has zero slope. |
| normalization | The three limiting inequalities on the two constants force the Einstein normalization. |

The proof file does not derive the differential equations, chart reconstruction, matter realization or the general classification. Those are analytical arguments in [Law](Law.md) and [Streams](Streams.md). In particular a proof of surjectivity of an integer array does not by itself identify the array with conserved matter transport.

## What the calculations check

| Calculation | Evidence and boundary |
| --- | --- |
| [stream.py](stream.py) · [results](stream.txt) | Computes symmetrized direction columns from timelike velocities, verifies zero divergence, selects independent rows and columns, and finds exact right inverses. |
| [certificate.py](certificate.py) · [results](certificate.txt) | Recomputes the selected matrices, transposed right inverses and denominators and compares them with the declarations used by Lean. |
| [sector.py](sector.py) · [results](sector.txt) | Reconstructs curvature tensors, checks the Bianchi identity and contractions, stress vertices, four invariant directions and eleven Hessian coefficients at 36 strictly dominant examples. Uses the R230 contraction routine. |
| [physical.py](physical.py) · [results](physical.txt) | Checks dust transport and stress matching to the stated orders in a metric Taylor polynomial, using [jets.py](jets.py) from the R230 calculation. |
| [device.py](device.py) · [results](device.txt) | Adds the gravitating recorder, solves wave and matter recursions and checks all ten Einstein components through their second derivatives. This tests Taylor data at events, with existence of a neighbourhood proved separately. |
| [dust.py](dust.py) · [results](dust.txt) | Charged static dust contractions, lapse variations and a spatial quadrature test. |
| [fall.py](fall.py) · [results](fall.txt) | Falling dust contractions, a rank calculation for 17 cubic columns and a time and mass integral under refinement. |
| [weak.py](weak.py) · [results](weak.txt) | Polynomial reconstruction and a worked oscillatory integral. No numerical precision target for a full instrument is inferred. |

The research is theoretical. No experimental data, clinical evaluations, measured gravitational constants or external peer review are included here.
