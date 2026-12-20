# A clock inside a body that makes its own metric

[Guide](Clocks-That-Weigh.pdf) · [Signal and readout](TwoShell.md) · [Freely moving medium](Mobile.md) · [Pressure](PressurePort.md) · [Proof checks](MetricBody.lean) · [Arithmetic](MetricBody.py) · [Results](MetricBody.txt)

The moving oscillator model gives a wave that changes sign when the clocks are reversed. Its entire stress stays the same. How could that wave be sourced by the stress? For that action it cannot. Here we change the material physics. A clock changes how much space a piece of matter wants to occupy. The resulting pressure and the motion it induces both enter the same stress that weighs the body.

**[P] Scope.** We give a nonlinear matter action, construct its spherical equilibrium with gravity and a free surface, and derive a nonnegative second variation in the coupled field, displacement and clock variables. The signal calculation, including quantization, is for this **quadratic** dynamics. It includes a moving surface and a static monopole. Its stable radial sector gives a noise bound. We do not assume fixed supports or an independent sign charge in that calculation.

**The gravity model is a deliberately testable rival.** We use a scalar field in Minkowski space and a common conformal metric for matter. Such a metric cannot account for the observed solar bending or delay of light. See [LightTest](LightTest.md) and the discussion of [scalar metric gravity by Deruelle](https://arxiv.org/abs/1104.4608). Our exponential parametrization with canonical kinetic term is specified below. The construction shows which parts of a measurement are possible even in an empirically inadequate model. Recovering these features does not select the observed law. We supply time, dimension, background causal structure, action, material labels, quantum rules and initial state.

## 1. A universal coupling and a material with a reference density

Use signature $(-,+,+,+)$ and $c=\hbar=1$. Write $g_{\mu\nu}=e^{2s}\eta_{\mu\nu}$ with $s=\beta\varphi$, $\beta>0$, and take the canonical scalar action $`-\tfrac12\int\partial_\mu\varphi\partial^\mu\varphi\,d^4x`$. At weak field the Newton constant in this pure scalar theory is $\beta^2/(4\pi)$. Every coupling of matter to the field below is through $g$.

Use material labels $a$ in the reference ball $B_R$. Let $X(t,a)$ be the position, $J=\det(\partial_a X)>0$, $v=\partial_t X$, $\gamma=(1-|v|^2)^{-1/2}$. Fix the number per label volume $N$. Proper number density and elapsed time on each element are
$$
 n=\frac{N}{e^{3s(t,X)}J\gamma},\qquad d\tau=e^{s(t,X)}dt/\gamma .
$$
A constant $B>0$ sets the units of the proper energy density. Choose
$$
 \rho(n)=B(1+3n^{4/3}),\quad
 p=n\rho'(n)-\rho=B(n^{4/3}-1),\quad
 -\rho+3p=-4B .
$$
This is the familiar linear relation $p=(\rho-4B)/3$ used in [ideal bag equations of state](https://link.springer.com/article/10.1140/epjc/s10052-020-08433-6). We make no identification of the proposed device with a quark star.

Take the matter action

```math
 S_m=-\int_{\rm body}\sqrt{-g}\,\rho(n)\,d^4x
 +\int d^3a\,d\tau\left[\frac{I(a)}{2}\left(\frac{dy}{d\tau}\right)^2-H_a(n,y)\right]. \tag{1}
```

The second term stores energy locally in a scalar clock $y$. Its coefficients are fixed at manufacture. If $T^{\mu\nu}$ denotes the variation of the **whole** matter action with respect to the metric, $`\delta S_m=\frac12\int\sqrt{-g}\,T^{\mu\nu}\delta g_{\mu\nu}`$, the scalar equation is

```math
 (\partial_t^2-\Delta)\varphi=\beta e^{4s} T^\mu{}_\mu . \tag{2}
```

It follows directly by conformal variation. Matter on its equations has $\nabla^g_\mu T^{\mu\nu}=0$ by a compact coordinate variation of the worldlines and metric, with the natural surface equation included. In flat coordinates the divergence of $e^{6s}T^{\mu\nu}$ equals $`e^{4s}T^\alpha{}_\alpha\,\partial^\nu s`$. This is cancelled by the canonical field stress using (2). The physical metric and the flat field coordinates play different roles. No independent displacement-dependent scalar force has been added.

## 2. Build the rest state first

Denote the static logarithmic potential by $s_0(r)$, its surface value by $s_R$, and put
$$
 A=B e^{4s_R},\qquad \rho_c=4A,\qquad \lambda=\beta\sqrt{\rho_c}.
$$
Here $\lambda$ is an inverse length, unrelated to the direct mixing in [LocalSignal](LocalSignal.md). Use $R=1/10$ and $\lambda=10^{-15}$ in period units. The general estimates use $R\le1$ and $0<\lambda\le1/100$. Set $X=a$, $y=0$, $N=e^{3s_R}$, and $`n_*(a)=e^{3(s_R-s_0(|a|))}`$. Choose $H_a$ and its first derivatives to vanish at $`(n_*,0)`$.

Then $`n=n_*`$ and $p(R)=0$. Since $e^{4s_0}(\rho+p)=\rho_c$, differentiating gives hydrostatic balance $p'=-(\rho+p)s_0'$. Equation (2) gives

```math
 (r^2s_0')'=\lambda^2 r^2 e^{4(s_0-s_R)}\quad(0<r<R),\qquad
 s_0(r)=-R^2s'_0(R)/r\quad(r\ge R).
```

First choose $R,\lambda,\beta$. Solve for $h=s_0-s_R$ inside by fixed point iteration of

```math
 h(r)=-\lambda^2\int_r^R v^{-2}\int_0^v x^2 e^{4h(x)}\,dx\,dv .
```

This maps the closed interval of continuous functions with $-\lambda^2 R^2/6\le h\le0$ into itself. Its uniform Lipschitz constant is at most $2\lambda^2R^2/3<1$. Thus a unique regular solution exists there, with $`0<s'_0(r)\le\lambda^2r/3`$ for $r>0$ inside. Set $`s_R=-R s'_0(R)`$ and $B=\lambda^2 e^{-4s_R}/(4\beta^2)$. The potential and its derivative match continuously. The common mass is present all the way to infinity. Define fluctuations about this solution without treating an infinite static displacement as a vector in the free radiation vacuum.

For the material constants choose

```math
 I=e^{s_0(a)},\quad d=\sqrt{\rho_c}\log(n_*/n),\qquad
 H_a=e^{-s_0(a)}\left(\tfrac{C}{2} d^2-\kappa(a)y d+\tfrac12 m^2(a)y^2\right).
```

Here $s_0(a)$ means $s_0(|a|)$ at the **reference label**, independent of future metric variations. Use
$$
 C=1/6,\qquad |\kappa|\le1/2,\qquad 38\le m^2\le41 .
$$
We take both spring coefficients radial, so the radial sector is invariant. These are choices, including a position-dependent clock calibration. The spring energy is positive since $Cm^2>\kappa^2$. The term linear in $y d$ gives a pressure even at $d=0$. Reversing the displacement can therefore reverse a component of the Hilbert stress. This is the change of mechanism from [Mobile](Mobile.md).

## 3. Derive the motion, including the surface

Use perturbations $x=\sqrt{\rho_c}(X-a)$, $\phi=\varphi-s_0/\beta$, and $y$. Define
$$
 D=\nabla\cdot x,\qquad
 H=3(\lambda\phi+x\cdot\nabla s_0),\qquad
 w=e^{4(s_0-s_R)} .
$$
The linear part of $d$ is $D+H$. The advection term $x\cdot\nabla s_0$ enters explicitly. The velocity factor in $n$ has no linear variation.

In label coordinates the first integrand of (1) becomes the negative of
$$
 B e^{4s(t,X)}J+3A J^{-1/3}(1-|v|^2)^{2/3}.
$$
Split off $AJ$ from the first term. Expanding this piece together with the second term cancels the first change in $J$ and its quadratic determinant contribution. The remaining quadratic terms in the Lagrangian are $|\dot x|^2/2-D^2/6$. The rest of the potential is the integral of $B e^{4s}-A$ over the **moving** body. The unperturbed integrand vanishes at the boundary. If the boundary moves normally by $\zeta=x_n/\sqrt{\rho_c}$, integrating a thin strip contributes

```math
 \tfrac12(4A s'_0(R))\zeta^2+4A\beta\phi\zeta .
```

Tangential shifts give no additional terms at this order because the background boundary value is constant and the integrand is zero there. The interior linear term cancels the background field variation. The interior quadratic term is $8B e^{4s_0}\beta^2\phi^2$. The spring part has vanishing first variation, so only its background time factors multiply the second variation.

Write the quadratic Lagrangian as half the sum of the three squared velocity norms minus $a(U,U)/2$, $U=(\phi,x,y)$. Norms of $\phi$ are on all space and those of $x,y$ on the ball. The full form is

```math
\begin{aligned}
 a(U,U)={}&\int_{\mathbb R^3}|\nabla\phi|^2\\
 &+\int_{B_R}\!\left[4\lambda^2 w\phi^2+D^2/3+
 C(D+H)^2-2\kappa y(D+H)+m^2 y^2\right]\\
 &+\int_{\partial B_R}\!\left[s'_0(R)x_n^2+2\lambda\phi x_n\right]. \tag{3}
\end{aligned}
```

There is no restriction to zero normal displacement. The cross term is essential to both the boundary force and the signal.

Set $b=C(D+H)-\kappa y$ and $p_c=-D/3-b$. In the interior the three linear equations are
$$
 \ddot x=-\nabla p_c-3 b\nabla s_0,\quad
 \ddot y=-m^2 y+\kappa(D+H),\quad
 (\partial_t^2-\Delta+4\lambda^2 w)\phi=-3\lambda b .
$$
Outside the ball the last equation is the free wave equation. The scalar is continuous, with jump of outer minus inner normal derivative $\lambda x_n$. The free surface satisfies $`p_c=s'_0(R)x_n+\lambda\phi`$. These follow by spatial integration by parts in (3). The leading propagation speeds in the bulk are one for the scalar, $1/\sqrt2$ for longitudinal sound and zero for the transported labels and internal oscillators. To see the derivative counting, use first-order variables $\dot x,D,y,\dot y,\dot\phi,\nabla\phi,x,\phi$ and include $H$ and $y$ in $p_c$. The principal equation for $\dot p_c$ contains only $-\nabla\cdot\dot x/2$. The force $-\nabla p_c$ closes the sound block. The boundary equations mix these systems locally. These are properties of the linearization about rest.

## 4. Can the moving edge make the equilibrium unstable?

Complete the clock square. For $u=D+H$,
$$
 C u^2-2\kappa y u+m^2 y^2=(u-6\kappa y)^2/6+(m^2-6\kappa^2)y^2\ge36y^2.
$$
The only indefinite term left to test is on the boundary. We first give the estimate used for the measurement and then check nonspherical disturbances as well.

**Radial sector.** Regular radial $x$ has $`x_r(r)=r^{-2}\int_0^r t^2D(t)\,dt`$. Cauchy–Schwarz and integration give

```math
 \|x_n\|_{\partial}^2\le R\|D\|^2/3,\quad \|x\|\le R\|D\|,\quad
 \|\phi\|_{\partial}^2\le R\|\nabla\phi\|^2,\quad
 \|\phi\|_{B_R}^2\le R^2\|\nabla\phi\|^2/2 .
```

The last two use radial integration from infinity with the weight $r^{-2}$. Applying $2|uv|\le u^2+v^2$ to the surface term gives

```math
 a(U,U)\ge0.99\|\nabla\phi\|^2+\tfrac14\|D\|^2+36\|y\|^2 . \tag{4}
```

This also proves closedness after adding the $L^2$ norm on the radial energy domain. Take the closure of smooth regular fields with scalar gradient and displacement divergence in $L^2$. The trace estimates make all the extra terms continuous. There is no normalizable kernel in this sector.

**All angular sectors.** For a harmonic of degree $j\ge1$ let $v$ be its scalar radial amplitude. Write $`h=s'_0>0`$ on $r>0$, and $a_R=h(R)$. Differentiating the static equation gives

```math
 -(r^2h')'+(2+4\lambda^2 r^2 w\,1_{r<R})h=0\quad (r\ne R),\qquad
 h'(R+)-h'(R-)=-\lambda^2 .
```

Use $v=h(v/h)$ inside and outside separately. Integrating by parts gives

```math
 \int_0^\infty\!\left[r^2|v'|^2+
 (j(j+1)+4\lambda^2 r^2 w\,1_{r<R})|v|^2\right]dr
 =\int_0^\infty\!\left[r^2 h^2|(v/h)'|^2+(j(j+1)-2)|v|^2\right]dr
 +R^2\frac{\lambda^2}{a_R}|v(R)|^2 .
```

At zero $h$ is proportional to radius to leading order. At infinity use compact tests then close the form. The last term completes the surface square $R^2a_R|x_n+\lambda v(R)/a_R|^2$ in the same normalized harmonic. The remaining divergence and clock terms are nonnegative. Thus no negative direction occurs even without imposing symmetry on the disturbance. The full form is closed on $H^1$ for the scalar and square-integrable displacement with square-integrable divergence and normal trace, with $y$ in $L^2$. The surface cross term is controlled by half the positive normal trace term plus a constant times the scalar trace squared. The latter is bounded by an arbitrarily small multiple of the gradient norm squared plus a finite multiple of the scalar norm squared, by the trace inequality on a collar. This gives equivalence of form norms after adding a sufficiently large multiple of the state norm squared.

A rigid translation by $d_0$ has $x=\sqrt{\rho_c}d_0$, $\phi=-d_0\cdot\nabla s_0/\beta$, $y=0$. It makes every square vanish. Some volume-preserving tangential material motions can also be neutral. We do **not** take a unique ground state for these modes. Spherical preparation and the concentric shell measurement couple only to the radial block at quadratic order.

## 5. How this changes the physical inference

The scalar source in (2) is precisely the matter trace, including a pressure response and advection of the mass boundary. This solves the earlier parity problem for a changed action. Even energy stored in a spring about zero displacement can give an odd pressure because differentiating its energy with respect to volume exposes the sign. The pressure coefficient and equation of state are explicit inputs.

[TwoShell](TwoShell.md) constructs an initial mode of this body, keeps the surface terms in its reaction estimate and computes the resulting clock record. [MetricBody.lean](MetricBody.lean) checks algebraic steps including determinant cancellation, spring positivity, the surface square and threshold implications. The material variation, background construction and angular form analysis are written arguments. [MetricBody.py](MetricBody.py) checks numerical margins and a separate example of the static and translation equations at stronger loading.

The nonlinear action is used to specify the charges and the second variation. A bound on actual nonlinear evolution for a finite preparation, including possible fluid caustics, a microscopic derivation of the material, the clock controller and a viable theory for gravity remain open.
