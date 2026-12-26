# A two-way echo with both antennas on the slow field

**Daniel John Murray · The Bounded Observer · R218 · Analytical draft for review**

[Guide](README.md) · [Propagation calculation](Front.md)

Can a moving observer query a remote body and read its answer when neither antenna nor body couples directly to the faster field? In this model the answer is yes. Both legs lie outside the slower cone. The body has an unknown sign and sends no signal by itself. The returned signal depends on the product of a fresh challenge and the sign. Its strength has a severe penalty at short times.

## 1 · The experiment

Use dimensionless lab units in three spatial dimensions, two real fields initially zero, and

```math
 \begin{aligned}
 (\partial_t^2-\Delta+2)u-v &= q J_h+\lambda B w u,\\
 (\partial_t^2-4\Delta+2)v-u&=0.
 \end{aligned}
```

Here $q=\pm1$ is a query chosen at departure, $B=\pm1$ is a pre-existing property of the remote body, and $0<\lambda\le1/2$ is fixed. The local susceptibility $w$ is nonnegative, bounded by one and confined to the body. The sign $B$ describes which of two types of material occupies the same region. No part of the query or detector protocol depends on it. First allow a prescribed body. Section 6 gives a local model with recoil and the same constitutive law for both alternatives.

An observer travels at speed $0\le b<1$ along axis $e_1$. Rotation covers any direction. Write $e_2$ for a perpendicular unit vector. Choose

```math
 \epsilon=1/200,\quad \delta=1/25,\quad 0<h\le1/3,\quad
 T=2(1+\delta)h,\quad y_b=\sqrt{1.6^2-(1+\delta)^2 b^2}.
```

The sites, expressed as time and position pairs, are

| Event | Time | Position |
| --- | --- | --- |
| Departure | $0$ | $0$ |
| Source centre | $\delta h$ | $0$ |
| Body at mid-trial | $(1+\delta)h$ | $b(1+\delta)h e_1+y_b h e_2$ |
| Detector centre | $(2+\delta)h$ | $b T e_1$ |
| Final report | $T$ | $b T e_1$ |

The source and detector occupy small lab patches. The body occupies a moving tube of radius $\epsilon h$ about $X_b(t)=b t e_1+y_b h e_2$. Require $w=1$ within radius $\epsilon h/8$ of that line during $|t-(1+\delta)h|<\epsilon h$. One example is a smooth profile $w=W((x-X_b(t))/h)$ equal to one on the inner ball and zero outside the outer ball. All sampling and interaction sites fit in a ball of radius $2h$ in coordinates $x-bt e_1$. The transverse offset is allowed to vary with $b$ and lies between $1.21 h$ and $1.6h$. This is a family of placements.

Choose fixed smooth nonnegative bumps $j,d$ supported on $|s|<\epsilon$, $|z|<\epsilon$. Set $`\|j\|_{L^1_s L^2_z}=\|d\|_{L^2_{s,z}}=1`$, and write $`J_*=\int j>0`$, $`D_*=\int d>0`$ for their space-time integrals. Use

$$
 J_h(t,x)=h^{-5/2}j(t/h-\delta,x/h),\qquad
 D_h(t,x)=h^{-2}d(t/h-2-\delta,(x-bT e_1)/h).
$$

Consequently $`\|J_h\|_{L^1_t L^2_x}=1`$ and $`\|D_h\|_{L^2_{t,x}}=1`$. The scalar report is $\langle D_h,u\rangle$ with pairing over space-time. No point source or point detector occurs. Prefix and suffix windows provide slack for ordinary local control. Each source cell lies inside the unit-speed future of departure, and each receiver cell inside the unit-speed past of the final report. Indeed $\epsilon<\delta-\epsilon$. The finite apertures and these short local control lines are supplied instruments. They do not extend to the body.

## 2 · Why neither leg can be slow

Let $S,D$ denote the two antenna supports. Let $\Omega$ be the part of the body tube reachable from $S$ and able to reach $D$ with speed at most two. Every succession of interactions that contributes to the report has all its body events in $\Omega$, by transitivity of the speed-two cone.

For an event in $\Omega$ take any causal leg between the event and an antenna point. In units of $h$ let the time length be $a$ and distance be $r$. Changing the antenna time by at most $\epsilon$, its position by at most $\epsilon$, and the body position by at most $\epsilon$ gives

$$
 \left|r-\sqrt{b^2(a+\delta)^2+y_b^2}\right|\le3\epsilon.
$$

This holds for either direction. When $a\le1$ the radical is at least $\sqrt{1.4784+a^2}$. Since $r\le2a$, this implies $a>2/3$ by squaring. When $a\ge1$ the radical is at least $1.6$. The opposite leg also needs more than $2/3$ and the sum is at most $2+2\epsilon$. Hence

```math
 2/3<a<1.35,\qquad 1.1<r/a\le2.
```

All relevant events in $\Omega$ lie in a time interval of length less than $h$, since the earliest and latest times are bounded by $(\delta-\epsilon+2/3)h$ and $(2+\delta+\epsilon-2/3)h$. On the inner cylinder described in §1 every point of either antenna gives $0.99\le a\le1.01$ and $1.585\le r\le1.615$. Therefore each ratio there lies between $1.1$ and $1.65$, strictly inside the speed-two cone. Even the entire body tube is outside the unit-speed two-way diamond of the starting and finishing events. Its transverse offset alone exceeds $T/2$.

## 3 · A signed echo with all rescatterings included

Let $G$ be the retarded unperturbed response from $u$ to $u$. By [the propagation calculation](Front.md), at speed $s=|x|/t$ between one and two and $`0<t\le1`$,

$$
 \left(1-\frac{t^2(1-s^2/4)}4\right)L(t,s)\le G(t,x)\le L(t,s),
 \qquad L(t,s)=\frac{t^2(2-s)^3}{432\pi s}.
$$

There is no surface measure at speed two. Thus on relevant antenna legs the kernel is between zero and $U h^2$, and on all inner-cylinder legs at least $g h^2$, where

```math
 U=\frac{1.35^2\,0.9^3}{432\pi\,1.1},\qquad
 g=\frac{3(0.99)^2(0.35)^3}{4\cdot432\pi\,1.65}.
```

Work first with $q=1$. Write $`a_0=G*J_h`$ and $`d_0=G^*D_h`$ restricted to $\Omega$, where the star in $`G^*`$ denotes the adjoint of retarded convolution. On $\Omega$ they are nonnegative and bounded above respectively by $`U J_* h^{7/2}`$ and $`U D_* h^4`$. On the inner cylinder the same expressions with $g$ are lower bounds. The powers include the antenna volume elements.

Let $K$ multiply a function on $\Omega$ by $w$, extend by zero, convolve with $G$ and restrict back to $\Omega$. Its space-time $L^2$ norm as an operator is at most $h^2/2$. To see this, at each spatial Fourier frequency $k$ the free matrix is

```math
 H(k)=
 \begin{pmatrix}|k|^2+2&-1\\-1&4|k|^2+2\end{pmatrix}\ \ge I.
```

The impulse propagator $\sin(\tau\sqrt H)/\sqrt H$ has matrix norm at most $\tau$ for $\tau\ge0$. Spatial Plancherel and the time convolution bound $`\int_0^h \tau\,d\tau=h^2/2`$ prove the assertion, including all near-field and front terms between successive body interactions.

For $m_B=\langle D_h,u_B\rangle$ and unperturbed reference $`m_0=\langle D_h,G*J_h\rangle`$, the exact formula is

$$
 m_B-m_0=\lambda B\langle d_0,w(I-\lambda B K)^{-1}a_0\rangle .
$$

This follows from the forced equation and restriction to the relevant tube. The inverse exists by the norm bound. Let $V_\epsilon=4\pi\epsilon^3/3$ and put

```math
 c_0=g^2J_*D_*\,2\epsilon V_\epsilon/8^3,\qquad
 C_0=U^2J_*D_* V_\epsilon,\qquad \rho=\lambda h^2/2 .
```

The inner cylinder and full tube volume bounds give

```math
 c_0 h^{23/2}\le\langle d_0,w a_0\rangle
 \le \|d_0\|_2\|a_0\|_2\le C_0 h^{23/2}.
```

The omitted terms in the inverse after its identity term contribute in absolute value at most $C_0 h^{23/2}\rho/(1-\rho)$ inside the pairing. Choose a **single positive** $h$ satisfying

$$
 h\le1/3,\qquad \rho\le c_0/(2C_0+c_0).
$$

The constants are independent of $b$. Thus for the actual query sign $q$ and measurement $m(q,B)$,

```math
 \boxed{\qquad
 \tfrac12\lambda c_0 h^{23/2}
 \le B\big(q\,m(q,B)-m_0\big)
 \le 2\lambda C_0 h^{23/2}.
 \qquad}
```

The direct query field can reach the detector. Subtracting its known response is essential. This reference depends on the protocol and velocity and is independent of $B$. The body term vanishes if the challenge is turned off, and changes sign with the challenge. No recorder at the body has to know $q$ in advance. For a prescribed linear body the order $h^{23/2}$ is two-sided for this family, under the stated source and readout normalizations.

## 4 · Readout and cost

For fixed $\lambda,h$, the sign test above tolerates a combined error smaller than $\lambda c_0 h^{23/2}/2$ from the reference, source calibration and final reading. An additive field error of space-time $L^2$ norm $r$ changes the report by at most $r$ because the detector has norm one. The two field histories differ over the receiver aperture by at least $\lambda c_0 h^{23/2}$ in that norm. With scalar Gaussian noise of standard deviation $\sigma$ and perfect calibration the success probability in either case is at least $\Phi(\lambda c_0 h^{23/2}/(2\sigma))$, with $\Phi$ the standard normal cumulative distribution. The noise and gain can be fixed across velocities.

These estimates can be extremely small. Here $c_0/C_0$ is about $4.88\times10^{-9}$. For example $\lambda=10^{-8}$ and $h=1/3$ satisfy the proof's sufficient inequalities. They also hold for $\lambda=1/2$ and $h=0.00009$. Neither choice is a design recommendation. The lower bound guarantees a positive margin. It says little about practical discrimination at realistic noise.

Let $E$ be the lab energy without the tag term,

```math
 E=\tfrac12\int (u_t^2+v_t^2+|\nabla u|^2+4|\nabla v|^2+2u^2+2v^2-2uv)\,d^3x .
```

It bounds half the sum of squared time derivatives and amplitudes in $L^2$. By multiplication of the equations by the velocities,

```math
 E'\le \sqrt{2E}\|J_h\|_2+\lambda E,\qquad
 \sup_{[0,T]}\sqrt{2E}\le e^{\lambda T/2}.
```

In particular the total absolute work delivered to the bare waves by the prescribed interaction is bounded by $\lambda T\sup E$, and the integrated absolute source work by $\sqrt{2\sup E}$. Prescribing a moving potential also involves mechanical power $-\lambda B\int w_t u^2/2$. For a comoving profile its magnitude is at most $`\lambda b\|u\|_2\|\partial_1 u\|_2\le\lambda E`$ by integration by parts. Silence without a query allows exchange of energy with a moving body. The mechanical estimate would need new assumptions for arbitrary time modulation. These bounds include radiation outside the apparatus. Define $`P=-\int(u_t\partial_1 u+v_t\partial_1v)\,d^3x`$. Then $|P|\le E$, so the moving energy including the tag potential,

```math
 F_b=E-bP-\tfrac12\lambda B\int w u^2\,d^3x,
```

is bounded above by $(2+\lambda)E$. It is nonnegative by completing the squares and using $2u^2+2v^2-2uv\ge u^2+v^2$. A stationary comoving profile satisfies $(\partial_t+b\partial_1)w=0$. In that case multiplication by the moving time derivatives gives $`F_b'=\int qJ_h(\partial_t+b\partial_1)u\,d^3x`$, so after the source stops $F_b$ is conserved. Thus $T\sup F_b$ is bounded independently of velocity. This argument alone leaves the prescribed body's mechanical cost unspecified.

## 5 · Which premise changed?

The R217 budget result required every sample of a component to be reachable in both directions through that component's own principal cone. Even with material and instrumentation restricted to $u$, the full coupled solution violates that access rule. An uncoupled speed-one field would give exactly zero dependence of the terminal report on this body, for every $b$ in the trial. Each possible scattering event is outside its diamond. The distinction between a characteristic speed and the support of a measured response has a direct experimental consequence in the model.

There are other differences as well. The question here is recovery of one remote sign through one antenna channel. R217 asks for a prescribed discrimination margin through each component separately. The trial uses an external query, and the prescribed body adds a spatially varying interaction. Consequently the echo does not contradict the original theorem. It tests a proposed justification of its access premise. Separate coupling at the ports is insufficient to justify that premise.

## 6 · Extension with mobile matter and conserved total energy

A rigid moving coefficient is unnecessary. Here is an alternative **within an enlarged classical model**. It introduces material particles, a specified dispersion and a specified interaction. It makes no claim that the two wave equations alone derive matter. The advantage is local recoil, with no instantaneous communication across the body.

Let the two possible species have signs $\sigma=\pm1$. Give each a collisionless nonnegative phase-space density $f_\sigma(t,x,p)$, spatial density $`n_\sigma=\int f_\sigma\,d^3p`$, and the local single-particle Hamiltonian

$$
 H_\sigma(t,x,p)=K_m(p)-\tfrac12\sigma\lambda u(t,x)^2.
$$

Take $K_m(p)=\sqrt{1+|p|^2}$ for definiteness. Its velocity $V_m=\nabla_p K_m$ has norm bounded by one and bounded derivatives of all orders. Replace $B w$ by $\sum_\sigma \sigma n_\sigma$ and $qJ_h$ by $\alpha qJ_h$ with a small fixed $\alpha>0$. The transport equations are

$$
 \partial_t f_\sigma + V_m(p)\cdot\nabla_x f_\sigma
 + \sigma\lambda u\nabla_x u\cdot\nabla_p f_\sigma=0.
$$

Only species $B$ is present initially. Its nonzero datum is

```math
 f_B(0,x,p)=W((x-X_b(0))/h)\,\eta(p-p_b),
 \qquad p_b=b e_1/\sqrt{1-b^2}.
```

Take $0\le W\le1$ smooth with plateau one on radius $\epsilon/4$ and support in radius $\epsilon/2$. Choose a smooth nonnegative probability bump $\eta$ with support radius $r$ so small that $`2.08\,r\sup\|D V_m\|<\epsilon/16`$. All particles have speed at most one. The density $w$ from free transport of this datum is bounded by one, supported inside the required tube and identically one on the required inner cylinder. Indeed the free displacement relative to $X_b(t)$ differs from its initial value by at most $`Tr\sup\|D V_m\|`$. Thus the prescribed calculation applies to the linearization at zero probe amplitude.

### A uniform small-amplitude estimate

Fix $h,\lambda$ as in §3. All constants in this paragraph can depend on them, the profiles and a fixed integer $s\ge7$. They are independent of $b,q,B$. Translate momentum to $p-p_b$. The initial Sobolev norms are uniform and velocity derivatives remain uniformly bounded. Write $Z(t)$ for the sum of $`H^{s+1}_x`$ norms of the fields and $H^s_x$ norms of their time derivatives, and $Y(t)$ for the $H^s_{x,p}$ norm of the occupied distribution. As long as translated momenta remain in a fixed ball, integration over $p$ gives $`\|n_B\|_{H^s_x}\le C Y`$ by Cauchy–Schwarz. The energy estimates are

```math
 \begin{aligned}
 Z(t)&\le C\alpha\|J_h\|_{L^1_tH^s_x}
        + C\int_0^t(1+Y)Z\,d\tau,\\
 Y(t)&\le Y(0)+ C\int_0^t(1+Z^2)Y\,d\tau,\qquad
 |p(t)-p(0)|\le C\int_0^t Z^2\,d\tau.
 \end{aligned}
```

For the first inequality commute spatial derivatives through the wave equations, bound $n_Bu$ by the Sobolev product inequality and use positivity of the free mass matrix. For the second, the leading transport terms integrate to zero by zero phase-space divergence. Derivatives on $V_m$ are bounded. For derivatives on the force use $`\|u\nabla u\|_{H^s_x}\le C Z^2`$. One may cut this force off in momentum beyond a larger translated ball for the commutator estimate. The differentiated products involving a derivative on the force and one on $f_B$ are controlled in $H^{s-1}$ since $s-1>6/2$. The momentum inequality follows along characteristics.

Bootstrap $Z\le1$ and momentum displacement at most one. The estimates give bounded $Y$, then $Z\le C\alpha$ and displacement at most $C\alpha^2$, closing both bounds for small $\alpha$. For existence, iterate linear transport in the preceding fields and linear wave evolution with the preceding density and field product on the right. These estimates bound the iterates on a common short interval. Differences satisfy the same integral estimates one derivative lower with forcing bounded by a constant times the preceding differences. In particular the transport difference term is a force difference times $\nabla_p f$ and costs that single derivative. The integrated estimate is a contraction on sufficiently short intervals in these lower norms. The uniform upper bounds pass by weak compactness. Restarting with the bounds above covers $[0,T]$. Finite propagation and bounded characteristic speeds keep the spatial supports bounded.

Subtracting free transport, the remaining source is $-B\lambda u\nabla u\cdot\nabla_p f_B$, of order $\alpha^2$ in $`H^{s-1}_{x,p}`$. Hence $n_B-w=O(\alpha^2)$ in $`H^{s-1}_x`$, uniformly on the trial. In particular $n_B\le 3/2$ for small enough $\alpha$. The momentum and position correction also keeps the material in the outer tube by the unused geometric margin. Subtract the prescribed wave solution with the same free-streaming $w$ and drive $\alpha qJ_h$. The extra term $\lambda B(n_B-w)u$ is of order $\alpha^3$ in $L^1_tL^2_x$. The §4 energy estimate with this drive bounds the resulting detector correction by $C\alpha^3$.

Thus one sufficiently small positive $\alpha$, independent of $b$, gives the actual recoil-model margin

```math
 B(q\,m_{\rm mobile}(q,B)-\alpha m_0)
 \ge \tfrac14\alpha\lambda c_0 h^{23/2}.
```

The choice here comes **after** fixing $h$. The proof supplies no uniform recoil asymptotic for a fixed nonzero drive as $h$ tends to zero.

### Cost including matter

The total energy and longitudinal momentum are

```math
 E_{\rm tot}=E+\sum_\sigma\int H_\sigma f_\sigma\,d^3x\,d^3p,\qquad
 P_{\rm tot}=P+\sum_\sigma\int p_1 f_\sigma\,d^3x\,d^3p.
```

The material energy derivative is the integral of $\partial_t H_\sigma$ against $f_\sigma$, cancelling the interaction term in the field energy derivative. The material momentum derivative similarly cancels the field force by the transport equation. Thus

```math
 (E_{\rm tot}-bP_{\rm tot})'=\int \alpha q J_h(\partial_t+b\partial_1)u\,d^3x .
```

This conserved quantity after the drive is nonnegative since $K_m-bp_1\ge0$ and $\lambda n_B\le3/4$. Initially the material cost per particle is at most $\sqrt{1-b^2}+2r$, by the velocity bound. Total particle number is fixed. The source contributes uniformly bounded work by the estimates above. This proves a uniform cap on $T\sup(E_{\rm tot}-bP_{\rm tot})$ including the moving body. Its lab energy is finite for each velocity but diverges as $b$ tends to one for this dispersion.

If a uniform lab cap is of interest the model choice can also be changed explicitly. Take $`K_m(p)=2+\int_0^{|p|}g_m(z)\,dz`$ with smooth nondecreasing $g_m$ equal to $z$ near zero and equal to one from $2$ onwards. Such a function is obtained by integrating a nonnegative smooth cutoff equal to one near zero, supported in $[0,2)$ and of integral one. Then $K_m\ge |p|$, speeds are at most one and each $b$ is attainable with $|p_b|\le2$. The same proof applies, with bounded lab energy too. This extra dispersion is a mathematical example only.

The optional matter model does not derive an autonomous source, a clock or a detector. Its uniform result concerns a supplied finite-energy query and a calibrated measurement with a fixed tolerance. The proof leaves open whether an instrument built entirely from the same dynamics could maintain that tolerance.
