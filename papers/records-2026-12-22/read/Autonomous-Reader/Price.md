[All studies](../../ORDER.md) · [Original source](../../collection/Autonomous-Reader/Price.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A third observation separates the two readers

**Bounded Observer · Charge and measurement · 21 December 2026**  
[Guide](README.md) · [Moving clock](Bound.md) · [Calculation with rational bounds](../../collection/Autonomous-Reader/prices.py) · [Log](../../collection/Autonomous-Reader/prices.txt) · [Formal checks](../../collection/Autonomous-Reader/Price.lean) · [Numerical comparison](Motion.md)

Two machines can be built to give the same two readings. Can they hide their difference from the clock that operates them? For the **two specific machines below**, the answer is no. The field equations force a difference in the amount of clock momentum lost during measurement. This remains true with nonlinear feedback and unknown incident amplitude over an explicit interval.

## 1. What to measure

Use the classical [moving-label system](Bound.md), with the positive square interaction, in flat $3+1$ spacetime. Take both switches from the indicated smooth inverse, gain $216\pi$, sampling radius one, output radius $1/4$ and either common probe mass $1/2$ or $2/3$. Keep the same units and target profiles. Initially the labels are undisturbed. Both probes start at zero. Use a nonzero signal displacement $x$ constant with zero velocity on a radius-ten ball and a smooth cutoff outside. The wide margin keeps the gradient shell separate from the local experiment. Let
$$
 \lambda=\max(x^2/t_s^2,x^2/b_s^2)\le 10^{-6}.
$$
The slopes $t_s,b_s$ are positive. They need not be the same in the two machines. On the material slice $T/t_s=3$, use the ball $|\mathbf R|/b_s\le4.25$. Let $Q_T$ be the integral of $n^\mu\nabla_\mu T$ over that ball with its **physical** volume and future unit normal $n$. Subtract the corresponding initial integral to give $\Delta Q_T$. Measure the first probe as in [Bound](Bound.md), and form
$$
 \boxed{\mathcal P=-t_s\Delta Q_T/M_1^2.}
$$
This is the normalized loss of the clock field's shift charge, a momentum integral. It uses the known normalization of the clock and the first reading in place of the unknown amplitude. A central speed measurement alone would miss this integral.

**Separation theorem for the specified classical instruments.**

```math
 \begin{aligned}
 m=1/2 &\quad\Longrightarrow\quad \mathcal P>0.00467,\\
 m=2/3 &\quad\Longrightarrow\quad \mathcal P<0.00463.
 \end{aligned}
```

Thus a threshold of 0.00465 tolerates absolute error up to 0.00002 on the final ratio under the exact model assumptions. The calculation bounds a physical field observable. It does not provide a second apparatus capable of resolving this small loss on a large background. The two alternatives and the switch construction are essential. No classification of all possible machines by mass is assumed.

## 2. Energy and the part that leaves the room

Use the original signature of [Gravity](Gravity.md). The integrated future-normal derivative on a constant laboratory time slice is $\int\dot T$. The source is supported in $|y|\le1.01$, $t\le1.51$. No disturbance has reached the material wall of radius 4.25 by the final comparison. Time and spatial labels there equal their background values. The side flux vanishes and the free clock current is conserved after switching. Integrating its equation, or deforming the endpoint to $t=3$, gives

```math
 t_s\Delta Q_T=\int \psi\,g_s(s,z)\cdot(\chi-\beta\tilde g\psi)\,dt\,d^3y,\qquad
 \beta=m^{-2},\quad\tilde g=g(s,z).
```

The sign is fixed by $D=\partial_t^2-\Delta$. The clock and rod displacements vanish exactly near the small central readout. The charge can still be nonzero because the response travels outwards. The additional observation requires a wider region and later collection of the flux information.

Let $E$ be the free energy in the two probes and the scattered part of the signal divided by $x^2$, after switching. The initial remote gradient shell evolves freely and its support is disjoint from the scattered part through $t=3$. Let $D_1$ be the positive quadratic energy in the clock and rod perturbations divided by $x^2$. The spatial cross term integrates to zero for the initially uniform rods, and the temporal one equals $t_s\Delta Q_T$. The whole Lagrangian is independent of laboratory time, so
$$
 -t_s\Delta Q_T/x^2=E+D_1 . \tag{1}
$$
This counts the reaction of the driving fields. Dropping that reaction would allow a prescribed switch to supply work invisibly.

We first bound the limiting energy $E_0$ per squared amplitude with labels frozen at their unperturbed values. The proof then controls the change when they actually move. The rational calculation uses the full fractions. The displayed strict thresholds are rounded outwards. [The replay](../../collection/Autonomous-Reader/prices.py) uses fractions throughout the inequalities, with floating point only for printing.

## 3. A finite certificate for the frozen fields

Write $\Psi=\psi/x$ and $C_i=\chi_i/x$, with incoming values one and zero on the interaction region. Put $f_i=\rho(y)w_i(t)$ for the normalized spatial density and the time densities in [the earlier receiver](../Physical-Reader/Receiver.md). For the two times $c_i=1/4,5/4$ the profiles satisfy

```math
 \|\rho\|_2<0.528,\quad \sup f_i<0.625,\quad
 \langle r^2\rangle_\rho<0.56,\qquad
 \langle(t-c_i)^2\rangle_{w_i}<0.018 .
```

To check these, express the radial taper as a mixture of indicators with radii $a\in[0.9,1]$ of mean $0.95$ before volume weighting. Symmetry of the derivative of the smooth step gives the mean. The volume is at least $4\pi(0.95)^3/3$. Squaring the unnormalized spatial taper only reduces its integral. The squared-radius moment is $3\mathbb E(a^5)/(5\mathbb E(a^3))$, using the chord upper bound on the fifth power and Jensen's lower bound on the third. Time half-widths in $[0.2,0.25]$ have mean $0.225$ before weighting. Their variance contribution is $\mathbb E(b^3)/(3\mathbb E b)$, bounded the same way.

### Bounds in each of sixteen time cells

Divide each half-unit window into eight equal cells $[a,c]$. Let $w$ be its exact probability under that window's time density. Each end cell contributes $(1/16-0.025)/0.45$ and each inner cell $(1/16)/0.45$. These follow from the reflected ramp and the flat interior. We estimate the entire spatial ball in each time cell. The free advanced readout weight $v$ has bounds $v_-\le v\le v_+$ there. Set $d=5/4$ and

```math
 \begin{aligned}
 L(z)&=27m^2(1-z/8+z^2/192-z^3/9216),\\
 U(z)&=27m^2(1-z/8+z^2/192),\\
 v_-&=L(m^2(3-a)^2),\qquad
 v_+=U(m^2((3-c)^2-d^2)).
 \end{aligned}
```

These are decreasing alternating-series bounds in squared Bessel argument $z\in[0,4]$ for the timelike tail. The radius $d$ includes both supports.

Use $G=0.135$ for the lighter mass and $0.095$ for the heavier. The matrix called $E$ in [Bound, section 2](Bound.md) will be called $E_g$ here. Its induced 1-norm is at most $0.134G$. Indeed $1.18(0.125\cdot0.75+0.625\cdot0.125)0.625<0.134$. Use the looser bounds $U_i=0.5475,0.09125$ on $\sum_j|u_j|$ in the two windows. Put
$$
 K_i=0.134+\beta U_i,\qquad D_c=v_--GK_i .
$$
For each mass the inverse iteration on the ball of radius $G$ maps into itself and contracts, since $`0.625/D_*<G`$ and $`0.625K_1/D_*^2<1`$ with $`D_*=L(9m^2)-GK_1`$. Uniqueness in the larger ball identifies this with the same smooth switch. The equation $(vI+E_g)g=f+\beta |g|^2u$ gives on window $i$

```math
 |g|_1\le f_i/D_c,\quad
 g_i\ge \frac{f_i}{v_+}\left(1-\frac{0.134G}{D_c}\right),\qquad
 |g_{j\ne i}|\le\frac{K_iG f_i}{v_-D_c}.
```

The lower bound uses $u_i\ge0$ from the massless advanced kernel. On the second window $u_1=0$ there and to its future, so $g_1$ vanishes exactly on that window.

At the cell's latest time $c$ let $z_0$ be the integral of the delay over all earlier switch times. It is $c^2/2$ on the first window and $c/2-1/8+(c-1)^2/2$ on the second. Put
$$
 q=1.23 z_0,\quad H_c=\frac1{1-z_0(\beta+q)G^2},\quad
 M=q G H_c,\quad P=1+z_0 G M .
$$
The free massive retarded operator has absolute norm at most $q$ on those sources. Thus $\max|C_i|\le M$ and $|\Psi-1|\le H_c-1$, by substituting the probe equation into the target inequality. Since $H_c<2$, $\Psi$ stays positive there. Dropping the nonpositive source $-\beta|g|^2\Psi$ against the positive massless kernel improves the upper bound to $\Psi\le P$.

### Upper energy from the sizes of the sources

For a forced free field starting at zero, the square root of twice its final energy is at most the time integral of the spatial $L^2$ norm of the force. This follows by integrating the energy derivative, or by the triangle inequality in the free evolution norm. Define for each cell in window $i$

```math
 b_c=0.528\,wP/D_c,\qquad
 A_i=\sum_{c\in i} b_c,\quad
 A_X=\sum_{c\in 1}b_c K_1G/v_-,\quad
 A_\psi=\sum_c b_c(M+\beta GP).
```

The cell contribution to the probe source comes from $g\Psi$. For the scattered target the source is $g\cdot(C-\beta g\Psi)$. Using the cross-window bound gives
$$
 2E_0\le A_\psi^2+A_1^2+(A_2+A_X)^2.
$$
For $m=2/3$ this yields **$E_0<0.00452$**.

### Lower energy from a freely continued probe

Take $m=1/2$. For each probe freely propagate the outgoing data back to its own window centre $c_i$. This is an isometry on the free energy norm. Pair that velocity with

```math
 \phi(r)=(1-r^2/d^2)_+,\qquad \|\phi\|_2^2=4\pi d^3(8/105)<1.37^2 .
```

At delay $\tau=t-c_i$ from the centre its test on the source is $\cos(\tau\sqrt{-\Delta+m^2})\phi$. On the source ball in its own window, $r+|\tau|\le d$. Finite propagation lets us replace the truncated polynomial by the full polynomial there, apart from measure-zero boundaries. The expression is
$$
 \cos(m\tau)(1-r^2/d^2)-3\tau\sin(m\tau)/(m d^2)
 \ \ge\ 1-r^2/d^2-(3/d^2+m^2/2)\tau^2>0.
$$
Substitution into the wave equation verifies the formula. On the earlier window the second probe's test can have either sign. Bound that contribution by the $L^2$ contraction of the cosine times $`A_X\|\phi\|_2`$.

With $a_i=0,1$ the starting times of the windows, the velocity pairings are at least

```math
 p_i=\left(1-\frac{0.56}{d^2}\right)
 \sum_{c\in i}\frac{w(2-H_c)}{v_+}
 \left(1-\frac{0.134G}{D_c}\right)
 -\frac{0.018(3/d^2+m^2/2)}{L(m^2(3-a_i)^2)}
 -\mathbf1_{i=2}\,1.37 A_X .
```

For the negative time correction we bounded the positive multiplier in the sum by the reciprocal of the window's lower tail bound. The two projection bounds, evaluated as fractions, exceed 0.10662 and 0.07903. Retain the full fractions in the next step. Cauchy–Schwarz on each free velocity, discarding all other positive energy, gives

```math
 E_0\ge\frac{p_1^2+p_2^2}{2\|\phi\|_2^2}>0.004707.
```

This argument permits a different free comparison time for each **decoupled** probe. The physical experiment proceeds forward throughout.

## 4. Pay for the controller's own motion

Restore the autonomous fields. On the source slab [Bound](Bound.md) gives

```math
 d_g=\|\tilde g-g\|_\infty
 \le 0.776(6.3\cdot5.2+3.15\cdot2.6)\lambda <32\lambda
```

using the sum norm over species. The upper bound $32\lambda$ also holds at zero by continuity. In units of $x$, let $p$ bound the difference of the two target solutions and $c$ the largest probe difference. Both have zero difference in their initial data. Taking $G=0.14$, the differences of the sources in those equations are bounded by
$$
 F=1.09 d_g+G p,\qquad
 J=G c+4G^2p+(0.141+8G\cdot1.09)d_g.
$$
Use $p\le0.776 J$ and $c\le0.92 F$. Substitution or a first-exit argument gives $p\le1.3d_g$, $c\le1.2d_g$. Here $F$ bounds the **sum** of the two absolute probe source differences. The joint Euclidean source difference is at most $2.2d_g$. The duration times the square root of the support volume is below 2.15. The energy norm estimate gives
$$
 |\sqrt{2E}-\sqrt{2E_0}|\le152\lambda.
$$
For the positive label wave energy use the same argument with the label force bounds $5.2,2.6$ and the physical slope factors. Thus $0\le D_1\le(2.15)^2(5.2^2+2.6^2)\lambda/2\le79\lambda$.

For the light mass $\sqrt{2E_0}>0.097$ and for the heavy mass $\sqrt{2E_0}<0.0951$. With $\lambda\le10^{-6}$ equation (1) therefore gives respectively
$$
 E+D_1>0.00468,\qquad E+D_1<0.00462 .
$$
Finally $|M_1/x-1|\le96\lambda$ by the actual moving-label estimate. Dividing by $(M_1/x)^2$ proves the two claimed strict charge bounds. [Selected scalar steps](../../collection/Autonomous-Reader/Price.lean) are machine checked. The wave estimates and their physical premises are mathematical arguments for review.

## 5. A version with dynamical gravity

The same **charge observable** survives a small-expansion limit, even though equation (1) relies on a flat conserved energy. Use the spherical plateau data in [Gravity](Gravity.md), enlarged to radius ten before tapering, and the positive square design. Use the same label ball of radius 4.25 and its material boundary through $T/t_s=3$. In the unperturbed expanding background the normal derivative of $T$ scales as $A^{-3}$ and the volume as $A^3$. Hence the background charge is constant and the comoving side wall has zero flux.

For sufficiently small expansion the full wall still lies in unperturbed data. Its past up to initial time stays within the plateau, and no disturbance from the switch reaches it. In flat space the two margins are strict since $4.25+3<10$ and $4.25-1.01>3$. The initial constraints give the unperturbed extrinsic curvature throughout the plateau. The usual domain of dependence and continuous dependence estimates used in [Gravity](Gravity.md) preserve both separations. Spherical symmetry fixes the boundary in label space.

Integrate the clock equation over this tube. The invariant volume element replaces $`dt\,d^3y`$ in the source formula in section 2. On dividing by $x^2$, the integrand becomes

```math
 \Psi\, g_s(s,z)\cdot(C-\beta\tilde g\Psi),\qquad
 (\Psi,C)=(\psi,\chi)/x.
```

It extends continuously in the normalized equations even as $x$ tends to zero. The metric volume factor, labels and ratio $M_1/x$ also depend continuously on the scaled parameters. Use the compact family with $0\le\lambda_t,\lambda_r\le10^{-6}$ and the background slope fraction in $[0,1]$ subject to the compatibility relation in [Gravity, section 4](Gravity.md). No division by a vanishing slope is required in that continuation. The boundary flux argument permits either the smoothly retuned design or the unchanged flat design.

By continuity and compactness the strict flat margins imply a common $`H_*>0`$ such that for $`0\le H<H_*`$ the light case has $\mathcal P>0.00466$ and the heavy case has $\mathcal P<0.00464$. At the same threshold this allows an absolute error of 0.00001. This is an existence statement about a classical Einstein–scalar family. **No numerical lower bound on this $`H_*`$ has been proved.** At positive expansion the charge comparison is justified directly by the current equation. We have not assumed a global conserved cosmological energy.

## 6. What would defeat the test?

The plateau, the gain, the two prescribed *designs* for the material coupling, the free label exterior and the absence of incoming probe or label waves are important. Additional initial current, a leaking side wall, an alternative inverse, or a mass outside the two tested values need separate bounds. In particular this test does not follow just from the two recorded numbers. It needs access to the physical history of the material doing the recording. It does not establish a selector for the elementary particles of nature.
