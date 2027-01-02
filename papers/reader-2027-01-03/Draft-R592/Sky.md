# The expansion response and the speed of tensor waves

**R592 · A conditional relation in homogeneous isotropic geometry**

[Source condition](One.md) · [Which fronts?](Front.md) · [Algebra](Front.lean) · [Numerical controls](sky.py) · [Output](sky.txt)

What could distinguish a varying gravitational response from a constant one in an expanding universe? With the assumptions below, one can compare the response inferred from the expansion to the propagation speed of a gravitational wave. The relation is exact in the model. Translating it into a measurement requires care because one experiment averages over a journey and the other needs the total stress.

## 1. Two coefficients and one condition

Use the one-probe result and conventions of [One](One.md) in a Friedmann–Lemaître–Robertson–Walker region. We do **not** use either of the stronger selection hypotheses in [Pressure](Pressure.md) or [Relation](Relation.md). If those apply, the varying alternative is already excluded. Use proper time, scale factor $a$, constant spatial curvature parameter $K$, $H=\dot a/a$ and
$$
 X=H^2+K/a^2,\qquad Y=\dot H-K/a^2 .
$$
Assume the metric block describes the tensor fronts as specified in [Front](Front.md). Use units with photon speed one. Denote the unit comoving vector by $u$.

In a comoving orthonormal frame the independent diagonal entries of the double dual are $U^{0i0i}=-X$ and $U^{ijij}=X+Y$ for distinct spatial indices. The stabilizing rotations and uniqueness force
$$
 W=\beta g+(\alpha-\beta)u^\flat u^\flat.
$$
For any infinitesimal boost $Z$ the components $(Z\cdot U)^{a0b0}$ vanish. For spatial $a,b$ each varied term would contain an odd number of time indices. Components with repeated indices within a pair vanish by antisymmetry. Rotations already fix the curvature. Thus differentiating equivariance as in [One](One.md) shows $S=\beta\mathrm{Ric}^\circ$ even when $\alpha\ne\beta$. Perfect-fluid symmetry and conservation give
$$
 \rho+p=-2\beta Y,\qquad \dot X=2HY,\qquad
 \dot\rho=-3H(\rho+p)=3\beta\dot X.
$$
The two relevant covariant derivatives are $\nabla_0 W_{ij}=-\dot\beta a^2\gamma_{ij}$ and $\nabla_i W_{0j}=H(\beta-\alpha)a^2\gamma_{ij}$, with spatial reference metric $\gamma$. By Codazzi they agree. The front normal satisfies $\omega^2/\alpha-|\mathbf q|^2/\beta=0$. Hence on a regular Lorentzian branch with $\alpha/\beta>0$,
$$
 \boxed{\quad\dot\beta=H(\alpha-\beta),\qquad
 \frac{d\log|\beta|}{dt}=H(c_T^2-1),\qquad c_T^2=\alpha/\beta .\quad}
$$
Where $H\ne0$ the logarithmic slope with respect to $a$ is $c_T^2-1$. At a bounce use the time identity. Constant speed equal to light throughout forces constant $\beta$. The converse needs $H\ne0$ or a continuity argument. The sign of $\beta$ is unspecified. Where $\dot X\ne0$, $\beta$ is one third the slope of **total** density against $X$. Its identification with a laboratory Newton constant, tensor amplitude damping or a quantity determined by expansion alone would need more assumptions.

## 2. A tensor amplitude check in a more restrictive setting

For $K=0$ consider a pure transverse traceless spatial perturbation $h$ of the dimensionless spatial metric $\delta_{ij}+h_{ij}$ in synchronous gauge. Suppose the matter supports this tensor sector with vanishing linear anisotropic stress and no extra tensor equations. Use an orthonormal frame, so background pressures times the metric variation are already removed. In this case the same coefficient also controls the friction in the tensor equation.

Here is the calculation. Write $`B^i{}_j`$ for the mixed extrinsic curvature with expanding sign, so $B=H I+\dot h/2$ to first order. The intrinsic three-dimensional Ricci variation in an orthonormal frame is $-\Delta h/(2a^2)$ by the trace and divergence conditions. The spatial Ricci tensor in spacetime contains this intrinsic term plus $`\dot B+(\mathrm{tr}\,B)B`$ in mixed spatial coordinates using the positive spatial metric for the mixed index. Thus

```math
 (\delta G^{ij})_{\rm TT}=\tfrac12(\ddot h+3H\dot h-\Delta h/a^2)_{ij}.
```

The spatial block of $U^{i0j0}$ is the intrinsic three-dimensional Einstein tensor minus $\mathrm{adj}(B)$ by the Gauss identity and the two epsilon contractions. The trace-free variation of this adjugate at $H I$ is $-H\dot h/2$ by the two-by-two minors. Therefore

```math
 (\delta U^{i0j0})_{\rm TT}=\tfrac12(H\dot h-\Delta h/a^2)_{ij}.
```

Use $P_W$ in the frame, so the linear equation adds $\beta$ times the first expression to $\alpha-\beta$ times the second. For comoving wave number $q$ the result is
$$
 \ddot h_q+(3H+\dot\beta/\beta)\dot h_q+
          c_T^2 q^2 h_q/a^2=0,\qquad
 \frac{d}{dt}(a^3\beta\dot h_q)+a\alpha q^2 h_q=0.
$$
The weighted Wronskian $a^3\beta(h_1\dot h_2-h_2\dot h_1)$ is constant for two solutions of the same mode equation. This equation would change with tensor sourcing or additional couplings. It does not determine an observed strain without source, propagation and detector models.

On a monotone $X$ interval write $\rho=\rho_0+3F(X)$. Then $\beta=F'(X)$ and $c_T^2=1+2YF''(X)/F'(X)$ where division is valid. For $K=0$ and $F=X+\lambda X^2$ the running and speed expressions coincide with the zero-integration-constant case in [Feng, Gu and Shu, equations 21–27](https://arxiv.org/pdf/2006.16751#page=4). Their specific model has its own hypotheses. The overlap is a consistency check, with no claim of priority or of equivalence of the theories.

## 3. Do the derivative tests alone set the speed to one?

No. Near an isotropic point with $Y\ne0$ take the simple unit timelike eigenvector $u$ of the Einstein tensor using the mixed index operator. Its sign does not matter. Define in that neighbourhood
$$
 X=G(u,u)/3,\quad Y=-2\mathrm{Ric}^\circ(u,u)/3,\quad
 M=uu-g^{-1}/4,\qquad
 N^{ab}=U^{acbd}u_cu_d-X(g^{ab}-u^au^b).
$$
All contractions use the metric to move indices. $N$ is trace-free. For any smooth $b(X)$ consider the equivariant algebraic function
$$
 \Phi=b(X)\mathrm{Ric}^\circ+2Y b'(X)N.
$$
At isotropy $N=0$ and $\mathrm{Ric}^\circ=-2Y M$. For a direction with $\delta u=0$ the variation of $N$ is $`(\delta U\,u^\flat u^\flat)^\circ+\delta X M`$, cancelling the term from differentiating $b$. Every remaining direction can be accounted for by adding a frame boost, which changes the eigenvector arbitrarily in the spatial directions. On boost directions equivariance gives the same result as section 1. Thus $d\Phi=P_W$ there, with $\beta=b$, $\alpha=b+2Y b'$. Codazzi holds along the isotropic history since $\dot X=2HY$. The [directional checks](sky.txt) include eigenvector motion.

This construction meets these necessary background and first derivative tests. It does **not** exhibit a nonlinear coupled theory admitting the full one-probe preparations. The stronger pressure or repeated probe hypotheses can rule it out.

## 4. Timing is an integral, with a sharp bound

The [GW170817 and GRB 170817A analysis, section 4.1](https://arxiv.org/pdf/1710.05834#page=6) reports the gamma signal arriving $1.74\pm0.05$ seconds later. It uses 26 Mpc conservatively and intrinsic lags of zero and ten seconds to bound the speed difference. Under a constant, nondispersive speed offset with the stated source assumptions, its rounded envelope of $-3\times10^{-15}$ to $+7\times10^{-16}$ for $c_T-1$ translates to roughly $[-6\times10^{-15},1.4\times10^{-15}]$ for the logarithmic slope above. These are approximate, assumption-dependent endpoints. A propagating wave packet need not measure the high-frequency characteristic.

Now allow the speed to vary. Take positive $H$ and $c_T$, $a_0=1$ and a common integration interval from redshift $Z$ to today. Write $L=\log(1+Z)$ and define comoving tensor distance $A$ and a known weight $B$ by

```math
 A=\int_0^Z\frac{c_T}{H}\,dz,\qquad
 B=\int_0^Z\frac{1+z}{H^2}\,dz .
```

Cauchy–Schwarz applied to $c_T/\sqrt{1+z}$ and $\sqrt{1+z}/H$ gives
$$
 \log\left|\frac{\beta(Z)}{\beta(0)}\right|
 =L-\int_0^Z\frac{c_T^2}{1+z}dz
 \ \le\ L-\frac{A^2}{B}.
$$
Equality requires $c_T\propto(1+z)/H$. This assumes the same endpoints and radial background geometry. An intrinsic emission delay or a different arrival interval must first be modelled.

In a coasting example $H=H_0(1+z)$, let $c_T=1+\delta\sin(2\pi\log(1+z)/L)$ for $|\delta|<1$. Tensor and light cover exactly the same distance, yet the log ratio is $-L\delta^2/2$. At $Z=0.5$ and $\delta=0.5$ the response ratio is about 0.95058. The large amplitude is an illustration of cancellation, with no fit to data. With flat spatial sections $X$ is monotone and this history defines a local $b(X)$ as in section 3. A second observable sensitive to the expansion response could reject such a cancellation even when timing alone cannot.
