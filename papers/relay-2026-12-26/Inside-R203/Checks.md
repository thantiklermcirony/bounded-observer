# Reproducing R203

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all six calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R203/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.



## What is formalized

| File | Count | What the verifier sees |
|---|---:|---|
| [Step.lean](Step.lean) · [log](Step-log.txt) | 6 | Composition at one clock, repeated increments, closure, containment, equality and the finite spectral inequality |
| [Wedge.lean](Wedge.lean) · [log](Wedge-log.txt) | 8 | Two signed reflections and one dilation generate all shears. Normalization, a strictly positive infimum and boundary cases give the exact cone |
| [Contact.lean](Contact.lean) · [log](Contact-log.txt) | 7 | Reciprocity, finite error, simultaneous row normalization, a dilation identity and the four-contact polynomial identity |
| [Repeat.lean](Repeat.lean) · [log](Repeat-log.txt) | 5 | Repetition and positivity, the fixed-edge contradiction and finite positive sums with prescribed component limits or growth |
| [Loop.lean](Loop.lean) · [log](Loop-log.txt) | 7 | R202 continuation and threshold obstruction, including its earlier constant-mass consequence |
| [Ports.lean](Ports.lean) · [log](Ports-log.txt) | 5 | R202 ranks and continuation of projected differences |

The final two files and their reports are unchanged from R202. The six modules contain 38 printed theorem dependencies, 26 new. There are no added axioms, admitted proofs or native decision shortcuts. The saved reports use only the standard Lean dependencies accepted by the verifier. The compilation mode checks them afresh.

**Step.equal** takes $P\subseteq C$, the order and closure assumptions and local linear comparisons with two different inclusion directions. **Wedge.shape** has no Lorentz condition on its input region. It takes the two sign constraints, two rays, closure of two slices, positive rescaling, addition along the rays, exclusion of one pure transverse vector, existence of a point with nonzero fourth coordinate and the three explicit symmetries. These assumptions follow on paper in [Cone](Cone.md). The normed-space structure in Step is used for convergence. Wedge uses scalar coordinates.

The passage from quantum locality to the modular identities, the construction of the coordinates, the identification of the two cones with physical tests, the strip and measure arguments, actual channel access and particle classification **are not one end-to-end Lean theorem**. The other papers provide mathematical arguments and identify imported results and remaining physical inputs. The theorem counts do not measure experimental support.

## Replays

| Source | Saved output | Scope |
|---|---|---|
| [geometry.py](geometry.py) | [Exact calculation](geometry.txt) | Oblique rational bases, independently scaled forms and rays, error bounds, degeneracy, cone failures, step 101 and the wrong-way comparison |
| [orbit.py](orbit.py) | [Orbit checks](orbit.txt) | Tilted boost plane, two ends, logarithmic endpoint, offset and axial counterexample. A Gaussian example tests finite differences of an analytic function |
| [labels.py](labels.py) | [Filter checks](labels.txt) | Kinematics, conditioning and a finite-time packet comparison |
| [cost.py](cost.py) | [Cost checks](cost.txt) | Cutoff constants, weighted ranks, source-size bounds and trial estimates |
| [weak.py](weak.py) | [Sensitivity checks](weak.txt) | Error bound for ordered words of one to four contractions in finite product examples. Propagation speeds come from the distinct continuum construction in [Records](Records.md) |
| [charge.py](charge.py) | [Sector checks](charge.txt) | Candidate supports, cancellation of offsets and finite-error inequalities |

[The interactive example](index.html) is an offline HTML file. Open it directly after extraction. Its sections have time coordinate one and zero longitudinal motion. For a field of transverse speeds $(a,b)$ the radial boundary at angle $t$ is $((\cos t/a)^2+(\sin t/b)^2)^{-1/2}$. Stability takes the smaller radial value. The propagation bound takes the convex hull. With crossed speeds $(a,1)$ and $(1,a)$ the common tangent in the first quadrant has $y+z=\sqrt{a^2+1}$, joining points where the slopes of the rays from the origin are $1/a^2$ and $a^2$. This accounts for the straight edges. The larger individual radius is shown separately. A convex hull alone supplies no device that converts one field into the other.

Browser mode checks all 4,095 combinations of 15 speeds, 91 angles and three field choices at each of four window widths. It compares the underlying numbers, displayed values and plotted endpoints with Python, checks local links and horizontal fit, and rejects browser errors. All examples are synthetic. The ordinary replay reads no external data and needs no network connection.
