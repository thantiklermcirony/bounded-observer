# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R223 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used mpmath 1.3.0, NumPy 2.3.5 and SciPy 1.17.0. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R223/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Formal scope

The [Lean source](Web.lean) and [log](Web-log.txt) cover 14 statements. They include the polynomial obstruction to the competing energy surface over any field, the exchange addition rule, the rank calculation after the three axial constraints, an exact numerical error inequality, the pressure interval separation, determinant and count steps, propagation of agreement on one exchange to its full linear span, two steps of the orbital width bound, the signed cubic identity, cycle tangency and the elementary support functional equation.

To apply `no_product` in [Web](Web.md), parameterize each nonconstant real coordinate on the ellipse as $a z+b+\bar a z^{-1}$ with $a\ne0$. Multiply **each** of the four factors by $z$. For one nonconstant factor this gives a polynomial $p$ of degree two with nonzero first and last coefficients. The remaining product $q$ has degree at most six. At the ten distinct complex nodes the equality becomes $p(z)q(z)=z^4$, impossible by the theorem. The conversion to those polynomials, the geometry generating the nodes and the measured premises are outside the Lean file. In the bounded-error calculation the final rational comparison is formalized. The separate Gram positivity check is exact Python fraction arithmetic.

The remaining derivations are paper proofs, including the regularity of collision invariants, the orbit argument, the classification of homogeneous cones, the physical realizations, the integral identities and the limiting estimates. We rely on the external mathematical theorems cited in [Product](Product.md) and [Common](Common.md). No individual theorem or replay is an empirical confirmation of the assumptions.

## Calculations

| Script and saved output | What the check covers |
| --- | --- |
| [exchange.py](exchange.py) · [log](exchange.txt) | Two directional ranks by fraction arithmetic, product and hyperboloid comparisons, a count change, the orbit of an exchanged vector, finite reservoirs and withheld energies |
| [web.py](web.py) · [log](web.txt) | 25 synthetic pair equalities, 37 distinct states, rational Gram elimination, an error inequality and the [CSV table](events.csv) |
| [pressure.py](pressure.py) · [log](pressure.txt) | Moment formulas and tails on three grids, independent integrations, rational comparison of intervals |
| [ring.py](ring.py) · [log](ring.txt) | Nominal scale arithmetic, 2,000 sampled orientations and perturbations, no event-level fit |
| [clocks.py](clocks.py) · [log](clocks.txt) | Cold expansions and corrections for comparison bands, multiple carriers and a simplex |
| [stability.py](stability.py) · [log](stability.txt) | Transverse fits, noisy data, sign failures and withheld predictions |
| [local.py](local.py) · [log](local.txt) | Dispersion and a discretized local receiver including a nonzero residual bias |

In the pressure replay the massive tail is $\beta^2 K_2(\beta)/2$, obtained by integrating the Lorentz cone or by setting radial momentum proportional to a hyperbolic sine. For the product case, two independent unit exponentials have product density $`\int_0^\infty e^{-x-y/x}\,dx/x=2K_0(2\sqrt y)`$, and tail $2\sqrt y K_1(2\sqrt y)$. Integrate over one pair's log product with the other pair's tail. These are independent numerical checks using modified Bessel functions. The deterministic error proof uses the positive gamma envelopes in [Pressure](Pressure.md) and requires no Bessel evaluation.

The [interactive page](index.html) calculates a lower time bound using the 24 ideal chord directions and the endpoint deduction from [Ring](Ring.md). Its comparison plot evaluates the two directed excesses in the product coordinates. The browser replay checks the plots' readouts against separate Python formulas at four widths. The page uses no network data. The published ring parameters enter as fixed scales only. All trial records, randomized samples and dispersion fits in this archive are generated examples.
