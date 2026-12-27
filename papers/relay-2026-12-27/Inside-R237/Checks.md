# Reproduce R237

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Interactive comparison](index.html)

Use an unmodified extraction of Inside-R237, Python with assertions enabled, and UTF-8. The reference environment uses Python 3.12.14 and NumPy 2.3.5. Portable mode uses only the standard library. Full numerical replay needs NumPy. Browser mode needs Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For Lean use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with the Mathlib dependencies available. Run from that project directory. Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e were used.

~~~console
lake env python -B /absolute/path/to/Inside-R237/verify.py --lean
~~~

Combine --lean and --browser to replay all checks. Portable mode checks the byte inventory, links and saved axiom reports. The full replay compares the numerical transcripts, compiles with warnings as errors and tests the interactive page at four widths when both flags are present. Numerical output is rounded to the displayed digits. Investigate any transcript difference on another platform.

## Lean scope

[Record.lean](Record.lean) and [its 21 dependency reports](Record-log.txt) cover the following.

* The first six declarations prove that projection preserves the accessible means, gives a best test, equals the least completion and is monotone under enlarged access in a real inner product space with a projectable subspace.
* The next eight verify scalar identities for the sign mixture, threshold tests, sign advantage, multiplying overlaps, the mode multiplier and the summed occupation bound.
* The last seven verify the resource implication, the gate arithmetic given the displayed numerical caps, the scalar form coefficient, the exposure integrand, a phase identity and the separation inequality used on hyperbolic rings.

The construction of the covariance space, Weyl algebra, unbounded operators, quantum receiver, area and time asymptotics, circuit causal reduction, lattice estimates, classical geometry and rate-coupling arguments are written mathematics. They require independent review. The 21 results do not formalize an entire physical theory.

## Computational scope

| Script | Saved output | Scope |
|---|---|---|
| [deadline.py](deadline.py) | [Decisions](deadline.txt) | Gram matrices, compression, truncated number basis, separate sign thresholds, finite mode estimates and projection tests. |
| [growth.py](growth.py) | [Areas](growth.txt) | Hyperbolic parent links, spacing, area inversion and small-radius comparison. |
| [geometry.py](geometry.py) | [Clocks](geometry.txt) | Classical cone envelopes, wave evolution, integrated budgets and arrival brackets. |
| [lattice.py](lattice.py) | [Sites](lattice.txt) | Propagation tails, counterexample to a linear mean-only estimate, and coherent mergers. |
| [rate.py](rate.py) | [Reaction](rate.txt) | Exact rational checks and numerical gravitational wave examples with rate-sensitive matter. |

In the deadline calculation the finite lower bounds assume a reserve of ten times the displayed routing scale suffices. They use the area of a disk shrunk by one block diagonal to bound the number of included unit cells from below. The large-scale proof permits a separate fixed routing constant. The finite output rows are evaluations of bounds, not full simulations of growing field systems.

The browser test exercises 101 pairs of limiting probabilities and 44 geometry settings at each of four widths. These checks use generated inputs. No experimental observations have been added.
