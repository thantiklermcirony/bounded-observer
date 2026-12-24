[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Next-observation/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two local observations can replace a stored prediction

**Daniel John Murray · 24 December 2026 · Working note following R110**

[Stationary model](../Inside-R110/Through/README.md) · [Original reference](../Inside-R110/Through/Reference.md) · [Window calculation](../../../papers/observation-2026-12-24/Next-observation/window.py) · [Output](../../../papers/observation-2026-12-24/Next-observation/window.txt) · [Lean](../../../papers/observation-2026-12-24/Next-observation/Window.lean) · [Axiom report](../../../papers/observation-2026-12-24/Next-observation/Window-log.txt)

R110 put the average of two predicted durations into a clock. Here we instead compare a feature of the local geometry at two different stages. By the second stage the process has finished in both histories. At the first stage it has finished in only one. The object being compared is a difference of directional spacetime curvatures, scaled by the physical stretch of the material. No duration prediction or numerical value of the baseline enters the comparison.

This is an additional observation of the same stationary **mean solution**. It still requires known material axes, stretch calibration and deliberately chosen observation windows. The geometric statement, a robustness guarantee for readings and an optional detector model have different assumptions.

## 1. An exact quantity accessible from the geometry

Use the interior homogeneous region of R110 Through at $x=1.5$ and take the two closed area intervals
$$
I=[4.75,4.77],\qquad K=[4.91,4.93].
$$
Both lie after the pressure switch and before the final phase gate closes. Write $R=A'$, $L=\exp B$, with primes denoting $T$ derivatives. For the material orthonormal longitudinal and transverse axes define

```math
Q=\frac{L^2}{\kappa}\bigl(\mathrm{Ric}_{\hat x\hat x}-\mathrm{Ric}_{\hat y\hat y}\bigr).
```

The trace cancels in the difference. The only spatial gradient of the map there is $Z_x=1$ with squared target norm $H$. The clock contributes $L^2(p_x-p_y)=0$ since its mean pressure vanishes on both windows. Therefore **$Q=H$**. This equality does not survive arbitrary anisotropic stresses or spatially varying waves.

There is also a way to compute a weighted average without second derivatives. In these coordinates $`\mathrm{Ric}_{xx}=B''+R B'/A`$ and $`\mathrm{Ric}_{yy}=R'/(2L^2)`$. Define $V=AB'-R/2$. Then

```math
V'=\kappa A Q,\qquad
\bar Q_{[l,h]}=\frac{V(h)-V(l)}{\kappa\int_{T(l)}^{T(h)}A\,dT}
```

where $V(l)$ and $V(h)$ are the values at the specified **areas**. Along the station $dT=d\tau/L$, $B'=dL/d\tau$ and $`R=L\,dA/d\tau`$. Thus measured stretches and their proper-time rates at the endpoints, plus the weighted elapsed time, suffice. A positive common factor such as $\kappa$ can be absorbed into the gain if the corresponding calibration bounds are adjusted.

## 2. A finite interval result

The plus case exits near $A=4.740127607$ and the minus case near $A=4.882871018$. In the inactive region $H=H_0$ exactly. Throughout $I$ on the still active minus branch, two outward-rounded meshes give
$$
0.0004 < H_0-H < 0.0011 .
$$
The [script](../../../papers/observation-2026-12-24/Next-observation/window.py) checks the SHA-256 digests of the R110 integration sources. It reuses the short initial layer enclosure, then tracks the increasing area while advancing the scalar coordinate on 200 and 256 steps at orders 10 and 11. Each step has a first-exit box enclosing its complete trajectory. Every step whose endpoint intervals permit intersection with $I$ contributes its entire box to the bound. Positivity of the clock and area derivatives justifies this test. The free continuation checks absence of re-entry through area 5. The two meshes share code.

For **any positive normalized averages** on each of the two intervals, including the rate formula above, the late minus early difference $C$ therefore satisfies

```math
C_+=0,\qquad 0.0004<C_-<0.0011 .
```

The result uses a different observable from the duration recorded by the original qubit. It does not turn that single unreferenced number into a sufficient statistic.

## 3. Measurement errors

Suppose each averaged value is reported as $G\bar Q+b+e$, where $G\in[0.8,1.2]$ and the offset $b$ are the same in both windows and $|e|\le0.000075$ per reading. The measured difference is at most 0.00015 in absolute value for plus and greater than 0.00017 for minus. The rule “report minus if the measured difference exceeds 0.00016” works for all these errors. The threshold can instead be set at twice the individual error allowance, with equality assigned to plus.

The budget concerns the **completed estimates** of the averages. It is not a tolerance on the underlying metric or on a clock digit. Drift remains a failure mode. For example an offset change of $-G C_-$ can exactly conceal the minus response. The [four Lean statements](../../../papers/observation-2026-12-24/Next-observation/Window.lean) check the rate identity given the geometric equation, common-offset cancellation and the two separation inequalities. The interval bounds and differential geometry are separate inputs.

## 4. An optional idealised detector

This is an extra constitutive assumption. Keep the mass and pressure switch of the stationary medium. Replace its spin term by a local effective interaction

```math
\mathcal H_s=\frac{\omega G}{2}\sigma_z\frac{dA}{d\tau}\,[k_K(A)-k_I(A)]\,Q,\qquad \omega=3750,
```

where for $W=[l,h]$, $k_W=140y^3(1-y)^3/(h-l)$ inside $W$, $y=(A-l)/(h-l)$, and zero outside. Both profiles integrate to one in $A$, with two vanishing derivatives at the ends. The relative phase is $\omega G C$ using these weighted averages. With the initial positive Pauli $X$ eigenstate and a final $X$ measurement, plus gives the positive outcome with certainty in the ideal model. For minus the phase lies between 1.2 and 4.95 radians, a subinterval of $[\pi/3,5\pi/3]$, so the probability of a positive outcome is at most $3/4$.

If 65 independent equatorial spins are available under identical conditions, assign plus only when every outcome is positive. Conditional on the same history and gain, the minus error is at most $(3/4)^{65}<8\cdot10^{-9}$. One can group spins and scale the element density inversely as in the reference experiment. This estimate assumes no additive read errors, ideal phase coherence and independent terminal measurements. It is separate from section 3.

The term is proportional to a conserved spin component with zero expectation. In an expectation-action model its first variation in the geometric and material variables at fixed spin is zero on this solution, since the coefficient $\langle\sigma_z\rangle$ vanishes everywhere, including where derivatives of the geometric variables occur. The spin equation still acts. The original pressure bounds for arbitrary spin states do **not** extend to this curvature coupling. An independent observation of the geometry in sections 1–3 requires no such Hamiltonian. Obtaining the same decision with ordinary material clocks, finite precision on the underlying stretches, and controlled backreaction outside the balanced state is open.

## Replay

Extract beside the supplied Inside-R110 directory. From this directory run the following with the [R110 dependencies](../Inside-R110/Checks.md).

~~~text
python -B window.py
lean -j4 -DwarningAsError=true Window.lean
~~~

Compare against [window.txt](../../../papers/observation-2026-12-24/Next-observation/window.txt) and [Window-log.txt](../../../papers/observation-2026-12-24/Next-observation/Window-log.txt). These tests concern specified mathematical models. Neither this calculation nor the earlier clock experiment supplies an observation of new physics.
