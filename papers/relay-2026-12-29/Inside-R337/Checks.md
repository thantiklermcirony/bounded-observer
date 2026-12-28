# Reproduce the study

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Programme overview](Overview.md)

Use a fresh extraction with Python assertions enabled. The following commands assume the study folder as the working directory except for the final command.

* **python -B verify.py --portable** checks file hashes, local links, equation delimiters, theorem names and recorded axiom lists.
* **python -B verify.py** also reruns the six numerical reports. Tested with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Textual comparison can be sensitive to floating-point libraries. The verifier sets the BLAS and OpenMP thread counts to one in its child processes.
* **python -B verify.py --browser PATH** adds [offline browser checks](check_view.py) with an installed Chromium executable at PATH. Requires Playwright Python. Set BROWSER_PYTHON to use an alternate interpreter for this test.
* **lake env python -B PATH/verify.py --lean** from a Mathlib project also compiles all three files with warnings treated as errors. Substitute the extracted study path for PATH. The reference environment uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e.

## Formal coverage

| Source and compiler report | Statements | Coverage |
|---|---:|---|
| [Shadow](Shadow.lean) · [log](Shadow-log.txt) | 11 | Polynomial bounds, equality of incidence output on the specified eigenmodes and positive interpolation on arbitrary finite spectra |
| [Mean](Mean.lean) · [log](Mean-log.txt) | 8 | Finite orthogonality and return bound, equality condition and perturbation inequalities |
| [Record](Record.lean) · [log](Record-log.txt) | 18 | Reversible bit copying, dephasing and a cyclic clock with gates commuting with an energy operator |

Record is a separate construction for nondisturbing registration of commuting observables with degenerate bit and clock energies. The converting contact of [Inside](Inside.md) includes its own energy and back reaction. Its pointer need not commute with the full Hamiltonian. Mean assumes frequency orthogonality under a finite average. The continuous uniform-period identity is a written integration. The statements do not formalize the entire spectral theorem, device, probability proof, access-count lower bound, propagation limit or emergence of a physical observer.

## Numerical coverage

| Source and report | What was tested |
|---|---|
| [shadow.py](shadow.py) · [output](shadow.txt) | Exact integer matrices in the original, larger and sign-reversed grids. Numerical final sine-square value |
| [winding.py](winding.py) · [output](winding.txt) | Residue enumeration, 21920 point sets and explicit two-channel competitor. Small Gaussian integers use exactly representable complex operations |
| [bounds.py](bounds.py) · [output](bounds.txt) | Rational verification of scalar comparisons for two register sizes under the written hypotheses |
| [pulse.py](pulse.py) · [output](pulse.txt) | Floating-point reduction of the full 2970-dimensional short register to the accessible space. All free spectral components of launch and contacts retained. Tests the invariant embedding, 4096 time samples and clock filtering. The large apparatus is bounded analytically |
| [balance.py](balance.py) · [output](balance.txt) | Gibbs-current example, resonant angles, nonzero coupling and equal-speed control |
| [front.py](front.py) · [output](front.txt) | Integer pulse evolution, first arrivals and front weights through 64 ticks |
| [check_view.py](check_view.py) · [output](view.txt) | Offline interactive comparison, three grids, seven viewport widths and 9835 pairs of displayed probabilities |

During development a check compared projections onto a single vector of a degenerate eigenspace. The two ports select different directions within it. The corrected comparison uses the norms of their full spectral projections. The results are synthetic. A passed replay is a reproducibility check and supplies no observation of nature.

A replay with a different BLAS thread count changed two near-zero current residuals, with the largest changing from $4.34\times10^{-19}$ to $4.88\times10^{-19}$. The script checks the same $10^{-12}$ threshold as before and now prints the threshold for these residuals. All other rows agreed.
