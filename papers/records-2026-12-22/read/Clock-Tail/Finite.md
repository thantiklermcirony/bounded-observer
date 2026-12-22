[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/Finite.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A finite expansion range for the two designs

[Guide](README.md) · [Rational calculation](../../collection/Clock-Tail/finite.py) · [Output](../../collection/Clock-Tail/finite.txt) · [Nonlinear comparison](Curvature.md) · [Flat charge test](../Autonomous-Reader/Price.md) · [Background propagation](../Autonomous-Reader/Gravity.md)

Use two unit-slope massless clocks $T,S$ and three unit rods. Only $T$ operates the two-window switch. Keep the original **flat** positive-square designs, including the mass-dependent coupling, gain $216\pi$ and radius-$`1/4`$ normalized central weight $h$. Write $C$ for the average of $T-S$ at material time three, and $M_1$ for the first probe. Use the constant plateau input of amplitude $x$.

**For every $`0<H\le1/7500`$**, the leading small-signal response obeys

```math
\mathcal R_H=\lim_{x\to0}\frac{-40\pi C}{H^2 M_1^2},\qquad
\begin{aligned}
m=1/2 &\ \Longrightarrow\ \mathcal R_H>0.00466,\\
m=2/3 &\ \Longrightarrow\ \mathcal R_H<0.00458 .
\end{aligned}
```

Thus the same threshold $0.00465$ works on a nonzero interval of initial expansion rates, in inverse sampling-radius units. The proof allows the fields, the probe gain and the tail to change. The explicit interval concerns the small-signal limit. It supplies no numerical amplitude range for the nonlinear Einstein evolution.

## 1. The signal and its weight

Use harmonic time $t$ on the zero-input background of [Gravity, section 3](../Autonomous-Reader/Gravity.md). The clock fraction is now $2/5$. Let $d\sigma=A^2dt$ and
$$
\dot A/A=H\sqrt{(2+3A^4)/5},\qquad
A''/A=H^2\alpha,\qquad \alpha=(3-2A^{-4})/5,
$$
where primes denote conformal derivatives. Put $`t_*=1.5`$, $`H_*=1/7500`$, $`a=(1-3H_*)^{-1}`$ and $`b=(1-6H_*)^{-1}`$. Then $1\le A^2\le(1-2Ht)^{-1}$, bounded by $a$ through $`t_*`$ and by $b$ through time three.

Write $\Psi,\chi$ for the signal and probe fields at first order divided by $x$, with incoming values $1,0$ and zero velocities. Only their causal domain matters, so extend the plateau constantly. Put $\beta=m^{-2}$ and

```math
V=\tfrac12m^2|\chi-\beta g\Psi|^2,\qquad
J=\Psi\,g_t\cdot(\chi-\beta g\Psi).
```

Here $g=g(t,y)$ is the fixed flat switch. The first-order equations are
$$
(\partial_t^2-A^4\Delta)(\Psi,\chi)=-A^6\nabla_{(\Psi,\chi)}V .
$$
The clock difference has zero background and zero initial data. Its order-$`x^2`$ coefficient solves the massless equation with right side $A^6 J$. A metric perturbation acting on the background difference gives zero. Displacing the final sampling event also gives zero against that background. This explains why the calculation uses just the limiting background and the two linear fields.

Let $Q_H=\lim_{x\to0}-40\pi C/(H^2 x^2)$. Every switch event is strictly timelike to every central readout point. For a source at $(t,y)$ and readout at $(3,z)$ put $\rho=|y-z|$. The first interior term of the massless retarded kernel gives

```math
Q_H=-\int A^6 FJ\,dt\,dy+\mathcal E_{\rm tail},\qquad
F=\int h(z)\frac{\int_{-1}^1 5\alpha((\sigma(t)+\sigma(3)+u\rho)/2)\,du/2}
{A(t)A(3)}\,dz .
```

Indeed the product of two spherical wave kernels integrated over the intermediate spatial point, at delays $l_1,l_2$, is $1/(8\pi\rho)$ when $`|l_1-l_2|<\rho<l_1+l_2`$, zero otherwise. This follows by integrating the two radial delta functions over the polar angle. The allowed insertion times form an interval of length $\rho$, with the continuous limit at zero separation. The two $A^{-1}$ factors convert the conformal kernel to harmonic time.

Extend $F$ outside the source ball by clipping $\rho$ at $1.25$ inside the integral. This preserves its source values and gives a Lipschitz test for spatial integration by parts. Throughout $`[0,t_*]`$,
$$
1\le F\le1+16H,\quad
2.7H\le\dot F\le3.1H,\quad |\nabla F|\le0.05H .
$$
In fact $q=5\alpha$ starts at one and $q'=8HA^{-6}\sqrt{(2+3A^4)/5}$ lies between $7.8H$ and $8H$. Its average is between $1+3.9H(t+3)$ and $1+4bH(t+3)$. Divide by $A(t)A(3)$, between $1+H(t+3)$ and $1+1.01H(t+3)$ by the background equation. In the time derivative the averaged $q'$ carries $A(t)^2/2$, with subtraction of $(\dot A/A)F$. In the spatial derivative subtract a constant $7.9H$ from $q'$ since the average of $u$ vanishes.

The later insertions are bounded by the [cone convolution formula](../Autonomous-Reader/Gravity.md). Since $q\le1.01$, the normalized remainder kernel is at most $`1.01\,v/(1-v)`$ with $v=1.01(3b)^2H^2/20$, hence below $0.55H^2$. The source bounds below give $|J|\le5.2$ on a unit ball over total time one, so $|\mathcal E_{\rm tail}|\le14H^2$.

## 2. Keep the signed cancellation

Set $u=(\Psi-1,\chi)$ and let $e$ denote its instantaneous energy density
$$
e=\tfrac12|\dot u|^2+\tfrac12 A^4|\nabla u|^2+A^6 V,\quad
\mathcal F=A^4\dot u\cdot\nabla u,\quad
D=\tfrac12 (A^4)^{\cdot}|\nabla u|^2+(A^6)^{\cdot} V.
$$
Differentiating gives $`\dot e=\mathrm{div}\,\mathcal F+D-A^6 J`$. Denote the final energy at $`t_*`$ by $E_H$, and the integral of energy from zero to $`t_*`$ by $I_H$. The initial energy vanishes. Integration by parts turns the signed source integral into

```math
\int F(t_*)e(t_*)\,dy+\int(-\dot F e+\nabla F\cdot\mathcal F-FD)\,dt\,dy .
```

Since $|\mathcal F|\le A^2 e$ and $0\le D\le6aHe$, the last integrand is nonpositive and at least $-10He$. Thus
$$
\boxed{E_H-10H I_H-14H^2\le Q_H\le(1+16H)E_H+14H^2.} \tag{1}
$$
This keeps the cancellation that would be lost in a direct absolute bound on $J$. The term $D$ counts the effect of the evolving metric.

## 3. Bound the energy without differentiating the switch

The following details specify the changes to the [sixteen-cell flat proof](../Autonomous-Reader/Price.md). Its inequalities for the switch are unchanged because $g$ itself is unchanged. The [replay](../../collection/Clock-Tail/finite.py) uses fractions throughout, with decimal rounding only for display.

Use $G=0.135,0.095$ respectively for the two masses. In each of the eight cells per window let $w$ be the temporal mass, $c$ the right endpoint, $v_\pm$ the flat tail bounds from Price, $K_i=0.134+\beta U_i$ with $U_i=0.5475,0.09125$ for windows one and two, and $D_c=v_--GK_i$. Thus for the normalized target profile $f_i$ in its own cell,

```math
|g|_1\le f_i/D_c,\quad
g_i\ge f_i(1-0.134G/D_c)/v_+,\quad
|g_{j\ne i}|\le f_i K_iG/(v_-D_c).
```

Also $g_1$ vanishes throughout window two. The spatial density has norm below $0.528$ in $L^2$. Its mean squared radius is below $0.547$ and each temporal variance is below $0.0172$. To sharpen the moment estimates in Price, the step derivative is symmetric unimodal by the [step calculation](../Autonomous-Reader/Bound.md). The mixing radii and half-durations before volume weighting have means $0.95,0.225$ and variances at most the uniform variances on widths $0.1,0.05$. Indeed every symmetric central interval carries at least its uniform mass. Expand the fifth and third powers about these means, bounding the fourth central moment by variance times squared half-width, and use Jensen in the radial denominator.

Let $z_0$ integrate the delay over earlier switching times at $c$. Use $r_0=1.01z_0$ and $r_m=1.23z_0$ as retarded absolute bounds for sources multiplied by $A^6$. To check them transform to conformal time. The source measure contributes $A^5$, and the delay increases by at most $a$. The propagator contributes a further factor bounded by $\sinh v/v$ with $`v=1.5a\sqrt{m^2a+H_*^2}`$, or $m=0$ for the signal. The combined prefactor can be rounded up to $a^4$ before this last factor.

In each cell put
$$
U=[1-r_0(\beta+r_m)G^2]^{-1},\quad
M=r_mGU,\quad P=1+r_0 GM,\qquad b_c=0.528 wP/D_c .
$$
Substituting the retarded probe into the signal gives $|\Psi|\le U<1.09$, $\Psi\ge2-U>0$ and $\max|\chi_i|\le M<0.141$. The massless retarded kernel is nonnegative by its insertion series since $\alpha>0$. Dropping the negative self term yields $\Psi\le P$. These bounds with $`|g_t|_1\le6.3`$ give the claimed $J$ estimate.

Accumulate the prefix sums $T_i=\sum_{c\in i} b_c$, $X=\sum_{c\in1} b_c K_1G/v_-$ and $S=\sum_c b_c(M+\beta GP)$. An upper bound on free energy anywhere in the prefix is
$$
B_c=\tfrac12 a^6[S^2+T_1^2+(T_2+X)^2].
$$
Indeed for each forced free component the square root of twice its energy divided by $A^3$ grows at most by the integral of $A^3$ times the source norm, using the energy derivative. This applies to free energy with the probe mass included. The three sums bound the separate source integrals before those scale factors. At the end $E_H\le B_{\rm last}$. For $I_H$ sum $B_c/16$ over the cells, adding half the first window's last value for the gap. Add also in each cell
$$
a^3\left[M b_c/0.528+\frac{\beta(0.528)^2 wP^2}{2D_c^2(0.45)}\right]
$$
for the mixed and squared coupling terms, using the time density cap $1/0.45$.

For the lower test take $d=1+a/4$ and $`\phi=(1-r^2/d^2)_+`$. For each probe solve the free massive equation for a test with data $(\phi,0)$ at its own window centre. The norm squared of the test consisting of position squared plus velocity squared divided mode by mode by $A^4|k|^2+m^2 A^6$ is nonincreasing forward, since this squared frequency increases. Its final symplectic pairing with the probe is therefore at most $`\|\phi\|_2`$ times the square root of twice the probe energy. That pairing equals the spacetime pairing of the test with $A^6g_i\Psi$ by the wave equations. The earlier cross term for probe two needs the test **backwards**, where the norm may grow. The same derivative inequality bounds the backward norm by the ratio of $A^3$ values. Including the source factor $A(t)^6$ thus costs at most $a^3$ overall.

In the probe's own window, propagation over distance at most $a/4$ permits the untruncated polynomial on the source ball. At offset $\tau$ from the centre the test is bounded below by
$$
1-r^2/d^2-\left(3a^2/d^2+m^2a^3/2\right)\tau^2>0 .
$$
Indeed its form is $u(t)(1-r^2/d^2)+v(t)/d^2$, with $\ddot u=-m^2 A^6u$ and $\ddot v=-m^2A^6v-6A^4u$, initially $1,0$ with zero velocities. On either quarter interval $1-m^2 a^3\tau^2/2\le u\le1$ and $-3a^2\tau^2\le v\le0$ by integration, using positivity of the short-interval unit-velocity solution. The latter follows by comparison with the constant largest frequency before its first zero.

Consequently use the projection formula $p_i$ of [Price, section 3](../Autonomous-Reader/Price.md) with the new $d,U$, moments, time coefficient just displayed, and cross subtraction $1.372a^3 X$. More explicitly, writing $v_{-,i}$ for the lower bound at the start of window $i$,

```math
p_i=\left(1-\frac{0.547}{d^2}\right)
\sum_{c\in i}\frac{w(2-U)}{v_+}\left(1-\frac{0.134G}{D_c}\right)
-\frac{0.0172}{v_{-,i}}\left(\frac{3a^2}{d^2}+\frac{m^2a^3}{2}\right)
-\mathbf1_{i=2}\,1.372a^3 X .
```

The positive own-window pairing allows dropping $A^6\ge1$ before applying the polynomial bound. Then $`E_H\ge\sum_i p_i^2/(2\|\phi\|_2^2)`$ with $`\|\phi\|_2^2=4\pi d^3(8/105)`$.

## 4. The first probe also changes

Write $m_H=\lim M_1/x$. The first probe is sourced only during window one. We bound $|m_H-1|\le28H$ relative to the flat inverse's unit gain.

* On $0\le t\le1/2$ compare $u$ with its flat counterpart using the massless conformal kernel, keeping the mass in the force. The spherical delay differs by at most $1.01H(t-s)$ and the kernel weight ratio $A(s)^5(\sigma(t)-\sigma(s))/(A(t)(t-s))$ differs from one by at most $3.6H$. For the flat fields the maximum component force and its spatial derivative are bounded by $0.216,6.5$ from [Bound](../Autonomous-Reader/Bound.md), including the probe mass. The force is Lipschitz with constant $0.6$ in maximum component norm. Integrating the delay gives $1/8$. For maximum field difference $e$ this yields $8e\le(1+3.6H)(0.6e+6.5\cdot0.505H)+3.6H(0.216)+2H^2$, the last term covering the conformal potential. Thus $e\le0.56H$, giving relative signal error below $0.7H$.
* In the interior massive kernel take out $-m^2/(8\pi)$. The flat remaining factor $2J_1(\sqrt z)/\sqrt z$, $z=m^2[(3-t)^2-\rho^2]$, is at least $1/2$ and has derivative bounded by $1/8$ through the slightly enlarged delay by its alternating series. Relative growth of squared delay is at most $7.02H$, by averaging $A^2\le1+2bHt$ between source and reception. This changes the factor by at most $3.51H$.
* At that new delay replace the constant conformal potential $m^2$ by $m^2A^2-H^2\alpha$. Its excess lies between $-H^2$ and $6.01Hm^2$. In each product of $n$ insertions telescope the difference, bounding remaining factors by $`m^2 b+H_*^2`$. Since the kernels alternate, sum positive and negative parities separately. Each parity sum of $1.01^j/(j!)^2$, $j=n-1$, is below $1.27$, and $`(3b)^2(m^2 b+H_*^2)/4<1.01`$. Thus the absolute change in the factor is at most $`1.27(6.01+4H_*)H<7.8H`$.

Finally the source and observation scale factor $A(t)^5/A(3)$ differs from unity by at most $3.01H$. Multiply these allowances using the positive flat integrand $g_1\Psi_{\rm flat}$ times the gain-weighted tail. Its integral is one. Equations (1) and $\mathcal R_H=Q_H/m_H^2$ now give the [certified brackets](../../collection/Clock-Tail/finite.txt), with lower endpoint $0.00468217$ for the lighter design and upper endpoint $0.00456876$ for the heavier.

## 5. Direct continuity check

For comparison to the particular flat energy $E_0$, one also has $|\mathcal R_H-E_0|\le125H$. This coarser estimate suffices by itself for $H\le 1/3{,}000{,}000$ using the earlier flat bounds. The larger interval above uses one-sided energy tests directly.

To verify it take the difference $v=u_H-u_0$ with squared norm $`\|\dot v\|_2^2+A^4\|\nabla v\|_2^2+\|v\|_2^2`$. The flat solution has $`\|\Delta u_0\|_2\le22`$ by integrating the [spatial source derivative bounds](../Quantum-Trace/Cutoff.md) per unit amplitude. Its full force norm is below one from the source sizes above and $`\|\chi\|_2\le0.19/m`$ by the prefix bound. The inhomogeneity $(A^4-1)\Delta u_0+(A^6-1)F_0$ has norm at most $(6.1\cdot22+9.1)H<145H$, where $F_0$ is the flat force. The remaining linear force matrix has norm at most $0.53A^6$. The norm derivative is therefore bounded by the norm itself plus $145H$, since $(1+0.53a^3)/2+2aH<1$. Integration to $1.5$ bounds the norm by $580H$. Comparing the two final free energy norms, including the change in weights by factors at most $A^3$, gives $|\sqrt{2E_H}-\sqrt{2E_0}|\le600H$. Both roots are below $0.19$. Insert this estimate, $I_H<0.116$ and $E_H<0.017$ into (1), then include the gain bound. This comparison and the finite classification concern the classical leading response. They assign no precision to a detector resolving a signal of order $H^2x^2$.
