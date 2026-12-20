# Can the clock medium move and still send the signal?

[Guide](Clocks-That-Weigh.pdf) · [Fixed medium](LocalSignal.md) · [Material bound](RadialMatter.md) · [Receiver](PressurePort.md) · [Checks](Mobile.py) · [Output](Mobile.txt)

**Yes for a classical scalar and a particular freely moving continuum.** The material moves under the field's reaction, without an external anchor or a common clock during the run. A smooth annulus of active oscillators emits a sign that can be read on the same two shells as in the fixed experiment. For a specified finite inertia, material elements stay ordered through two periods. Freeing the material changes the classical shell reading by less than 0.00061. The signed reading stays above 4.45.

We change the radial loading profile and leave the central labels inactive to give explicit estimates. We solve for the field and the trajectories together. The construction assumes a local scalar coupling, special relativity, a prepared displacement and very large positive inertia. It does not quantize the moving continuum or derive a universal gravitational charge.

## 1. Material equations and their energy

Use the units of [LocalSignal](LocalSignal.md), $c=\hbar=1$, one period as the time unit, metric $(-,+,+,+)$ and $\omega=2\pi$. For labels $\mathbf a$ in a ball let $X$ be a timelike worldline with proper time $\tau$, $U^\mu=dX^\mu/d\tau$, and $u$ an oscillator on it. The scalar is $\psi$. Each label carries its fixed parameters $M_a>0$, $\lambda$ and $b=\sqrt{1-\lambda^2}$. Take the action

```math
 -\tfrac12\int \partial_\mu\psi\,\partial^\mu\psi\,d^4x
 +\int d^3a\,d\tau\left[-M_a+\tfrac12(u')^2-\tfrac12\omega^2 y^2\right],
 \qquad y=\lambda\psi(X)+bu .
```

A prime means proper time derivative. $M_a$ is rest energy per initial label volume. Define

$$
 Q=\lambda y,\qquad q=\omega^2 Q,\qquad m=M_a+\tfrac12[(u')^2+\omega^2 y^2].
$$

The equations are

```math
 \Box\psi=J=\int d^3a\,d\tau\,q\,\delta^4(x-X),\qquad
 u''=-\omega^2 b y,\qquad (mU^\mu)'=-q\partial^\mu\psi(X). \tag{1}
```

Indeed in a worldline parameter $s$ the material integrand is $-N(M_a+\omega^2 y^2/2)+(du/ds)^2/(2N)$ with $N=\sqrt{-(dX/ds)^2}$. Its derivative with respect to $dX^\mu/ds$ is $mU_\mu$. The kinetic energy of the oscillator belongs in $m$. Direct differentiation gives $m'=qU^\nu\partial_\nu\psi$, as required by the time component. The symmetric stress is

```math
 T^{\mu\nu}=\partial^\mu\psi\,\partial^\nu\psi
   -\eta^{\mu\nu}\partial_\alpha\psi\,\partial^\alpha\psi/2
   +\int d^3a\,d\tau\,m U^\mu U^\nu\,\delta^4(x-X).
```

The wave contribution has divergence $J\partial^\nu\psi$. Testing the last term on a compact test function and integrating by parts along each line gives the opposite divergence. Both terms have nonnegative energy and causal energy flux in every inertial frame. The material has the momentum flux of moving dust. There is no pressure holding the labels apart. The no-crossing estimate below is essential to that choice.

## 2. Smooth data and the laboratory clock

Write $a=|\mathbf a|$, $\ell=10^{-4}$. Take $M_a=M$ up to radius 0.05, tapering smoothly to zero by 0.06, positive inside the open ball. The active labels lie within

$$
 I=[0.01,0.05],\qquad \lambda=\ell c(a),\qquad 0\le c\le1,\quad |\partial_a c|\le500.
$$

Here $c(a)$ is a profile, with light speed set to one. Use $c=1$ on $[0.02,0.04]$ and zero in collars of both ends of $I$. Let $W$ be smooth, nonnegative, supported inside $[0.02,0.04]$, with $`4\pi\int a^2 W(a)\,da=1`$, $W\le10^4$, $|\partial_a W|\le4\cdot10^6$. For example take a trapezoid on $[0.021,0.039]$ rising and falling linearly in widths 0.0025, with height one. Smooth by convolution in the radial variable with a nonnegative smooth unit mollifier of radius 0.0005. It remains one on $[0.025,0.035]$, giving the bounds upon normalization. Use the same procedure for $c$ on $[0.012,0.048]$ with ramp widths 0.004 and no normalization.

Fix
$$
 M\ge 10^{20},\qquad \eta=10^{20}/M\le1 .
$$

The total resting energy is below $0.001 M$. This is a sufficient choice of inertia, with no optimization or accounting for the body's own gravity. In particular $M$ is not a mass in Planck units.

The radius of a label at time $t$ is $R(t,a)$ with direction fixed. Set $v=\tanh\theta$, $`S=\mathrm{sech}\,\theta=d\tau/dt`$, $d(t,a)=\psi(t,R(t,a))$, $C=\ell b u$, $D=\ell u'/\omega$ and $L=(C,D)$. The symbol $d$ here is a field value. Write $P=\psi_t(t,R)$ and $G=\psi_r(t,R)$ for partial derivatives at that event. A dot denotes laboratory time derivative along a label. Equation (1) gives

```math
 \begin{aligned}
 \dot R&=v,\qquad \dot\theta=-q(G+vP)/m,\qquad \dot d=P+vG,\\
 \dot C&=\nu D,\qquad \dot D=-\nu(C+\ell^2 c d),\qquad \nu=\omega b S,\\
 Q&=c C+\ell^2 c^2 d,\qquad
 m=M_a+\frac{\omega^2}{2\ell^2}\left[D^2+(C+\ell^2 c d)^2\right].
 \end{aligned} \tag{2}
```

For example the projection of (1) along the unit radial spacelike vector $(\sinh\theta,\cosh\theta)$ gives $m\theta'=-q\cosh\theta(G+vP)$. This accounts for the force due to the temporal gradient as well as the spatial one.

Initially take $R=a$, $\theta=0$, $\psi=\psi_t=0$, $D=0$ and $C=-z\sqrt\pi W$, $z=\pm1$. Thus $Q_i=-z\sqrt\pi W$. The initial oscillator energy is $`\omega^2\pi\|W\|_2^2/(2\ell^2)<6.3\cdot10^{13}`$. Outside $I$ the spectators remain at rest. The preparation supplies all non-rest energy. There is no incoming field or common scalar monopole.

## 3. Retarded solution without differentiating the density

As long as $R_a>0$, the Eulerian source is $J(t,R)=q S a^2/(R^2 R_a)$. Estimating its gradient directly would introduce second derivatives of the flow. Instead set $\chi=r\psi$. The odd half-line wave solution, with vanishing initial data, is

```math
 \chi(t,r)=-\frac12\int_0^t ds\int_I da\,
 \frac{a^2 q(s,a) S(s,a)}{R(s,a)}
 \left[\mathbf1_{|r-R(s,a)|\le t-s}
       -\mathbf1_{r+R(s,a)\le t-s}\right]. \tag{3}
```

This follows by odd extension of $-rJ$ and the one-dimensional wave formula. It includes the passage of waves through the centre. The Jacobian $R_a=\partial_a R$ cancels. For $r=R(t,x)$, with $x$ a receiving **label**, the outgoing direct term comes from $`a<x`$ and the incoming one from $a>x$. Indeed $s\mapsto s+|r-R(s,a)|$ increases strictly, and the side of the intersection on the past light cone is set by the position at time $t$ because $|v|<1$.

For $\delta=\pm1$ define
$$
 H_\delta(s,a)=a^2 q(s,a)e^{\delta\theta(s,a)}/R(s,a).
$$
Use the following three integrals, clipping the label ranges to $I$ and taking empty ones as zero. For each integrand use the unique root $0\le s\le t$ shown.

| Integral | Range of $a$ | Root equation | Integrand |
| --- | --- | --- | --- |
| $A_+$ | $r-t\le a\le x$ | $s-R(s,a)=t-r$ | $H_+(s,a)$ |
| $A_-$ | $x\le a\le r+t$ | $s+R(s,a)=t+r$ | $H_-(s,a)$ |
| $A_i$ | $a\le t-r$ | $s+R(s,a)=t-r$ | $H_-(s,a)$ |

Differentiating (3) gives

$$
 T=\chi_t=(-A_+-A_-+A_i)/2,\quad
 Z=\chi_r=(A_+-A_--A_i)/2,\qquad
 P=T/r,\quad G=(Z-d)/r . \tag{4}
$$

The time Jacobian gives $S/(1-\delta v)=e^{\delta\theta}$. The image has the opposite sign from the direct wave. The formulas require only past and present label values. In particular $d$ can be evolved by (2) with (4) as a separate variable. Since $d(Rd)/dt=T+vZ$ and both sides of $Rd=\chi(t,R)$ start at zero, this recovers the actual field without an extra degree of freedom.

### Why these equations have a local smooth solution

We detail the continuation argument because pressureless motion can otherwise fail. In (2) integrate the right sides in time with (4) evaluated on trial histories $(R,\theta,d,C,D)$. For a short slab use a closed class of continuous histories with the given past, bounded values and time Lipschitz constants, $`\mathrm{Lip}_t R\le v_*<1`$, and $`\mathrm{Lip}_a(R-a)\le\kappa<1`$. Keep $R$ bounded away from zero on $I$, $m\ge M$ and a spatial Lipschitz bound on $\theta$. The histories need not satisfy $\dot R=v$ during iteration. One may use exactly the displayed $H_\delta$ in this iteration.

The inverse time arguments in the table move by at most twice the sup distance of two radius histories divided by $`1-v_*`$ on their common label domains. The remaining intervals have length bounded by the change of $r$ at each moving limit. With the uniform time Lipschitz bounds all three integrals are thus Lipschitz in history sup norm. For a spatial change of the receiving label, the same estimate uses only the change of $r$ and of the endpoint $x$. It never needs a derivative of the *emitting* label history in space.

Choose time Lipschitz bounds larger than the local suprema of the right sides, possible because the displayed integrals use bounded values only. Choose $`v_*`$ above the local speeds. The spatial Lipschitz bounds on the returned $R,\theta$ hold on a short slab with slack at its start. For this step also bound the spatial Lipschitz constants of $d,C,D$ and use the spatial estimate just given. Time integration multiplies the history Lipschitz constant by the slab length, giving a contraction for sufficiently short length. At the fixed point $R_t=v$, so (3)–(4) and the material equations are consistent. The same proof continues any solution with uniform bounds on values, first derivatives, $1/R$, $1/(1-|v|)$ and a strict margin in $`\mathrm{Lip}_a(R-a)<1`$.

For regularity, the time derivatives from (2) are continuous. With the solution histories now held fixed in the integrands, the table defines continuously differentiable functions of $(t,r,x)$ near the graph $r=R(t,x)$. The time inverses have denominators bounded below by $`1-v_*`$. Moving limits use just the continuous integrands. For this differentiation one may extend histories at the time endpoints with their one-sided derivatives and use oriented intervals. At the clipped ends the integrands vanish in collars. Smooth dependence on the parameter $x$ in the resulting ordinary differential equations gives the first spatial derivatives. Iterating, derivatives of order $n$ of the integrals need at most $n$ time derivatives of the histories in the interior and order $n-1$ derivatives at moving endpoints. The evolution gives the next time derivative, and parameter differentiation gives the next spatial derivatives. This propagates smoothness on the existence interval. The Eulerian source then extends smoothly by zero away from the active annulus. Formula (3) gives a regular radial wave also at the origin by oddness of $\chi$.

## 4. No crossings for two periods

Use suprema up to any time $t\le2$ on the interval of existence. Start with the provisional bounds
$$
 |\theta|\le10^{-5},\qquad |\partial_a\theta|\le1,\qquad
 |\partial_a R-1|\le1/2 .
$$
They hold strictly at zero. Then $R\ge0.998a$ on $I$, $1/R<101$ and $a e^{|\theta|}/R<1.01$. Each direct label is counted once and the image counts it at most once more. As $`\int_I a\,da=0.0012`$ and $\omega^2<40$, (4) gives

```math
 \max(\|T\|_\infty,\|Z\|_\infty)\le0.05\|Q\|_\infty,\qquad
 \|d\|_\infty\le12\|Q\|_\infty .
```

The second inequality integrates the derivative of $R d$. The homogeneous oscillator is a rotation, even at variable proper speed. Variation of constants in (2) gives

```math
 \|L\|_\infty\le \sqrt\pi\,10^4+14\ell^2\|d\|_\infty,\qquad
 \|Q\|_\infty\le\sqrt\pi\,10^4+15\ell^2\|d\|_\infty .
```

Here $L$ has the Euclidean two-component norm. Closing these scalar inequalities and using (2)–(4) gives

| Quantity | Upper bound | Quantity | Upper bound |
| --- | ---: | --- | ---: |
| $L,Q$ | $2\cdot10^4$ | $d$ | $3\cdot10^5$ |
| $T,Z$ | $1000$ | $q$ | $8\cdot10^5$ |
| $P$ | $1.1\cdot10^5$ | $G$ | $4\cdot10^7$ |
| $\dot d$ | $1.1\cdot10^5$ | $\dot Q$ | $1.5\cdot10^5$ |
| $\dot\theta$ | $4\cdot10^{-7}\eta$ | $`\partial_x d=G\,\partial_x R`$ | $8\cdot10^7$ |

It remains to control differential acceleration. Write a subscript $x$ for the derivative with respect to the receiving label after evaluation on the flow. From $|b_x|\le6\cdot10^{-6}$ and $`|S_x|\le|\theta|\,|\theta_x|`$ we have $|\nu_x|<0.0002$. Differentiating the oscillator and using rotation again,

```math
 \|L_x\|_\infty\le\sqrt\pi\,4\cdot10^6+
 2\left[0.0002(2\cdot10^4+\ell^2\,3\cdot10^5)
 +7\ell^2(500\cdot3\cdot10^5+8\cdot10^7)\right]<1.1\cdot10^7 .
```

Consequently $|q_x|<9\cdot10^8$ and $|m_x|<2\cdot10^{21}$ on $I$, where the reference $M$ is constant.

Each $H_\delta$ is bounded by 41000. Its time derivative is bounded by 310000 using

```math
 40(1.01)(0.05)
 \left[\|\dot Q\|_\infty+\|Q\|_\infty
  \big(\|\dot\theta\|_\infty+101\|v\|_\infty\big)\right].
```

Differentiate the table in $x$. Two endpoint terms move with $x$, at most three with $r$ of derivative bounded by 2. The root derivative is bounded by $2/(1-10^{-5})$. The sum of the three integration lengths is at most 0.08. It follows that
$$
 |T_x|,|Z_x|\le
 \tfrac12\left[8(41000)+0.08(310000)\frac2{1-10^{-5}}\right]
 <3\cdot10^5,\qquad
 |P_x|,|G_x|<2\cdot10^{10}.
$$
The last bounds differentiate the quotients in (4). Finally

```math
 |\partial_x\dot\theta|
 \le \frac{|q_x|(|G|+|P|)+|q|(|G_x|+|P_x|+|P|)}{M}
      +|\dot\theta|\,\frac{|m_x|}{M}
 <0.001\eta .
```

These yield strict improvements throughout the slab,
$$
 \boxed{|\theta|\le10^{-6}\eta,\quad |R-a|\le2\cdot10^{-6}\eta,\quad
 |\theta_x|\le0.002\eta,\quad |R_x-1|\le0.004\eta .} \tag{5}
$$
Since $\theta$ and $R-a$ vanish in the inactive collars, this also proves ordering across the edges. Continuity and the continuation argument now give existence and uniqueness of the smooth radial solution through $t=2$ in this class. The total momentum stays zero by symmetry, but none of the displacement bounds followed from this fact alone.

**Return after one period.** Since $1-S\le\theta^2$ here and $1-b\le\ell^2$, the proper time lag through $t=2$ is at most $2\cdot10^{-12}\eta^2$. At $t=1$ the rotation angle differs from $2\pi$ by at most $7(\ell^2+10^{-12})$. Therefore

```math
 \|L(1)-L(0)\|_\infty
 \le 2\cdot10^4\,7(\ell^2+10^{-12})+7\ell^2\,3\cdot10^5 <0.023 .
```

This is an absolute error on the **scaled** pair $(\ell b u,\ell u'/\omega)$, without division by a local amplitude that may vanish. It is not an exact energy reset. The outgoing radiation has a cost.

## 5. Comparison with the same body held fixed

Use a superscript $0$ for the linear system with $R^0=a$, $\theta^0=0$ and all other initial data and profiles identical. It obeys the field and oscillator equations of [LocalSignal §2](LocalSignal.md). The same bounds on $L,Q,d,\dot Q$ hold. Write $`\Delta F=\|F-F^0\|_\infty`$ in label coordinates up to $t=2$.

Comparing the two oscillator trajectories in (2), using the mobile rotation for the homogeneous part of the difference, gives
$$
 \Delta L\le14\big[(2\cdot10^4+0.003)10^{-12}\eta+\ell^2\Delta d\big],\qquad
 \Delta Q\le3\cdot10^{-7}\eta+1.5\cdot10^{-7}\Delta d.
$$
To bound $\Delta d$, compare (3) at the two receiving radii $R(t,x)$ and $x$. Equation (5) gives $|aS/R-1|\le0.00021\eta$. Either distance in an indicator differs from its fixed value by at most $4\cdot10^{-6}\eta$. For each $a$, each indicator can thus disagree only in a time interval of length at most $8\cdot10^{-6}\eta$ about the fixed cone time. The difference of the two indicators in a single solution lies in $[0,1]$. Separating amplitude and indicator changes gives

```math
 \begin{aligned}
 \Delta(Rd)
 &\le20(0.0012)
 \left[2(\Delta Q+0.00021\eta\,2\cdot10^4)
      +16\cdot10^{-6}\eta\,2\cdot10^4\right]\\
 &\le0.048\Delta Q+0.21\eta,\\
 \Delta d&\le101\left[\Delta(Rd)+2\cdot10^{-6}\eta\,3\cdot10^5\right]
 \le 4.85\Delta Q+82\eta .
 \end{aligned}
```

Here $\Delta(Rd)$ compares $Rd$ with $x d^0$. Solving the inequalities yields
$$
 \boxed{\Delta d<83\eta,\qquad \Delta Q<1.4\cdot10^{-5}\eta,\qquad
 \Delta L<1.3\cdot10^{-5}\eta .} \tag{6}
$$
This controls the error from releasing the supports separately from the backreaction already present in the fixed problem.

## 6. A moving retarded source at the two shells

Use any normalized positive time average on $[1.49,1.51]$ and the difference of normalized uniform volume averages on the shells $0.96\le r\le1.04$ and $1.64\le r\le1.72$. Let $Y$ be this average of $\psi$ and $\mu=-zY$. Under sign reversal, $d,C,D,Q,\psi$ change sign and all trajectories, $m$ and the stress remain identical by uniqueness. The outer shell has no signal because its nearest point lies beyond the wavefront.

For the inner shell, (3) is equivalent to

```math
 4\pi r\psi(t,r)=-\omega^2\int_I 4\pi a^2 da\,\frac12
 \int_{-1}^{1} dw\,
 \frac{S(s,a)Q(s,a)}{1-wv(s,a)},\qquad
 s-wR(s,a)=t-r . \tag{7}
```

Indeed for each label the integration in (3) ranges from $s+R(s,a)=t-r$ to $s-R(s,a)=t-r$. Change variables to $w=(s-t+r)/R(s,a)$, so $dw/ds=(1-wv)/R$. All these roots are positive and below one. This formula retains both proper time and the moving light cone.

The fixed time is $s_0=t-r+wa$. Thus $|s-s_0|\le2\cdot10^{-6}\eta$, and the factor $S/(1-wv)$ lies between $e^{-|\theta|}$ and $e^{|\theta|}$. Its distance from one is below $2\cdot10^{-6}\eta$. By (6) the change of the integrand relative to $Q^0(s_0,a)$ is less than

```math
 (2\cdot10^4\,2\cdot10^{-6}+1.4\cdot10^{-5}
  +1.5\cdot10^5\,2\cdot10^{-6})\eta<0.35\eta .
```

With the volume bound $V=4\pi(0.05)^3/3$ this gives

```math
 |\mu-\mu^0|\le(\pi/0.96)V\,0.35\eta<0.00061\eta . \tag{8}
```

For the pinned solution the departure from $Q_i\cos(\omega s_0)$ is bounded pointwise by $`15\ell^2\,3\cdot10^5+2\cdot10^4\,7\ell^2<0.047`$ by (2), including the $b$ frequency shift. On the support of $W$, $|s_0-1/2|\le0.09$. Hence

$$
 \frac{\pi^{3/2}}{1.04}(1-20\cdot0.09^2)-\frac{\pi V}{0.96}0.047
 \le\mu^0\le
 \frac{\pi^{3/2}}{0.96}+\frac{\pi V}{0.96}0.047,\qquad
 \boxed{4.45<\mu<5.82}.
$$

### How much energy cannot have returned?

The shell bounds apply pointwise on the inner shell as well as after averaging. In particular $|\psi(1.5,1)|>4.45$. Outside radius 0.06 the retarded wave has $r\psi(t,r)=F(t-r)$ by (3). It vanishes for $t-r\le-0.05$ since every active label starts at radius at most 0.05 and travels below light speed. Thus $|F(0.5)|>4.45$. At the **end of the first period**, the free scalar energy already beyond $r_0=0.5$ is

```math
 E_{\rm out}=4\pi\int_{-\infty}^{0.5} |F'(w)|^2\,dw+
        \frac{2\pi}{r_0} F(0.5)^2
 \ \ge\ \frac{4\pi(4.45)^2}{0.55}>450 .
```

The surface term comes from integrating $-\partial_r(F(t-r)^2/r)$ in the radial energy. The lower bound uses Cauchy–Schwarz from the first possible arrival. Total energy is conserved, the scalar began at zero and $`\int m\cosh\theta\,d^3a\ge\int m\,d^3a`$. The integrated proper oscillator energy $`\int (m-M_a)\,d^3a`$ must therefore have fallen by more than 450. Small absolute errors in the scaled coordinates are consistent with this finite loss from a large store.

### What the reading establishes

For a classical prescribed input to the ideal phase readout of [LocalSignal §5](LocalSignal.md), the score function $\sin(0.2\mu)$ changes by less than $0.000122\eta$ on freeing the body. Even multiplying that score by a visibility of 0.996 would leave a value above 0.76. This last comparison is a tolerance, **not a bound on the noise of moving quantum matter**. The field here is evaluated before any detector reaction. The linear quantization and central commutator used for the fixed device do not follow for (1). Neither the 256-trial guarantee nor a universal gravitational inference has been established for this continuum.

The freely moving action has trace of the material stress even in the prepared sign and scalar source odd in it. Consequently that source cannot be proportional to the unmodified material trace on both branches when the signal is nonzero. A fixed common scalar background also spoils the sign argument through cross terms. These are independent of how small (8) becomes.

For a different material whose pressure enters a single metric variation, see [MetricBody](MetricBody.md). The [checks](Mobile.py) verify the numerical inequalities with rational margins and test the direct and image signs and the moving delay factor separately. They do not integrate the coupled nonlinear continuum or prove its existence by simulation.
