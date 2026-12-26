# Reproducing R202

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all five calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R202/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.


## The formal chain

| Source and dependency record | Count | Scope |
|---|---:|---|
| [Loop.lean](Loop.lean) · [log](Loop-log.txt) | 7 | Noncommutative cancellation, analytic continuation to a boundary limit, the impossibility of a nonzero new jump with one analytic total jump, and the constancy proof on a connected patch |
| [Average.lean](Average.lean) · [log](Average-log.txt) | 9 | Unchanged R201 proof of the positive-average argument including finite errors |
| [Joint.lean](Joint.lean) · [log](Joint-log.txt) | 2 | Normal calculation and joint conclusion for the squared threshold and every constituent exponent |
| [Ports.lean](Ports.lean) · [log](Ports-log.txt) | 5 | Alternative for an incomplete set of probes, including the rank obstruction and continuation of the projected difference |

There are 14 new declarations and nine carried forward. Lean checks explicit implications. The two main endpoints are as follows.

**Joint.select.** This uses the full matrix version in [Opening](Opening.md). The analytic domain is a connected region joining regular points below the opening to an approach from below the cut at a regular positive energy. The variable called S in the chart is the isolated new-channel term. Its lower boundary value is minus and the physical upper value is plus. The term adj encodes the adjoint of the physical inverse. The formalism uses their algebraic equations and limits. Deriving them from the microscopic Hamiltonian, adjoints and actual local measurements is an analytical and physical step. The set of good invariant slices is dense, with irrelevant real values outside the patch added if needed. Branch and Compatible are required at the respective transverse points. A chart is supplied everywhere, with arbitrary data permitted where no transverse test is required.

For the normal calculation, K and V denote squared momentum and velocity, P their inner product. Inputs include the group velocity, encoded by two directional derivative identities for $g=B^2-K$, a positive threshold and the normalization of the time component. Lean derives the constant support value, then invokes Average.vanish. The assumed averages preserve constants. Their recurrence and scalar bounds use §4 of [Opening](Opening.md), with $C=\cosh r$, $L=r^3/(6\sinh r)$, $w_i=c_i q_i^{b_i}$, $t_i=\phi(b_i)$, $d_i=(C-t_i)/(1-b_i)$ or the derivative limit at one. The bounds $d_i\ge 2L$ and $(t_i-1)^2\ge L^2 b_i^2$ follow by keeping the quadratic term in the series for $\phi$ in $1+b_i$. All higher differences have the same sign. Specifically $d_i\ge (3+b_i)L$ and $|t_i-1|\ge |b_i|(2+b_i)L$. The angular integration, series estimates, calibration of the signal cone, classification of the laws and identification of the threshold with separated constituents are outside Lean.

**Ports.crossing.** This theorem is separate from Joint.select. It proves that common analytic data below and the two stated limits above imply the rank restriction in [Rank](Rank.md). It uses the supplied symmetric response, inverse relations, a jump factorization and the analytic representations. The physical origin of these matrices, identification of rank via partial loss measurements, singular value estimates and finite experimental error bounds are on paper.

## Independent replays

| Script | Report | Tests |
|---|---|---|
| [bands.py](bands.py) | [Output](bands.txt) | Two continua, exact loss identity, four-reading contrasts and finite margins |
| [rank.py](rank.py) | [Output](rank.txt) | Passive matrices, singular values, flat opening and the half-rank limit |
| [hidden.py](hidden.py) | [Output](hidden.txt) | Exact cancellation identities and spectral moments in a graph with open leads |
| [coulomb.py](coulomb.py) | [Output](coulomb.txt) | Contact response, damping, resolution and angular phase tests |
| [signals.py](signals.py) | [Output](signals.txt) | Arithmetic on transcribed primary tables, interpolation and sensitivity to curvature |

The [interactive example](index.html) varies the offset and the new coupling. Browser tests compare 861 slider settings at five energies with an independent complex-arctangent evaluation, including the displayed coefficients and four presets on four screen widths. The equations are in [Bands](Bands.md). The experimental script uses published inputs listed in [Signals](Signals.md). Its replay verifies calculations on those values. It does not independently calibrate a physical apparatus.
