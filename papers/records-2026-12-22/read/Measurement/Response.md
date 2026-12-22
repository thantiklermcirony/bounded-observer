[All studies](../../ORDER.md) · [Original source](../../collection/Measurement/Response.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# From a change of scale to a clock reading

**A conditional prediction from a microscopic equilibrium measurement**

[Guide](README.md) · [Internal comparison](Inside.md) · [Response table](../../collection/Measurement/response.txt) · [Clock equation](../Scattering/Bridge.md) · [Checks](Checks.md)

## Start with the clock

Suppose a universe contains both a field with a measurable phase and an expanding transverse area $\mathcal A$. Take $d=\log(\mathcal A/\mathcal A_0)-\chi/c$, where $\chi$ is a continuously tracked phase. In the [earlier homogeneous model](../Scattering/Inverse.md), with longitudinal circumference $L$, proper time $\tau$ and gravity coefficient $K>0$,

$$
 2K\frac{d}{d\tau}(L\mathcal A\dot d)=\mathcal D,\qquad
 \mathcal D=L\mathcal A(\rho-p_\parallel).
$$

If initially $\dot d=0$, the required source is $2KL\mathcal A\ddot d$. The source depends on pressure as well as energy. **Can an equilibrium comparison of charge records give that combination without putting a collision formula into the measurement?**

## A finite change gives an integral, exactly

Use a system at fixed charge $q$, circumference $L$ and inverse temperature $\beta$. Let $E_q=-\partial_\beta\log Z_q$ and $p_q=\beta^{-1}\partial_L\log Z_q$ with all other couplings and the transverse area fixed. Pressure here is a one-dimensional force. For context see [Meyer, Eq. 2.4](https://arxiv.org/pdf/0905.1663#page=4) and the [sigma-model thermodynamics calculation](https://arxiv.org/pdf/1209.4243#page=15). We use the finite-volume derivative, without assuming extensivity or replacing pressure by minus free energy divided by length.

For a differentiable family with $(L_s,\beta_s)=(sL,s\beta)$, define $D_q=E_q-L_s p_q$, and $B_q(s)=-\tfrac12\log[Z_{q+1}(s)/Z_{q-1}(s)]$. The chain rule gives

$$
 \frac{d}{ds}\log Z_q(s)=-\beta E_q(s)+L\beta_s p_q(s)=-\beta D_q(s),
$$

```math
 \boxed{B_q(2)-B_q(1)=\beta\int_1^2
          \frac{D_{q+1}(s)-D_{q-1}(s)}{2}\,ds .}
```

The identity is thermal and needs no ground-state assignment. It integrates over a family of equilibria. The integration variable is neither proper time nor a cosmological history. At two integer lattice sizes only the left side is directly defined by the simulation. Reading it as a continuum stress integral requires a consistent smooth physical family with cutoff effects under control.

Given [the sharing measurements](Inside.md), the left side follows purely from comparing the two sequences of internal log odds. A common shift of all sector energies drops out. The charge-dependent term requires the reflection calibration, or one can compare the change between two charge centers. Divide by $\beta m=T/\xi$ to quote the average response in mass units. In terms of the original centered costs this is

$$
 \overline D_q/m=2C_q(2M,2T)-C_q(M,T).
$$

**The conditional clock prediction.** Prepare the pair of neighboring sectors separately at each size. If their stress supplies the above homogeneous source, with other contributions matched or subtracted, the same quantity must equal

```math
 \frac{K}{m}\int_1^2 L_s\mathcal A
       \left[\ddot d_{q+1}(0;s)-\ddot d_{q-1}(0;s)\right]\,ds .
```

This assumes $\dot d=0$ initially in each preparation. The other initial expansion data must satisfy the gravitational constraints for their respective energies. No equality of incompatible initial data is imposed. The identification requires a renormalized stress, an admissible family of preparations and a physical clock. Here it is a falsifiable matching condition inside a candidate model.

## Where the two proposed interactions change order

The candidate energies are the consecutive-label levels from [the previous study](../Charge/Selection.md). At zero temperature use $E_N/m=\sum_i\cosh x_i$ and $\ell=mL$. The rapidity equations have form $\ell\sinh x_i+\sum_j\delta(x_i-x_j)=2\pi I_i$. If $J$ is their Jacobian and $v_i=\sinh x_i$, differentiation gives $dx/d\ell=-J^{-1}v$, hence

```math
 D_N/m=E_N/m-\ell\,v^\mathsf{T}J^{-1}v .
```

We used this derivative and checked it with fresh nearby solves. For the integrated response we used the two endpoints directly. This is a numerical calculation in the proposed spectrum. The two proposed interactions differ by a [phase invisible to the fixed-momentum internal measurements](../Scattering/Inverse.md). Together with the assignment to the lowest states they predict the following centered responses at $\ell=377/47.07$.

| Charge | Local reference | Local modified | Average reference | Average modified |
|---:|---:|---:|---:|---:|
| 16 | 1.1216 | 1.3567 | 1.0136 | 1.2829 |
| 30 | 1.4132 | 1.4261 | 1.2239 | 1.3871 |
| 32 | 1.4521 | 1.4305 | 1.2529 | 1.3946 |
| 44 | 1.6739 | 1.4472 | 1.4201 | 1.4239 |
| 46 | 1.7092 | 1.4490 | 1.4469 | 1.4271 |
| 60 | 1.9453 | 1.4572 | 1.6268 | 1.4425 |
| 128 | 2.9253 | 1.4677 | 2.3781 | 1.4636 |

The first ordering reversal in the even scan occurs between **30 and 32** for the local derivative and **44 and 46** for the doubling average. These are model comparisons at discrete charges. No simulation here locates a transition in that narrow range. Neither response itself changes sign.

## Change the size of the actual simulation

For each of the original four couplings we doubled both lattice dimensions at fixed bare coupling and kept the selected charges. Six new streams per setting give 72 follow-up runs. This was an exploratory test after the original estimates. The continuum formulas were available when selecting efficient sampling tilts. The same [charge estimator](Measurement.md) is used at each endpoint. The two sets of seeds are disjoint. Errors propagate as $`\sqrt{4\,\mathrm{SE}_2^2+\mathrm{SE}_1^2}`$.

| Widths | $q=16$ | $q=60$ | $q=128$ |
|---|---:|---:|---:|
| 63 → 126 | 1.064 ± 0.012 | 1.935 ± 0.005 | 3.252 ± 0.022* |
| 112 → 224 | 1.024 ± 0.020 | 1.794 ± 0.009 | 3.009 ± 0.033* |
| 206 → 412 | 1.011 ± 0.019 | 1.710 ± 0.015 | 2.746 ± 0.010 |
| 377 → 754 | 1.051 ± 0.018 | 1.679 ± 0.010 | 2.549 ± 0.014 |
| Reference at the finest pair | 1.014 | 1.627 | 2.378 |
| Modified at the finest pair | 1.283 | 1.443 | 1.464 |

Rows marked with an asterisk have low minimum side counts, 208 and 138. In the second case a first-half ratio was undefined. Twelve additional streams with retuned biases raised the minimum counts to 8,310 and 9,669. Reusing the original smaller rings, the corresponding responses are **3.280 ± 0.015** and **3.016 ± 0.011**. Both versions remain in [the table](../../collection/Measurement/response.txt). At the finest pair and charge 16 the two halves give 1.087 and 1.020, a substantial shift. Sampling errors alone understate the uncertainty.

The simulation lies below the modified prediction at 16 and above it at 60 and 128 on every grid. In all 12 original settings the reference is closer. But the finest-grid response at 128 exceeds its reference by **7.2%** even though the smaller ring's cost was **3.0% below** its reference. Subtracting two extensive contributions exposes the cutoff sensitivity. A preferred ranking does not give precision agreement.

## A single comparison that removes the remaining common calibrations

Write $Y_q=B_q(2)-B_q(1)$. Under an arbitrary change $f_q(s)\to f_q(s)+a(s)+b(s)q$ the $Y_q$ all acquire the same additive shift. Also allow one unknown, common nonzero conversion factor between two instruments. Provided the denominator is nonzero, the following number is unchanged by **both** adjustments,

$
 \boxed{\mathcal R=\frac{Y_{128}-Y_{60}}{Y_{60}-Y_{16}}.}
$

To see the operational meaning, use the internal comparisons at every intervening charge. At either size $`B_v-B_u=-r_u/2-\sum_{u<j<v}r_j-r_v/2`$ for $`u<v`$. No reflection or zero-charge reading is needed for that difference. In the runs at 16, 60 and 128 we used the calibrated three-center method, because we did not sample all the intervening charges. Each simulation's particular sampling tilt must be removed before comparison. This construction removes a *common* unknown slope at each size. It cannot remove independent errors at different charges.

A laboratory using the proposed clock could instead compute $`G_q=\int_1^2 s[\ddot d_{q+1}(0;s)-\ddot d_{q-1}(0;s)]\,ds`$. If the preparations above are realized, $Y_q=\beta KL\mathcal A G_q$. This gives a direct test using only the ratio of changes. The clock and the charge experiment must give the **same** $\mathcal R$. Only a common conversion is eliminated. A response of the clock calibration that depends on charge or size must be included physically. Three readings give a sharp test because two readings can always be matched by an affine calibration when both pairs are distinct. The third is then a prediction.

| First width | Simulated $\mathcal R$ | Reference | Modified |
|---|---:|---:|---:|
| 63 | 1.512 ± 0.036 | 1.225 | 0.132 |
| 112 | 1.580 ± 0.066 | 1.225 | 0.132 |
| 206 | 1.482 ± 0.068 | 1.225 | 0.132 |
| 377 | **1.383 ± 0.060** | **1.225** | **0.132** |

The first two rows retain the sparse samples. Using the repeats gives 1.544 and 1.589. At the finest spacing the two halves give 1.536 and 1.253. The propagated sampling error uses the three independent charges and includes the shared middle reading in both differences. The central estimate exceeds the reference by 13%. This ratio was chosen after examining the results. The comparison favors a candidate, leaves a visible mismatch, and supplies a target for an independent calculation. [Calculation](../../collection/Measurement/shape.py) · [All checks](../../collection/Measurement/shape.txt)

## What even perfect charge measurements would miss

Let the model admit an additional uniform energy density $u$, the same in every charge sector. At fixed transverse area it shifts the free energy by $uL\mathcal A$, the energy by the same amount and the one-dimensional pressure by $-u\mathcal A$. Then

$
 Z_q\longmapsto e^{-\beta uL\mathcal A} Z_q,\quad
 D_q\longmapsto D_q+2uL\mathcal A,\quad
 \ddot d_q(0)\longmapsto \ddot d_q(0)+u/K .
$

The last statement uses the same gravitational coefficient and matched initial clock conditions, adjusting expansion consistently. Every sharing probability and every centered comparison above is unchanged, including $\mathcal R$. The absolute clock source changes. This gives an explicit counterexample to inferring absolute gravity from arbitrarily precise relative charge data. An independent absolute reference is essential. With a complete relative table at both sizes, a **single** value of $`\beta\int_1^2 D_0(s)\,ds`$ fixes all the corresponding integrated sources by subtracting $\log[Z_q/Z_0]$ at the two endpoints. It does not determine the instantaneous source along the family. Neither the origin nor the magnitude of a cosmological constant follows from this reasoning.

## What would settle the gravitational part?

The calculation supplies an equilibrium target for the right-hand side of the clock equation in terms of finite measurements. No clock acceleration entered the simulation. A dynamical calculation must obtain the left-hand side from an independently evolved phase and metric, while accounting for the energy of the preparation and readout. Substituting the right-hand side as an assumed source and reading it back would make agreement automatic.

The [geometric obstruction](../Scattering/Bridge.md) is concrete. Holding the transverse area exactly fixed throughout evolution in the plane-symmetric classical Einstein model forces vanishing longitudinal stress. A massive charged state cannot be imported that way. Fixing the area as an initial datum or as an argument in a derivative imposes no such condition on future evolution. A fully coupled, time-dependent calculation with a consistent stress is still needed. Until that succeeds the result is an equilibrium test and a prediction for a proposed coupling, with no evidence here of a new gravitational law.
