[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Forced.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The induced density has a definite sign at the ruler epoch

[Guide](README.md) · [Linear split](Split.md) · [Second-order source](Twice.md) · [Bounds](Bound.md) · [Check](../../collection/Structure/twice.py)

A source need not leave a lasting disturbance. Here it does. Take $c_m=2$, the same expanding solution, and a nonzero real spatial harmonic $Y_n$ with $n\ge2$ and $k_{n,0}\le15$ in inverse ruler units. Start a pure scalar marker wave at $y=10600$ with $r=1$, $\dot r=0$ per unit perturbation parameter. Use the initially unperturbed phase and uniform expansion preparation below. At $y=1060$ the coefficient of $\lambda^2$ in the calibrated phase contrast, projected to degree $2n$, is a **strictly negative multiple of $\Pi_{2n}Y_n^2$**. It has no linear term. This is a prediction about a prepared disturbance. It does not determine the amplitude, statistics or presence of the disturbance in our universe.

## 1. Prepare exact data

Use synchronous normal coordinates at the starting slice. Choose the spatial metric with first variation from [Split §3](Split.md), the corresponding displaced map $S$ via the target exponential, spatially uniform $\alpha$ and normal velocity $v$ equal to background, and $K=(\theta/3)h$ with constant $\theta$ near $3H$. Set the normal map velocity to zero. These choices solve the momentum constraint. A standing wave has zero first variation of the mixed extrinsic curvature in this gauge.

Allow an extra conformal factor $e^{2\zeta}$ in the spatial metric with $\zeta$ of mean zero. The sole remaining constraint is
$$
 R_h-2|dS|^2_{h,\gamma}+\tfrac23\theta^2-2\Lambda-2(v^2+2V)=0.
$$
At the background $R_h=2|dS|^2$. The derivative in $(\zeta,\theta)$ is $-4\Delta_h\delta\zeta+4H\delta\theta$. It is an isomorphism from mean-zero $C^{k+2,\beta}$ functions plus a real constant to $C^{k,\beta}$ functions on the compact sphere, $0<\beta<1$, by the mean-zero Poisson equation and $H>0$. The implicit function theorem gives exact nearby data, smooth by elliptic regularity. Their extra conformal and expansion corrections start at second order because the prescribed linear wave already solves the linear constraints. The expansion correction is homogeneous. As in [Initial](Initial.md), sufficiently small smooth data follow the background on this finite interval. Synchronous coordinates can be retained by smooth closeness of the normal geodesic flow to the unperturbed one on the compact slab.

## 2. A regular system through every turn

Use synchronous time throughout. At first order the phase and expansion perturbations vanish identically. Project second-order coefficients onto degree $2n$ and along $`Y_*=\Pi_{2n}(Y_n^2)`$, using that nonzero function as the basis vector. Write $q,p,\vartheta$ for the coefficients of phase, phase speed and expansion. All three start at zero. Let $k=k_{2n}$ be the **output** physical wavenumber and $k_n$ the input wavenumber. From (4) of Twice, $Q_2$ has output coefficient $-a_n\dot r^2$, where
$$
 a_n=\frac{2n^2(n-1)^2[(n+3)^2-3]}{\ell^2}>0,\quad \ell=n(n+2).
$$
The synchronous phase equation and normal expansion equation give
$$
 \dot q=p,\quad \dot p=-3Hp-(k^2+V_{\alpha\alpha})q-v\vartheta,\quad
 \dot\vartheta=-2H\vartheta-2(2vp-V_\alpha q)+a_n\dot r^2 . \tag{1}
$$
The normal has zero acceleration. Only the square of the first-order shear and normal map velocity supplies the inhomogeneous quadratic source. There is no metric variation multiplying a nonzero first-order phase gradient. The intrinsic reading $e_\perp=-g^{-1}(d\alpha,d\alpha)/2+V$ has no spatial gradient contribution at this order.

Write $C_2=vp-\dot v q$, $P=-C_2/k^2$, and set
$$
 T=\frac{\vartheta+3v q}{k^2},\quad
 \widehat q=q+vT,\quad \widehat p=p+\dot vT,\quad S=\frac{a_n\dot r^2}{k^2}.
$$
Then $\dot T=P+S$ by (1), $\dot H=-v^2$ and $\partial_t(k^2)=-2H k^2$. Direct substitution gives
$$
 \dot P=-HP+v\widehat q,\qquad
 \dot{\widehat q}=\widehat p+v(P+S),
$$
$$
 \dot{\widehat p}=-3H\widehat p-(k^2+V_{\alpha\alpha})\widehat q+
 3v\dot P-V_\alpha P+\dot v S,\qquad
 v\widehat p-\dot v\widehat q=-k^2P . \tag{2}
$$
The calibrated contrast is $C_2/e$. It is the density variation at fixed phase between turns and extends through turns by its formula. Equivalently use the intrinsic scalar $e_\perp$ and the correction $3Hv(\alpha_\lambda-\alpha)$ on the **corrected energy clock** slices of [Clock](Clock.md). This clock has zero first variation here because the marker tilt affects the phase speed only quadratically. Thus its slice shift starts at second order and cancels out of $C_2$ as in [Initial](Initial.md). A clock with a first-order shift would require additional quadratic terms.

## 3. The source is the lost wave energy in normalized units

Use the variables of [Scalar §3](Scalar.md) on the hatted pair and $N=\log(10600/y)$. In (2) the extra drive $(v,\dot v)S$ leaves $C_2$ unchanged directly. It adds exactly $(1+3g\eta)S$ to $W'$. Thus the same homogeneous two-component system of [Bound](Bound.md) applies with that one additional term. If $z=\dot r/k_n$ and $u=k_n/H$, then
$$
 r'=uz,\qquad z'=-2z-ur,\qquad
 S=\beta z^2,\quad \beta=a_n\frac{\ell}{2n(2n+2)},\qquad
 (r^2+z^2)'=-4z^2 .
$$
The accumulated nonnegative drive is therefore $`I=\int_0^{N_f} S\,dN=\beta(1-r_f^2-z_f^2)/4`$, $N_f=\log 10$. This identity concerns the normalized wave equation. It does not equate the energy density of the two sectors.

Compare the exact $X=(P,W)$ with the **forced cold** solution
$$
 p_c'=-p_c+\rho w_c,\qquad w_c'=p_c-\rho w_c+S,\qquad
 \rho=R_c/2,\qquad (p_c,w_c)(0)=(0,0) .
$$
Use the actual source $S$ in both. Since $k_{2n,0}<2k_{n,0}\le30$, omitting the slow pressure $b$ costs at most $`(1+4.6E_*)30^4 Y/(6m^2 C)<5\cdot10^{-10}`$ in the integrated bound on the original state, including the change of variables. In the transformed equation (3) of Bound the new forcing differs from $(0,S)^t$ by at most $7 E S$ in the sum norm because $`\|M\|_1\le4.6E`$ and $|3g\eta|\le1.5E$. The cold propagator is a contraction. With $`E_*=4.4\cdot10^{-7}`$ and $`B_*=\sup\|X\|_1`$ up to $N_f$ this gives

```math
 \|X-(p_c,w_c)^t\|_1\le
 (4.6E_*+250\cdot2E_*/3+5\cdot10^{-10}) B_*+7E_* I .
```

Since $`\sup\|(p_c,w_c)\|_1\le I`$, moving the small multiple of $`B_*`$ to the left gives an error below $0.00009 I$ for $I>0$. This comparison uses no division by the oscillating phase speed.

## 4. Enough drive arrives early

Let $b_0=k_{n,0}>0$. The background envelope on this interval gives
$`0.52 b_0 e^{N/2}<u<0.54 b_0 e^{N/2}`$.
Write $`J_1=\int_0^1 z^2\,dN`$ and $`J_f=\int_0^{N_f}z^2\,dN\le1/4`$.

If $1\le b_0\le15$, suppose $J_1\le0.001$. For $0\le N\le1$, Cauchy-Schwarz gives $|r-1|\le0.54(15)e^{1/2}\sqrt{0.001}<0.43$. Thus on $[1/2,1]$, the integrating factor for $z$ gives $-z\ge0.52(0.57)(1-e^{-1})/2>0.09$. This contradicts the supposition. Therefore $J_1/J_f>0.004$.

If $`0<b_0<1`$, the same bound using $J_1\le1/4$ gives $|r-1|<0.45$ up to 1. Then $-z>0.089 b_0$ on $[1/2,1]$. On the entire interval $|r|\le1$ gives $|z|\le0.54 b_0 e^{N/2}/2$. Hence $J_f\le0.54^2(10-1)b_0^2/4$ and again $J_1/J_f>0.004$.

Every impulse in $w_c$ of unit area leaves $p_c+w_c=1$ thereafter. Its contribution to $p_c$ grows from zero according to $p_c'=\rho-(1+\rho)p_c$. Since $\rho>1$ throughout this early interval, after at least one expansion time unit it is at least $(1-e^{-2})/2>0.4$ by scalar comparison. Since $N_f>2$, all the drive before 1 has this property and later drive contributes nonnegatively. Thus

```math
 p_c(N_f)>0.4(0.004) I,\qquad
 P(N_f)>0.0015 I>0,\qquad
 (C_2/e)(N_f)<-0.0015\,k^2 I/e .
```

This proves the sign assertion. It gives a lower bound per squared perturbation parameter in a specified harmonic convention. The exact nearby solutions inherit the sign for sufficiently small nonzero amplitudes, without a quantitative amplitude range. An arbitrary mixture of phase disturbances, a nonuniform initial expansion or extra matter can alter the conclusion. A physical ruler would still require the correct spatial correlation, amplitude, damping and subsequent history.

## 5. Tighter lower bound

The preceding elementary estimate can be improved by keeping the time dependence of $u$. Define
$$
 F(t)=\int_0^t(e^{s/2}-e^{-2s})^2ds
 =e^t-1-\tfrac43(1-e^{-3t/2})+\tfrac14(1-e^{-4t}).
$$
Then $F(1)>0.91$ and $F(N_f)<8$. The integrating factor for $z$, with $|r|\le1$, gives $J_f\le(0.54/2.5)^2F(N_f)b_0^2<0.374 b_0^2$.

Suppose $J_1\le0.03\min(1,b_0^2)$. If $b_0\le3$, Cauchy-Schwarz through time 1 now gives $`r\ge1-0.54\sqrt{(e-1)0.03}\, b_0>1-0.123 b_0`$. The integrating factor implies
$$
 J_1\ge(0.52/2.5)^2F(1)b_0^2(1-0.123 b_0)^2>0.03\min(1,b_0^2).
$$
For $b_0\le1$ use $1-0.123b_0\ge0.877$. From 1 to 3 the function $b_0(1-0.123 b_0)$ increases. If $b_0\ge3$, integrate $(rz)'=u(z^2-r^2)-2rz$. Use $\int_0^1r^2dN\ge1-5J_1$ from the energy identity, $|rz|\le1/2$ at the endpoint, and Cauchy-Schwarz. This yields

```math
 0.52 b_0(1-5J_1)\le0.54\sqrt e\, b_0 J_1+2\sqrt{J_1}+1/2,
```

which fails already at $b_0=3$, with an increasing gap. Both cases contradict the supposition. Thus $J_1/J_f>0.08$ and
$$
 \boxed{P(N_f)>0.0319 I .}
$$
Here $I$ is the integrated source in §3, not the initial amplitude or a measured matter fraction. The finite-amplitude consequence concerns the signed inner product with $`Y_*`$ at this endpoint. It says nothing about the sign at each point or the permanence of this sign later.

For the [interactive profiles](../../collection/Structure/index.html) use $Y_n(\xi)=\sin((n+1)\xi)/\sin\xi$ for polar distance $\xi$ on the unit sphere. These solve the radial harmonic equation and $Y_n^2=\sum_{j=0}^n Y_{2j}$ by summing the sines. The display normalizes the two profiles separately. The large coefficients in [the illustrative table](../../collection/Structure/twice.txt) use unit potential $r$, so physical strains grow with spatial derivatives. The input amplitude must be made small separately at each degree. The table uses a cold expansion for numerical illustration. The inequality uses the oscillating background.
