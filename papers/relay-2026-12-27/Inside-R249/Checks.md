# Reproduce R249

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R249. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R249/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs seven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Replay | Evidence |
|---|---|
| [Formal file](Record.lean) · [Compiler report](Record-log.txt) | Sixteen Lean statements. The verifier compares the saved dependencies with the theorem list and rebuilds when requested. |
| [Direct network](direct.py) · [Output](direct.txt) | Sparse Hamiltonian with both labels of a reference, incoming carrier and stationary memory. Checks 300 time points across 12 small machines, including coherent return and mismatch controls. |
| [Finite clock certificate](certificate.py) · [Output](certificate.txt) | Integer time stepping with analytical error propagation. The interval bound assumes the intended Hamiltonian and exact local rotations. |
| [Clock identities](clock.py) · [Output](clock.txt) | Finite matrix commutators, changing clock sizes, four independent evaluations of the fixed clock. |
| [Hardware count](resources.py) · [Output](resources.txt) | Literal unwrapped array sizes, agreement with the direct matrices and a binomial miss bound for the alternative clock. |
| [Width and volume](capacity.py) · [Output](capacity.txt) | Clipped layouts, rational width and volume bounds. Numerical local isometry checks and 2,940 small subset comparisons. |
| [Time and drift](limit.py) · [Output](limit.txt) | Gaussian quadrature at two orders, finite binomial matrices, split comparison and nonuniform links. These numbers approximate the limit. |
| [Interactive samples](chart.py) · [Output](chart.txt) | Compares the page with 578 clock values, two 101-point limit curves and a separately calculated port probability. |

Run the scripts with assertions enabled. The largest direct simulation works in a 31,950-dimensional space plus a two-dimensional reference, using sparse operations. The 232-million-position network is treated by reduction. Archive bytes, line endings and paths are significant for the integrity check. The numerical calculations use Python, NumPy and SciPy.

## Formal scope

In [Apparatus](Apparatus.md), piled_history lifts the basis identity through finite sums. clock_powers propagates an intertwining identity to all powers. latch_weight factors a common probability through a sum. split_flux gives the scalar conservation identity at a splitter, and energy_floor sums the form bound given the local estimates.

In [Clock](Clock.md), acceleration_defects checks the scalar coefficients at the exceptional positions. entrance_residence derives the integrated bound from the current and correlation inequalities. deficit_to_late and clock_deficit carry the moment and overshoot inequalities into the tail estimate. The commutator calculations, integrals and the probabilistic interpretation are on paper.

For [Deadline](Deadline.md), critical_split checks the scalar comparison given Cauchy–Schwarz and log-concavity. All the spectral reasoning, Fourier limits, variational arguments and applications of Prékopa's theorem are on paper. For [Finite](Finite.md), discretization propagates the scalar local errors, joint_success and finite_threshold check probability multiplication at reduced precision. The Taylor bound, interpolation, integer program and full quantum channel are outside Lean.

In [Space](Space.md), cost_scalar and volume_floor check the weighted inequality, and escape_count iterates the dimension inequality. The singular-value argument and rank accounting are analytical. Compilation does not derive the model's physical premises. The formal statements depend only on standard Lean axioms as reported. They do not constitute one formal proof of a theory of nature.