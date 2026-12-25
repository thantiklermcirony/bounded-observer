# R171 verification map

[Guide](README.md) · [Verifier](verify.py) · [Internal digests](SHA256SUMS.txt)

## Formal result and limits

The archive contains six Lean modules with **26 named statements including supporting lemmas**. Six are carried forward from R170 with a smaller import list. Twenty are new. A single theorem can have many substantive hypotheses. Counting declarations does not measure physical evidence.

| Source | Count | Scope | Report |
| --- | ---: | --- | --- |
| [RestTest](RestTest.lean) | 6 | R170 maximum principle with compact reference sublevel and matched degree-two flux | [Output](RestTest-log.txt) |
| [Gate](Gate.lean) | 4 | Repeated budget at rest, upper bound for moving inputs, involution and equality, finite error | [Output](Gate-log.txt) |
| [Moves](Moves.lean) | 4 | Active derivative calculations and mixed derivative equality from independently varied outputs | [Output](Moves-log.txt) |
| [Wave](Wave.lean) | 4 | Differentiated flux, local constancy and squared wave identity | [Output](Wave-log.txt) |
| [Quanta](Quanta.lean) | 6 | Scalar reflection identities, degree multipliers, coefficient bound, exact exclusion and integer reset phase | [Output](Quanta-log.txt) |
| [Modes](Modes.lean) | 2 | Evolution of the two quadratures under the specified equations | [Output](Modes-log.txt) |

**Read the inputs to Wave.common.** The full apparatus is a Gate.Bench with RestTest.Setup. Its two energy readings have matched flux functionals, an assumption derived in the written field setting from the canonical response and momentum identities. Gate.repeatable bounds the accumulated gain at every rest input. Moves.Field supplies the active space, energy derivative, involution, differential response, symmetry and flux. Wave.access uses Moves.rectangle to link the two systems through a local family of input and output differences. It requires the ability to perturb the two chosen output ports independently. [Exchange](Exchange.md) derives these inputs in the stated class. Lean checks the implication given the inputs. The construction of the input maps from field equations is a written argument.

[Standing](Standing.md) gives the analytic identification needed to apply Modes.acceleration to a measured quantum sector. The normal form, integrated packet test, configuration and curvature argument, Gibbs-state analysis, Fock operator estimates, autonomous controller, piston and rank theorems are analytic work for review. The six arithmetic statements in Quanta do not constitute a formalization of a quantum theory. None of the programs tests nature directly.

## Replay

| Program | What is checked | Transcript |
| --- | --- | --- |
| [transfer.py](transfer.py) | 96 exact coupled triples, inverse changes, compensation and charge failures | [Output](transfer.txt) |
| [fock.py](fock.py) | Normal ordering, Kraus operators, error growth, two-mode lower bound, rotor phases and finite Fourier evolution | [Output](fock.txt) |
| [standing.py](standing.py) | Three-copy thermal and wave calibrations, failure and signed moments | [Output](standing.txt) |
| [cavity.py](cavity.py) | Published parameter calculations, rounded spacing check, 1,771 population identities | [Output](cavity.txt) |
| [spectral.py](spectral.py) | Constrained versus pulse work, cutoff covariance and tilt controls | [Output](spectral.txt) |
| [whole.py](whole.py) | Curvature, quartic and exterior-derivative failures, nonlinear chart | [Output](whole.txt) |
| [rank.py](rank.py) | Scalar rank tests, hidden interaction, smoothing and twelve copies | [Output](rank.txt) |
| [stress.py](stress.py) | Three strokes, mixed couplings, a hidden bump and finite error arithmetic | [Output](stress.txt) |

Only [Cavity](Cavity.md) inserts experimental parameters for the proposed quantitative comparison. Those parameters come from the paper as cited. No raw data, new experiment or direct confirmation of the exchange is claimed. The remaining numerical inputs are constructed.

Run in the extracted directory with assertions enabled. Portable mode checks the checksum manifest, internal Markdown targets and saved Lean dependencies. The second command adds the eight programs. The last adds Playwright and a local Chromium-family executable.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/browser"
```

The interactive experiment runs offline. The browser test checks 101 budget settings and 2,001 missing-pair rates at widths 320, 390, 768 and 1200, the numerical readings, presets, keyboard, links, script errors and overflow. The source link goes to the paper and is never opened by the verifier.

For Lean use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal). Build dependencies and run in its environment.

```text
lake env python -B "/absolute/path/to/Inside-R171/verify.py" --lean
```

The compiler must be on PATH and its compiled dependencies on LEAN_PATH. Resolve relative library entries against the formal project if needed. The verifier uses a temporary build directory, treats warnings as errors, compares the reports and allows only propext, Classical.choice and Quot.sound among the printed dependencies. Browser and Lean flags can be combined. The reference environment uses Python 3.12.14, NumPy 2.3.5, Playwright 1.66.1 with Edge, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Floating point transcripts can depend on platform and rounding.
