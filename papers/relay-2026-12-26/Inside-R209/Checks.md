# Reproducing R209

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all seven calculations, using NumPy and SciPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R209/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.

## Formal scope

The 56 Lean declarations have a saved dependency report per theorem. Each source is standalone. The verifier checks that all theorem names and reports correspond and that the reported dependencies are confined to the standard axioms for propositional extensionality, classical choice and quotient soundness. Only the Lean option performs a fresh compilation.

| File | Theorems | What the checker covers | Report |
| --- | ---: | --- | --- |
| [Capacity](Capacity.lean) | 11 | Energy-cutoff separation and finite packing, an alternative without projected orthogonality and the finite factorization estimate used for nuclearity | [Log](Capacity-log.txt) |
| [Reference](Reference.lean) | 6 | Relativistic shift inequalities, limits and a strict gap between the two orders of optimization under the envelope assumptions | [Log](Reference-log.txt) |
| [Fusion](Fusion.lean) | 13 | Finite abstract fusion rules, positive nontrivial costs, equality trees, infimum closure and the least set of charged labels under the stated finiteness assumption | [Log](Fusion-log.txt) |
| [Filter](Filter.lean) | 13 | Automorphisms transporting decreasing subgroups, geometric stabilization, finite witnesses and rigidity for compact groups with the neighborhood condition | [Log](Filter-log.txt) |
| [Memory](Memory.lean) | 6 | Weighted variance, equality and the bound from a visible slow component | [Log](Memory-log.txt) |
| [Twelve](Twelve.lean) | 7 | Two linear Fourier identities with coefficients supplied, conditional lower bounds and exact decimal error allowances | [Log](Twelve-log.txt) |

The continuum arguments in [Capacity](Capacity.md), [Channels](Channels.md), [Realization](Realization.md), [Profile](Profile.md), [Stress](Stress.md), [Reference](Reference.md) and [Tower](Tower.md) are written proofs for review. The Lean files do not derive the quantum assumptions, the full stochastic construction, the lattice input or a unique theory of nature. Field-theoretic assumptions, representation theory and numerical certificates each require separate assessment.

## Replayed calculations

* [Local capacity](capacity.py) checks four Gaussian phase energies, a 110-term oscillator expansion, 600 finite spectral mixtures, a late-time failure and a theta-sum comparison. The mixtures check the energy argument and do not simulate a field apparatus. [Results](capacity.txt)
* [Particle test](stress.py) checks three cutoff integrals, 160 radial bounds, 2,048 relativistic momenta and the narrow-window power. A finite oscillator example checks 363 even histories, an unavailable odd control and the time error of encoded gates. Its frequencies are illustrative. The analytic field proof and the lower cost from wave propagation are separate. [Results](stress.txt)
* [Minimum lists](fusion.py) check all 773 accepted symmetric lists with positive integer costs from one to four on cyclic groups of sizes two through ten, and include a nonabelian example. [Results](fusion.txt)
* [Clock](clock.py) checks 18 Cauchy averages of real-time functions against analytic transforms. Two symmetry settings isolate a continuous component, with a leakage control. The illustrative densities are shifted unit-scale gamma laws of shapes 1.5 and 2.3, starting at zero and one. [Results](clock.txt)
* [Hidden memory](memory.py) compares matrix exponentials of an 18-state generator with its spectral mixture, retains a negative Fourier rate, and verifies 114 families of upper envelopes. [Results](memory.txt)
* [State count](states.py) verifies three-time tables on every visible value and uses rational Taylor bounds and principal minors for the robust lower bound. [Results](states.txt)
* [Flux](flux.py) squares the transcribed ratios, tests all box corners on complete lists and uses primal and dual linear programming checks for missing entries. The bounds in the Lean file are weaker directional roundings of particular lower endpoints. [Results](flux.txt) · [Input and source](Flux.md)

The [viewer](index.html) needs no connection. The browser replay checks buttons and plot selection, cross-checks the constants against the transcribed SU(12) row, validates the two polygons, compares 546 hypothetical pairs with independent sums and a fast Fourier transform, compares 399 combinations of averaging and leakage with a logarithmic calculation, and checks 1,271 combinations of preparation size and squared-mass resolution against an independent evaluation of the bound. Four window widths are tested. A successful replay establishes numerical consistency, not a new physical measurement.
