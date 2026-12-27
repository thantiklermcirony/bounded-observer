# Reproduce R253

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R253. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R253/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

* [Record.lean](Record.lean) and its [compiler output](Record-log.txt) cover 11 steps. These include the commuting reduction and symmetry in a general ring, the linear stationarity step, positivity and equality for a finite sum of squares, strict weights, uniqueness for a positive form, connectivity by unequal labels, the rank-one zero exclusion over real scalars, an error rearrangement and two real equations for the six-site estimator. They do not formalise the complete spectral expansion, locality, many-body lifting, cyclic-space argument, variational inference or simulation.
* [pin.py](pin.py) and [pin.txt](pin.txt) use the five local averages over 11 sizes, seven asymmetries and eight pin strengths. They test 616 exact-model inputs and 1,848 perturbed readings. Both coefficients pass the error bound in all 1,624 trials returning bounds. The other 224 fail the margin test. Independently, 144 finite-temperature five-spin examples compare full-chain and three-site partial-trace equations. The infinite-temperature example is flagged.
* [local.py](local.py) and [local.txt](local.txt) build the ring with an antiperiodic shift and test the six-site calculation. They check the local entries against direct matrix multiplication. For eight perturbations per case, 3,882 bounds cover both parameters and 1,046 trials return no bound. With no pin the demonstration refuses all three examples at the stated tolerance.
* [separate.py](separate.py) and [separate.txt](separate.txt) build the many-body hopping matrices independently by enumerating occupation configurations. They compare a known density dressing with the wrong measurement basis and retain a second-spin ambiguity.
* [table.py](table.py) and [table.txt](table.txt) regenerate all 168 five-number records embedded in [the offline page](index.html). The three sizes are 16, 64 and 128. The page recovers the two unknowns from these records. Simulator inputs select the row and set a reference ratio separately. Browser replay checks inversion, margins, controls and layout at four widths.

## Reading the errors

The simulated perturbations test deterministic algebraic bounds. They are not experiments or a model of detector statistics. Tests start from floating-point diagonalisation. In the browser, if the vector error radius is $r$ and $\widehat x_1>r$, a conservative interval for nonnegative asymmetry is

$$
 \left[\max(0,(\widehat x_2-r)/(\widehat x_1+r)),
 \min(1,(\widehat x_2+r)/(\widehat x_1-r))\right].
$$

This uses the promised parameter range. The page pads the endpoints by one part in ten billion before rounding outwards for display. If the bound fails or does not secure a positive first coefficient it shows the whole range. It makes no claim that every point in that range produces the same data. The measurements in the six-site and nine-site tests have different error definitions.
