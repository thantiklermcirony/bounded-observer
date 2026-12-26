# When a moving bound state needs more than one wave number

**Daniel John Murray · The Bounded Observer · R216 · Analytical draft for review**

[Guide](README.md) · [Moving minimizers](Motion.md) · [Exact arithmetic](beats.py) · [Output](beats.txt)

Take the mixed model in which two fields exchange charge and disturbance speeds are one and two. At high total charge the phase rate carried by an energy minimizer has a definite limit. At low speeds and again close to speed one, a single spatial wave gives the exact limit. At a specific intermediate speed even the best single wave loses to two interfering waves. Every sufficiently large minimizing state there needs a spread of longitudinal wave numbers. Whether an optimal profile has exactly two peaks remains open.

The rate here is the common phase advance per unit lab time along the translating profile. Reading it requires a phase reference. No laboratory clock, universal spacetime symmetry or unique minimizing shape is assumed.

## 1 · A sharp large-charge limit at every speed

Let $x$ denote the direction of motion, $0\le b<1$, $s=b^2$, $a=1-s$, $d=4-s$, $G=\mathrm{diag}(a,d)$ and $H=\mathrm{diag}(1,4)$. Use $\Phi=(u,v)$, velocity $\pi$, $X=|u|^2$, $Y=|v|^2$, $S=X+Y$ and $0<\gamma<1/2$. Write $`|h|_G^2=h^\dagger Gh`$. The conserved charge and momentum are

$$
 Q=\mathrm{Im}\int\Phi^\dagger\pi,\qquad
 P=-\mathrm{Re}\int\pi^\dagger\Phi_x .
$$

Define $F_b=E-bP$ and $I(q)=\inf_{Q=q}F_b$ for $q>0$. The potential and its high-intensity limit are

$$
 V=\frac{S+|u-v|^2}{2}-\gamma\frac{XY}{1+S},\qquad
 V_\infty=\frac{S+|u-v|^2}{2}-\gamma\frac{XY}{S}.
$$

Set ratios with $S=0$ to zero. Write $F_b^\infty$ for the same functional with $V_\infty$. Both potentials dominate $\alpha S$ with $\alpha=1/2-\gamma/4$. Completing the velocity square gives

```math
 F_b^\infty=\int\left[
 \frac{|\pi+b\Phi_x|^2}{2}+\frac{|\Phi_x|_G^2}{2}
 +\frac{|\nabla_\perp\Phi|_H^2}{2}+V_\infty\right].
```

Define $\Lambda=\inf_{Q>0}F_b^\infty/Q$ on $H^1\times L^2$ states. This number is positive by coercivity at $b<1$ and Cauchy–Schwarz. For instance the velocity and longitudinal gradient together dominate $(1-b)|\pi|^2/2$ in the original expression. Smooth compact trials suffice by density, since $V_\infty$ is homogeneous of degree two with bounded first derivative on the unit sphere.

**Limit and explicit error.** For every $L>0$,

$$
 0\le\frac{I(q)}q-\Lambda
 \le\frac{6\pi^2\Lambda}{\alpha L^2}+\frac{\gamma L^3}{4q}.
 \tag{1}
$$

The lower bound follows from $V\ge V_\infty$. For the upper bound take a homogeneous trial with $Q=1$ and $F_b^\infty\le\Lambda+\epsilon$. Multiply both fields and velocities by $\chi((\mathbf x-\mathbf y)/L)$ where $\chi$ is the product of three factors $\sqrt2\sin(\pi x_j)$ on the unit cube extended by zero. Its squared integral is one and its squared gradient integral is $3\pi^2$. Integrate over centres with measure $d^3\mathbf y/L^3$. This recovers the full charge and homogeneous energy except for a positive gradient cost at most $`6\pi^2\|\Phi\|_2^2/L^2`$, since all terms linear in cutoff derivatives integrate to zero. The mass is at most $(\Lambda+\epsilon)/\alpha$. Some piece with positive charge must therefore achieve the averaged bound on the ratio to arbitrary accuracy. Pieces of nonpositive charge have nonnegative energy.

Scale the chosen piece in amplitude to have charge $q$. The extra cost per unit volume is $V-V_\infty=\gamma XY/[S(1+S)]\le\gamma/4$. Sending $\epsilon$ to zero proves (1). Taking $L=q^{1/5}$ gives convergence with error $O(q^{-2/5})$.

For a minimizer of [Motion](Motion.md), let $\omega$ be its charge multiplier, with motion $e^{i\omega t}\Phi(x-bt,\mathbf x_\perp)$. Differentiation along a common amplitude rescaling of both fields and velocities gives

$$
 I(q)-\omega q=\gamma\int\frac{XY}{(1+S)^2}
 \le F_b-F_b^\infty\le I(q)-\Lambda q .
$$

Thus $\Lambda\le\omega\le I(q)/q$ and (1) also bounds the frequency error. This holds for all minimizers without differentiating the infimum in $q$. The strict binding needed for their existence at large $q$ follows below.

## 2 · A geometric formula for the entire limit

The following characterization works even when a single spatial wave fails. Let $\lambda_0=\sqrt{1-\gamma/2}$, the minimum of $\sqrt{2V_\infty/S}$ over nonzero amplitudes. Indeed $XY/S^2\le1/4$ and equal components saturate the bound.

**Loop criterion.** $\Lambda$ is the largest $\lambda\in[0,\lambda_0]$ for which every closed piecewise smooth curve in the two complex field amplitudes satisfies

```math
 b\lambda\left|\oint\mathrm{Im}(\Phi^\dagger d\Phi)\right|
 \le\oint\sqrt{2V_\infty-\lambda^2S}\,|d\Phi|_G .
 \tag{2}
```

To see this, $F_b^\infty-\lambda Q$ is nonnegative on all states exactly when $\lambda\le\Lambda$ for nonnegative $\lambda$. The bound $\Lambda\le\lambda_0$ follows by spreading an equal-component field with $\pi=i\lambda_0\Phi$ over progressively larger regions. Minimize twice the difference in $\pi$, attaining $\pi=i\lambda\Phi-b\Phi_x$. Aside from the nonnegative transverse derivatives, the remaining density is

```math
 |\Phi_x|_G^2+2b\lambda\,\mathrm{Im}(\Phi^\dagger\Phi_x)+2V_\infty-\lambda^2 S .
 \tag{3}
```

Every longitudinal slice of a smooth compact trial traces a closed curve through zero. The arithmetic–geometric mean applied to the first and last terms of (3) proves sufficiency of (2).

Conversely, orient any violating loop to make the middle term negative. Use arc length in $G$ and reparametrize with speed $`|\Phi_x|_G=\sqrt{2V_\infty-\lambda^2S+\epsilon}`$. The integral of the first and last terms approaches twice the right side of (2) as $\epsilon\downarrow0$, by dominated convergence on the finite curve. Fix a small positive $\epsilon$ giving negative action. Repeat this loop many times and join the ends to zero with two fixed finite-cost paths. The longitudinal action is then negative. A broad transverse cutoff multiplies it by a factor proportional to the transverse area while the transverse derivative cost stays bounded by scaling. Such trials have finite positive charge because the action is negative. This proves necessity.

The loop is a path through internal field values, parameterized by spatial position. Equation (2) is an exact variational description, leaving an optimization over shapes at general $b$.

## 3 · Single-wave prediction and a test of its optimality

Write $z=Y/S$, $r_z=\sqrt{z(1-z)}$, $C_z=1+3z$ and

$$
 M_z=2-2r_z-2\gamma r_z^2,\qquad h(z)=M_z(1-s/C_z).
$$

Here $M_z$ is a scalar mass coefficient in the potential. For fixed $z$, equal phases minimize the potential. Consider a constant vector $(\sqrt{1-z},\sqrt z)$ rotating as $e^{-ikx}$. Twice the minimized action (3) per unit intensity becomes

$$
 (C_z-s)k^2-2b\lambda k+M_z-\lambda^2 .
$$

Its minimum over $k$ occurs at $k_z=b\lambda/(C_z-s)$ and equals $M_z-\lambda^2 C_z/(C_z-s)$. Hence the best rate from a single common spatial wave number is $\min_z\sqrt{h(z)}$. Broad smooth cutoffs remove the infinite-volume idealization. The excess gradient cost divided by volume tends to zero. Transverse wave numbers only add cost.

The same calculation with $\gamma=0$ and Fourier decomposition of the quadratic model gives its threshold $\tau$. Its minimum occurs in $`0<z<1`$ because the mixing term $-2r_z$ lowers the value on moving inward from either endpoint. At this fraction $\gamma>0$ strictly lowers $h$. Thus $\Lambda\le\min_z\sqrt{h(z)}<\tau$ at every $b<1$, which with (1) places all sufficiently large $q$ in the bound regime.

**A sufficient certificate for exactness.** For a candidate fraction $t\in(0,1/2]$ set

$$
 D=(1-2t)(1+2\gamma r_t),\qquad
 s=\frac{D C_t^2}{D C_t+3r_t M_t},\qquad
 \lambda=\sqrt{h(t)}.
 \tag{4}
$$

This parametrizes the stationarity condition $h'(t)=0$. Suppose

```math
 L_*=\frac{3D(C_t-s)}{(4-s)(1-s)}\le1 .
 \tag{5}
```

Then $\Lambda=\lambda$. The proof uses a quadratic bound in physical space before Fourier transformation. Replace the term $-2\gamma XY/S$ in $2V_\infty$ by $-2\gamma[t^2 X+(1-t)^2Y]$. The discarded nonnegative residual is exactly $2\gamma(Y-tS)^2/S$. In each Fourier mode of fast fraction $z$, the new mass coefficient is bounded below by

$$
 m(z)=M_z-2\gamma(z-t)^2 ,
$$

with equality at equal phases. By the calculation of the optimal wave number, it suffices to show $m(z)\ge f(z)=\lambda^2 C_z/(C_z-s)$ for all $z$.

At $t$ the functions and derivatives agree, with $m'(t)=-D/r_t=-3s\lambda^2/(C_t-s)^2$. Their exact remainders after subtracting this common tangent are

```math
\begin{aligned}
 m(z)-m(t)-m'(t)(z-t)
 &=\frac{(z-t)^2}{r_t\big(\sqrt{z(1-t)}+\sqrt{t(1-z)}\big)^2},\\
 f(z)-f(t)-f'(t)(z-t)
 &=\frac{9s\lambda^2(z-t)^2}{(C_t-s)^2(C_z-s)} .
\end{aligned}
```

The first identity follows by rationalizing the difference of the two square roots, with the value at $z=t$ given by continuity. Weighted Cauchy–Schwarz yields

$$
 \frac{\big(\sqrt{z(1-t)}+\sqrt{t(1-z)}\big)^2}{C_z-s}
 \le\frac{1-t}{4-s}+\frac t{1-s}
 =\frac{C_t-s}{(4-s)(1-s)} .
$$

The second remainder is at most $`L_*`$ times the first. This proves the certificate. A failed certificate alone would leave the single-wave prediction undecided.

## 4 · Two speed ranges with a definite answer

The following bounds apply throughout $0<\gamma<1/2$. They give sufficient ranges. They do not locate the exact transitions.

**Slow motion, $0\le s\le0.49$.** The right side of (4) is continuous as a function of $t$, vanishes at $1/2$ and exceeds $0.49$ at $t=0.4$. Indeed $D\ge0.2$ there and $3r_tM_t\le6r_t(1-r_t)\le1.5$. Choose a solution in $[0.4,0.5]$. The expression $(1-2t)(C_t-s)$ decreases on that interval. Since $1+2\gamma r_t\le1.5$,

```math
 L_*\le 0.9\,\frac{2.2-s}{(4-s)(1-s)}<0.87 ,
```

where the fraction increases with $s$ by the partial fractions above.

**Approach to the slower front, $0.95\le s<1$.** Use $`0<t\le0.0001`$. Equation (4) gives

$$
 \frac{1-s}{r_t}=\frac{3[M_t-(t/r_t)DC_t]}{DC_t+3r_tM_t}>5.4 .
$$

For this bound $M_t\ge1.9799$, $t/r_t<0.01001$, $DC_t<1.011$ and $3r_tM_t\le0.06$. Hence $1-s>0.05$ at $t=0.0001$ and tends to zero at the other end. Choose a solution for each specified $s$. Then $D\le1+a/5.4$, $t<0.035a^2$ and

```math
 L_*=\frac{D(1+3t/a)}{1+a/3}
 \le \frac{(1+a/5.4)(1+0.105a)}{1+a/3}<1 .
```

The [rational checks](beats.py) verify the numerical guards in both arguments.

**What moves with the record.** In either strict range, as $q\to\infty$ the minimizing states satisfy

$$
 \frac{Q_u}{q}\longrightarrow 1-t,\qquad
 \frac{Q_v}{q}\longrightarrow t,\qquad
 \frac{P}{q}\longrightarrow k_t,\qquad
 \frac{E}{q}\longrightarrow\Lambda+b k_t .
 \tag{6}
$$

To justify the limits, divide fields and velocities by $\sqrt q$. They are bounded in the energy space for fixed $b$. The normalized homogeneous action at $\lambda=\Lambda$ tends to zero by (1), so the nonnegative quadratic form of the certificate and the velocity square both tend to zero. In Fourier variables the quadratic form after the velocity minimization has just one zero direction. Equality requires $z=t$, aligned phases, zero transverse wave number and $k=k_t$, with convention $e^{-ikx}$. Strictness in (5) ensures all other fractions cost strictly more.

Away from the zero wave vector the smallest eigenvalue of the symbol is bounded below on compact sets disjoint from the zero, and grows at least quadratically at large wave number since $G,H$ are positive definite. Thus the normalized fields concentrate in wave number at $k_t$ with transverse wave number zero, including the gradient norm. At that point the nonzero eigenvalue is positive. Continuity of the matrix and shrinking the neighborhood force the orthogonal projection to the complement of $(\sqrt{1-t},\sqrt t)$ to vanish in squared norm. Consequently $\Phi_x+ik_t\Phi=o(\sqrt q)$ and $\pi-i(\Lambda+b k_t)\Phi=o(\sqrt q)$ in $L^2$. Inserting these facts into $Q=q$ and the momentum formula gives (6). This is a concentration statement in Fourier space. It does not assert a finite-energy plane wave.

**Curvature of the clock law.** At low speed put $A=1-\gamma/2$, $B=2(1+\gamma)$, $C=5/2$ and $y=1/2-t$. Then $M_t=A+B y^2+O(y^4)$ and $C_t=C-3y$. The stationary branch is smooth near $s=0$ since $h''(1/2)=2B$ there. Expanding (4) gives $y=3As/(2BC^2)+O(s^2)$ and

$$
 \frac{\Lambda(b)^2}{\Lambda(0)^2}
 =1-\frac{b^2}{C}-\frac{9A}{4BC^4}b^4+O(b^6).
 \tag{7}
$$

A single metric clock law with adjustable constant speed $c$ would give $1-b^2/c^2$ for this squared ratio in these coordinates. Fitting its leading coefficient leaves the fourth-order deviation. At the opposite end $r_t=a/6+O(a^2)$ from (4), so $t=a^2/36+O(a^3)$ and $\Lambda^2=2a-a^2/6+O(a^3)$. The faster field carries a vanishing fraction in this second limit. These expansions take the large-charge limit at fixed speed first. They concern the variational clocks defined here.

## 5 · An exact two-wave counterexample between the ranges

Choose

$$
 \gamma=\frac14,\qquad s=\frac{4729296}{6907289},\qquad
 t=\frac1{101},\qquad \lambda^2=\frac{420077780}{697636189}.
$$

These satisfy (4). For $p=\sqrt{z/(1-z)}$, direct multiplication gives

$$
 h(z)-\lambda^2=
 \frac{(10p-1)^2(c_0+c_1p+c_2p^2+c_3p^3+c_4p^4)}
 {1395272378(1+p^2)^2(1+4p^2)}
$$

with coefficients $(39753612,-84836932,78351291,-80733592,58909212)$. The quartic is positive because $c_0,c_4>0$ and $c_2>c_1^2/(4c_0)+c_3^2/(4c_4)$, by completing two squares. The limit at $z=1$ is also strictly positive for the difference. Therefore $\lambda$ really is the best single-wave rate.

Now take $z=1/2$, $\epsilon=1/4$ and the spatial profile

$$
 \Phi(x)=\frac{(10,1)}{\sqrt{101}}e^{-ik_t x}
 +\epsilon\frac{(1,1)}{\sqrt2}e^{-ik_z x},\qquad
 k_j=\frac{b\lambda}{C_j-s},\qquad
 \pi=i\lambda\Phi-b\Phi_x.
$$

The spatially averaged charge per volume is $\lambda J$ with $J=C_t/(C_t-s)+\epsilon^2 C_z/(C_z-s)>0$. Averages below are over one period of the phase difference. Only the relative phase enters these quadratic and potential terms.

Use the tangent quadratic form from §3, retaining the discarded term exactly. The first wave has zero quadratic action and the cross terms average to zero. The second wave contributes to **twice** the homogeneous action per volume, divided by $\epsilon^2$,

$$
 B_0=\frac78-\frac12(1/2-t)^2-\lambda^2\frac{5/2}{5/2-s}
 =-\frac{76084009641}{1023276713812}.
$$

The residual is $(Y-tS)^2/(2S)$ before division by $\epsilon^2$. Here $S\ge(1-\epsilon)^2$ and

```math
 Y-tS=\epsilon^2(1/2-t)+2\epsilon\,r_t\frac9{\sqrt{202}}\cos((k_z-k_t)x).
```

Using the mean square of cosine, the averaged residual divided by $\epsilon^2$ is at most

$$
 B_1=\frac{\epsilon^2(1/2-t)^2+2r_t^2(81/202)}
 {2(1-\epsilon)^2}=\frac{167589}{8242408}.
$$

Their sum is below $-0.054$. Multiplying fields and velocities by a broad smooth real cutoff gives admissible trials with the same limiting averaged ratio. Indeed all terms without cutoff derivatives scale with its square and periodic averaging, while derivative errors divided by volume tend to zero. Therefore

$$
 \Lambda\le\lambda+\frac{\epsilon^2(B_0+B_1)}{2\lambda J}
 <\frac{1199}{1200}\lambda .
 \tag{8}
$$

The [exact certificate](beats.py) checks the polynomial identity, the signs and the last strict bound with fractions. The state in (8) is a trial. It supplies an upper bound without asserting that either the trial or a pure two-wave state solves the field equations.

## 6 · The bandwidth cannot shrink to zero

At the same parameters let $N=\int S$ and

```math
 \sigma=\min_{k\in\mathbb R}\frac{\|\Phi_x+ik\Phi\|_2}{\sqrt N}.
```

This is the root mean square longitudinal wave-number deviation from the best common centre. For any state with $F_b\le\lambda q$, $N\le\lambda q/\alpha$ and $`\|\Phi_x\|_2^2\le2\lambda q/a`$. The minimizing $k$ satisfies $`|k|\sqrt N\le\|\Phi_x\|_2`$.

In (3) replace $\Phi_x$ by $-ik\Phi$. The resulting expression is pointwise nonnegative by the single-wave bound, for every local fraction and relative phase. Restore $R=\Phi_x+ik\Phi$. The discarded quadratic term in $R$ is nonnegative, while the two cross terms in the integrated expression can reduce it by at most $`2(4|k|+b\lambda)\sqrt N\,\|R\|_2`$ since $d\le4$. Dropping the positive velocity square, transverse cost and saturation correction is permissible. Thus

$$
 \lambda-\frac{F_b}{q}
 \le\lambda\left(4\sqrt{\frac{2}{a\alpha}}+\frac{b\lambda}{\alpha}\right)\sigma.
$$

By (1) and (8), every sufficiently large minimizing state obeys

$$
 \sigma>\frac{1}{1200\big(4\sqrt{2/(a\alpha)}+b\lambda/\alpha\big)} .
$$

This strict lower bound and the vanishing bandwidth in §4 describe two qualitatively different regimes within one model. The model supplies the spatial metric, lab time, potential and phase symmetry. It shows a moving bound phase need not have a universal metric rate. Deriving a universal rate for actual physical clocks would require further hypotheses or a different dynamics.
