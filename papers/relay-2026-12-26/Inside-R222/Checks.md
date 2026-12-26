# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R222 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used mpmath 1.3.0, NumPy 2.3.5 and SciPy 1.17.0. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R222/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Scope of formal verification

The [Lean file](Balance.lean) and [dependency report](Balance-log.txt) contain 19 algebraic and inductive statements. They cover a dyadic spectral loss bound with an explicit telescoping potential, two error recurrences, constants in the outcome bounds, cancellation of a commuting inverse switch, a rescaled clock cost, scalar steps in the patch and three-velocity inversions, a support doubling recurrence and five recoil identities. In the clock polynomial put $z=(T\delta^4)^{1/3}$. For $T\delta^2\ge1$ one has $1/b\le z^2$ and $b\delta^2=z$. Numerical constants depending on the band or packet remain outside that calculation.

In particular the spectral theorem, evolution of the timer, carrier classification, physical protocol, geometry of the Gram quotient, collision reconstruction, hierarchical projections and full asymptotic results are **paper proofs**. A saved dependency report is evidence about the checked statements alone.

## Calculation inventory

| Run and output | What is tested |
| --- | --- |
| [motion.py](motion.py) · [log](motion.txt) | Angular rank, central-ray interference, a two-velocity impostor, three-velocity inverse |
| [patch.py](patch.py) · [log](patch.txt) | 600 local inversions with positive, zero and negative $c$ and withheld points |
| [clock.py](clock.py) · [log](clock.txt) | Moving-frame Fourier simulation of one two-level sector and a separate product-of-records experiment |
| [recoil.py](recoil.py) · [log](recoil.txt) | Direct high-precision energy differences, triple contrast under four recoil prescriptions |
| [echo.py](echo.py) · [log](echo.txt) | Fourier averages, explicit reflections, a classical label ensemble, projection schedule counts |
| [ceiling.py](ceiling.py) · [log](ceiling.txt) | Bounded trajectory including the prescribed comparator on 512, 999 and 2,048 intervals |
| [ticks.py](ticks.py) · [log](ticks.txt) | Hidden families on grids, mixed-time ranks and Gram continuations |
| [loops.py](loops.py) · [log](loops.txt) | Seven-laboratory ring, every proper subset, loop composition and amplification |
| [pair.py](pair.py) · [log](pair.txt) | Collision examples including a 16 by 16 symmetric interaction, calibrated scales and conditioning |

The clock simulation factors off the tangent translation for a timer with $h(p)=\sqrt{17}\sqrt{1+p^2}/4$ at carrier momentum 4. In the translating coordinate the two static contact regions pass the packet. It uses a periodic Fourier truncation of width $24b$, two refinements and symmetric splitting of the kinetic and potential terms. The envelope is proportional to the positive part of $1-x^2$ to the sixth power. The chosen gap is $\delta^2/4$. Refinement differences check resolution only. The deviations from the desired coherence are appreciable at finite scales. The separate record simulation uses synthetic cubic phases with independent quadrature outcomes. Neither calculation simulates an entire six-particle laboratory.

The [interactive page](index.html) uses 32,768 midpoint samples per contrast with the full energy difference of the central rays. Dots are a subsample. It compares $E=\sqrt{1+|p|^2}$ and this band plus $\sqrt{4+p_1^2}$ at the first coordinate vector. It uses the measured Hessian for each and the first coordinate plane at angle zero. The scaled timing and angular selection are those of Motion. It also evaluates the exact two-label reflection formula. Browser replay compares these displays to Python results at four widths, with both bands and all recoil settings.

All examples are generated from explicit models. There are no observations of physical particles, human subjects or clinical outcomes in this edition. No priority or independent validation is claimed.
