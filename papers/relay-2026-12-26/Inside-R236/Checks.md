# Reproduce R236

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the archive and work inside Inside-R236. Use Python with assertions enabled. The reference system used Python 3.12.14 and NumPy 2.3.5. The propagation calculation needs NumPy. The remaining four calculations use only the standard library.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Portable mode checks the manifest, local links and Markdown delimiters, simulation values in the figure and saved theorem reports. Default mode recomputes all five calculations. The optional browser check needs Python Playwright and a Chromium-family browser executable. At each of four widths, it exercises 288 phase settings, four simulations, 13 analytical bounds and four controls. The visual itself has no network dependencies. Last decimal places can vary across platforms, especially those using other FFT libraries. Investigate transcript mismatches before relying on the numerical results.

For Lean use the [pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R236/verify.py --lean
~~~

The reference build uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The --lean and --browser flags can be combined. Compilation uses a temporary directory with warnings treated as errors.

## What the 20 declarations check

[Lean source](Record.lean) · [Axiom reports](Record-log.txt)

| Statements | Scope |
|---|---|
| lapse_constraint, log_rate, stiff_positive | Canonical sign and the positive coefficient. |
| quantum_of_action, scaled_commutator | Scaling identities in real numbers. |
| overlap_integral, resource, passive_resource | Real comparison for an overlap deficit given a derivative bound, followed by necessary action inequalities. |
| joint_bound, wrong_port, conditioning | Triangle estimate, probability from the vector norm and postselection arithmetic. |
| signature, oscillation | Final phase and the fourth-power oscillatory decomposition. |
| volume_cost, two_cycles, faithful_return | Classical volume margin, equal quadratic integrals and the overlap implication for exact return. |
| frequency_budget, residual_budget, selected_gate, detector_demo | Parts of the propagation estimates and rational checks of explicit performance claims. |

Only propext, Classical.choice and Quot.sound are allowed in the saved dependency reports. In particular the covariant equations, reduction, global operator and domain arguments, full uncertainty estimate, nonlinear Schrödinger comparison, controlled return theorem and engineering of a detector have **not** been formalized end to end.

## Calculations

| Code | Coverage |
|---|---|
| [exchange.py](exchange.py) · [output](exchange.txt) | All tensor components on 48 rational jets of the classical solution, identities and classical numerical trajectories. |
| [reduction.py](reduction.py) · [output](reduction.txt) | Constraint substitutions, positivity-branch uncertainty and linear-mode propagator derivatives. |
| [constants.py](constants.py) · [output](constants.txt) | Rational error coefficients using elementary upper bounds, plus 72 checks of the reference clock hand. |
| [propagate.py](propagate.py) · [output](propagate.txt) | Direct evolution with the full nonlinear spatial potential at modest wave numbers. |
| [return_test.py](return_test.py) · [output](return_test.txt) | Quadratic return schedules, source sensitivity, parity moments and the separate semiclassical limit. |

## How the direct simulation differs from the proof

The numerical experiment uses the scaled coordinate $X=N y$ with $X\in[-3,3)$ for the material mode. In these coordinates the generator divided by $\epsilon$ is

$$
 -\frac{\partial_X^2}{2bt}+\frac{tN^4}b U(X/N)+\frac{s\kappa X^2}{2bt}.
$$

The gravitational mode and common scalar terms cancel exactly in the overlap at each $b$ because the two modes separate within that fiber. The code propagates both detector branches for three material shares. It integrates the remaining complex overlap with the squared cosine packet over $b$ before computing port probabilities. It does not replace the nonlinear potential by a quadratic one.

A symmetric split step uses the instantaneous potential half-step, the exactly integrated Fourier kinetic phase as time advances, and another potential half-step. A symmetric three-step composition cancels the leading local splitting error. The working formula uses coefficients $a,1-2a,a$ with $a=(2-2^{1/3})^{-1}$. All temporary times remain positive. The coarse spatial grid has $\max(256,5N)$ points and the fine grid twice that. There are $10N$ and $20N$ time steps per run, and 9 and 13 quadrature nodes for the gravitational momentum. Tests check norm drift, sampled edge amplitudes and the complex overlap difference. The computation is periodic on the truncated interval. We do not certify a continuum error from two grids.

**Failed setup kept in the record.** A first 4 versus 8 steps per wave-number unit gave overlap disagreement around 0.00181 at $N=16$, above the target 0.0005. Coarse spatial grids of 128 points at $N=32$ and 192 at $N=64$ exceeded the sampled edge threshold of $3\times10^{-7}$. Increasing spatial and temporal resolution resolved those checks. The final trend at $N=16,32,64,128$ is an independent illustration. It is outside the $N\ge256$ domain used to prove the large-scale error bound.

No astronomical data or laboratory measurements were used. The comparisons are for a particular reduced model. Independent scientific and formal review remain open.
