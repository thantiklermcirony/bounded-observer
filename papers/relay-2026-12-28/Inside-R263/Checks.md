# Reproduce R263

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R263. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R263/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs six calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[Record.lean](Record.lean) contains 41 selected statements. The checks cover the flux/weight algebra, positivity, odds factorization, logarithmic coordinate, boost classification including the fixed-band obstruction, inversion of the two event coordinates, calibration, correction bounds and orthogonality of the tag orbit for a real inner product. The tag argument extends to complex spaces by taking real parts for the real orthogonality statement. Complex orthogonality itself follows directly by unitary cancellation as in [the paper](Archive.md).

The spectral recurrence, root continuation, exceptional sets, weak limit, integral recovery, detector dynamics, Airy limit and free-marker estimates are paper arguments. They have not been checked in Lean. The saved dependency report covers just the named Lean statements.

| Calculation | What is compared | Retained log |
|---|---|---|
| [First contact](meet.py) | Site propagation and disk transfer at a complex frequency, discounted Gram and angular quadrature, two expressions for the free integral, plus a joint transform test | [Output](meet.txt) |
| [Inverse test](reverse.py) | Two launch orders and independently integrated free moments | [Output](reverse.txt) |
| [Wave packets](packets.py) | Four finite preparations at three scales | [Output](packets.txt) |
| [Finite tag](archive.py) | Six ring evolutions against the line, reversal, expired storage and a short ring | [Output](archive.txt) |
| [Free clock](clocktest.py) | Fourier propagation, endpoint optimizations and the Airy kernel | [Output](clocktest.txt) |
| [Guided head](head.py) | 24 rings against a cut line, archive lifetime, inverse controls and failures | [Output](head.txt) |

In [the transfer code](meet.py) the direction order becomes inward, outward and the two same-level components. Eliminate the last two components by a two-by-two inverse. The remaining matrix with entries $x,y,w,h$ yields $h z^2-(1+xh-yw)z+x=0$. At the sampled disk frequencies the smaller-modulus root gives the analytic transfer. The space-time test integrates $\exp[(-t+im)/(2L)]$ against the matrix of first records through $16L$. Any later term together contributes at most $e^{-8}$ in operator norm, by contraction. The tail bound concerns truncation, not the approach to the scaling limit.

In [the page](index.html) the free target is tabulated at 128,000 quadrature points with cumulative sums. The verifier compares a second mesh, matches finite results to the saved log and tests speed changes, boosts, deadlines, example buttons and layout at four widths. It checks selected outputs and page geometry. It cannot judge every visual detail. Numerical thresholds are regression checks, with no claims of interval certification or preregistration.
