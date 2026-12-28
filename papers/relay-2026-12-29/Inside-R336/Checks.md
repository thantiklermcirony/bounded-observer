# Reproduce the study

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Programme overview](Overview.md)

Use a fresh extraction with Python assertions enabled. The following commands assume the study folder as the working directory except for the final command.

* **python -B verify.py --portable** checks file hashes, local links, equation delimiters, theorem names and recorded axiom lists.
* **python -B verify.py** also reruns the eight numerical reports. Tested with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Textual comparison can be sensitive to floating-point libraries. The verifier sets the BLAS and OpenMP thread counts to one in its child processes.
* **python -B verify.py --browser PATH** adds [offline browser checks](check_seam.py) with an installed Chromium executable at PATH. Requires Playwright Python. Set BROWSER_PYTHON to use an alternate interpreter for this test.
* **lake env python -B PATH/verify.py --lean** from a Mathlib project also compiles all six files with warnings treated as errors. Substitute the extracted study path for PATH. The reference environment uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e.

## What the formal files prove

| File | Statements | Scope |
|---|---:|---|
| [Inverse](Inverse.lean) · [log](Inverse-log.txt) | 5 | Two-endpoint factorization and one oriented triangle |
| [Transport](Transport.lean) · [log](Transport-log.txt) | 8 | Propagation along a chosen connected set, consistency on remaining edges, modulus obstruction and arbitrary free edge phases |
| [Speed](Speed.lean) · [log](Speed-log.txt) | 8 | Cancellation, area scaling and ratio assuming the reference area identity |
| [Walk](Walk.lean) · [log](Walk-log.txt) | 11 | Unitary step given the isometry and swap, compression, two-step criterion and trace enclosure |
| [Power](Power.lean) · [log](Power-log.txt) | 9 | Orthogonality, least energy and sign obstruction |
| [Pulse](Pulse.lean) · [log](Pulse-log.txt) | 9 | Weighted projection and covariance given a normalized basis |

The 50 statements support parts of the arguments. The topology, band classification, embedding theorem, acoustic expansion, complete statistical constructions, finite filters and optimality proofs still depend on written mathematics. The scripts perform additional checks. A compiler run supplies no empirical evidence.

## What the replays cover

| Source and record | Method |
|---|---|
| [bands.py](bands.py) · [result](bands.txt) | Integer determinant signs for the rational example, 26 floating-point spectrum comparisons using measured phase products and 18 speed reconstructions |
| [twist.py](twist.py) · [result](twist.txt) | Early vertex amplitudes, loop phase and finite sensitivity on [generated meshes](meshes.py) |
| [resonance.py](resonance.py) · [result](resonance.txt) | 33 networks. Compare stationary and onset reconstruction with direct lowest frequencies in four directions at twist scales 0.04 and 0.02. Extrapolate by four times the finer ratio minus the coarser, divided by three. Real-gauge angle and middle checks. Two adverse controls |
| [walk.py](walk.py) · [result](walk.txt) | Explicit 324-mode walk on 54 encoded inputs, then four finite-time spectral studies |
| [finite.py](finite.py) · [result](finite.txt) | Integer moments, rational enclosures and search over 300 clock pairs |
| [gaussian.py](gaussian.py) · [result](gaussian.txt) | Six numerical proposals followed by integer acceptance checks, up to 25600 sites |
| [records.py](records.py) · [result](records.txt) | Two covariance comparisons and six sizes for the optimal scalar rival |
| [seam.py](seam.py) · [result](seam.txt) | Exact subset search on sides 3 and 4 and constructive checks |
| [check_seam.py](check_seam.py) · [result](seam-browser.txt) | Interactive ranking comparison, 1128 configurations and seven viewport widths |

The fitted examples, the negative controls and the model comparisons are all synthetic. The code and assumptions are available for adversarial review.
