# Reproduce R238

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Interactive page](index.html)

Extract the ZIP to a fresh directory. Work inside Inside-R238. Use Python with assertions enabled and UTF-8. Portable mode uses the standard library. For numerical replay the reference environment is Python 3.12.14 with NumPy 2.3.5. The browser option requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For Lean use the [pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies available. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R238/verify.py --lean
~~~

Combine the --lean and --browser flags for the full replay. The portable inventory includes saved axiom reports, local links and the entries used in the figure. Full replay compares the six numerical outputs, compiles with warnings as errors and exercises the page when those optional flags are selected. Numerical outputs are rounded. Investigate differences arising from libraries or precision before relying on a new calculation.

## The 27 Lean declarations

[Record.lean](Record.lean) · [Saved reports](Record-log.txt)

* The first five establish the charge spacing, the existence of all the five-circle configurations by the four-square theorem, the cost of a charge span and the constraint on a single circular reference.
* The next ten carry the path bound from individual edge inequalities through telescoping sums. For a real sequence padded with a final zero they prove the cosine upper bound on the neighbouring product sum and equality on the sine vector. This is the scalar spectral step of the separable reference calculation.
* The last twelve cover the elementary pulse and kinetic identities, alignment and reversal algebra, the binary projector, the dilation arithmetic, resource thresholds and the common interval on the area clock.

The reduction to charge blocks, the convex mixture frontier, the differential equations, quantization, propagation error bounds, operational and gravitational interpretations, and the field and network results require independent analytical review. There is no end-to-end Lean proof of the physical model.

## Numerical checks

| Source | Saved run | Question |
|---|---|---|
| [pulse.py](pulse.py) | [Single clock](pulse.txt) | Does direct wave-packet evolution produce the relative sign phase? |
| [reference.py](reference.py) | [Reference states](reference.txt) | Do finite charge-block trace norms, energy shells, thresholds and random mixtures agree with the frontier? |
| [flag.py](flag.py) | [Shared clock](flag.txt) | Does the flag read the relation for both orientations and all four input pairs? |
| [gravity.py](gravity.py) | [Rate detector](gravity.txt) | How do number and coherent preparations differ in the nonlinear reduction? |
| [network.py](network.py) | [Local delivery](network.txt) | Do finite energy comparisons, local charge bounds and delivery circuits match the proposed construction? |
| [impedance.py](impedance.py) | [Vacuum](impedance.txt) | Do cutoff sums and the angular tensors match the predicted energy cost? |

The clock simulations remove the fast plane wave and work in the coordinate moving at unit speed. The residual Hamiltonian has a kinetic Fourier multiplier and a time-dependent multiplication potential. A symmetric split uses the potential at the step midpoint. The scalar clock intervals are periodic for simulation. Pulse compares two grids and a larger domain. Flag compares 1,024 and 2,048 points and 360 and 720 steps respectively, on a moving interval of length 16. The quantum envelope is evaluated at the actual clock-dependent entrance and exit rotations. The norm estimates in the papers concern the real line and do not rely on agreement between grids.

**A failed check is informative.** At first we demanded the raw flag error be identical even for different true answers. The flag starts at zero. A late tail that has not reached the exit therefore favours agreement. The corrected check requires invariance within each truth class and equal joint failure after an incomplete exit is counted, and reports the worse raw error. A hard endpoint grid sum changed the estimated joint failure under mesh refinement. Trapezoidal endpoint weights reduce this effect. The largest failure-probability change in the final table is below 0.000008. In the reference test, the first cosine increment divided by its energy increment equals one. The slope test starts above one and uses exact endpoint values.

The browser replay covers 481 targets and 24 paired alignment cases at each of four widths. The numerical examples are simulations and algebraic checks. They are not new observations of nature.
