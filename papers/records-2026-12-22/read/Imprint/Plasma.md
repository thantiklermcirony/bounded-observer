[All studies](../../ORDER.md) · [Original source](../../collection/Imprint/Plasma.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A control with radiation, a ruler and a fixed velocity amplitude

[Guide](README.md) · [Background bounds](Bath.md) · [Angular equations](Angular.md) · [Generator](../../collection/Imprint/plasma.py) · [Transfer table](../../collection/Imprint/plasma.txt) · [Survey calculation](../../collection/Imprint/velocity.py) · [Results](../../collection/Imprint/velocity.txt)

Can a conventional physical starting point supply enough motion across all the tested scales without adjusting its amplitude to the galaxy data? **Yes when the observed tracers can correlate imperfectly with matter. With one constant concentration factor the north misses the selected tolerance.** This gives a concrete target for a proposed origin of the fluctuations.

This is a **standard cosmology control** with a geometric correction to distances. It does not evolve the complete curved reference-field system. The energy and scalar-fluid cancellations in [Angular](Angular.md) motivate the comparison, but directional streaming, the independent marker, higher moments and departures of the phase from pressureless matter can change it. The [pure phase bounds](../Origin/Ceiling.md) cannot simply be applied to this changed background.

## 1. Close the ruler equation

Hold $A=0.00080594$, $w=10^{-7}$, $\omega_b=0.02237$, $N_{\rm eff}=3.044$ with massless neutrinos, $T_0=2.72548$ K. Use the units of [Bath](Bath.md), $\omega_r=R(L/d)^2$. For each trial ruler $d$ in Mpc set
$$
 H_0/100=\sqrt{(A+C)(L/d)^2+\omega_r},\qquad
 \omega_{\rm cold}=C(L/d)^2-\omega_b.
$$
Calculate the drag distance and last-scattering quantities with [CAMB](https://camb.info/) 1.6.6 in the standard flat background, with its default recombination and helium choices. Solve $d=r_{\rm drag}(d,C)$ numerically. Correct the transverse distance by $\sin x/x$ for $`x=\sqrt{w}\,D_{\rm flat}/d`$. This retains the small round-space effect on distance, without putting a second curvature term into the expansion law.

* Case 0 uses the original distance-fit coefficient $C=0.00034124$.
* Case 1 fits $C$ together with $d$ to satisfy the ruler equation and the conventional microwave angular scale $`100\theta_*=1.04109`$ from [Planck 2018 Eq. 9](https://arxiv.org/pdf/1807.06209). The reference error is 0.00030. This is an extra calibration.

| Quantity | Original coefficient | Angular calibration |
|---|---:|---:|
| $C$ | 0.000341240 | 0.000339878 |
| Ruler in Mpc | 147.4594 | 147.7646 |
| $H_0$ in km/s/Mpc | 68.863 | 68.680 |
| Drag redshift | 1059.86 | 1059.78 |
| $`100\theta_*`$ | 1.042856 | 1.041090 |
| Squared distance for [13 DESI DR2 numbers](../Return-Field/Sky.md) | 10.289 | 10.434 |

Case 0 differs from the angular benchmark by 5.89 of its quoted errors. This is a mismatch diagnostic with fixed inputs. It is not a joint likelihood significance. The $`0.40\%`$ change in $C$ in case 1 has a much smaller effect on the 13 low-redshift summaries. Those summaries already informed the original calibration.

## 2. Fix the input fluctuations before comparing with the motions

Use standard adiabatic growing initial conditions with $\log(10^{10} A_s)=3.044$, $n_s=0.9649$ at $0.05$ inverse Mpc and optical depth 0.0544 from [Planck Table 2](https://arxiv.org/pdf/1807.06209). These inputs already specify the missing primordial amplitude and slope. We do not derive them from a bounded measurement. At redshift 0.61 take the CAMB linear density of cold matter plus baryons and the [Newtonian velocity response](https://camb.readthedocs.io/en/latest/transfer_variables.html) of cold matter. Baryon and cold velocity powers differ by less than 0.031% at the nodes. In the conventional survey approximation we use the synchronous matter density and Newtonian velocity, ignoring the small relativistic number-count corrections. Use the same [fiducial positions](../Lightcone/Anisotropy.md) as before. If $s_V=(s_\perp^2s_\parallel)^{1/3}$ is the volume-equivalent separation multiplier in the fiducial units per ruler, $k_{\rm phys}=k_{\rm fid}s_V/d$ and $P_{\rm fid}=(s_V/d)^3P_{\rm phys}$. This preserves power per log interval. The baseline neglects anisotropic dilation within this conversion.

Keep the eight-node [BOSS DR12 angular model](../Origin/Power.md), mock covariance and reconstruction used in Chapter 33, using the [released survey products](https://arxiv.org/abs/2106.06324). For each case fix the velocity auto-power $D_i$ with no freely fitted scale multiplier. Compare three descriptions of the tracer density.

| Assumption | North 0 | North 1 | South 0 | South 1 |
|---|---:|---:|---:|---:|
| One positive bias for each region | 46.06 | 45.76 | 26.09 | 25.76 |
| Separate positive bias at every node | 37.79 | 36.80 | 21.70 | 21.45 |
| Arbitrary density powers and allowed cross-correlations | 13.12 | 13.14 | 11.53 | 11.55 |

Entries are squared distances in the specified covariance. The first two are numerical fits. They use the CAMB density, velocity and cross-powers multiplied by $b_i^2,1,b_i$ respectively. The third is bounded from both sides below. Permitting more freedom in tracer density makes it easier to fit. The north with a single bias falls to 19.36 in case 1 if the two largest wavenumbers are dropped, and to 35.32 with one change of the residual shot term. A failure at the chosen tolerance 36 in the baseline cannot by itself decide the physical model.

## 3. A direct lower bound at fixed velocities

Let $d_o$ denote the multipole observations, $V$ their covariance and $g$ the model part due to fixed velocity power. Let $Xx$ denote the rest of the multipoles, linear in the density and cross-power pairs $x=(A_i,B_i)$, with $A_i\ge B_i^2/D_i$ and $D_i>0$. For any vector $u$ with pairs $(a_i,b_i)$ of $X^T u$ satisfying $a_i>0$,

```math
 \|Xx+g-d_o\|^2_{V^{-1}}
 \ \ge\ 2u^T(g-d_o)-u^TVu-\sum_i D_i b_i^2/(2a_i).
```

Complete the covariance square, then minimize $a_i B_i^2/D_i+b_i B_i$ at each node. The code corrects the dual vector to the permitted set and separately constructs feasible powers. The numerical bounds differ by less than 0.002 throughout the [reported checks](../../collection/Imprint/velocity.txt).

This control shows what is gained by adding ordinary matter and a calibrated primordial distribution. It supplies no evidence that a closed marker theory is preferred. A forward prediction for that theory still requires the joint state of the phase, radiation, baryons and markers and their subsequent transport.

The default replay uses the archived CAMB numbers. See [Checks](Checks.md) to regenerate them and verify them separately.
