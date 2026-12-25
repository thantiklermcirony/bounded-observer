[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R138/Time/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# The reading succeeds. Does the clock still work later?

[Simulation](../../../../papers/signal-2026-12-25/Inside-R138/Time/check.py) · [Reproduction](../../../../papers/signal-2026-12-25/Inside-R138/Time/check.txt) · [Original clock](../Clock/README.md) · [Exact phase comparison](../../../../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean)

A clock can respond correctly once and carry a disturbance which grows for many cycles. Here that risk survives a perfect check of signal speeds. A different local measurement finds it.

## An ambiguity invisible to speed measurements

Compare the two nonnegative potentials $V_0$ and $V_2$ in the original construction. They differ by $r^2(1-\cos h)$. They share

* the linear spectrum about the chosen vacuum and every cubic vertex there,
* the exact unprobed moving breather and its energy and momentum,
* the principal wave speeds for every field on every background, and
* the instantaneous phase contrast of the $a$ acceleration at fixed probe value.

The last equality concerns a local force at the same state. The signals after propagation can differ. Neither the reaction data nor an exact common speed determines how a pulse leaves the device.

Linearize around the rest breather $h_0$ with small transverse fields $r,a$. Put $s=\sin h_0$. Direct differentiation gives

```math
\begin{aligned}
r_{tt}-r_{xx}&=-[2s+\kappa(1-\cos h_0)]r-sa,\\
a_{tt}-a_{xx}&=-sr-4a.
\end{aligned}
```

The isolated oscillator has period $\pi$. A time-dependent restoring coefficient can amplify an input. The fact that total nonlinear energy is positive does not bound a derivative with respect to initial data for arbitrarily long times.

## A measurement that distinguishes the two

Start at a phase with $a=0$ and use a known small $r$ profile with $r\ne0$ locally. Measure the initial coefficient $(r_{xx}-r_{tt})/r$ in the linear limit. Average the result for opposite phases $h$ and $-h$. The odd part cancels, leaving $\kappa(1-\cos h)$. At the centre at $t=\pi/4$, $h=\pi$, so the reading is $2\kappa$, either **0 or 4**. The original $a$ contrast is blind there. It is worth measuring the part of the response that the phase contrast discarded. The Lean statements Motion.opposite, Motion.turningPoint and Motion.identify check this algebra.

This identifies one free coefficient inside this family. Other potentials could agree at the same phases and fail later.

## Two numerical challenges

**First variation.** Take unit derivative $r(x,0)=\exp[-(x/0.6)^2]$ with the other variations and time derivatives zero. On a periodic interval of radius 90 integrate the linearized system with exact breather coefficients for 24 periods. At 8, 16, 32 cells per unit length the centre value with $\kappa=0$ reaches 5249.71, 5116.99 and 5083.97. With $\kappa=2$ it falls to 0.00938, 0.00967 and 0.00974. These values are **sensitivities**, not field amplitudes. We inspected several nonnegative coefficients and selected 2 after seeing short coarse runs. Intermediate positive coefficients can amplify the effect further. This is an exploratory contrast.

**Finite read.** Now solve the full coupled equations on a periodic interval of radius 72. Use a Gaussian of height 0.005 launched from $x=-3$ as in the first experiment. Compare the positive-phase clock with and without that pulse on the same grid. Also launch the same pulse at a half-period-shifted clock. The signed read is half the difference in the two $a$ values at $x=2$ and the sample nearest $t=7$. The remaining entries give the largest absolute difference between probed and unprobed positive-phase $h$ profiles at that time in cycles.

| $\kappa$ | Cells per unit | Signed read | Cycle 4 | Cycle 12 | Cycle 16 | Cycle 20 |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 16 | 0.00007219 | 0.0003893 | 0.187576 | 2.28282 | 0.437914 |
| 0 | 32 | 0.00006692 | 0.0003876 | 0.190743 | 2.15701 | 0.375608 |
| 2 | 16 | 0.00007972 | 0.0000116 | 0.0000491 | 0.0000678 | 0.0000861 |
| 2 | 32 | 0.00007715 | 0.0000112 | 0.0000471 | 0.0000643 | 0.0000803 |

Both initial reads are positive. In one simulation the late profile change reaches order unity before it shrinks again. For $\kappa=2$ it is small but increasing over the reported times. The time step is $\pi/(12N)$ at $N$ cells per unit distance. The largest relative final energy drift on the finest grid is below 0.00008. The late values at $\kappa=0$ visibly vary with grid refinement. We report the scale separation, without assigning high precision to individual values.

This is finite-time numerical evidence of amplification in one family. It proves neither an unstable continuum eigenvalue nor stability of the alternative. A rigorous stability calculation should bound propagation over whole periods, include all transverse inputs and moving preparations, and distinguish loss of shape from a shift in position or phase. The table measures the difference in a fixed lab frame. It does not measure destruction of the clock or the chance of a wrong reading. No biological mechanism is inferred.
