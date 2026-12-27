# Reproduce R286

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R286. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R286/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.


## Evidence map

| Source | Saved result | Scope |
|---|---|---|
| [echo.py](echo.py) | [Return probabilities](echo.txt) | Full two-store isometries and all charge blocks through width ten, singular-value thresholds through width 64 |
| [rigid.py](rigid.py) | [Responses](rigid.txt) | Phase-equivalent returns and 80 different completions with identical blank emission columns |
| [roots.py](roots.py) | [Exact signs](roots.txt) | Width-four integer and quadratic-ring tests for 6, 7, 49 and 50 rounds. Independent reader thresholds at reference widths 16 and 18 |
| [trial.py](trial.py) | [Decision rule](trial.txt) | Exact rational probability tails, state filtering, phase changes, incompatible gate |
| [guard.py](guard.py) | [Reference transfer](guard.txt) | 9,728 scalar rows of complex conserving instruments, a failed smaller reference and exact unrestricted thresholds |
| [world.py](world.py) | [Preparation limits](world.txt) | Optimal fidelity, sharp-start trace error and joint coherent counterchecks. Additional proofs are in its opening text |
| [oscillator.py](oscillator.py) | [Reader cost](oscillator.txt) | Independent reversible reader, packing, physical sector dimensions, Pascal flows, running sums and log memory accounting |
| [block.py](block.py) | [Earlier recurrence](block.txt) | Bounded middle-stage walks and endpoint arithmetic of the alternative design |
| [recycle.py](recycle.py) | [Alternative service](recycle.txt) | Reversible output-bit transfer and parked histories in the alternative design |

[chart.py](chart.py) recreates every data table on the interactive page. The browser replay compares the embedded arrays with a fresh calculation, operates the sliders and presets, and checks widths of visible components. Printed results are rounded. Floating-point tests and proof by exact integer arithmetic are identified separately.

## What Lean checked

[Record.lean](Record.lean) contains 39 selected statements with [dependency output](Record-log.txt). They cover the two-step gauge and positive recurrence, reflection identities, matrix similarity through every power, width of a charge sector, the exact 6/7 inequality, both guard directions on rows, reversible division and bit storage, gain and potential identities, the perfect-return implication for two abstract isometries with a common blank component, a scalar error bound, a separable cap and the final rational comparisons. The kernel checks the two fractional cutoffs. The fractions themselves come from the exact binomial sums in trial.py.

The complete finite model, construction of the operators, mapping from physical hypotheses to those abstract identities, 49/50 determinant certificates, full asymptotics, resource claims and experimental calibration have not been formalized end to end. The long controller has component checks, not an all-input replay at the quoted lengths. No physical measurements or independent peer review are included. The prior R285 archive has SHA-256 2ec21219f5816813f2f8da999bd93bf3fe3cc4481f5bbaeb44105b32d113e09c. This archive runs independently.
