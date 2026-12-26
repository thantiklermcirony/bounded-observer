# How to check R229

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. From the extracted Inside-R229 directory the first command checks saved evidence using the standard library. The second repeats the numerical calculations using [these versions](requirements.txt). Browser mode additionally needs Python Playwright 1.66.1 and an installed Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

No part of the replay requires a network request once dependencies are present. The portable test checks file hashes, local Markdown links, formula delimiters and the saved Lean report structure. Full calculations can take several minutes, including 72 exact metric expansions for the position test. The replay compares printed results. Investigate precision or platform differences if a comparison fails.

## What Lean checks

Use the [formal project and pinned dependencies](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal). After building dependencies run this from the formal project directory.

~~~console
lake env python -B /absolute/path/to/Inside-R229/verify.py --lean
~~~

Only this mode recompiles the [Lean file](Record.lean). It can be combined with the browser flag. The local run uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and warnings as errors. The verifier compares the [six dependency reports](Record-log.txt) and permits only propext, Classical.choice and Quot.sound.

1. **local_matrix** proves over the reals that the ten equations at the sample event have trivial kernel. The rows have positive denominators cleared. Their connection to the computed geometry is checked separately by [certificate.py](certificate.py).
2. **same_slope** integrates a fixed derivative on an open connected real set.
3. **law_on_patch** proves affinity of a two-variable function given the derivative identifications, the response equations and coverage of a rectangle by regular events. Passing from the one exact matrix to these coverage hypotheses uses the continuity and submersion arguments in the paper.
4. **ripple_response** proves the parameter implication from the initial acceleration equation.
5. **fifth_coefficient** checks the last arithmetic step given the wave and gate expansions.
6. **family_covers** proves surjectivity of the displayed two-parameter invariant formula with positive amplitudes and arbitrary signed slope.

The continuum equations, analytic existence argument, curvature identities, topology, wave inverse and interval algorithms remain outside these proofs. The Lean claims do not certify a full physical theory.

## Calculation map

| Source | Method | Evidence |
| --- | --- | --- |
| [law.py](law.py) | Rational spacetime series, two ranks, kinetic inversion and column scaling | [Rows and determinants](law.txt) |
| [action.py](action.py) | Direct variation of ten Lagrangians at the same geometry via 150 metric test polynomials | [Entry checks](action.txt) |
| [certificate.py](certificate.py) | Rebuilds the rows and rational inverse combinations and checks their presence in the Lean file | [Link check](certificate.txt) |
| [offset.py](offset.py) | Rational interpolation with a degree bound, Sturm chain and polynomial gcds. The verifier also regenerates all embedded plot coefficients | [Exceptional positions](offset.txt) |
| [curvature.py](curvature.py) | Two coordinate expansions and exact window bounds for the vacuum mode | [Finite readings](curvature.txt) |
| [ripple.py](ripple.py) | Real-ball enclosures for the coupled linearized response over finite durations | [Eight comparisons](ripple.txt) |
| [twist.py](twist.py) | Oriented frame contractions, auxiliary equations and integer bounds on a nonlinear finite gate | [Constraint and gap checks](twist.txt) |
| [quantum.py](quantum.py) | Quantum mode and tag feedback with interval enclosures and an independent full-matrix numerical integration at four points | [Readout bounds](quantum.txt) |

[The interactive page](index.html) runs offline. Its decimal entries illustrate the exact polynomials. Exceptional settings stand for isolated algebraic roots and use rounded values to display entries. The rank statements are supplied by the exact proof. The browser replay inspects every entry at 25 settings on each of four widths.

These are internal consistency and reproducibility checks, not laboratory validation or outside peer review. The relative strengths of the conclusions and their remaining assumptions are summarized in the [guide](README.md).
