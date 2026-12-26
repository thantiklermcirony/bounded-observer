# Reproducing R230

[Overview](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the archive. Run these commands from Inside-R230 with assertions enabled. The numerical work uses the Python standard library. The reference replay uses Python 3.12.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Portable mode checks the file manifest, saved Lean reports, Markdown links and formula delimiters. Normal mode additionally repeats the computations and compares the results. It may take several minutes. Browser mode requires Python Playwright, tested with an installed Microsoft Edge executable. It checks the seven integration settings and five marker cases at each of four widths. The [interactive figure](index.html) can also be opened directly offline.

For the formal replay use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with its dependencies built. Run from that project directory.

~~~console
lake env python -B /absolute/path/to/Inside-R230/verify.py --lean
~~~

Lean mode additionally compiles [Record.lean](Record.lean) with warnings as errors and compares all [seven reports](Record-log.txt). The two optional modes --lean and --browser can be combined. The local environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The only permitted dependencies in the reports are propext, Classical.choice and Quot.sound. No sorry, additional axiom declarations or native_decide are admitted by the replay.

## What the checks establish

| Check | What it actually verifies |
| --- | --- |
| [patch.py](patch.py) and [patch.txt](patch.txt) | Exact arithmetic on the initial data, spatial stress, wave minors, fourth order metric, invariants, projected source and 32 coefficients. Uses the Taylor algebra in [law.py](law.py), retained from R229 with its original two-variable control, and [response.py](response.py). |
| [action.py](action.py) and [action.txt](action.txt) | 4,700 component comparisons using direct variation of the coordinate action, including a synthetic metric. Both methods take the same input metric. |
| [certificate.py](certificate.py) and [certificate.txt](certificate.txt) | The actual arrays and common denominator in the Lean source are reproduced from the calculated response after clearing positive row denominators. |
| [shape.py](shape.py) and [shape.txt](shape.txt) | Exact polynomial interpolation and Bernstein bounds. The degree bounds and the implication of a simple root are analytical. |
| [twist.py](twist.py) and [twist.txt](twist.txt) | Algebraic curvature contractions and acceleration rank in twenty examples, with a separate line test. The universal arguments in [Twist](Twist.md), [Motion](Motion.md) and [Comparison](Comparison.md) require mathematical review. |
| [example.py](example.py) and [example.txt](example.txt) | Floating-point geodesic integration, refinement comparison, reversed and absent pulse controls, four fixed markers and volume integrals. The table uses rounded values. |
| [record.py](record.py) and [record.txt](record.txt) | Exact difference weights and 44,100 monomial checks, harmonic cancellations and a pair of ambiguous wave histories. Full noisy interval reconstruction has not been run. |

### Lean scope

1. **checked_product** uses kernel reduction on integer matrices to verify the witness times the cleared response equals a nonzero multiple of the identity. Nonvanishing of the displayed multiplier is also checked in local_matrix.
2. **step_sum** identifies the recursive product with a finite sum.
3. **local_matrix** transfers this certificate to a real nullspace statement.
4. **law_on_patch** assumes regular matched event systems throughout an open connected patch, with slots tied to a candidate derivative and Hessian. It proves the affine form and absence of the squared Ricci term. The construction of the patch and the physical interpretation of those slots are separate.
5. **pure_direction** checks the cancellation after the two differentiations of the highest derivative identity. The tensor differentiation itself is analytical.
6. **acceleration** checks the null direction and surjectivity deduction for an acceleration Hessian identity. The construction of representatives is analytical.
7. **material_divergence** checks the last estimate along fourth powers of integers under the stated oscillation, drift and remainder bounds. It assumes the estimates proved on paper.

The geometry, differential equations, physical premises and their interpretation have not been formalized end to end. The package uses no observational data. Matching these files establishes reproducibility, without independent scientific review.
