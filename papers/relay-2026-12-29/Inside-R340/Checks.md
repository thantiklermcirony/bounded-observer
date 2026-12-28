# Reproduce the study

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Programme overview](Overview.md)

Use a fresh extraction with Python assertions enabled. The following commands assume the study folder as the working directory except for the final command.

* **python -B verify.py --portable** checks file hashes, local links, equation delimiters, theorem names and recorded axiom lists.
* **python -B verify.py** also reruns the nine numerical reports. Tested with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Textual comparison can be sensitive to floating-point libraries. The verifier sets the BLAS and OpenMP thread counts to one in its child processes.
* **python -B verify.py --browser PATH** adds [offline browser checks](check_view.py) with an installed Chromium executable at PATH. Requires Playwright Python. Set BROWSER_PYTHON to use an alternate interpreter for this test.
* **lake env python -B PATH/verify.py --lean** from a Mathlib project also compiles all four files with warnings treated as errors. Substitute the extracted study path for PATH. The reference environment uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e.

## Formal coverage

| Source and compiler report | Statements | Coverage |
|---|---:|---|
| [Copies](Copies.lean) · [log](Copies-log.txt) | 5 | Omitted-reader argument, noncommuting powers, Hilbert-space records, transport and the launch theorem for $`nk<m`$ |
| [Sharing](Sharing.lean) · [log](Sharing-log.txt) | 6 | Perfect compressed effect implies intertwining, covariance transports it, two compatible readers force commuting input orbits |
| [Contact](Contact.lean) · [log](Contact-log.txt) | 14 | Extension of exact conservation to words, the relative response identities and stability estimates under specified norm properties |
| [Exchange](Exchange.lean) · [log](Exchange-log.txt) | 20 | Cubic commutator identity, residual, scaled equality and the entire additive scalar-square family including polarization |

These 45 statements include supporting lemmas. No additional axioms are declared. The logs report either no axioms or a subset of propositional extensionality, classical choice and quotient soundness. Copies assumes a common isometry commuting with the sum, the two perfect readouts at each site and that each term commutes with all but its indicated readers. Sharing takes covariance for the indexed readouts as a premise. The other hypotheses appear in the source files.

The static construction, analytic and approximate extensions, the selection argument using R125, the representation and topology arguments, probability calibration, passivity and endpoint estimates are mathematical arguments on paper. The compiler does not certify these arguments, physical assumptions, priority or experimental validity.

## Numerical coverage

| Source | Main check | Report |
|---|---|---|
| [copies.py](copies.py) | Integer support masks, matrix powers, exact writing to numerical precision and finite-time amplitudes. Includes extra memory when one reader is touched per term. | [copies.txt](copies.txt) |
| [window.py](window.py) | Interpolation bounds at exact rational times and a controlled writer attaining the vanishing order for new readers | [window.txt](window.txt) |
| [records.py](records.py) | Transfer to a single support, copying a label twice, imperfect covariance and noisy mixtures | [records.txt](records.txt) |
| [words.py](words.py) | Explicit swaps, twelve calibration commands, 32 separate pairs per model, perturbations and the two-path device | [words.txt](words.txt) |
| [spin.py](spin.py) | Spin ladders, compatible commutants, orientation reversal and the two-clock relay | [spin.txt](spin.txt) |
| [passive.py](passive.py) | 450 random unitary tests with ordered, affine and uniform inputs plus swaps | [passive.txt](passive.txt) |
| [robust.py](robust.py) | Sharp linear coefficient, small directions, families and reflection identities | [robust.txt](robust.txt) |
| [catalyst.py](catalyst.py) | Finite batteries, leakage, invalid assumptions and 512 random Hermitian devices | [catalyst.txt](catalyst.txt) |
| [orientation.py](orientation.py) | Two windings, projected contact zeros and an incoherent escape on a grid | [orientation.txt](orientation.txt) |

The [browser report](view.txt) checks the [writer](writer.html) and [battery](index.html) offline. All numerical inputs are synthetic. “Held out” in the order experiment means words outside the calibration list in a deterministic calculation. It is not a blind physical trial. The scripts check formulas and counterexamples against matrices. They cannot establish that nature realizes these devices.
