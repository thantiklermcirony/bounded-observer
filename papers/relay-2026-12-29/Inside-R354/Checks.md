# Reproducing R354

[Guide](README.md) · [Paper](Bend.pdf) · [Source](Bend.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the full study archive. Keep the eighteen reference directories beside Inside-R354. Use assertions. The verifier checks the manifest, archive references, local links, formal declarations, logged dependencies and selected executions. The recorded environment is Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Numerical text is compared directly after stripping outer whitespace. Library differences may change last digits.

| Command from Inside-R354 unless specified | What it runs |
|---|---|
| **python -B verify.py --portable** | Six standard-library calculations. |
| **python -B verify.py** | All nine calculation reports, including the three matrix studies. |
| **python -B verify.py --browser PATH** | Also use Playwright with a Chromium executable at PATH. BROWSER_PYTHON can point to an interpreter containing Playwright. [Viewer test](check_view.py) · [Output](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), replace PATH with the absolute Inside-R354 directory. First build InsideKernel.Law with Lake. Recompile the five study files in dependency order with warnings treated as errors. |

The reference project uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The formal reference, its dependencies, Python libraries and browser are external to the archive. For an offline replay install those first. The portable check requires only Python. It inspects saved Lean reports without recompiling them.

## What is formal

These five modules give 144 named theorems, including supporting lemmas. Each has a recorded axiom report. The verifier matches all names and accepts only the ordinary logical dependencies propext, Classical.choice and Quot.sound or a subset. Run the Lean command to rebuild. The names below are in dependency order.

| Source and log | Count | Scope |
|---|---:|---|
| [Direction](Direction.lean) · [Log](Direction-log.txt) | 5 | Scalar flux, one-query restriction under the given equation, and relaxation identities. |
| [Back](Back.lean) · [Log](Back-log.txt) | 47 | Law, projected paths, physical inverse, equal echo rates, bounds, equality and input independence. |
| [Witness](Witness.lean) · [Log](Witness-log.txt) | 13 | Law and joint sharp tests, independent sampling identity, equivalence of exact zero and commutation. |
| [Balance](Balance.lean) · [Log](Balance-log.txt) | 34 | A generator limited to exchanges, conserved regional difference and layer expectation under symmetry at every time. |
| [Relay](Relay.lean) · [Log](Relay-log.txt) | 45 | Microscopic graph, exact evolution with unit coupling, position probabilities, transfer and layer response. |

The modules prove separate implications. Identifying a marker setting with particular faces, assigning angles, joining their premises, reading an actual loop, and interpreting the clock, physical reversal and calibration remain written arguments. The recorded return formulas, autonomous reader, distance estimates, resource bounds and energy certificates are outside Lean. No physical measurement is certified.

## Calculations

| Study | Code and replay text |
|---|---|
| Rational clock rotations | [direction.py](direction.py) · [Output](direction.txt) |
| Exact and approximate history capacities | [tape.py](tape.py) · [Output](tape.txt) |
| Neutral reservoirs and torus sectors | [shell.py](shell.py) · [Output](shell.txt) |
| Triangle loops and graph distances | [belt.py](belt.py) · [Output](belt.txt) |
| Metric ball and area bounds | [survey.py](survey.py) · [Output](survey.txt) |
| Sampled tests and return probabilities | [witness.py](witness.py) · [Output](witness.txt) |
| Two certified failures for energy ordering | [energy.py](energy.py) · [Output](energy.txt) |
| Propagation and record costs | [relay.py](relay.py) · [Output](relay.txt) |
| Autonomous clock and recorders | [reader.py](reader.py) · [Output](reader.txt) |

The last three use NumPy. The last two also use SciPy. The energy calculation uses floating-point approximations followed by integer residual checks. Survey imports belt. The interactive page evaluates the formulas. Its tests include the displayed boundary segments and 104 measurement settings at each of ten widths. All examples are constructed.
