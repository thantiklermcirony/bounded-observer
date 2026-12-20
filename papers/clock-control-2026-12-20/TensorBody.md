# A free surface with both Einstein and scalar gravity

[Guide](Where-the-Reference-Goes.pdf) · [Mixed timing signal](MixedSignal.md) · [Radial stability](RadialEnergy.md) · [Material action](MetricBody.md) · [Radial signal](TwoShell.md) · [Solar comparison](LightTest.md) · [Calculation](TensorBody.py) · [Output](TensorBody.txt)

A spherical clock made from compressible matter must come to rest under its own weight before it can be loaded. The pure conformal field of MetricBody gives the wrong bending of light. What happens when part of the measured attraction comes from the Einstein metric?

**[P] At any fixed Newton fraction from zero to one we construct a weak, static body with a regular centre and a free surface.** Both limits are continuous. The leading pressure at fixed measured gravity is independent of the split. The next correction is diagnostic. The far-field scalar charge is smaller than the tensor mass in matched units, with the difference given by an integral of the pressure. A useful estimate below resolves that difference even when ordinary floating-point subtraction gives zero.

We then solve the linear radial metric constraints on a given displacement and scalar perturbation, including the density jump. The resulting expressions control the corrections to the compression measured by each clock and the lapse measured by exterior clocks. Those are inputs to a dynamics calculation. Neither stability nor an observed signal follows from this static solution.

## 1. Which metric is measured?

Use signature $(-,+,+,+)$ and $c=\hbar=1$. Fix the Newton constant $G$ measured between weak, slow sources. Define
$$
 0\le\sigma\le1,\qquad a_T=1-\sigma,\qquad
 G_T=a_T G,\qquad \beta^2=4\pi G\sigma .
$$
Take the Einstein action for $g$ with coefficient $1/(16\pi G_T)$, a scalar with Lagrangian $-(\nabla\varphi)^2/2$ in that metric, and the **entire** material action (1) of [MetricBody](MetricBody.md) in the physical metric $\widetilde g=e^{2s}g$, $s=\beta\varphi$. At $\sigma=1$ take the fixed flat Einstein-metric limit. At $\sigma=0$ the scalar decouples. In the weak point-source limit the two contributions to the potential are $-G_T M/r$ and $-\beta^2 M/(4\pi r)$. Varying $\sigma$ at fixed $G$ therefore changes both couplings.

The field equations in these conventions are

```math
 G_{\mu\nu}[g]=8\pi G_T\left(T^{\varphi}_{\mu\nu}+e^{2s}\widetilde T_{\mu\nu}\right),
 \qquad
 \Box_g\varphi=-\beta e^{4s}\widetilde T^\mu{}_\mu .
```

For example, varying $\varphi$ in the matter action gives $`\sqrt{-g}\,\beta e^{4s}\widetilde T^\mu{}_\mu\,\delta\varphi`$. The matter stress is conserved with the physical connection. Spherical stellar equilibrium and radial perturbations in scalar-tensor theories have a substantial literature. See [Mendes and Ortiz, including their supplemental equations (10)–(12)](https://arxiv.org/pdf/1802.07847#page=6). Here the coupling function, surface density and internal clocks are specified below.

Use Einstein-frame areal radius $r$ and time normalized at infinity,
$$
 ds_E^2=-e^{2\nu}dt^2+e^{2\Lambda}dr^2+r^2d\Omega^2,\qquad
 F=e^{-2\Lambda}=1-2\mu/r,\qquad \nu(\infty)=s(\infty)=0 .
$$
Let $s=\sigma h$, or equivalently $\varphi=\beta h/(4\pi G)$, on the static branch. This auxiliary $h$ stays regular when $\sigma$ goes to zero.

## 2. Solve hydrostatic balance exactly

Write $\rho,p,n$ for proper matter density, pressure and number density. The rest clocks have zero displacement and the material spring energy and its first derivatives vanish on their prescribed rest state. Use the bag law
$$
 \rho=B(1+3n^{4/3}),\quad p=B(n^{4/3}-1),\quad \rho-3p=4B,\quad B>0 .
$$

The surface is at $r=R$, with $p(R)=0$. We construct members by specifying this radius and obtaining the requisite material content. Hydrostatic balance $p'=-(\rho+p)(\nu'+s')$ gives

```math
 n_*(r)=\exp\{3(\nu_R+s_R-\nu(r)-s(r))\}.
```

The physical surface radius is $e^{s_R}R$. There is a density jump from $4B$ to zero. No surface matter sheet is required.

For reference labels equal to the rest coordinates, choose number per Euclidean label volume

```math
 N_{\rm lab}(r)=n_*e^{3s+\Lambda}
              =\exp[3(\nu_R+s_R-\nu)+\Lambda] .
```

The physical volume element accounts for the extra factor $e^\Lambda$. The label density is now generally position dependent. To keep the time calibration of MetricBody set at manufacture

```math
 I=e^{\nu+s},\qquad d=\sqrt{\rho_c}\log(n_*/n),\qquad
 H_{\rm lab}=e^{-\nu-s}\left[C_s d^2/2-\kappa y d+m^2y^2/2\right],
 \qquad \rho_c=4B e^{4s_R}.
```

Here $C_s=1/6$, and the metric factors in the **manufactured constants** are evaluated on the static labels and held fixed in the variation. The letter $\rho_c$ is a density scale, distinct from the central proper density. A single calibration across different hypothetical worlds is not assumed.

The radial equations follow from the energy density, radial pressure and scalar flux. The scalar contributes $F\varphi'^2/2$ to both energy density and radial pressure, and its tangential pressure is the negative of that quantity. Inside set $\mathcal E=e^{4s}\rho$, $\Pi=e^{4s}p$ and put both to zero outside. Primes here are $r$ derivatives.

```math
 \begin{aligned}
 \mu' &=4\pi G_T r^2(\mathcal E+F\varphi'^2/2),\\
 \nu' &=\frac{\mu+4\pi G_T r^3(\Pi+F\varphi'^2/2)}{r^2F},\\
 (r^2e^\nu\sqrt F h')' &=16\pi G B\,r^2 e^{\nu+4s}F^{-1/2}\,{\bf1}_{r<R}.
 \end{aligned} \tag{1}
```

In particular the scalar gradient outside contributes to the mass equation. Cutting the mass integral off at the surface in a mixed theory loses that contribution.

## 3. A uniform construction including infinity

Here are two useful choices of what stays fixed. Use $j=0$ to prescribe $\rho_c$, hence $\lambda_N^2=4\pi G\rho_c$ as a convenient strength for the mode calculation, and recover $B$ from $s_R$. Use $j=1$ to prescribe the **same proper bag constant** $B$ at any split. Define

$$
 D=e^{4js_R},\qquad \bar\rho=\rho_c/D,\qquad k=4\pi G\bar\rho R^2 .
$$

Thus $\bar\rho=4B$ for $j=1$. The contraction below works for both choices with $`0<k\le10^{-3}`$. Put $x=r/R$ and introduce profiles

$$
 \mu=a_T k R A(x),\quad \nu=-a_T k N(x),\quad h=-k H(x),\quad
 r^2e^\nu\sqrt F h'=kR C(x).
$$

The normalized profiles exist by continuation even when the corresponding coupling vanishes. In the interior define
$$
 W=D e^{4(s-s_R)},\qquad V=D e^{4(\nu_R-\nu)},\qquad
 E=\frac{\mathcal E}{\bar\rho}=\frac{W+3V}{4},\qquad
 P=\frac{\Pi}{\bar\rho}=\frac{V-W}{4}.
$$
Set $E,P,W$ to zero beyond the ball when used as source terms. The following single iteration uses unmarked profiles from the input, $F=1-2a_T k A/x$, and newly computed $A_+,C_+$ in the **linear numerators only** of the last two expressions. Define $J(t)=\sigma k e^{2a_T kN(t)}C(t)^2/2$. All quantities inside integrals are evaluated at $t$.

```math
 \begin{aligned}
 A_+(x)&=\int_0^x [t^2 E+J/t^2]\,dt,\\
 C_+(x)&=\int_0^{\min(x,1)}t^2 W e^{-a_T kN}/\sqrt F\,dt,\\
 N_+(x)&=\int_x^\infty [A_+/t^2+tP+J/t^3]\,dt/F,\\
 H_+(x)&=\int_x^\infty C_+e^{a_T kN}\,dt/(t^2\sqrt F).
 \end{aligned} \tag{2}
```

At a fixed point these are exactly (1), including the normalization of time and potential at infinity. In particular a constant scalar charge flux beyond the ball does not imply a flat exterior geometry.

### Contraction and regularity

Use the two weights

```math
 I_0(x)=\min(x^3,1),\qquad b(x)=I_0(x)/x^2,\qquad
 L(x)=\int_x^\infty b(t)dt
 =\begin{cases}(3-x^2)/2&x\le1,\\1/x&x\ge1.\end{cases}
```

Take the maximum of the four uniform norms after dividing $A,C$ by $I_0$ and $N,H$ by $L$. Use continuous profiles on $x>0$ in the closed box of nonnegative functions of norm at most one, with $N,H$ nonincreasing. The box is complete. Nonnegative $P$ follows from monotonicity. In the box $F\ge1-2k$, and the factors $F^{-1}$ and $e^{6k}$ are below $1.01$. In particular $0\le W\le1$, $E\le1.01$, $0\le P<0.005$. Use

```math
 \int_0^x I_0(t)^2 t^{-2}\,dt\le \tfrac65 I_0(x),
 \quad I_0(t)^2/t^3\le b(t),\quad t{\bf1}_{t<1}\le b(t).
```

The first two outputs are at most $0.34 I_0$ and the two inward integrands at most $0.35 b$.

For clarity, the following Lipschitz bounds are in multiples of $k$ times the input distance. They apply to the functions in the indicated units.

| Quantity | Bound |
| --- | ---: |
| $W,V,E$ in the ball | 11 |
| $P$ | 5.5 |
| $F^{-1},F^{-1/2}$ | 2.1, 1.1 |
| $e^{\pm a_T kN},e^{2a_T kN}$ | 1.6, 3.1 |
| $A_+/I_0,C_+/I_0$ | 5, 5 |
| Both inward integrands divided by $b$ | 14 |

Indeed the exponents of $W,V$ differ by at most $10k$ times input distance, since $L(0)=1.5$, $L(1)=1$ and $a_T+\sigma=1$. In $J$ the bound is $(2.02+3.1k)I_0^2/2$. Integration then gives at most $11/3+3(2.02+3.1k)/5<5$ for $A_+/I_0$. For the $N_+$ integrand use $(5+5.5+(2.02+3.1k)/2)1.01+2.1(0.35)<14$. The other products obey the displayed bounds by the same factors. Thus the Lipschitz constant is at most $14k<1$.

There is a unique solution **in this box**. The central fluxes are $O(x^3)$ and potential derivatives are $O(x)$. Regularity on each side follows by (1), with the regular even central expansions obtained by substituting the integrals into the smooth coefficients. At $R$ the potentials, $\mu$, $\nu'$ and scalar flux are continuous. The jump in $\mu'$ is allowed. The induced metric and normal extrinsic curvature match, also after the smooth conformal rescaling to first derivative order. There is no horizon in this construction.

An iteration from the zero input gives $A_+=C_+=I_0/3$ and $N_+=H_+=L/3$. Comparing this input with the fixed point, whose norm is at most $0.35$, gives the useful error bounds
$$
 \left|A-I_0/3\right|,\ \left|C-I_0/3\right|\le5k I_0,\qquad
 \left|N-L/3\right|,\ \left|H-L/3\right|\le5k L ,
$$
$$
 \left|-dN/dx-b/3\right|,\ \left|-dH/dx-b/3\right|\le5k b . \tag{3}
$$
In particular $0<\nu'+s'$ away from the centre. The pressure is strictly positive inside and reaches zero with strictly negative inner derivative. At $j=0,\sigma=1$, (2) reduces to the static equation of MetricBody, including its normalization of $B$.

## 4. Pressure distinguishes the two mass coefficients

Define $A_\infty=A(\infty)$ and $C_\infty=C(1)$. The static lapse equation can also be written in flux form,

```math
 (r^2e^\nu\sqrt F\,\nu')'
   =4\pi G_T\,r^2e^\nu(\mathcal E+3\Pi)/\sqrt F .
```

This is the time-time Ricci equation. The scalar contributes energy plus radial plus twice tangential pressure equal to zero. The asymptotic lapse flux is $\mu(\infty)$ by (1). The scalar flux instead weighs $\mathcal E-3\Pi$. Consequently, using $x$ again,

```math
 A_\infty=\int_0^1 x^2\frac{e^\nu}{\sqrt F}(E+3P)\,dx,\qquad
 C_\infty=\int_0^1 x^2\frac{e^\nu}{\sqrt F}(E-3P)\,dx,
```

```math
 \boxed{A_\infty-C_\infty
     =6\int_0^1 x^2\frac{e^\nu}{\sqrt F}P\,dx>0.} \tag{4}
```

At an endpoint with one vanishing coupling the corresponding **normalized** flux is understood by continuity. Outside, both fluxes are constant. In particular $C_\infty N(x)=A_\infty H(x)$ for $x\ge1$.

One independent particle-count check follows from $2(E+3P)+(E-3P)=3V$. Let $`\mathcal N=4\pi R^3\int_0^1 x^2 N_{\rm lab}(Rx)\,dx`$. Then
$$
 \frac{kR}{G}\frac{2A_\infty+C_\infty}{3}
    =4B e^{\nu_R+s_R}\mathcal N .
$$
The normalized tensor mass includes exterior scalar energy, even though the alternative flux formula in (4) is an interior integral.

**How large is the difference?** Let $T(x)=(1-x^2)/6$ inside. Integrate (3) to the edge. The depth $d_0=\nu_R+s_R-\nu-s$ lies between $kT(1-15k)$ and $kT(1+15k)$. Also $P=W(e^{4d_0}-1)/4$. Thus the integrand pressure including its redshift factor is bounded below by $kT(1-15k)e^{-7.5k}$ and above by $kT(1+15k)e^{6k}/(1-2k)$. Since $`\int_0^1 x^2 T\,dx=1/45`$,
$$
 \boxed{\left|\frac{A_\infty-C_\infty}{2k/15}-1\right|\le25k.} \tag{5}
$$
For $R=0.1$ and $\lambda_N=10^{-15}$ with $j=0$ this is a relative bound of $2.5\times10^{-31}$ on a difference of order $10^{-33}$. The tiny uncertainty is an analytic bound **within this ideal model**, independent of material uncertainties. The code integrates the pressure with an exponential-minus-one function. Subtracting separately rounded masses misses the effect.

**Which scalar fraction would a distant test see?** In the large-radius limit $\nu\sim-a_T kR A_\infty/r$ and $s\sim-\sigma kR C_\infty/r$ for nonzero respective terms. The physical time potential therefore uses their sum in magnitude. In an isotropic radial coordinate the spatial coefficient uses their difference, since the Einstein areal radius exceeds the isotropic radius by $\mu(\infty)$ to this order. For $0<\sigma<1$ define
$$
 \sigma_{\rm body}=\frac{\sigma C_\infty}{a_T A_\infty+\sigma C_\infty},
 \qquad \gamma_{\rm body}=1-2\sigma_{\rm body}.
$$
Then
$$
 \sigma-\sigma_{\rm body}
 =\frac{\sigma a_T(A_\infty-C_\infty)}{a_T A_\infty+\sigma C_\infty}
 =\frac25 \sigma a_T k+O(k^2)>0 .
$$
The first equality is exact for the asymptotic coefficients. This illustrates a finite-source dependence of the curvature-to-attraction ratio even with universal microscopic coupling. It is no solar fit. The Sun would need its own matter and pressure profile. In the zero-loading limit the [linear pole result](LightTest.md) is recovered.

## 5. The radial constraint needed by a clock

Return to $r$ derivatives. In polar areal coordinates with zero shift, perturb the matter by a radial displacement $\xi(t,r)$ and the canonical scalar by $f=\delta\varphi$. The coordinate $r$ is the **background** label radius when following matter. Use $\delta$ for Eulerian perturbations and $\Delta_{\rm mat}$ for changes following a label. Write

```math
 K=4\pi G_T,\qquad \mathcal W=\mathcal E+\Pi
   =\rho_c e^{4(\nu_R-\nu)}\quad(r<R),
```

with $\mathcal W=0$ outside. The background equations imply
$$
 \Lambda'+\nu'=Kr(\mathcal W/F+\varphi'^2).
$$

The momentum constraint is $`\dot\mu=Kr^2 T^r{}_t`$ for the total Einstein-frame stress. To first order the matter flux is $-\mathcal W\dot\xi$ and the scalar flux is $F\varphi'\dot f$. For regular perturbations of the given labels and no extra central mass the constraints give
$$
 \boxed{\delta\mu=Kr^2(-\mathcal W\xi+F\varphi' f),\qquad
        \delta\Lambda=\delta\mu/(rF).} \tag{6}
$$
The clock energies are quadratic at the reference point. Their pressure can have a first variation even though their energy density has none.

For clarity the linear Hamiltonian constraint also fixes the integration function that could remain after integrating only in time. Number conservation gives the change in logarithmic dilution

```math
 d_1=\delta_{\rm mat}\log(n_*/n)
 =\frac{(r^2\xi)'}{r^2}+\delta\Lambda+\Lambda'\xi
                 +3\beta(f+\varphi'\xi).
```

This is the linear change of physical volume per label, including the radial metric and advection. The Lorentz factor starts at quadratic order in velocity. In the open interior

```math
 \delta\mathcal E=-\mathcal W d_1-e^{4s}\rho'\xi+4\beta f\mathcal E,\quad
 \delta\mu'=Kr^2\left(\delta\mathcal E+
       F\varphi' f'-\delta\mu\,\varphi'^2/r\right).
```

Outside use only the scalar terms. Differentiate (6) using $\mathcal W'=-4\nu'\mathcal W$ in the interior and
$$
 (r^2F\varphi')'=r^2\beta(\mathcal E-3\Pi)
                   -(\nu'+\Lambda')r^2F\varphi' .
$$
This reproduces the constraint. The derivative of the indicator in (6) supplies $KR^2\rho_c\xi_R\delta(r-R)$ from the moving surface. Any remaining difference $q$ in $\delta\mu$ solves $q'=-(\nu'+\Lambda')q$, has no jump and vanishes at the regular centre. Thus $q=0$.

Substitution gives a shorter **material** expression
$$
 \boxed{d_1=\frac{(r^2\xi)'}{r^2}-\nu'\xi
              +(3\beta+Kr\varphi')(f+\varphi'\xi).} \tag{7}
$$
Let $x_r=\sqrt{\rho_c}\xi$ be the normalized radial displacement of TwoShell, $D_x=(r^2 x_r)'/r^2$, and $`\lambda_s=\beta\sqrt{\rho_c}=\sqrt\sigma\,\lambda_N`$. Then

```math
 \sqrt{\rho_c}\,d_1
 =D_x+(3+a_T r h')\lambda_s f
       +[(3+a_T r h')s'-\nu']x_r .
```

Equation (2) bounds $`0\le h'\le0.35\, k r/R^2`$ inside, with the same upper bound multiplied by $a_T$ for $\nu'$. Hence

```math
 \left|\sqrt{\rho_c}d_1-D_x-3\lambda_s f\right|
 \le 0.35\,a_T k\lambda_s |f|
       +1.06\, k\,r |x_r|/R^2 .
 \tag{8}
```

In the pure scalar limit (7) gives precisely the metric and advection terms of MetricBody. In the Einstein limit the $-\nu'\xi$ term remains. Scaling just the scalar amplitude of the old formula would miss it.

### Surface conditions

Put $b_s=C_s\sqrt{\rho_c}d_1-\kappa y$. The proper clock-pressure perturbation is $`-e^{-\nu-4s-\Lambda}\sqrt{\rho_c}\,b_s`$. Indeed the proper energy per volume contains $nH_{\rm lab}/N_{\rm lab}$, so its pressure contribution is $n^2\partial_n H_{\rm lab}/N_{\rm lab}$, and the clock kinetic term has no first variation. Thus a free edge satisfies

```math
 0=e^{4s_R}\Delta_{\rm mat} p_{\rm total}
   =-\rho_c d_1(R)/3-e^{-\nu_R-\Lambda_R}\sqrt{\rho_c}\,b_s(R).
```

This condition couples pressure to the moving surface. It does not set $\xi_R=0$.

Write $`[\,\cdot\,]`$ for exterior minus interior limits. Continuity on the moving boundary requires $[\delta\Lambda]+\xi_R[\Lambda']=0$, consistent with (6), and $[\delta\nu]=[f]=0$. The scalar's normal derivative also matches there. Since the unperturbed field is static and $[\varphi']=0$, this gives $[f']=-\xi_R[\varphi'']$. By (1),

```math
 \boxed{[f']=\frac{\rho_c}{F_R}(\beta+K R\varphi'_R)\,\xi_R .} \tag{9}
```

Here $[\Lambda']=-KR\rho_c/F_R$ supplies the second term. In the pure scalar limit the jump is $\lambda_s x_r(R)$, including the sign required by MetricBody. The mixed correction factor for $\beta>0$ is $`(1+a_T R h'_R)/F_R`$.

## 6. What the exterior metric adds to a timing signal

The radial pressure constraint fixes the lapse on each reference-time slice, and obeys $\delta\nu(\infty)=0$.

```math
 \delta\nu'=\frac{1+2r\nu'}{r}\,\delta\Lambda
    +\frac{Kr}{F}\left[\delta\Pi+F\varphi'f'
                                  -F\varphi'^2\delta\Lambda\right].
```

Here $\delta\Pi$ is the full Eulerian Einstein-frame material pressure change, including the clock pressure. In the exterior it is zero and (6) gives $\delta\Lambda=Kr\varphi'f$. Also $\nu'+\Lambda'=Kr\varphi'^2$ and $\varphi''=-(2/r+\nu'-\Lambda')\varphi'$. Subtract the derivative of $\delta\Lambda$ and integrate towards infinity. For $\beta>0$ and a decaying perturbation the result is

```math
 \boxed{\frac{\delta\nu(r)}{\beta}
 =a_T\left[r h'(r) f(r)
     -2\int_r^\infty [1+t(\nu'(t)-\Lambda'(t))]h'(t) f(t)\,dt\right].} \tag{10}
```

The variable $t$ inside this expression is a radial integration variable on the same time slice. In particular the lapse outside a compact scalar front has no perturbation from the interior at this order. This uses the absence of an extra mass in (6).

For $r\ge R$ the estimates from (2) give $0\le h'\le0.35 kR/r^2$ and $0\le\nu'\le0.35a_T kR/r^2$. Using $\nu'+\Lambda'=a_T\sigma r h'^2$ gives $r|\nu'-\Lambda'|\le kR/r$. Consequently

```math
 \left|\delta\nu(r)/\beta\right|
 \le 1.1\,a_T\,\frac{kR}{r}\sup_{u\ge r}|f(u)| .
 \tag{11}
```

For clocks held at fixed **Einstein coordinate radius**, the first-order fractional change of proper time relative to the calibrated static rate is $\delta\nu+\beta f$. At fixed **physical areal radius** the necessary radial displacement is $-r\beta f/(1+rs')$, so there is an additional fractional rate change $-r(\nu'+s')\beta f/(1+rs')$. Velocity enters the proper time only at second order about rest. Its displacement term divided by $\beta$ is at most $0.35(kR/r)|f|$. These are two different specified detector motions. Neither supplies a model of their supports or of time synchronization.

For the two normalized shells of [TwoShell](TwoShell.md), the cumulative correction to the calibrated difference divided by $\beta$ is thus at most

```math
 \frac{2(1.45) k R}{0.96\sqrt{4\pi\cdot0.96}}
       \int_0^{T_*}\|\nabla f(\tau)\|_{L^2(d^3x)}\,d\tau .
```

Use $`|f(u)|\le\|\nabla f\|/\sqrt{4\pi u}`$ by radial integration from infinity in the reference coordinates. The estimate compares the full rate with the scalar part of the **same** mixed solution. It does not compare $f$ itself with the pure scalar solution. For $\sigma=0$ an expression divided by $\beta$ is only a limiting coefficient. There is then no scalar coupling and the exterior lapse change in (6)–(10) is zero.

## 7. Checks and unresolved dynamics

The [script](TensorBody.py) solves (2) with a uniform grid in $r/R$ inside and $R/r$ outside, including infinity as a grid endpoint. It integrates quadratic interpolants separately on either side of the density jump. It checks the pressure and number identities, central pressure scale, exterior flux ratio, Schwarzschild endpoint, jump relations and convergence. The fixed-point proof uses no grid. The numerical residuals are diagnostics and do not bound the discretization error.

For example at $k=10^{-3}$ and $\sigma=1/2$ with $\rho_c$ specified, the calculated $A_\infty$ and $C_\infty$ are $0.33338890$ and $0.33325555$. With $B$ specified at the same numerical $k$ they are $0.33316684$ and $0.33303367$. The small difference between these preparations is expected because the surface redshift enters the definition of $k$ only in the first. At $k=10^{-32}$ the pressure integral still resolves $(A_\infty-C_\infty)/k$ as approximately $0.13333333$.

The construction determines the static state, the off-equilibrium radial **constraints** and how an exterior lapse depends on a given scalar solution. The radial acoustic and scalar evolution, the full reduced quadratic energy, its stability, finite-loading errors and the quantum state of the coupled detector require further work. A universal Einstein-plus-scalar action is an explicit hypothesis. Constructing a regular body in that action does not establish it as the law of nature.
