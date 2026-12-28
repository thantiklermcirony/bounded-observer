# Reproduce the study

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Programme overview](Overview.md)

Use a fresh extraction with Python assertions enabled. The following commands assume the study folder as the working directory except for the final command.

* **python -B verify.py --portable** checks file hashes, local links, equation delimiters, theorem names and recorded axiom lists.
* **python -B verify.py** also reruns the seven numerical reports. Tested with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Textual comparison can be sensitive to floating-point libraries. The verifier sets the BLAS and OpenMP thread counts to one in its child processes.
* **python -B verify.py --browser PATH** adds [offline browser checks](check_view.py) with an installed Chromium executable at PATH. Requires Playwright Python. Set BROWSER_PYTHON to use an alternate interpreter for this test.
* **lake env python -B PATH/verify.py --lean** from a Mathlib project also compiles all three files with warnings treated as errors. Substitute the extracted study path for PATH. The reference environment uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e.

## Formal coverage

| Source and compiler report | Statements | Coverage |
|---|---:|---|
| [Clicks](Clicks.lean) · [log](Clicks-log.txt) | 12 | Centered list, pairwise fourth-order identity, stability, cosine variance and no-alias theorem |
| [Rigidity](Rigidity.lean) · [log](Rigidity-log.txt) | 12 | Opposite-sign tests, additive off-diagonal entries and full balanced-slice equivalence on the centered hyperplane |
| [Static](Static.lean) · [log](Static-log.txt) | 12 | Positive weighted certificate and pair count equivalent to equal centered squared energies at the specified nonzero radius |

The 36 Lean statements cover the finite algebra indicated. Clicks uses all ordered pairs. The physical alternating-state mean excludes equal indices, changing the normalization by a known factor. The tensor model, spectral and clock arguments, apparatus assumptions, high-dimensional factor classification after the diagonal reduction, preparation bound, numerical inversion and physical interpretation use written proofs. The compiler logs record dependencies on standard axioms. Portable verification checks the saved logs. Only recompilation runs Lean.

## Calculations

| Source and report | Scope |
|---|---|
| [device.py](device.py) · [report](device.txt) | Joint Hamiltonian, bare energy, arbitrary common bases, two- and four-bit pointers, memory comparison and bad preparation |
| [order.py](order.py) · [report](order.txt) | Common calibration line and reverse-path propagation including skew triples |
| [resources.py](resources.py) · [report](resources.txt) | Copy threshold partitions, ranks, exact leading response and exchange audit |
| [window.py](window.py) · [report](window.txt) | Pointer chain, direct conditional small-bank simulations and analytic reduction of the 60-qubit example |
| [static_check.py](static_check.py) · [report](static_check.txt) | Exact rational certificate on 1,281 finite multisets |
| [two.py](two.py) · [report](two.txt) | Four-level ambiguity and exact integer coefficient certificate for the two-setting threshold |
| [timing.py](timing.py) · [report](timing.txt) | Integer bounds for a specific bank of 6,144 probes |
| [check_view.py](check_view.py) · [report](view.txt) | 84 offline cases, two instruments and seven display widths, including explicit pointer sums |

The simulations test mathematical apparatus models. They include no results from a physical device. The scripts share model assumptions with the papers. These replays do not constitute independent scientific review.
