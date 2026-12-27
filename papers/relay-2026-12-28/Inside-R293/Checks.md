# Reproduce R293

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R293. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R293/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs eleven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[Record.lean](Record.lean) and its [saved log](Record-log.txt) cover 47 selected statements. Read the hypotheses in the source. Some are formal algebraic identities and some start after an analytic reduction in the paper.

| Part | Lean coverage | Still a paper argument |
|---|---|---|
| Recovery | Noncommutative split, finite signed support sum, scalar gap, leakage and prefix identities | Quantum realization, angular characterization, sequential induction, mixed-state comparison |
| Sampling | Majority threshold, projection estimates, norm budget, cancellation and divergence bounds after reduction | Matrix estimation, probability laws, full minimax proof |
| Tape | Paired rank arithmetic, exclusion of 26 after frame reduction, plan recurrence and counts | Channel reconstruction, frame argument, coherent implementation |
| Clock | Residue separation, width arithmetic, reset and marker identities | Unitary transport, spectral decomposition, angular bound, construction |
| Comparison | Finite sum error bound, gap arithmetic, residual, norm witness and inverse formula | Minimax interchange, trace duality, implementation by rotations |

No complete scientific claim in this edition is represented as a single machine-verified derivation.

| Calculation | Source | Saved result |
|---|---|---|
| Mixed preparations and balanced probes | [rank.py](rank.py) | [rank.txt](rank.txt) |
| Pure pairs, decoders and repeated examples | [multi.py](multi.py) | [multi.txt](multi.txt) |
| Prefix witness, powers and hidden leakage | [witness.py](witness.py) | [witness.txt](witness.txt) |
| Estimation frames and finite samples | [infer.py](infer.py) | [infer.txt](infer.txt) |
| Paired devices and lower-bound checks | [hard.py](hard.py) | [hard.txt](hard.txt) |
| Reconstruction, label ranks and repeated controller | [control.py](control.py) | [control.txt](control.txt) |
| Adaptive plans and 28 maps | [tape.py](tape.py) | [tape.txt](tape.txt) |
| Programmed source, lamp and unobserved reversal | [room.py](room.py) | [room.txt](room.txt) |
| Six marker cases, four-step generators and exact binomial cutoff | [tag.py](tag.py) | [tag.txt](tag.txt) |
| Twelve coherent comparisons with complete matrix exponentials | [echo.py](echo.py) | [echo.txt](echo.txt) |
| Conditional-error witnesses and inverse bounds | [robust.py](robust.py) | [robust.txt](robust.txt) |

[chart.py](chart.py) computes the tables embedded in the [interactive page](index.html). The browser test checks readouts, modes, layouts and plotted points. Numerical tests use complex floating point matrices with tolerances, except where the code explicitly uses rational or integer arithmetic. The large clock is represented as repeated common blocks and changes of basis. No large dense exponential is assumed in that replay.

The 200-trial reset threshold and the prefix witness are proposals under different conditions. There is no hardware, patient or astronomical evidence in these tests. No independent human review is implied.
