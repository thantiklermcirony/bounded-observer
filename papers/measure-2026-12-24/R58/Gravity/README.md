# The receiver, its supports and the local Einstein equations

A gate placed by a clock and a spatial mark changes the dynamics of both. Here one action accounts for that reaction. It also exposes a large cost of the particular spatial mark. Winding a unit circle once around the longitudinal direction adds a term $(t^2-1)/4$ to the logarithm of the unperturbed lapse. A pair of ordinary real fields can avoid this term.

For the specified **first write** with winding, [the quantitative comparison](Survival.md) proves that a difference between the two earlier gravitational signals survives after adding the receiver. The calculation assumes classical Einstein gravity and the stated matter action.

## 1. Coupled equations

Use $8\pi G=1$, no cosmological constant, signature $(-,+,+,+)$ and the unit spatial periods of the [balanced preparation](../../R57/Load/README.md). Time $t\ge1$ is the area of the transverse symmetry orbits. Let $\Phi=(U,r,v,w)$ with $r$ valued in $\mathbb R/\mathbb Z$ and target metric

```math
G=dU^2+dr^2+dv^2+F\,dw^2,\qquad F=1+2\epsilon f(U)\chi(r)g(v).
```

Assume smooth couplings, $\chi$ periodic, $g(0)=0$ and $`0<F_{\min}\le F\le F_{\max}<\infty`$. Smooth bounded cutoffs outside the operating region suffice. Use the action and spacetime metric

$$
\mathcal S=\frac12\int\sqrt{-g_{\rm sp}}\left[R-
g_{\rm sp}^{\mu\nu}\langle\partial_\mu\Phi,\partial_\nu\Phi\rangle_G\right]d^4x,\qquad
ds^2=e^{2A(t,x)}(-dt^2+dx^2)+t(dy^2+dz^2).
$$

All matter fields depend on $t,x$. Denote target covariant differentiation along the map by $D$. Since $\sqrt{-g_{\rm sp}}=t e^{2A}$, the field equation is

$$
D_t\Phi_t-D_x\Phi_x+\Phi_t/t=0.
$$

Only $\Gamma^a_{ww}=-F_a/2$ and $\Gamma^w_{aw}=\Gamma^w_{wa}=F_a/(2F)$ can be nonzero, with $a=U,r,v$. In ordinary derivatives,

$$
a_{tt}+a_t/t-a_{xx}=\frac12 F_a(w_t^2-w_x^2),\qquad
\partial_t(t F w_t)=\partial_x(t F w_x).
$$

Thus $v$ can accelerate from a blank state even where $F=1$ at that instant. The first source is proportional to $g'(0)(w_t^2-w_x^2)$. The clock and the mark react when their own partial derivatives of $F$ become active. In particular the mark in the gate function is $r(t,x)$, not the coordinate $x$.

Write $`E=(|\Phi_t|_G^2+|\Phi_x|_G^2)/2`$, $P=\langle\Phi_t,\Phi_x\rangle_G$. Metric compatibility and $D_t\Phi_x=D_x\Phi_t$ give

```math
E_t=P_x-|\Phi_t|_G^2/t,\qquad P_t=E_x-P/t .
```

The full Einstein equations are solved by

$$
A_t=tE-\frac1{4t},\qquad A_x=tP .
$$

Indeed the second balance gives compatibility, and the first gives $`A_{tt}-A_{xx}=(|\Phi_x|_G^2-|\Phi_t|_G^2)/2+1/(4t^2)`$. In these coordinates the potentially nonzero Ricci components are $R_{tt}=-A_{tt}+A_{xx}+1/(2t^2)+A_t/t$, $R_{xx}=A_{tt}-A_{xx}+A_t/t$ and $R_{tx}=A_x/t$. Substitution gives $R_{\mu\nu}=\langle\partial_\mu\Phi,\partial_\nu\Phi\rangle_G$ in every component. The absence of $A$ from the reduced wave equations is a consequence of this symmetry and the conformal cancellation in two dimensions.

## 2. Initial data and conserved quantities

The [metric check](../../R57/Load/check.py) computes the Ricci entries above from the connection. The wave-map generalization uses the two local balance identities in section 1, so no change of curvature formula or additional spatial equation is needed.

At $t=1$ take $A=0$, $r=x$ modulo one, all other fields zero, $U_t=1$, $w_t=H_\sigma$ the balanced launch velocity, and $r_t=v_t=0$. Thus $P=0$, $F=1$ and $E=1+H_\sigma^2/2$. The two launches have identical intrinsic and extrinsic geometry and stress. The initial energy integral is $1+Q/2$ with $Q=\int H_\sigma^2=393216/546975$.

* The period integral of $tP$ stays zero. Integrating $A_t$ from the common initial value gives a periodic $A$ satisfying $A_x=tP$ at every time.
* The scalar shift charge $`q_w=\int t F w_t\,dx=256/1575`$ stays fixed for both launches. The corresponding quantity for $a=U,r,v$ changes at rate $`\frac t2\int F_a(w_t^2-w_x^2)\,dx`$. A mark or clock momentum need not be conserved separately.
* The spatial degree $`\int r_x\,dx=1`$ is preserved. Use the lift $r=x+\eta$ with periodic $\eta$.
* The reduced energy integral decreases at rate $`-\int|\Phi_t|_G^2 dx/t`$. The spacetime stress is covariantly conserved. In detail, the $w$ stress alone has divergence $`-\tfrac12\partial_\nu F\,(\nabla w)^2`$. The three other stresses have total divergence $`+\tfrac12\partial_\nu F\,(\nabla w)^2`$ by their equations. There is no external switching work in this action.

In the frame $n=e^{-A}\partial_t$, $e_{\hat x}=e^{-A}\partial_x$, the local signatures are

```math
\rho=p_{\hat x}=e^{-2A}E,\quad T_{n\hat x}=e^{-2A}P,\quad
p_{\hat x}-p_{\hat y}=p_{\hat x}-p_{\hat z}=e^{-2A}|\Phi_x|_G^2,\quad
R=e^{-2A}(|\Phi_x|_G^2-|\Phi_t|_G^2).
```

In particular the stationary mark by itself contributes $\rho_r=e^{-2A}/2$ and negative transverse pressures of that magnitude while $r=x$. It supplies real anisotropic stress even when the gate is inactive. The physical transverse expansion rate is $2H_\perp=e^{-A}/t$. The normal worldlines generally have acceleration $e^{-A}A_x$ along $e_{\hat x}$, so following one through the write may require a support.

## 3. Regularity, propagation and lapse

Set $V_\pm=\Phi_t\pm\Phi_x$. Then

$$
D_{t\mp x}V_\pm=-(V_++V_-)/(2t),
$$

where $D_{t\mp x}=D_t\mp D_x$. Parallel transport preserves target norms. Multiplying along a characteristic by $\sqrt t$ gives

```math
\sqrt t\,|V_\pm(t,x)|\le M_0+\int_1^t M(s)/(2\sqrt s)\,ds,\qquad
M(t)=\max_{x,\pm}|V_\pm(t,x)|,\quad M_0\le\sqrt{18}.
```

The integral comparison with $M_0\sqrt t$ yields $M(t)\le M_0$. The initial bound uses $|H_\sigma|\le4$. Uniform positivity of $F$ now controls all coordinate first derivatives, and the fields stay in a bounded coordinate range on each finite interval, using the lifted mark. To see continuation directly, the component equations along the two characteristics form a first-order integral system for $V_\pm,\Phi$, with $\Phi_t=(V_++V_-)/2$. Its right side is locally Lipschitz on each such bounded set. Picard iteration on short time strips gives existence and uniqueness, and the identity $\Phi_x=(V_+-V_-)/2$ propagates by subtraction. Differentiating in $x$ gives a linear system at the highest order with bounded coefficients and lower derivatives as sources. Integral comparison propagates the available regularity. The polynomial launch is $C^3$ in velocity, sufficient for the classical equations. No singularity occurs at finite $t\ge1$.

The same integral system has propagation speed one in $x,t$. If the interaction source is confined to a set, the difference from the uncoupled solution with the same launch vanishes outside its causal future. This also holds for $A$ by vertical integration. No conclusion about geodesic completeness beyond this coordinate evolution is used.

The winding gives $`\int E\,dx\ge\int r_x^2\,dx/2\ge1/2`$. Write a bar for coordinate mean. Thus

$$
\frac{t^2-1}{4}-\frac{\ln t}{4}\le\bar A(t)\le
(1+Q/2)\frac{t^2-1}{2}-\frac{\ln t}{4}.
$$

Moreover $`(\partial_t\pm\partial_x)(A+\ln t/4)=t|V_\pm|_G^2/2\ge0`$. Every point on the circle at time $t-1/2$ can reach $(t,x)$ causally. Hence for all $t\ge3/2$ and all positions,

$$
A(t,x)\ge\frac{(t-1/2)^2-1}{4}-\frac{\ln t}{4}.
$$

The longitudinal lapse $e^A$ therefore grows rapidly and $2H_\perp$ decays rapidly, even without a small-coupling assumption. With no gate at all the solution is exactly $U=\ln t,\ r=x,\ v=0$ plus the original $w$, and $A=A_{\rm original}+(t^2-1)/4+(\ln t)/2$.

## 4. Exit from the gate and the future clock

The late free-field argument requires the gate to switch off permanently. One sufficient condition at $T$ is

```math
q_U=T\bar U_t(T)\ge0,\qquad
\bar U(T)>\sup\mathrm{supp}\, f+
\left(\frac{\int[(U_t-\bar U_t)^2+U_x^2] (T)\,dx}{12}\right)^{1/2}.
```

Continue freely from $T$. The mean is $\bar U(T)+q_U\ln(t/T)$, while the energy of the mean-free wave decreases. The zero-mean periodic bound $`\|z\|_\infty\le\|z_x\|_2/\sqrt{12}`$ follows by writing $z$ as the convolution of $z_x$ with the centered unit sawtooth. The continued field therefore stays outside the gate. By uniqueness this is the coupled solution. The same test applies after the final gate of a sequence.

**A limitation on using $U$ as a permanent clock.** Suppose a free $U$ has any nonzero spatial Fourier excitation after $T$. If $U_t\ge|U_x|$ everywhere at a later time, each Fourier coefficient of either derivative has magnitude at most $q_U/t$. For frequency $k=2\pi n\ne0$, the corresponding mode of $u=\sqrt t(U-\bar U)$ would have energy $`|u'_n|^2+(k^2+1/(4t^2))|u_n|^2=O(1/t)`$ at such times. Yet its derivative is $-|u_n|^2/(2t^3)$, so its energy is bounded below by its value at $T$ times $\exp[-1/(4k^2T^2)]$. Thus the future-directed causal gradient condition cannot hold on every point of sufficiently late slices. This does not prevent $U$ from timing a finite gate or staying above its cutoff. The late read in [Survival](Survival.md) uses orbit area.

## 5. Which part of the cost belongs to winding?

After free exit put $Y=(U,\eta,v,w)$, $q=t\bar Y_t$, $u=\sqrt t(Y-\bar Y)$ and $`\mathcal E=\int(|u_t|^2+|u_x|^2+|u|^2/(4t^2))\,dx`$. The exact mean identity in [Survival](Survival.md) yields $\bar A=t^2/4+t\mathcal E(\infty)/2+(|q|^2/2-1/4)\ln t+O(1)$. Spatial variation is $O(\sqrt t)$, due to the term $t\eta_t$ in $A_x$. In the free regime $`\|u_t\|_\infty,\|u_x\|_\infty`$ stay bounded by the same energy argument applied also to $u_x$, followed by the one-dimensional periodic bound. Consequently $e^{2A}R=1+O(t^{-1/2})$. The positive late Ricci sign alone cannot discriminate the two launches.

Instead one can mark the initial location with **two ordinary real fields** $(r_1,r_2)=a(t)(\cos(2\pi x),\sin(2\pi x))$ in the ungated solution. Their free equation is $a''+a'/t+4\pi^2a=0$. Choosing $a(5/4)=1/(2\pi)$ and $a'(5/4)=0$ fixes regular launch data by evolving backward to $1$. Their combined flux vanishes identically and their reduced energy density is $(a'^2+4\pi^2 a^2)/2$, homogeneous and equal to $1/2$ at $5/4$. For bounded smooth coupling through this pair the same wave-map estimates apply with $r_1,r_2$ as Cartesian target coordinates. In a free future they need no fixed spatial lift. A circle traversed in the plane can shrink.

For any such real-field preparation with zero integrated total momentum and permanent free exit, take $Y$ to comprise all the real scalars. Then $A_t=t(|Y_t|^2+|Y_x|^2)/2-1/(4t)$ and $A_x=tY_t\cdot Y_x$. The mean identity loses its $t^2/4$ term entirely, and $t\int(|Y_t|^2+|Y_x|^2)$ is bounded by the transformed energy estimate. The oscillation is at most a quarter of this last quantity. Thus uniformly

$$
A(t,x)=\tfrac12\mathcal E(\infty)t+
\left(\tfrac12|q|^2-\tfrac14\right)\ln t+O(1).
$$

This changes the initial matter load. [Section 5 of the comparison](Survival.md) separately verifies that the gravitational distinction survives the Cartesian first write and gives a corresponding finite read.
