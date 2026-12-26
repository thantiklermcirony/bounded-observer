# The minimum charge for a moving record

**Daniel John Murray · The Bounded Observer · R216 · Analytical supplement for review**

[Guide](README.md) · [Moving minimizers and the field equations](Motion.md)

Consider the mixed model with $\ell=1$. For each fixed speed $0\le b<1$ and $0<\gamma<1/2$ there is a positive finite threshold $q_c(b,\gamma)$. Below it there is no minimizer at that charge. At and above it there are moving minimizers, orbitally stable as a set at each fixed charge. Both laboratory charges have the same strict sign on each such state, even though only their sum is conserved on general solutions.

The required charge grows without bound as the speed approaches the slower wave front. In fact, writing $a=1-b^2$, we obtain

```math
 10^{-15}\gamma^{-3/2}a^{-3}\ \le\ q_c(b,\gamma)
 \le\ 2\cdot256^3\gamma^{-3/2}a^{-3}
 \quad(0<a\le10^{-8}).
```

The constants are conservative. The exponent is sharp for this constrained minimization problem. Failure to minimize does not exclude other travelling solutions.

## 1 · Conventions and the linear threshold

Write $x=|u|^2$, $y=|v|^2$, $S=x+y$, $W=xy/(1+S)$ and $V=S/2+|u-v|^2/2-\gamma W$. Let $\Phi=(u,v)$, $\Pi=(\pi_1,\pi_2)=\partial_t\Phi$ and $\partial_1$ be the longitudinal derivative. The two speeds are $c_1=1,c_2=2$. Set $D_1=a$, $D_2=d=4-b^2$. Spatial integrals are over $\mathbb R^3$. Put

```math
\begin{aligned}
 E &= \tfrac12\sum_i\int (|\pi_i|^2+c_i^2|\nabla\phi_i|^2)+\int V,\\
 P &= -\sum_i\mathrm{Re}\int\bar\pi_i\,\partial_1\phi_i,\qquad F_b=E-bP,\\
 Q_i &= \mathrm{Im}\int\bar\phi_i\pi_i,\qquad Q=Q_1+Q_2,\qquad I(q)=\inf_{Q=q}F_b .
\end{aligned}
```

By complex conjugation it suffices to take $q>0$. Write $M_i=\int|\phi_i|^2$, $M=M_1+M_2$, $J_i=\mathrm{Im}\int\bar\phi_i\partial_1\phi_i$, $J=J_1+J_2$. The linear threshold $\tau$ is the infimum of $(F_b+\gamma\int W)/Q$ over $Q>0$. In unitary Fourier coordinates $(k,\xi)\in\mathbb R\times\mathbb R^2$ with $\partial_1$ represented by $ik$, completion of the velocity square gives

```math
\begin{aligned}
 G&=F_b-\tau Q+\gamma\int W\\
 &=\tfrac12\|\Pi+b\partial_1\Phi-i\tau\Phi\|_2^2+
 \tfrac12\int \widehat\Phi^*
 \begin{pmatrix}A&-1\\-1&D\end{pmatrix}
 \widehat\Phi\,dk\,d\xi ,\\
 A&=2-\tau^2+2\tau bk+ak^2+|\xi|^2,\qquad
 D=2-\tau^2+2\tau bk+dk^2+4|\xi|^2 .
\end{aligned}
```

The matrix is positive semidefinite. Otherwise a narrow Fourier packet with the velocity square zero would have negative $G$, impossible for either sign of $Q$. Its smaller eigenvalue vanishes at some finite $`(k_*,0)`$, since at fixed $b<1$ the symbol grows quadratically at infinity and uniform strict positivity would permit increasing $\tau$. The minimum occurs at $\xi=0$, with $`k_*\le0`$ by reflection. Completing the squares separately after removing the nonnegative alignment energy gives $\tau\ge\sqrt a$. Testing only the first component gives $\tau\le\sqrt{2a}$. In the second test the mass squared is two. Equivalently $`A(k,0)=(\sqrt a\,k+b\tau/\sqrt a)^2+2-\tau^2/a`$ must be nonnegative.

The eigenvector at the zero has two nonzero entries. A smooth real envelope dilated over all three coordinates multiplying this vector and $`e^{ik_* z_1}`$, with $\Pi=i\tau\Phi-b\partial_1\Phi$, has $G$ scaling as length and $\int W$ scaling as volume at fixed amplitude. Its charge is $`(\tau-bk_*)M`$. This gives $I(q)<\tau q$ for all sufficiently large $q$. Taking instead amplitude proportional to the inverse square root of volume gives $I(q)\le\tau q$ for every $q>0$.

## 2 · Why equality is attained at the threshold

Let $`q_c=\inf\{q>0:I(q)<\tau q\}`$. Scaling all fields and velocities by $\sqrt\theta$ multiplies charge and every quadratic term by $\theta$. The additional attraction gained over exact linear scaling is

$$
 \gamma\theta(\theta-1)\int\frac{W}{1+\theta S}>0
$$

for $\theta>1$ when the overlap is positive. The ratio $I(q)/q$ is nonincreasing. Continuity on $q>0$ follows by scaling in both directions with the uniform energy bounds of [Motion](Motion.md). Consequently the strict inequality holds for every $q>q_c$, with equality through $q_c$ if positive.

**A lower bound on overlap.** Fix any finite $q_{\max}>0$. For $`0<Q\le q_{\max}`$ and $F_b\le\tau Q$ the norm is bounded by coercivity and $M\le (8/3)\tau Q$, since $V\ge3S/8$. We show that $G$ and $\int W$ are bounded away from zero uniformly over these states, at fixed $b,\gamma,q_{\max}$.

Let $h_0(k)$ be the smaller matrix eigenvalue at $\xi=0$. The larger one is strictly positive there because the off-diagonal entry is $-1$. The determinant at $\xi=0$ is a polynomial of degree four with positive leading coefficient $ad$. Thus the zeros of $h_0$ are isolated and of order at most four. Near a zero $k_j$ one has $h_0(k)\ge c|k-k_j|^4$ on a small neighborhood. At large $|k|$, $h_0(k)\ge c k^2$. The full matrix dominates $h=h_0(k)+|\xi|^2$ times the identity. For $`0<t\le1`$,

```math
 \int\frac{dk\,d\xi}{(t+h)^2}
 =\pi\int\frac{dk}{t+h_0(k)}\le C t^{-3/4}.
```

The equality integrates the two transverse dimensions. The power follows by scaling $k-k_j=t^{1/4}z$. By Hausdorff–Young and Hölder, componentwise,

```math
 \int W\le C\|\Phi\|_4^4
 \le C\left(\int(t+h)|\widehat\Phi|^2\right)^2
       \int(t+h)^{-2}
 \le C(2G+tM)^2 t^{-3/4}.
```

For the middle bound, write $|\widehat\phi|^{4/3}=[(t+h)|\widehat\phi|^2]^{2/3}(t+h)^{-2/3}$ and cube the integrated estimate. A state with $Q>0$ has $G>0$, since the symbol is positive almost everywhere. If $G\to0$, take $t=G$. The estimate $G\le\gamma\int W\le C G^{5/4}$ is impossible. This also rules out $Q\to0$ because $G\le\gamma M/4$. Hence $q_c>0$. Any minimizer at a smaller positive charge would have $G=\gamma\int W>0$ and scale to strict binding at $q_c$, which is impossible.

**Attainment and stability at equality.** Choose minimizers at $q_n\downarrow q_c$ from the strict regime of [Motion](Motion.md). Their overlap is bounded below by the preceding estimate. Rescaling to exact $q_c$ changes the states by $o(1)$ in the energy norm. This gives a minimizing sequence at equality with overlap bounded below.

Every such sequence is compact modulo translations along a subsequence. Indeed the cube argument and splitting estimates in [Motion](Motion.md) give a nonzero weak limit of charge $p$. Every state of charge $r$ costs at least $\tau r$ for $0\le r\le q_c$, and more than $\tau r$ for negative $r$. To exclude $p<0$ or $p>q_c$ use monotonicity of $I$ at positive charges, evenness, and the strictly positive cost of the nonzero negative-charge part. If $p=0$, the limit has strictly positive energy cost and the remainder already costs at least $\tau q_c$ in the limit. If $`0<p<q_c`$, both parts must meet equality. The weak limit would then have $G=\gamma\int W>0$ and could be scaled up to strict binding at $q_c$, a contradiction. Thus $p=q_c$ and the residual cost tends to zero. Coercivity gives strong convergence.

At $q_c$ a sequence can also spread out with vanishing overlap while approaching the same infimum. For stability use a first exit. Actual minimizers have uniformly positive overlap. The overlap integral is uniformly continuous on norm-bounded sets, so a small fixed neighborhood of the minimizing set has overlap bounded away from zero too. If orbits starting arbitrarily close could exit a sufficiently small such neighborhood, their states at first exit would approach the minimizing energy and charge by conservation. Correcting the charge by a factor tending to one gives a minimizing sequence with overlap still bounded below. The compactness just proved contradicts the fixed exit distance. This works at every sufficiently small exit distance and proves orbital stability of the threshold set.

## 3 · Both laboratory charges keep their sign

At any minimizer, including one at equality, optimizing the velocities gives

$$
 \pi_i=i\omega\phi_i-b\partial_1\phi_i,\qquad
 \omega=(q+bJ)/M,\qquad Q_i=\omega M_i-bJ_i .
$$

The comoving charge density $\mathrm{Im}[\bar\phi_i(\pi_i+b\partial_1\phi_i)]$ is simply $\omega|\phi_i|^2$. The lab charge also contains a phase-gradient term that could in principle matter when $b$ is large. We now bound it. The reduced cost is

```math
 H=\frac{T}{2}+\frac12\sum_i c_i^2\|\nabla_\perp\phi_i\|_2^2
       +\int V+\frac{(q+bJ)^2}{2M},\qquad
 T=\sum_i D_i\|\partial_1\phi_i\|_2^2.
```

Put $B=\int W/(1+S)$. Stationarity under amplitude scaling in $F_b-\omega Q$ gives $\omega q=I(q)-\gamma B$. The right side is bounded below by the moving quadratic cost with both squared masses replaced by $1-\gamma/2$ and alignment dropped. Indeed $W+W/(1+S)\le S/4$. Completing the squares gives

$$
 \omega\ge\sqrt{(1-\gamma/2)a}>0 .
$$

**A change in slope at onset.** At $q_c$ we have $I(q_c)=\tau q_c$ and $\omega=\tau-\gamma B/q_c<\tau$ for every minimizer. In fact,

```math
 I'_-(q_c)=\tau,\qquad I'_+(q_c)=\min_{Q=q_c,\ F_b=I(q_c)}\omega<\tau .
```

The minimum exists by compactness up to translation and continuity. Scale a threshold minimizer to charge $q_c+h$ by multiplying the state by $\sqrt{1+h/q_c}$. Its cost has derivative $\omega$ at zero by the amplitude identity, giving the upper bound on the right difference quotient. Conversely, choose minimizers at $q_c+h$ and scale each down to $q_c$. This gives a lower bound by their own amplitude derivatives up to $O(h)$, uniformly since the second derivatives of $\theta^2 xy/(1+\theta S)$ near $\theta=1$ are bounded by a constant times $S$. As $h\downarrow0$ the compactness argument in §2 gives subsequential limits at threshold, proving the reverse bound. Below onset the left slope is the cost per unit charge of a dispersed packet. There is no minimizing clock below onset whose measured frequency would need to jump.

The common ramp $e^{ik z_1}\Phi$ gives $\sum_iD_iJ_i=-\omega bM$ by differentiation of $H$ at $k=0$. Conjugate both profiles, then apply this common ramp, choosing the optimal velocities again at fixed charge. With $C=\sum c_i^2 M_i$ the resulting difference from $H$ is

$$
 -2qbJ/M+2bqk+Ck^2/2\ge0
$$

for every $k$. For $b>0$ take $k=-2bq/C$ to get $J\le-bqM/C$, equivalently $J\le-b\omega M^2/(aM_1+dM_2)$. Hence

$$
 J_1=(dJ+\omega bM)/3\le0,\qquad Q_1\ge\omega M_1 .
$$

For the fast component dilate both profiles longitudinally by $\phi_i^\lambda(z_1,z_\perp)=\lambda^{-1/2}\phi_i(z_1/\lambda,z_\perp)$. In $H$ only three terms vary, with sum

$$
 T/(2\lambda^2)+(q+bJ/\lambda)^2/(2M)-\gamma\int xy/(\lambda+S).
$$

Differentiation at one gives $T+\omega bJ=\gamma B$. This variation uses explicit integrals and requires no spatial moment assumption. Both masses are positive by the overlap bound. If $J_2>0$, put $L=\omega bM_2+dJ_2$. The common ramp identity gives $-J_1=(\omega bM_1+L)/a$. Therefore

```math
 \frac{\gamma M_2}{4}\ge\gamma B=T+\omega bJ
 \ge\frac{aJ_1^2}{M_1}+\omega bJ_1
 =\frac{-J_1}{M_1}L\ge\frac{\omega b\,dJ_2}{a} .
```

Here $x/(1+S)^2\le1/4$ and Cauchy–Schwarz gives the gradient bound. Thus $bJ_2\le\gamma\omega M_2/[4d(1-\gamma/2)]\le\omega M_2/18$. When $J_2\le0$ the claim follows immediately. At $b=0$ both lab charges equal $\omega M_i$. In all cases

$$
 \boxed{Q_1\ge\omega M_1,\qquad Q_2\ge(17/18)\omega M_2 .}
$$

For $q>q_c$ one can use $M_i\ge\int W\ge(\tau q-I(q))/\gamma$. For $q=q_c$ use the overlap bound in §2. At each fixed $b,q$ the two lower bounds stay strictly positive throughout the minimizing set. Compactness modulo common translations makes the charge tails uniformly small outside a sufficiently large ball about an appropriate centre. Both conclusions extend to a small energy-norm neighborhood by continuity, hence along sufficiently nearby orbits by stability. A moving reader still needs to track that centre. The estimates give no fixed instrument size or noise budget uniform up to $b=1$.

## 4 · A lower bound on the charge at high speed

Assume $`0<a\le10^{-8}`$. Split by longitudinal Fourier coordinate into low $|k|\le 1/(40\sqrt a)$ and high complementary parts, denoted by subscripts $l,h$. Let $m=A-1/D$. On the low part $A\ge1.9$ and $D\ge1.99$, using $\tau\le\sqrt{2a}$ and completion of the square for $D$. On the high part $D\ge2k^2$, $|\partial_k D|\le9|k|$, so

$$
 |\partial_k^2(1/D)|\le 23/k^4\le23\cdot40^4 a^2\le a .
$$

The low matrix is strictly positive and $m$ increases with $|\xi|^2$ with derivative at least one. A zero at $\xi=0$ cannot occur on the positive high half-line, where $m\ge 1+ak^2$. On the negative high half-line $\partial_k^2 m\ge a$, so there is a unique zero $`k_*`$. The square for $A(k,0)$ in §1 and $1/D\le800a$ there give $\tau^2/a\ge2-800a$ and $`|\sqrt a\,k_*+b\tau/\sqrt a|\le\sqrt{800a}`$. In particular

```math
 1\le-\sqrt a\,k_*\le2,\qquad 2/a\le D_*=D(k_*,0)\le18/a .
```

Taylor's bound on the negative high half-line and $`1+ak^2\ge a(k-k_*)^2/8`$ on the positive high half-line give throughout the high set

```math
 m\ge a(k-k_*)^2/8+|\xi|^2 .
```

Write $z=\mathcal F^{-1}[D^{-1}\widehat u_h]$, $w=v_h-z$ and set

```math
 K=\int \big[a(k-k_*)^2+|\xi|^2\big]|\widehat u_h|^2 .
```

Completing the high matrix square in the fast field gives a contribution to $G$ of at least $K/16+\tfrac12\int D|\widehat w|^2$. For the negative potential use the pointwise estimate

$$
 W\le\min(x,1)|v|^2
 \le \tfrac54 |v_l|^2+10 |w|^2+10\min(x,1)|z|^2.
$$

Multiplying by $\gamma$, the first term is absorbed by the low quadratic form, whose fast diagonal becomes $D-5\gamma/2\ge0.74$ with determinant at least $1.9\cdot0.74-1>0$. The second is absorbed by the $w$ cost since $D\ge 1/(800a)$ on the high set.

Use $`\|f\|_6^2\le16\|\nabla f\|_2^2`$ in three dimensions. One elementary proof for compact smooth $f$ bounds $|f|^4$ in each direction by the line integral of $4|f|^3|\partial_j f|$. Multiply the three bounds, take a square root and integrate. For three nonnegative factors $g_j$ each independent of coordinate $j$, successive Cauchy–Schwarz inequalities give $\int\sqrt{g_1g_2g_3}\le\prod_j(\int_{\mathbb R^2}g_j)^{1/2}$. Applying this to the line integrals and then Cauchy–Schwarz to each integral of $|f|^3|\partial_j f|$ gives the stated constant. Density extends the estimate. Remove the phase $`e^{ik_*z_1}`$ from $z$ and substitute $`z_1=\sqrt a\,s`$ in this estimate. It gives

```math
 \|z\|_6^2\le 16 a^{-1/3}(800a)^2 K .
```

If $F_b\le\tau q$, then $`M\le4\sqrt a\,q`$. Hölder now gives

```math
 10\gamma\int\min(x,1)|z|^2
 \le10\gamma M^{2/3}\|z\|_6^2
 \le10\gamma\cdot4^{2/3}\cdot16\cdot800^2\,a^2q^{2/3} K .
```

For $q\le10^{-15}\gamma^{-3/2}a^{-3}$ the last coefficient is at most $0.026<1/16$. Thus $G-\gamma\int W>0$ for any nonzero state satisfying the assumed inequality, a contradiction. Indeed if $K=0$, then $u_h=0$, and the strict remaining low, fast and velocity squares force the zero state. This establishes the lower bound.

## 5 · A matching power by explicit preparation

Let $`r=1/D_*`$, $`f(s)=\prod_{j=1}^3(1-|s_j|)_+`$ and $`L=256/(\sqrt\gamma\,a)`$. Choose

```math
 u(z_1,z_\perp)= e^{ik_*z_1} f\big(z_1/(\sqrt a L), z_\perp/L\big),\qquad
 v=r u,\qquad \Pi=i\tau\Phi-b\partial_1\Phi .
```

The product of tent functions belongs to $H^1$. Its squared and fourth-power integrals are $8/27$ and $8/125$, and $\int|\partial_j f|^2=8/9$. Divide by the volume factor $`U=\sqrt a\,L^3`$. The carrier terms of the linear form vanish because $(1,r)$ is in the kernel at $`k_*`$. The real envelope removes the terms linear in its gradient. Consequently

$$
 \frac{G}{U}=\frac{4}{9L^2}\left[\frac{a+dr^2}{a}+2(1+4r^2)\right]\le\frac{8}{3L^2},
 \qquad
 \frac{1}{U}\int W\ge\frac{8r^2}{125(2+r^2)}\ge\frac{8 a^2}{125\cdot3\cdot18^2}.
$$

Here $a/18\le r\le a/2$. These bounds give strict binding. The charge is $`(\tau-bk_*)(1+r^2)(8/27)U\le2L^3`$, proving the upper bound. Enlarging $L$ at fixed carrier preserves strict binding.

The construction explains the power of three. As $b$ approaches one, the fast field in the linear mode has amplitude of order $a$ relative to the slow one. The attractive energy available per unit volume is then of order $a^2$ for the chosen envelope. A transverse scale of order $1/a$ and a longitudinal scale smaller by $\sqrt a$ bring the gradient cost below this gain. The charge per unit volume grows as $1/\sqrt a$. Section 4 shows that choosing more general profiles cannot improve the exponent.

These are model-unit predictions for minimum-cost relative equilibria. They do not require a universal Lorentz transformation or supply an actual laboratory measurement of a field charge.
