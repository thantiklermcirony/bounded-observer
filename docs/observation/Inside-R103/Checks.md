[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R103/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R103

[Paper](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R103/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R103/SHA256SUMS.txt) · [Lean](../../../papers/observation-2026-12-24/Inside-R103/Bridge.lean) · [Axiom report](../../../papers/observation-2026-12-24/Inside-R103/Bridge-log.txt)

Extract the package, enter Inside-R103 and keep Python assertions enabled. There is no network dependency. No prior archive is needed. The previous public comparison is [R101](https://github.com/thantiklermcirony/bounded-observer/tree/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101).

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
python -B verify.py --compiler cc
~~~

- Portable mode needs the Python standard library. It checks file hashes, local Markdown links and 15 saved dependency reports.
- The default also replays seven transcripts with NumPy. Reference environment Python 3.12 and NumPy 2.3.5. Small differences in final printed digits on other platforms may require inspection. The integer bound uses directed rounding. Check the argument as well as the output.
- The Lean option adds a fresh build with warnings as errors. Use Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and dependencies on LEAN_PATH.
- The browser option needs Playwright and a local Chromium-family executable. It tests four widths, twelve settings of the triangle and nine combinations of clock and expansion law.
- The compiler option builds the second implementation of the 10,061-site lower certificate in a temporary directory. A C99 compiler and standard library are sufficient. For a freestanding compiler define BARE and call the exported function answer, which should return 10061. The C program uses the same pivot argument and rounded half-weights, with independently written loops. It does not verify the mathematical reduction from quantum measurements to a graph.

## What is checked by the Lean kernel?

| Statements | Formal scope |
|---|---|
| triangle, calibrate, chord, obstruction | Cancellation of fixed clock rates, rate assignment from cycles, one chord identity and a ratio inequality |
| two_swaps, fourth, flip, odd_trace | Anticommutation identities and disappearance of a triple in a cyclic reading |
| rest, gap | Scalar linear term of a nonnegative centred quadratic on the line, and the square identity after anticommutation |
| comoving | Equal charge increments for three massive levels force alignment on one axis |
| compare_clocks, disguise | Pointwise kernel inequality for the interval proof and the rate ambiguity |
| conjugate_pairs, exchange | Product cancellation and preservation of commutation by a common change of basis |

The proofs have no admitted steps. The argument for the local gap uses arbitrarily small positive and negative parameters. The scalar Lean statement assumes global nonnegativity. The geometric interpolation, spectral classification, graph recursion, eigenvalue estimates, scattering domains, packet limit, physical identification, integral comparison and measurement interpretations are written arguments with separate calculations. The 15 facts are not a formalization of the whole paper.

## What can be rerun?

| Study | Code | Saved output |
|---|---|---|
| Shape, matrix and lithium checks | [Python](../../../papers/observation-2026-12-24/Inside-R103/Cone/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R103/Cone/results.txt) |
| Reference graph | [Python](../../../papers/observation-2026-12-24/Inside-R103/Reference/check.py) and [C](../../../papers/observation-2026-12-24/Inside-R103/Reference/replay.c) | [Output](../../../papers/observation-2026-12-24/Inside-R103/Reference/results.txt) |
| Moving charges | [Python](../../../papers/observation-2026-12-24/Inside-R103/Lock/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R103/Lock/results.txt) |
| Delay and conditional clock | [Python](../../../papers/observation-2026-12-24/Inside-R103/Delay/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R103/Delay/results.txt) |
| Local collision | [Python](../../../papers/observation-2026-12-24/Inside-R103/Detector/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R103/Detector/results.txt) |
| Many-body transfer | [Python](../../../papers/observation-2026-12-24/Inside-R103/Carrier/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R103/Carrier/results.txt) |
| Read window | [Python](../../../papers/observation-2026-12-24/Inside-R103/Window/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R103/Window/results.txt) |

The lithium computation uses reported central values and errors from [Table I of the original experiment](https://arxiv.org/pdf/1409.7951#page=4). It is a secondary calculation. The other numerical results are model tests. No data here test the full conjunction of the assumptions.
