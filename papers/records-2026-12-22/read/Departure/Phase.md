[All studies](../../ORDER.md) · [Original source](../../collection/Departure/Phase.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When does the oscillating phase follow cold matter in a radiation bath?

[Chapter guide](README.md) · [Initial constraints](../Imprint/Seed.md) · [Stress and marker subtraction](../Imprint/Angular.md) · [Rational checks](../../collection/Departure/phase.py) · [Output](../../collection/Departure/phase.txt)

**A conditional error bound for the material response.** Follow the actual gravitational potentials of the radiation, baryon and phase system. Give pressureless test matter those same potentials and match its initial density and bulk motion as specified below. From $1+z=10600$ to today, every harmonic with present wavenumber at most 30 inverse rulers has a calibrated phase contrast within **0.0011 times the driving amplitude** of that cold response. The error in a dimensionless phase delay is below **$7\times10^{-8}(1+z)/10600$ times the same amplitude**. These are absolute errors. Neither estimate divides by a signal that might cross zero.

The result allows distinct time-dependent metric potentials, nonzero shear stress and momentum exchange between the other species. It uses the gravitational momentum equation to cancel terms that would otherwise spoil the approximation. It bounds the residual when cold matter is substituted into a given solution. To bound the difference between two fully coupled universe histories one must still propagate that residual through their gravitational and radiative feedback.

## 1. Clocks, matter and the input size

Use $N=\log(Y/y)$, $Y=10600$, $y=1+z$, $t=y/Y=e^{-N}$. A prime denotes $d/dN$ and a dot proper-time differentiation. The variable $t$ is a scale ratio. Take [Bath's coefficients](../Imprint/Bath.md)

```math
 A=0.00080594,\quad 0.00033\le C\le0.00035,\quad
 0\le C_b<C,\quad 0\le R_0\le1.3\cdot10^{-7},\quad m=10^{11}.
```

The homogeneous baryon pressure is neglected and all radiation redshifts as $y^4$. Let $M_\alpha=C-C_b$, $s=m\sin\alpha$, $\omega=m\cos\alpha$, $v=\dot\alpha$, $J=v^2+s^2$. The background equations are

$$
 H^2=A+J/3+C_b y^3+R_0 y^4,\quad
 \dot v=-3Hv-s\omega,\quad
 \dot H=-v^2-\tfrac32 C_b y^3-2R_0 y^4 .
$$

Set $\alpha=0$ and $v=\sqrt{3M_\alpha y^3}$ at the initial slice for the material preparation below. Alternatively the background estimate works when this calibration is made today. Those are distinct initial-value problems.

Take one real harmonic of degree $n\ge2$, $\ell=n(n+2)$, $b^2=10^{-7}\ell$, $`0<b\le30`$, $k=by$. Use the adjusted variables of [Angular §1](../Imprint/Angular.md), writing $r$ for the marker wave, $\tau=3\dot r/k^2$,

```math
 P=\Psi-r+H\tau,\qquad F=\Phi-\dot\tau,\qquad
 q=\delta\alpha-v\tau,\qquad p=\delta v_{\rm normal}-\dot v\,\tau .
```

Here $\delta v_{\rm normal}=\dot{\delta\alpha}-v\Phi$ in longitudinal coordinates. In particular the driver is $F$, even when $P-F$ is nonzero. Let $\mathcal U=\widehat U_{\rm other}/H$ be the adjusted momentum potential of the baryons and radiation combined, in Angular's stress units. Define

$$
 B_e=\frac{3C_b y^3/2+2R_0 y^4}{H^2},\quad B=-\dot H/H^2,\quad
 R=J/H^2,\quad K=k^2/H^2,\quad\eta=H/\omega,\quad
 f=v^2/J,\quad g=vs/J,\quad D=1+3g\eta.
$$

Thus $B=B_e+Rf$. The quantities compared to cold matter are

$$
 \Delta=\frac{2(vp-\dot v q)}{J},\qquad L=\Delta/D,\qquad
 V=\frac{H(vq-sp/\omega)}{JD}.
$$

$\Delta$ is the calibrated comoving density contrast. The time subtraction cancels from its numerator. $V$ is a regular, marker-adjusted phase delay in Hubble units. The inverse formulas $q=vV/H+sL/(2\omega)$ and $p=vL/2+\dot vV/H$ require no division by $v$. In particular $V$ is **not** an assertion that a uniform-phase rest frame exists at every turn.

The driving amplitude $\mathcal M$ bounds $|\Delta_i|,|V_i|$ and, throughout the interval,

$$
 |P|,\quad |F|,\quad |\mathcal U|,\quad |\mathcal U'|/6 .
$$

All terms refer to the same normalization of the harmonic. A sufficient replacement for the derivative condition is $`|\widehat{\delta p}_{\rm other}/H^2-K\Pi_{\rm other}/3|\le\mathcal M`$. Indeed total momentum conservation outside the phase gives

```math
 \mathcal U'=(B-3)\mathcal U+B_e F+
 \widehat{\delta p}_{\rm other}/H^2-K\Pi_{\rm other}/3 .
```

Here $\Pi_{\rm other}$ includes the curved-space stress factor of Angular. Internal collision forces cancel in this sum.

One can even omit the external velocity history. Write $`\|X\|_\infty`$ for the supremum of $|X|$ over time. A sufficient choice is

```math
 \mathcal M=1.000006\max\!\left\{
 |\Delta_i|,|V_i|,|\mathcal U_i|,\|P\|_\infty,
 2\|F\|_\infty+
 \left\|\widehat{\delta p}_{\rm other}/H^2-K(P-F)/3\right\|_\infty
 \right\}.
```

Indeed $\Pi_{\rm other}=P-F$ since the phase has no linear shear stress. The momentum propagator from $u$ to $N$ is $e^{-3(N-u)}H(u)/H(N)$. By the energy bound (4) and monotonicity of $(A+Cy^3+R_0y^4)/y^4$ in $N$, this is at most $1.000006e^{-(N-u)}$. Integration then gives $|\mathcal U|\le\mathcal M$ and the derivative condition follows. For massless radiation plus pressureless baryons the only pressure needed here is one third the adjusted radiation density perturbation.

The amplitude is a functional of the coupled history. A value estimated on a cold run alone cannot certify the value on the exact run.

## 2. Matching the initial surface

For [Seed](../Imprint/Seed.md), let $l$ be the coefficient of the initial perturbation in the material loading per marker cell. The expansion is spatially constant, the extrinsic curvature has no shear, the marker displacement and its normal velocity vanish, the species are at rest and the initial radiation is isotropic. In longitudinal gauge define

$$
 J_i^{\rm mat}=3CY+4R_0Y^2,\qquad
 d_i=\frac{2b^2}{2b^2+3J_i^{\rm mat}}l .
$$

Seed's constraint and the zero crossing of the background phase give

$$
 q_i=0,\quad p_i=v_i d_i/2,\quad
 L_i=\Delta_i=d_i,\quad V_i=0,\qquad
 P_i=F_i=-\frac{J_i^{\rm mat} l}{2b^2+3J_i^{\rm mat}},\qquad P_i'+F_i=0 .
$$

In particular $\Delta_i/3-P_i=l/3$. At the angular calibration of [Plasma](../Imprint/Plasma.md), $b\simeq5$ gives $\Delta_i=0.22786$ and $P_i=-0.25738$ per unit $l$. The [seed function](../../collection/Departure/evolve.py) uses $l=3$ per unit initial curvature. The conditions describe a slice prepared at rest, distinct from taking a pre-existing adiabatic growing solution at that same time. The theorem also allows other phase data and does not require $V_i=0$.

## 3. Exact reduction with gravitational feedback in the driving term

Assume minimal coupling and no direct exchange between the phase and the added species. In the adjusted variables the phase equations and the metric momentum equation read

$$
 \dot q=p+vF,\qquad
 \dot p=-3Hp-(k^2+\omega^2-s^2)q+3v\dot P-s\omega F,
$$
$$
 P'+F=\mathcal U+v q/H
      =\mathcal U+RfV+Rg\eta L/2 .
 \tag{1}
$$

In transforming the phase equation the spatial shift from $r$ cancels since $k^2\tau=3\dot r$. No perfect-fluid closure of the radiation was used. Define $A_0=3\mathcal U-3B_e V$ and $\mathcal A=A_0-KV$. Direct differentiation gives

```math
 \begin{aligned}
 L'&=\frac{2f}{D}\mathcal A+\frac{g\eta}{D}(3Rf-K-3Rg\eta)L,\\
 V'&=F-BV+E_v,\qquad
 E_v=-\frac{g\eta}{D}\mathcal A+
 \frac{\eta^2(1-f)}{2D}(K-R-3Rf)L .
 \end{aligned} \tag{2}
```

For example $\dot{(vp-\dot v q)}=-3H(vp-\dot v q)-(k^2-3\dot H)vq+3v^2(\dot P+HF)$. Also $D'=3(2f-1)D+3g\eta(-B+Rg\eta)$. These identities yield the first row. The term $3RfV$ from (1) cancels its counterpart in $3BV$. Retaining the oscillations of $\dot H$ while prescribing unrelated smooth potentials would generally lose this cancellation.

Compare to freely falling cold test matter in the same expansion and adjusted potentials,

$$
 V_c'=F-BV_c,\qquad \delta_c'=3P'-K V_c,\qquad
 \Delta_c=\delta_c+3V_c .
$$

Match $V_c,\Delta_c$ initially to $V,\Delta$. The promised estimates are

```math
 \boxed{
 |V-V_c|<7\cdot10^{-8}t\,\mathcal M,\quad
 |\Delta-\Delta_c|<0.0011\mathcal M,\quad
 |\Delta-\Delta_c|<0.00046\mathcal M\ \ (y\le3).
 } \tag{3}
```

For the identically zero input read the bounds as equalities at zero. The adjusted raw fractional energy is $L-6fV$, whereas the cold fractional density is $\Delta_c-3V_c$. Their instantaneous difference can contain a term of order $V$ even for arbitrarily high mass. The choice of reading matters.


## 4. Background and elementary bounds

Write $E=6\cdot10^{-7}$, $`D_*=1-3E/2`$, $j=J/(3M_\alpha y^3)$. On the entire interval,

```math
 |j-1|<5\cdot10^{-6},\quad
 \eta\le E t^{3/2},\quad D\ge D_*,
 \qquad K\le260/t,\quad
 K\eta\le5.3\cdot10^{-5}\sqrt t,\quad K\eta^2\le1.02\cdot10^{-11}t^2 .
 \tag{4}
```

For the proof, provisionally take $j\le2$. Then $H^2\le(A+2C+R_0Y)y^3$, $J\le3H^2$, so the phase remains in its initial well with $\omega>0.9999m$, and $\eta$ satisfies (4). As in [Bath §2](../Imprint/Bath.md) the corrected energy $\mathcal E=J/2+3H\alpha v/2$ satisfies

$$
 |2\mathcal E/J-1|\le2.36H/m,\qquad
 |(\log(\mathcal E/y^3))'|\le8H/m .
$$

These use only the phase law, small $H/m$ and $0\le B\le3$. The correction vanishes at the calibrated end. Integrating in either direction with $`\int H/m\,dN\le2E/3`$ gives the first estimate of (4), closing the provisional bound. The remaining estimates follow from $H^2\ge0.00033(1-5\cdot10^{-6})y^3$ and $\omega>0.9999m$.

For $0\le u\le N$, put $t_u=e^{-u}$. The same bounds, retaining the radiation term on both slices and using $y\ge1$, yield

```math
 W(N,u)=\frac{H(N)}{H(u)}
 \le\min\{1,1.87(t/t_u)^{3/2}\},
 \qquad K(u)\le 1.87^2(t/t_u)K(N).
 \tag{5}
```

Indeed $H^2/y^3$ lies between $C(1-5\cdot10^{-6})+R_0 y$ and $A+C(1+5\cdot10^{-6})+R_0 y$. Also

$$
 f'=-2gD/\eta,\qquad g'=(2f-1)D/\eta,\qquad
 \eta'/\eta=-B+Rg\eta,\qquad K'/K=2B-2 .
$$

Use $R\le3,\ B_e\le2,\ |R'/R|=|2B-6f|\le6,\ |B_e'|\le8,\ |D'/D|<3.001$. The two terms in $B_e$ have logarithmic slopes $2B-3$ and $2B-4$ when nonzero.

By linearity normalize $\mathcal M=1$. The dust velocity is the initial value times $W(N,0)$ plus the integral of $WF$. Thus $|V_c|\le1+2(1.87)/3<2.25$. Using $`\int_0^N K(u)\,du\le1.87^2 K(N)`$ in the dust density gives $|\Delta_c|\le17+8K$.

Take $|V|\le2.3$, $|L|\le18+8K\le2100/t$ provisionally. These hold strictly at the start. Substitution into (2) gives

$$
 |A_0|\le17,\quad |\mathcal A|\le620/t,\quad
 |E_v|\le0.0002,\quad |V'|\le8,\quad |L'|\le1300/t .
$$

Hence $|A_0'|\le122$, $|\mathcal A'|\le4700/t$. No derivative of $F$ was needed.

## 5. Keeping the cancellations over many turns

Let $\delta V=V-V_c$ and $\lambda=\eta^2/(2D^2)$. Then

```math
 \delta V(N)=\int_0^N W(N,u)E_v(u)\,du,\qquad
 -g\eta/D=\lambda f',\quad
 \lambda\le1.81\cdot10^{-13}t^3,\quad |\lambda'|\le12.1\lambda .
```

Integrate $W\lambda f'\mathcal A$ by parts. Since $\partial_u W=B(u)W$, the two end terms together cost at most $1.81\cdot10^{-13}\cdot620(1+1.87)t$. The remaining integrand including the second term of $E_v$ is bounded by

```math
 Wt_u\left[
 1.81\cdot10^{-13}(15.1\cdot620+4700)+
 (1.02\cdot10^{-11}+12E^2)\frac{2100}{2D_*}
 \right].
```

Equation (5) gives $`\int_0^N Wt_u\,du\le3.74t`$. This proves the velocity bound.

For density the exact difference is

$$
 (L-\Delta_c)'=(2f/D-1)\mathcal A-(K+3B)\delta V
 +\frac{g\eta}{D}\left[\tfrac32 R(2f-1)-K-\tfrac{15}2 Rg\eta\right]L .
 \tag{6}
$$

The initial mismatch $|(1/D_i-1)\Delta_i|$ is below $9.1\cdot10^{-7}$ and vanishes for §2. The second term integrates in absolute value to at most $10(260+9)7\cdot10^{-8}$ since $\log Y<10$.

The absolute value of the **signed integral** of the last term in (6) is below $2\cdot10^{-7}$. For the first two pieces of its bracket substitute $g\eta/D=-\lambda f'$ and integrate by parts with primitives $f^2-f$ and $f$. Use $|f^2-f|\le1/4$, $K\lambda\le5.2\cdot10^{-12}t^2$, $|(K\lambda)'|\le8.1K\lambda$, $|(R\lambda)'|\le18.1R\lambda$. The $g^2$ piece can be bounded absolutely. The three costs in order are at most

```math
 \begin{aligned}
 &\frac{4.5}{4}\,1.81\cdot10^{-13}
 \left(2\cdot2100+\frac{18.1\cdot2100+1300}{2}\right),\\
 &5.2\cdot10^{-12}(2\cdot2100+8.1\cdot2100+1300),\\
 &\frac{22.5\,E^2\cdot2100}{8D_*}.
 \end{aligned}
```

For the remaining integral set

```math
 Q=\frac{g\eta}{D^2},\qquad
 A_*=\eta'/\eta-2D'/D+3D,\qquad
 2f/D-1=Q'-Q A_*.
```

Thus $|Q|\le0.501\eta$, $`|A_*|\le12.1`$. Integration by parts against $A_0$ costs at most

$$
 0.501 E\left[2\cdot17+\tfrac23(122+12.1\cdot17)\right]<0.000077 .
$$

Against $-KV$, combine the derivatives of $K,V$ with $`A_*`$ before taking absolute values. The terms in $B$ cancel outside a factor proportional to $\eta$. The result is

```math
 -\left[QKV\right]_0^N+
 \int_0^N QK\left[(7-12f+\rho)V+F+E_v\right]du,\qquad
 \rho=9g\eta+Rg\eta-\frac{6g\eta(-B+Rg\eta)}D .
```

The endpoints cost below 0.000123. The $F,E_v,\rho V$ terms together cost below 0.000054 since $|\rho|\le15.1\eta$ and $`\int_0^N\sqrt{t_u}\,du\le2`$. Finally $QK=-K\eta^2 f'/(2D^3)$. The coefficient of $-f'$ is at most $5.2\cdot10^{-12}t^2$ with absolute logarithmic derivative below 11.1. Integrating with the primitive $7f-6f^2$, bounded by 2.05 in absolute value, gives a cost below $3\cdot10^{-10}$.

Adding the unrounded bounds gives $|L-\Delta_c|<0.00045$. Both provisional bounds on $V,L$ now hold with strict room to spare, extending the proof by continuity. Finally

$$
 |\Delta-L|\le1.5(18E+8\cdot5.3\cdot10^{-5})\sqrt t .
$$

With the unrounded sum this gives (3), including the sharper late bound since $\sqrt{3/Y}<0.017$.

## 6. The smooth expansion and the gravitational residual

Two further comparisons help connect (3) to the [coupled calculation](../../collection/Departure/evolve.py). All bounds below are per unit $\mathcal M$ unless indicated otherwise.

### A smooth expansion with given potentials

Use $`H_*^2=A+Cy^3+R_0y^4`$, and cold matter $`V_*,\Delta_*`$ matched to the same initial dimensionless data. In the code's conventions the adjusted cold velocity variable is $`v_c=b y V_*/H_*`$ and its density variable is $`\Delta_*-3V_*`$. Give this cold equation the same $P,F$ as functions of $N$. Equation (4) yields

```math
 |H/H_*-1|<2.51\cdot10^{-6},\quad
 |W_*/W-1|<5.1\cdot10^{-6},\quad
 |K_*/K-1|\le5\cdot10^{-6}.
```

Here $`W_*,K_*`$ use $`H_*`$. The velocity integral gives $`|V_*-V_c|<1.15\cdot10^{-5}`$ and $`|V_*|\le2.25`$. In the density integral use $`|K_*V_*-KV_c|\le K(|V_*-V_c|+5\cdot10^{-6}|V_*|)`$. Consequently

```math
 |V-V_*|<1.16\cdot10^{-5},\qquad
 |\Delta_*-\Delta_c|<3(1.15\cdot10^{-5})+8\cdot10^{-5}K .
```

For $2.5\le b\le30$ and $y\le3$, $K>3300$, so $`|\Delta-\Delta_*|/K<8.1\cdot10^{-5}`$. This normalization is useful for a gravitational source. It need not be a small fraction of $`\Delta_*`$.

If a second calculation changes the potentials as well, let $d_F,d_P$ bound the absolute changes over the interval, in the same units as the other inputs. With common initial potentials and the same initial dimensionless matter data the additional costs are at most

```math
 1.25d_F \quad\text{for }V_*,
 \qquad 3d_P+(3.75+4.38K_*)d_F \quad\text{for }\Delta_* .
```

This follows from (5) applied to the smooth expansion. Finding $d_P,d_F$ is a separate stability problem.

### What must be controlled in the field equations?

Keep the exact expansion, the other species and the potentials fixed. In units of $H^2$ the contribution of the phase to the comoving density constraint is $R\Delta/2$. Replacing this by the cold source with background density $3M_\alpha y^3/2$ gives the scaled residual

$$
 \frac{R}{2(1+K)}|\Delta-\Delta_c/j|
 <0.0018 .
$$

For $2.5\le b\le30$ and $y\le3$ the right hand side can be reduced to 0.000061 by (3), (4) and $|\Delta_c|\le17+8K$. Scaling by $1+K$ keeps the estimate finite for long waves. Direct inversion of the density constraint uses $K$, which can be very small there.

The momentum residual on the right of (1) is

$$
 \mathcal R_v=\frac R2\left[
 (2f-1)V+(V-V_c)+(1-1/j)V_c+g\eta L
 \right].
$$

At any time $`\left|\int_0^N\mathcal R_v\,du\right|<0.00019`$. To see this, use

$$
 2f-1=(g\eta/D)'-(g\eta/D)(\eta'/\eta-D'/D),\qquad
 g\eta=-\eta^2 f'/(2D).
$$

Integration by parts on the first and last terms of $\mathcal R_v$ costs below $1.4\cdot10^{-5}$ and $6\cdot10^{-9}$ respectively. For the first use $|R'/R|+|\eta'/\eta|+|D'/D|<12.01$ and $|V'|\le8$. For the last the coefficient $R\eta^2/(4D)$ is at most $`3E^2t^3/(4D_*)`$ with absolute logarithmic derivative below 15.1. Bound the other terms absolutely using (3) and (4).

The signed integral controls the direct accumulated forcing of $P$ in the momentum equation. The instantaneous momentum residual can still be large. A change to $P$ can drive another change to the radiation and its shear, which feeds back into $F$. The estimates have not bounded that loop. They apply from $Y=10600$, and cannot justify a pressureless continuation to arbitrarily early times in the [early preparation limit](Memory.md).

## 7. Replay

Run `python phase.py` here with assertions enabled. The script checks the numerical margins using rational arithmetic, clears denominators and verifies both evolution equations as exact polynomial identities, tests the quotients separately at seven rational states including both signs of a phase turn, and prints the constraint data for four allowed modes. For the polynomial check the common denominator of $L,V$ is $d=\omega J+3vsH$. The two rows of (2) are multiplied by $H^2\omega d^2$ and $2H^2\omega d^2$ respectively. Independent monomial coefficients of each difference vanish. The script does not integrate individual turns or fit sky data.
