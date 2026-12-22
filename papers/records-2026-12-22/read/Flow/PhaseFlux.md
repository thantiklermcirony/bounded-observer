[All studies](../../ORDER.md) · [Original source](../../collection/Flow/PhaseFlux.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A bounded phase can produce large resolved counterflows

[Guide](README.md) · [One-lobe obstruction](Counterflow.md) · [Checks](../../collection/Flow/flux.py) · [Output](../../collection/Flow/flux.txt)

**The one-lobe bound does not survive projection to a finite set of measured wavelengths.** Inside a single potential well the phase can reverse repeatedly while its normal derivative also reverses. Their product carries momentum in the same direction on both sides of each zero. The accumulated momentum potential counts the turns.

For the parameters below, every prescribed scalar velocity field through degree 15810 of peak speed at most $10^{-5}$ can be matched **exactly in all those modes** by a periodic scalar on an initial slice. The total flux of all species vanishes everywhere. The fractional variation from the reference material energy is below $6.6\times10^{-10}$ even before smoothing. The corresponding result through degree 94867 at peak speed $10^{-4}$ has energy error below $6.3\times10^{-8}$.

Here velocity means the spatial momentum one-form divided by the reference cold density, projected in the round marker coordinates. This is the instantaneous source in the momentum constraint. Whether it subsequently acts like cold matter with that velocity is a different question.

## 1. An exact momentum potential

Keep [Counterflow's units](Counterflow.md) and write $h_0=a^2\gamma$, $h=\psi^4h_0$, $m=10^{11}$. Denote the normal derivative of the phase by $z$. Prescribe uniform oscillator energy, excluding spatial gradients,

$$
 J=3M_c,\qquad x=\sqrt J/m<1,\qquad
 \alpha=\arcsin(x\sin\theta),\qquad z=\sqrt J\cos\theta .
$$

The angle $\theta$ is a smooth real field and can extend over many periods, while $|\alpha|\le\arcsin x$ and $z^2+m^2\sin^2\alpha=J$ exactly. Set

```math
 B(t)=\sqrt{1-x^2\sin^2 t},\qquad
 W(t)=2\cos^2 t/B(t),\qquad Q(t)=\int_0^t W(s)\,ds .
```

The scalar flux one-form and normal energy satisfy

```math
 \boxed{\displaystyle
 \frac{\mathbf j_\alpha^{\flat_h}}{M_c}
 =-\frac{2z}{3M_c}\,d\alpha=-\frac1m dQ(\theta),\qquad
 \frac{E_\alpha}{M_c}=1+
 \frac{\cos^2\theta}{m^2 B(\theta)^2}|d\theta|_h^2 .}
 \tag{1}
```

This identity also gives a restriction. At exactly uniform oscillator energy in one well, $(m\sin\alpha,z)/\sqrt J$ takes values on the unit circle and admits a smooth angle lift on the simply connected three-sphere. Its normalized flux is exact, so even mixing arbitrary harmonics cannot produce a divergence-free component in the round projection. Spatially varying oscillator energy would change this argument.

Write $Q(t)=At+R(t)$ where $A$ here denotes the period mean of $W$ and $R$ is periodic. For $d=(1-x^2)^{-1/2}-1$,

```math
 1\le A\le1+d,\qquad \|R\|_\infty\le\tfrac12+\pi d .
```

Indeed the uncorrected integrand $2\cos^2 t$ has primitive $t+\sin(2t)/2$. The nonnegative extra integrand has integral at most $\pi d$ in a period, as does its mean. Take $d<10^{-12}$, verified in [the numerical instance](../../collection/Flow/flux.py).

For any smooth potential $U$ put $\theta=-mU/A$. Then the instantaneous flux potential is

$$
 -Q(\theta)/m=U-R(-mU/A)/m .
 \tag{2}
$$

The potential error is less than $0.501/m$ uniformly, even though its derivative can be large locally. We can remove the error exactly at any prescribed finite resolution.

## 2. Matching every resolved mode at once

Let $\Pi_N$ project onto scalar harmonics of degrees $0$ through $N$ in normalized round volume $d\mu$. Write $k_N=\sqrt{N(N+2)}/a$. Let $`U_*`$ be real with $`\Pi_N U_*=U_*`$ and $`\|dU_*\|_{\infty,h_0}\le\epsilon`$. We construct $U$ through degree $3N$ such that

```math
 \Pi_N[-Q(-mU/A)/m]=U_*,\qquad
 \|dU\|_{\infty,h_0}\le
 G=\epsilon+8.49(0.501) k_N/m .
 \tag{3}
```

Differentiating the projected potential gives precisely the projection of the flux onto the gradients of these harmonics by integration by parts. The frequency bound $3N$ applies to $U$, while $\alpha,z$ can contain much higher frequencies.

For the proof, let $D_N(x,y)$ be the real orthogonal projector kernel and $s_N=\sum_{j=0}^N(j+1)^2$. Define a smoothing operator

```math
 Tf(x)=\frac1{s_N}\int D_N(x,y)D_{2N}(x,y) f(y)\,d\mu(y).
```

The restrictions of degree-at-most-$`N`$ polynomials to the sphere are spanned by harmonics through degree $N$ by the decomposition into harmonic polynomials and traces. Hence $D_N(x,\cdot) f$ has degree at most $2N$ for $f$ through degree $N$. Reproduction by $D_{2N}$ and the constant diagonal $D_N(x,x)=s_N$ give $Tf=f$ in this case. The kernel is symmetric, so $\Pi_N T=\Pi_N$. The range lies in degrees through $3N$.

At fixed $x$ the squared integral of $D_N(x,\cdot)$ is $s_N$. For its $x$ gradient the corresponding value is at most $k_N^2s_N$ by homogeneity and integration of each eigenfunction's squared derivative. Thus by Cauchy–Schwarz and $s_{2N}/s_N<8$,

```math
 \|Tf\|_\infty\le\sqrt8\,\|f\|_\infty,\qquad
 \|dTf\|_{\infty,h_0}\le\sqrt8(k_N+k_{2N})\|f\|_\infty
 \le8.49 k_N\|f\|_\infty .
```

Apply the finite-dimensional Brouwer fixed point theorem to

```math
 U\longmapsto U_*+T\left[R(-mU/A)/m\right]
```

on the closed sup-norm ball of radius $\sqrt8(0.501)/m$ around $`U_*`$ in degrees through $3N$. The map is continuous and preserves the ball. At a fixed point the two estimates and $\Pi_N T=\Pi_N$ give (3). This is an existence proof. No uniqueness or fast iteration is needed.

## 3. Completing the gravity constraints with small density variation

Use the constant expansion, resting markers and volume normalization of [Counterflow §§1–3](Counterflow.md). The relative oscillator energy is fixed at one per physical volume, so a phase label in the notation of that note would have $L_c=\psi^6$. There is no conserved cold particle number for this scalar. Keep the plasma and free radiation labels $L_p=L_n=1$ exactly. The construction uses a boosted thermal distribution for the free species on the initial slice.

In addition to the prescribed scalar flux through degree $N$, choose a smooth plasma momentum one-form $`W_p\,u_p`$ with $`|u_p|_{h_0}\le\epsilon`$. Here $W_p=M_p+4R_p/3$, $W_n=4R_n/3$. Give the free radiation precisely the negative sum of both momentum one-forms. All three forms are independent of $\psi$, and their physical norms scale as $\psi^{-2}$. Equation (1) gives the following bounds in the round metric,

```math
 |\mathbf j_\alpha^{\flat_h}|_{h_0}\le 2.001 M_c G,\qquad
 |\mathbf j_p^{\flat_h}|_{h_0}\le P_p=W_p\epsilon,\qquad
 |\mathbf j_n^{\flat_h}|_{h_0}\le P_n=P_p+2.001M_c G .
```

The actual particle velocities follow from the flux inversions in Counterflow. Through degree $N$ the three momentum forms agree exactly with the desired compensated sources when $u_p$ also lies in that band. The fine structure in the compensating radiation is additional input.

Let $D_0=M_c+M_p+R_p+R_n$. In both numerical cases take a bound $\delta$ larger than

$$
 \frac{1.001}{D_0}
 \left(M_c G^2+\frac{P_p^2}{2W_p}+\frac{P_n^2}{2W_n}\right).
 \tag{4}
$$

Set $r=\delta/4<10^{-8}$. On $|\psi-1|\le r$, the sum $E$ of these three normal energies satisfies

$$
 E_{\rm rest}(\psi)\le E\le E_{\rm rest}(\psi)+\delta D_0,
 \qquad E_{\rm rest}(\psi)=M_c+M_p\psi^{-6}+(R_p+R_n)\psi^{-8}.
 \tag{5}
$$

To verify the bound, let $s$ denote one fluid's physical flux magnitude, $v$ its speed and $g=\psi^{-6}$. Differentiate (1) of Counterflow at fixed $g$ or fixed $s$ to get

$$
 \partial_s E_i=v,\qquad
 \partial_g E_i=M_i/\Gamma_i+
       4R_i g^{1/3}/(3\Gamma_i^{4/3}).
$$

Consequently $v\le s/(M_i g+4R_i g^{4/3}/3)$ and the increase over rest is at most $s^2/[2(M_i g+4R_i g^{4/3}/3)]$. Together with (1) these imply (5), since the prefactors from $\psi$ and $1/B^2$ are covered by 1.001.

For clarity [the checks](../../collection/Flow/flux.py) use $y=10600$, $a^{-2}=10^{-7}y^2$, $M_p=C_b y^3$, $M_c=(C-C_b)y^3$, $R_p=R_\gamma y^4$, $R_n=R_\nu y^4$ and the [transfer calibration](../../collection/Departure/evolve.py), rounding $(4/11)^{4/3}$ down to 0.259551220183. They verify the following margins by rational inequalities on the wider interval $|\psi-1|\le10^{-8}$,

$$
 v_p,v_n<0.0003,\qquad 4D_0<-E_{\rm rest}'<8D_0,\qquad
 -\partial_\psi E>4D_0.
$$

For the last inequality, the decreasing flux magnitudes give a nonnegative contribution to $-\partial_\psi E$. The $g$ derivatives contribute at least $(1-0.0003^2)(-E_{\rm rest}')$. The gradient energy in (1) decreases as $\psi^{-4}$.

Write $D=H_L^2-\Lambda/3$. For each $D_0\le D\le D_0(1+\delta)$ the constants $1-r,1+r$ bracket the roots of $D=E$ by (5) and the derivative bounds. Moreover $\psi^5(D-E)$ is increasing between them since $|D-E|\le4\delta D_0$ there. Thus

$$
 -4a^{-2}\Delta_\gamma\psi+3\psi^5(D-E)=0
$$

has a smooth solution in the bracket by the monotone iteration of Counterflow §3. Within the bracket the solution is unique and strictly decreases with $D$. At the lower end of the $D$ interval the constant 1 is a subsolution, and at the upper end it is a supersolution. Continuity therefore gives a solution with $\langle\psi^6\rangle=1$. Compensation solves the momentum constraint identically. In summary,

$$
 |\psi-1|\le\delta/4,\qquad |E/D_0-1|\le3\delta,\qquad
 0\le D/D_0-1\le\delta .
$$

These estimates control the normal energies even at unresolved wavelengths. The exact projection in (3) uses the marker metric $h_0$. A physical orthonormal measurement of the vector components has the additional factor $\psi^{-2}$. The change in volume weighting is $\psi^6$.

| Maximum degree | $k_N/y$ | Target speed bound | $\delta$ | Bound on $\lvert E/D_0-1\rvert$ |
|---:|---:|---:|---:|---:|
| 15810 | 4.99988 | $10^{-5}$ | $2.2\times10^{-10}$ | $6.6\times10^{-10}$ |
| 94867 | 29.99990 | $10^{-4}$ | $2.1\times10^{-8}$ | $6.3\times10^{-8}$ |

## 4. One explicit wave and the remaining physical question

Take polar angle $\chi$, $n=N=15810$, $\epsilon=10^{-5}$ and $`U_*=-a\epsilon\cos(n\chi)/n`$. The resolved radial component is $\epsilon\sin(n\chi)$. Use $\theta=X\cos(n\chi)$. To match the flux, choose the unique positive $X$ satisfying

```math
 \frac2\pi\int_0^\pi Q(X\cos t)\cos t\,dt=\frac{ma\epsilon}{n}.
```

The left side increases strictly since $Q$ does, and is unbounded by the drift term of $Q$. Only odd cosine multiples of $n$ occur by symmetry. On the three-sphere $2\cos(j\chi)$ is the difference of the zonal harmonics $\sin((j+1)\chi)/\sin\chi$ and $\sin((j-1)\chi)/\sin\chi$. For $j\ge3n$ both degrees exceed $n$. Thus the one coefficient matches every requested mode.

The [rational bracket](../../collection/Flow/flux.txt) gives **$`18.941818533<X<18.941818535`$**. To check it, replace $Q(t)$ by $t+\sin(2t)/2$. Expanding the sine and integrating even cosine powers gives $X+\sum_{r\ge0}(-1)^r X^{2r+1}/(r!(r+1)!)$. The omitted correction to the coefficient is between zero and $2dX$ by the integrand bound in §1. The script bounds the alternating tail and verifies signs at both endpoints. This explicit choice has $`\|d\theta\|_{\infty,h_0}/m<1.004\epsilon`$ and hence also fits §3.

Within each positive resolved lobe the exact flux has **12 interior zeros** where $z=0$. Its direction on either side is unchanged. The obstruction in [Counterflow §6](Counterflow.md) requires strict positivity on the full open lobe, which fails here. This is a finite example in a single well.

The construction has a physical cost that the normal energy alone misses. At a phase turn the local scalar pressure can be close to minus its density, and at a zero crossing it can be close to plus its density. Large differences of oscillator angle are compatible with tiny density differences. A linear perturbation around a single homogeneous oscillator generally does not cover this preparation. A transfer prediction would require controlling the time evolution of the resulting stresses, the fine radiation multipoles and the gravitational response. The theorem rules out using the one-lobe bound alone to reject a measured coarse momentum. It does not derive primordial counterflows or establish their subsequent cold evolution.

Run `python flux.py` with assertions enabled. No external data or numerical field solver is needed.
