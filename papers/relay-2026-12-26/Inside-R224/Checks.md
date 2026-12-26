# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R224 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used mpmath 1.3.0 and NumPy 2.3.5. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R224/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Formal scope

[Line.lean](Line.lean) and its [log](Line-log.txt) give two results about polynomial characteristic equations. A bivariate polynomial of degree at most $N$ is represented by the Table constructors, allowing constants with padded degree. The first theorem constructs a polynomial of degree at most $4N$ agreeing with $z^{3N}D(z,z^{-3})$ off zero. The second proves that more than $4N$ distinct nonzero exact matches imply $D(i,i)=0$ for any scalar with $i^2=-1$. In [Finite](Finite.md) coordinates this corresponds to $p=0,E=i$. A characteristic equation with only real roots there cannot fit those readings. This Lean count is deliberately conservative. The sharper $4N-2$ test for positive nodes and the finite error analysis use analytical arguments.

[Order.lean](Order.lean) and its [log](Order-log.txt) cover eleven results. They include the mixed wedge, a line in a double cone, the finite speed implication at zero time, mixed signs, the shifted and unshifted energy tests on a line, residue positivity given a lower bound on pi, equal-time separation, separation with bounded thickness, the frequency wedge and the conclusion from a finite cycle of inclusions.

The formal files do **not** encode the distribution theory, cone classification, comparison theorem, current classification, or the full continuum and lattice arguments. The main results are mathematical drafts. Automated checking of components and numerical examples does not constitute independent scientific peer review.

## Numerical scope

* [leak.py](leak.py) compares the original Mellin contour with an independent special-function evaluation. [Output](leak.txt).
* [finite.py](finite.py) checks interpolation, quadratures, auxiliary modes and rational brackets. [Output](finite.txt).
* [lattice.py](lattice.py) checks the chain construction, finite-step walk and invisible or weak extra lines. [Output](lattice.txt).
* [current.py](current.py) checks the pair collision, initial release and rotating body examples. [Output](current.txt).

All four use synthetic inputs. The browser replay checks three orientations and three scales at four widths. It compares two plotted points with the independent quadrature values and checks the analytic bounds. The manifest detects changes against a supplied copy. It is not a signed certificate of origin.
