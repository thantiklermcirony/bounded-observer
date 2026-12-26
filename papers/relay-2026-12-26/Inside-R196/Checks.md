# Reproducing R196

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all eleven calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R196/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.

## What is formal

| Source and dependencies | Statements | Scope |
|---|---:|---|
| [Window.lean](Window.lean) · [report](Window-log.txt) | 9 | Maximum score, finite sweep inequalities, vanishing mass and the threshold implication. |
| [Single.lean](Single.lean) · [report](Single-log.txt) | 4 | A linear exclusion with repeated scattering, quantitative score constraint and the single-setting implication. |
| [Transport.lean](Transport.lean) · [report](Transport-log.txt) | 7 | Either threshold test, finite and limiting slope comparisons, propagation along paths and combination with the R195 spectral test. |
| [Opening.lean](Opening.lean) · [report](Opening-log.txt) | 7 | Algebra of the optimized opening for unequal masses, signs, monotonic comparisons and the equal-mass root. |
| [Carrier.lean](Carrier.lean) · [report](Carrier-log.txt) | 4 | Protected encoding, iterates with an involution, response of the graph to bare changes and a lower bound on excess energy. |
| [TwoRadii.lean](TwoRadii.lean) · [report](TwoRadii-log.txt) | 7 | Prior R195 source included unchanged for the two-setting comparison of directional spectra. |

There are 31 new declarations checked as theorems and 7 reused. These include intermediate steps. Each dependency report is checked against the standard set of propositional extensionality, classical choice and quotient soundness.

**Read the premises.** The two routes enter [Transport.Reading](Transport.lean) as a disjunction. The first requires a spectral mass cover plus access to an interval. The second requires arbitrarily fine bounds with positive response and, if the proposed energy is above threshold, a nonzero lower estimate for coupling into the continuum. They are abstract sufficient conditions. Lean does not construct a laboratory, prove spectral calculus or show that matter meets these premises. The wave reconstruction linking the R195 factors to physical readings remains conditional.

Among the analytical arguments outside Lean are the dependence of the resolvent on a local adjustment, the minimax test with calibration error, convex minimization, continuum shell independence, normalizability at the threshold, spatial locality, wave packet evolution, classical field dynamics and the work protocol.

## Numerical replays

The reference environment uses Python 3.12.14 and NumPy 2.3.5. For each row the linked program must reproduce the saved text with all assertions active.

| Source | Transcript | Independent check or failure tested |
|---|---|---|
| [opening.py](opening.py) | [thresholds](opening.txt) | Nested optimization on 450 cases. |
| [triples.py](triples.py) | [three bodies](triples.txt) | Equal-share trial, finite spectral ceiling and two quadrature orders. |
| [shell.py](shell.py) | [curves](shell.txt) | Conditioning of five sources, 60 scattering tests and a polynomial zero. |
| [stencil.py](stencil.py) | [lattice](stencil.txt) | 240 interior energies and two-site versus separated emission. |
| [window.py](window.py) | [sweeps](window.txt) | Full matrix returns, interval covers and exact finite counterexamples. |
| [drift.py](drift.py) | [calibration](drift.txt) | 120 boundary cases and rejection after reducing one allowance. |
| [carrier.py](carrier.py) | [clock](carrier.txt) | Coupled Hamiltonians and a moving target. |
| [protection.py](protection.py) | [walls](protection.txt) | Classical equations, bounds and a probe. |
| [record.py](record.py) | [signal](record.txt) | Recoil and detector costs, phase and information loss. |
| [access.py](access.py) | [work](access.txt) | Energy delivery, timing and weak links. |
| [bench.py](bench.py) | [plotted experiment](bench.txt) | Reconstructs a published circuit with saved marker coordinates. See [Bench](Bench.md) for the optional source PDF check. |

Browser verification evaluates the two curves and their interpretations at 151 momenta per speed selection, through four viewport widths. It uses the momentum-ratio equation for comparison with the page's separate derivative minimization. The diagram is calculated locally. No remote scripts or experimental data downloads are required.

The manifest checks package integrity relative to its contents. The separate ZIP digest is the check on the delivered archive. Neither substitutes for physical validation or independent scientific review.
