[All studies](../../ORDER.md) · [Original source](../../collection/Selection/Motion.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How an early velocity leaves a late density record

[Overview](README.md) · [Density theorem](Attractor.md) · [Checks](../../collection/Selection/slip.py) · [Limits](../../collection/Selection/slip.txt) · [Fourier comparison](../../collection/Selection/contrast.txt)

**The density and motion assumptions can be separated.** In the growing-dominated phase histories below, free-fall velocities approach the cold growing reference within 0.007% at redshifts up to two for modest initial velocity differences. If the sources also start with the phase density contrast on a common clock, they cannot generate the order-one excess used in [Chapter 31](../Lightcone/Flow.md) by that modest velocity difference. A much larger initial relative velocity can produce it. We derive the required size and the remaining observable difference between the two explanations.

## 1. Put the populations on the same clock

Use [Attractor](Attractor.md), $N=\log(Y/y)$, $Y=10600$, $y=1+z$, $k=k_0 y$, $`0<k_0\le30`$. Set the independent marker perturbation to zero. Use the exact scalar background and include a conserved negligible population of freely falling sources. No merger or creation term is present after the initial slice. Let $W_t=H u_t$ be the dimensionless tracer velocity potential of [Velocity](../Structure/Velocity.md), $K=k^2/H^2$, and $\delta_g$ its density contrast in longitudinal gauge. With primes in $N$, conservation and free fall give

$$
 W_t'=P+(H'/H)W_t,\qquad \delta_g'=-K W_t+3P'.
$$

Indeed the covariant spatial velocity is $-\partial_i(u_t Y_n)$, and to first order coordinate number density has contrast $\delta_g-3P$ in the perturbed volume element. A reference for these laws is [Ma and Bertschinger, §5](https://arxiv.org/abs/astro-ph/9506072).

Take the phase **angle** as clock, with time shift $V/H$ in [Attractor §2](Attractor.md). With $\mathcal D=1+3g\eta$ in [Scalar §3](../Structure/Scalar.md), $V=W/\mathcal D$ since the angle changes by $\omega u$ and its unperturbed time derivative is $\omega\mathcal D$. Work on the continuously lifted branch with background phase calibration. A first-order change of the observer rest frame does not affect the normal speed of a homogeneous scalar. The two contrasts on this same clock are

```math
 G=\delta_g+3V,\qquad M=2\,\delta e/J+6fV=\Delta/\mathcal D .
```

The last equality follows by inserting the constraint for $\delta e/J$. Keep $\Delta$ as the calibrated contrast of Attractor. $\mathcal D_o=1$ today. This choice avoids dividing by a speed that can vanish. It also avoids comparing each population on its own moving time slice.

Set $T=P+V$, $r_H=H/H_i$, $h=(y/Y)r_H$, $L=2k_0^2/(3C)$ and $`\mathcal J(y)=\int_i^N K r_H\,dN`$. Then the exact first-order count equation becomes

```math
 G'=-K W_t+3T',\qquad
 \mathcal J(y)=\frac{k_0^2}{H_i}\int_y^Y\frac{z\,dz}{H(z)} .
```

The **difference** between two geodesic populations in the same geometry is particularly simple. Alter $W_{ti}$ by $c$ and $G_i$ by $f$. At every epoch the velocity potential changes by $c r_H$, and $G$ changes by **$f-c\mathcal J(y)$**. No approximation of the phase frequency enters this statement.

## 2. Control for general initial phase and velocity

Use the sufficient condition of [Attractor §1](Attractor.md), $0<|\Delta_o|$ and $|\Delta_i|\le|\Delta_o|$. Its two amplitudes satisfy $A_g=T_o\ne0,\ |B_d|=|0.4P_i-0.6V_i|\le6400|A_g|$. Write $p$ for the cold comparison potential, $w=1-p$ and

$$
 c=W_{ti}+B_d-0.4 A_g=W_{ti}-V_i+0.4(T_i-A_g).
$$

Here $c$ is a signed velocity coordinate. Substituting Attractor (4) into [the geodesic integral](../Structure/Velocity.md) gives

$$
 W_t=w A_g-h B_d+r_H c+E_W,
 \qquad |E_W|\le 8.5\times10^{-6}|A_g|+3\times10^{-9} r_H |B_d| .
 \tag{1}
$$

The decaying integral is exact because $(H(y)/H(z))h(z)=r_H(y)z/Y$, which integrates to $r_H(1-y/Y)$. The cold integral for $p$ with starting velocity $0.4$ gives $w$. The kernel ratio error is bounded by $\rho=3.6\times10^{-6}$, its cold integral by 1.23, and the potential remainder per growing amplitude by $e_P=3\times10^{-9}+11(4.4\times10^{-7})$. Thus $0.7\rho+1.23(1+\rho)e_P<8.5\times10^{-6}$.

For $|W_{ti}-V_i|\le|A_g|$, $|c|\le1.001|A_g|$ by the drift estimate. At $y\le3$, $r_H<5.1\times10^{-6}$ and $|W_t/A_g-w|<2.29\times10^{-5}$. Today $|P_o/A_g-p_o|<1.04\times10^{-6}$. With $w\ge0.4,\ p_o>0.30$ and $|H_c^2/H^2-1|\le\rho$, the same ratio as [Velocity §2](../Structure/Velocity.md) therefore gives

$$
 \left|\frac{-K W_t/\Delta_o}{D_c'}-1\right|<7\times10^{-5},
 \qquad D_c=p/(y p_o).
$$

This is a velocity statement at each epoch. No derivative of a density error bound was taken.

## 3. Where the excess comes from

For $1\le k_0\le30$ and **any** initial tracer velocity in the linear system we obtain

```math
 \boxed{\left|(G-M)(y)-(G-M)_i+c\,\mathcal J(y)\right|
 <0.00017|\Delta_o| .} \tag{2}
```

For the proof write $h_c=(y/Y)H_c(y)/H_c(Y)$ and set $`M_*=-L(pA_g+h_c B_d)/y`$. In the cold equations $`M_*'=-K_c(wA_g-h_c B_d)`$, $K_c=k^2/H_c^2$. Use the two positive bounds

```math
 \int K_c\,dN\le1.5 L,\qquad
 \int K_c h_c\,dN\le L/Y .
```

Indeed $K_c/L=(3/2)\Omega_m/y$, and $K_c h_c=-(L/Y)(H_c/H_{ci})'$. The relative error in $1/(j_e\mathcal D)$ is at most $\epsilon=4.3\times10^{-6}$. With $u=10^{-9}$ put $m(x)=(1+x)(1+\rho)(1+3u)-1$. The following estimates are in units of $L|A_g|$. Direct substitution of the potential and velocity remainders gives

* $`|M-M_*|`$ at either endpoint is bounded in these units by $(1+\epsilon)e_P+0.6\epsilon+m(\epsilon)6400/Y<1.3\times10^{-5}$.
* The integral of $|K(W_t-r_H c)-K_c(wA_g-h_c B_d)|$ is bounded by $1.5[(1+\rho)8.5\times10^{-6}+0.7\rho]+m(\rho)6400/Y<2.2\times10^{-5}$.

Finally $|T-A_g|<1.3\times10^{-5}|A_g|$ and $|\Delta_o|>0.29999L|A_g|$. Adding two endpoint errors, the integral and the $3T$ difference gives (2) using $L\ge2/(3C)$. [Rational checks](../../collection/Selection/slip.py) use the unrounded margins. The term proportional to $c$ was integrated exactly, so the bound is independent of its size.

Since $\mathcal J\le3(1+\rho)L/Y$ by $`H(z)^2\ge C(1-8E_*)z^3`$, an initially unbiased population with $|W_{ti}-V_i|\le|A_g|$ has $|G-M|<0.00112|\Delta_o|$. Compare this with the **fitted** $0.96429|\Delta_o|$. The late density curve by itself supplies no reason for such a large extra concentration.

## 4. Two signed preparations and a measurement

Take a baseline population with $G_i=M_i$ and $c=0$. Give one comparison population extra initial density $B F$, $F=\Delta_o$, $B=0.96429$. Give another zero extra initial density but change its velocity coordinate by $-BF/\mathcal J(1)$. The final excesses agree exactly. At intermediate times their extra contrasts are $BF$ and $B S(y) F$ respectively, where

```math
 I(y)=\int_y^Y\frac{z\,dz}{H(z)},\qquad S(y)=I(y)/I(1),\qquad
 S'=y^2/[H(y)I(1)].
```

The second transfer is independent of wavelength because the required starting velocity potential has been chosen proportional to $1/k_0^2$. This is an extra, scale-dependent preparation. The initial peculiar speed difference in spatial rms for a unit-rms harmonic is $|B F|Y/[k_0 I(1)]$, about $0.9273 |F|/k_0$ in light-speed units. In units of the growing potential coefficient the required velocity offset is about **1,607** in the cold reference. This comparison of coefficients is distinct from the physical speed. Keep amplitudes small enough for linear and nonrelativistic approximations to apply. The model does not explain production of such tracers at $Y=10600$.

For numerical predictions use the [cold reference](../Structure/Growth.md), $D$ normalized to one today and $v=D'$. In the linear local redshift approximation the two velocity-to-density ratios are

$$
 \beta_{\rm tag}=\frac v{D+B},\qquad
 \beta_{\rm motion}=\frac{v+B S'}{D+B S}.
$$

For a mixture with excesses $B_1,B_2$, each measured ratio obeys $B_1+(S-S'/\beta)B_2=v/\beta-D$. Two distinct values of the coefficient of $B_2$ determine both amplitudes. If they are close, the inversion amplifies errors. The [calculation](../../collection/Selection/slip.txt) illustrates the effect of using a different calibration. Matching $\beta$ at 0.38 instead of matching the final excess changes the pure-motion amplitude to 0.978026.

| Redshift | Inherited | Motion, equal excess today | Motion, same ratio at 0.38 |
|---:|---:|---:|---:|
| 0.38 | 0.323400 | 0.325853 | 0.323400 |
| 0.51 | 0.333249 | 0.336113 | 0.333510 |
| 0.61 | 0.337681 | 0.340859 | 0.338165 |
| 2 | 0.290882 | 0.297776 | 0.294941 |

The numbers describe transfer functions. The same linearly conserved population is an assumption at every epoch. Extrapolating to actual high-redshift galaxies would need formation and selection physics.

## 5. Would the survey distinguish them?

Apply the fixed predictions at 0.61 to the [windowed frequency-space comparison](Multipoles.md). Profile only the density amplitudes at each ratio, retaining coherence $r=1$. The baseline uses eight nodes between 0.02 and 0.10 in $h/{\rm Mpc}$. The [calculation](../../collection/Selection/contrast.py) gives squared residuals in the stated covariance metric.

| Region | Free coherent ratio | Inherited | Motion calibrated at 0.38 | Motion matched today | No excess |
|---|---:|---:|---:|---:|---:|
| North | 17.83 | 25.35 | 25.46 | 26.14 | 420.53 |
| South | 18.05 | 18.86 | 18.89 | 19.02 | 138.28 |

The northern fixed-ratio fit loses 7.52 relative to the refitted one. Stopping at 0.08 reduces that difference to 1.23. Shifting the residual shot term by ±20% changes it substantially. The original calibration was sensitive to close pairs and used overlapping data. There is tension in part of the comparison and little separation between the two proposed histories.

For another check take the fitted inherited mean as noiseless input and refit its eight amplitudes at the motion ratio calibrated at 0.38. The covariance distances, **before squaring**, are 0.0216 north and 0.0125 south. Thus the shapes are far closer to one another than the measurement errors in this model. More accurate observations over a longer baseline and an independently calibrated tracer population are necessary. The [output](../../collection/Selection/contrast.txt) includes altered scales, noise and geometric stretch.
