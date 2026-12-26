# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R225 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used NumPy 2.3.5. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R225/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Formal scope

The [Lean file](Orient.lean) and [dependency log](Orient-log.txt) cover 20 statements. In particular the formal theorem **orient** treats arbitrary, possibly infinite sign tables. Given nonnegative rectangle products, a common nonzero witness for the anchor and each pair of columns, and an active column in every row, it constructs sign choices giving nonnegative entries. The reverse theorem needs no witness. The [no finite cover proof](Signs.md) that supplies those witnesses for a distribution and its own transform is analytical.

Further formalized steps concern zero crossings on spectral lines, the triangle identity, exact repetition and two-pulse signs, rejection examples, component uncertainty, the angular bound, gain cancellation, detector cells and recovery by half sums. The formal repetition statement uses exact additive copies. The sublinear-error extension is on paper.

**The principal double-support theorem is not fully encoded in Lean.** Its Fourier analysis, continuation, geometry and applications require independent review, as do the scattering, leakage and energy arguments. Passing the replay checks formal components and examples. No experimental data were supplied.

## Numerical scope

| Script | What it checks | Stored results |
| --- | --- | --- |
| [signs.py](signs.py) | Product sign error corners, dimensional failure, two independent work calculations and a mixed-cone test | [Transcript](signs.txt) |
| [bounds.py](bounds.py) | Synthetic interval reconstruction and a withheld direction | [Transcript](bounds.txt) |
| [star.py](star.py) | Matching, transverse reflection and the missing-coordinate counterexample | [Transcript](star.txt) |
| [selftest.py](selftest.py) | Angular reversal, mixed Hessian reconstruction, threshold controls and nonlinear wave phase sampling | [Transcript](selftest.txt) |
| [resolution.py](resolution.py) | Exterior envelope constants and examples of power-law, exponential and stretched-exponential decay | [Transcript](resolution.txt) |

The browser check runs both laws at four settings and four viewport widths, checks a second angular quadrature, and exercises sign flips and resets. The display is a mathematical simulation. The manifest is a content comparison against a supplied copy. It is not a signed proof of origin.
