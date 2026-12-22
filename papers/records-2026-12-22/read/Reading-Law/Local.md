[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Local.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A finite reading ball cannot identify the whole geometry

[Guide](README.md) · [Hyperbolic preparation](../Sourced-Room/Target.md) · [Central measurements](../Sourced-Room/TwoMeasurements.md) · [Expansion optimum](#7-even-the-sharp-expansion-budget-allows-nonhomogeneous-geometry) · [Numerical test](../../collection/Reading-Law/local.py)

Fix any finite radius $F$ in the space of scalar readings. There is a smooth, complete, rotationally symmetric reading metric that agrees with hyperbolic space on a neighbourhood of the entire ball $f\le F$ and has variable negative curvature outside. It gives **the same sharp global density threshold, the same limiting expansion, and exactly the same minimizing Einstein data inside the ball**. This provides a counterexample to inferring global homogeneity from the local readings and these bounds.

Here $f$ is distance in the metric of scalar values. The physical spatial metric is determined separately. As in [Target](../Sourced-Room/Target.md), take $8\pi G=1$, zero cosmological constant, a clock with initial normal speed $w>0$, three scalar readings with constant proper Jacobian $J=a^3>0$, and mixed coupling $g$ with $s=gJ$. The construction also admits $s=0$ as a control.

There are two optimization problems. Sections 1–6 retain the earlier minimum of matter energy on each reading ball. Section 7 gives a separate family where the supremum of the mean expansion is **exactly** the sharp value in [Budget](Budget.md), even with nonconstant curvature on both the reading space and the physical slice.

## 1. Put the curvature change outside the experiment

Choose $b>0$ and use $x=bf$. Write the reading metric as

```math
 G=df^2+S(f)^2d\Omega^2,\qquad
 S(f)=\frac{\Sigma(x)}b,\qquad
 \Sigma(x)=\sinh x\,e^{\epsilon\beta(x-A)}.
```

Take $A=\max(1,bF+1/4)$, $B=A+1$ and

```math
 \beta(t)=
 \begin{cases}
 \exp(4-1/[t(1-t)]),&0<t<1,\\
 0,&\text{otherwise},
 \end{cases}
 \qquad
 0<\epsilon\le \frac{1}{128\sinh^2 B}. \tag{1}
```

All derivatives of the bump vanish at its endpoints. The centre is exactly hyperbolic, the angular radius is positive for $f>0$, and every escaping path has infinite length since its length bounds the change in $f$. Radial lines attain the distance $f$ from the centre.

Use dots for $x$ derivatives and primes for $f$ derivatives. On the bump put $y=1/[t(1-t)]\ge4$. Then
$$
 \dot\beta=y^2(1-2t)e^{4-y},\qquad
 \ddot\beta=[y^3(y-2)(1-2t)^2-2y^2]e^{4-y}.
$$
Thus $|\dot\beta|\le16$ and $|\ddot\beta|\le64$. For the latter estimate the negative part is at most $32$ and the positive part is at most $y^3(y-4)e^{4-y}\le432/e^2$, by maximization at $y=6$.

Two consequences of (1) are useful. First, for every $x>0$,
$$
 c=\dot\Sigma/\Sigma=\coth x+\epsilon\dot\beta,\qquad
 \dot c=-\mathrm{csch}^2 x+\epsilon\ddot\beta
 \le-\tfrac12\mathrm{csch}^2 x<0 .
$$
Since $c\to1$, it follows that $c>1$. Second,

```math
 \ddot\Sigma/\Sigma
 =1+\epsilon(2\coth x\,\dot\beta+\ddot\beta)+\epsilon^2\dot\beta^2>0
```

because on the shell $\coth x<2$ and $128\epsilon\le1/\sinh^2 2<1$. Hence $S'=\dot\Sigma>1$ away from zero.

The radial and tangential sectional curvatures of $G$ are $-b^2\ddot\Sigma/\Sigma$ and $b^2(1-\dot\Sigma^2)/\Sigma^2$. Both are negative. At $x=A+1/2$ the radial curvature is $-b^2(1-32\epsilon)$, while at every point inside the test ball all planes have curvature $-b^2$. No isometry can send such an interior point to the shell midpoint. The new metric is nonhomogeneous. This example uses smoothness and would be excluded by a hypothesis of real analyticity in the same radial coordinate.

## 2. A bound on the entire tail

Set

```math
 W(f)=\int_0^f S(t)^2dt,\qquad D=W/S^2,\qquad
 d(x)=bD(f)=\int_0^x\frac{\Sigma(t)^2}{\Sigma(x)^2}\,dt .
```

The derivative of the hyperbolic ratio tends to zero. Small absolute errors on an arbitrarily large finite grid would give no proof of positivity on the end. Instead, strict decrease of $c$ yields

```math
 0<d(x)\le\int_0^x e^{-2c(x)(x-t)}\,dt
 =\frac{1-e^{-2xc(x)}}{2c(x)}<\frac12,\qquad
 D'(f)=\dot d(x)=1-2c(x)d(x)>0 .
```

This holds for every positive finite $x$. Beyond the shell the exact relation is

```math
 d(x)=\frac{\coth x-x\,\mathrm{csch}^2 x}{2}
       +\frac{\Delta}{\sinh^2 x},\quad
 \Delta=\int_A^B\sinh^2 t\,\big(e^{2\epsilon\beta(t-A)}-1\big)\,dt>0. \tag{2}
```

The metric there is again hyperbolic, while the integrated volume retains the extra constant $4\pi\Delta/b^3$. In particular $D\uparrow1/(2b)$ with $D',D''\to0$. Equations (1) and (2) control both the shell and the full exterior.

The same global area to volume bound holds for arbitrary smooth compact domains in the reading space. The regular vector $D\partial_f$ has divergence one and norm below $1/(2b)$. Integrating its divergence gives $`\mathrm{Area}(\partial\Omega)\ge2b\,\mathrm{Vol}(\Omega)`$. Concentric balls approach equality in the ratio by (2), so the infimum is exactly $2b$.

## 3. Matter, the common cone and the density ceiling

Use the kinetic metric $G$ on the scalar triplet, the canonical clock and the shifted Maxwell action of [Dynamics](../Sourced-Room/Dynamics.md) with

```math
 L=gW(f)\omega,\qquad dL=g\,d{\rm vol}_G,\qquad
 \widehat{\mathcal F}=\mathcal F+\phi^*L .
```

Here $\omega$ is the unit-sphere area form. The two-form is smooth at the centre since $W(f)/f^3$ is smooth and even there. In the equations for the shifted field the Maxwell source is $`\phi^*dL`$. In the scalar variation the exact part of the pullback variation pairs with the Maxwell equation. The remaining coupling involves only first scalar derivatives and $\widehat{\mathcal F}$. The scalar principal operator is the metric wave operator times the positive matrix $G$ and the connection terms are lower order. In a first-order formulation with first scalar and metric derivatives as variables, the Maxwell sources are algebraic. The clock, scalar, physical Maxwell and harmonic-gauge Einstein waves retain the common spacetime light cone.

On the initial slice take $\phi=(f,\text{angles})$ in polar coordinates, zero normal triplet velocities, spatially constant clock, and ordinary $\mathcal F=0$. The matter flux vanishes. The minimizing spherical data of [Target §2](../Sourced-Room/Target.md) take the form
$$
 U^4-JU=s^2D^2,\quad U\ge a,\qquad
 d\ell=df/U,\quad r=S\sqrt{U/J},\quad
 h=d\ell^2+r^2d\Omega^2,\quad
 \widehat B_\ell=sD/U .
$$
Indeed $S^2U/r^2=J$, the shifted flux is $4\pi gW$, and the two equal tangential stretches are $\sqrt{J/U}$. The quartic has a unique regular root on $[a,\infty)$ since $4U^3-J\ge3J$. It gives
$$
 \rho=\frac{w^2+U^2+2J/U+(sD/U)^2}{2}
      =\frac{w^2}{2}+U^2+\frac{J}{2U}.
$$
This saturates the calibrated lower bound on each reading sphere. The density is increasing for $s\ne0$ and has the hyperbolic supremum
$$
 U_\infty^4-JU_\infty=\frac{s^2}{4b^2},\qquad
 \rho_\infty=w^2/2+U_\infty^2+J/(2U_\infty).
$$
Thus a local ceiling $\rho_{\max}>\rho_0=(3a^2+w^2)/2$ admits the whole end exactly for $b\ge |s|/(2P_c)$, where $U_c\ge a$ solves $\rho(U_c)=\rho_{\max}$ and $P_c^2=U_c^4-JU_c$. Necessity follows from the sphere bound on arbitrarily large balls. Sufficiency includes the gravity check below. At equality the ceiling is attained only in the limit for $s\ne0$. With $s=0$ one has $U=a$, $\widehat B_\ell=0$ and $\rho=\rho_0$ everywhere, for either reading metric.

## 4. Einstein completion and bounded expansion

Write $p=dr/d\ell$ and $q=p/r$. Then
$$
 p=\frac{U^{3/2}}{\sqrt J}\left(S'+\frac{SU'}{2U}\right)\ge1,
 \qquad q=Ubc+U'/2 .
$$
Here $U'\ge0$ by the result on $D'$. The physical metric is complete since $U\le U_\infty$ and $r>0$ away from the smooth centre. Use the two eigenvalues $v$ (angular) and $b_K$ (radial) of the extrinsic curvature, with either fixed sign in

```math
 \mu(r)=\int_0^r \rho(y)y^2\,dy,\qquad
 m=\mu/r^3,\qquad
 v=\pm\sqrt{q^2-r^{-2}+m},\qquad b_K=v+r\,dv/dr . \tag{3}
```

The radicand is at least $\rho_0/3$ since $p\ge1$. Near the centre these data are precisely the regular hyperbolic data. The last equation gives $dv/d\ell=q(b_K-v)$. Differentiating $\mu=r(1-p^2+r^2v^2)$ gives the Hamiltonian constraint

```math
 (1-p^2-2r\,dp/d\ell)/r^2+v^2+2vb_K=\rho .
```

These are the [two Einstein constraints](../Sourced-Room/Geometry.md) with zero matter flux.

From (2) and the regular root, $U',U''\to0$. Hence $q\to bU_\infty$, $dq/d\ell\to0$, and both physical spatial sectional curvatures $r^{-2}-q^2$ and $-dq/d\ell-q^2$ tend to $-b^2U_\infty^2$. Also $m\to\rho_\infty/3$ by averaging the density. In (3),

```math
 b_K-v=\frac{2\,dq/d\ell+2/r^2+\rho-3m}{2v}\longrightarrow0,\qquad
 v,\ b_K\longrightarrow\pm\sqrt{b^2U_\infty^2+\rho_\infty/3}.
```

Smoothness on compact intervals now gives globally bounded extrinsic curvature and expansion $\theta=b_K+2v$. Equality of limits alone would not imply equality of the maxima on the shell.

If a specified expansion allowance has **strict slack** for the original hyperbolic solution, $\epsilon$ can also be reduced to retain it. For fixed $A,b$, smooth dependence gives uniform convergence to the original profiles on compact intervals as $\epsilon\downarrow0$. On the end $\Delta=O(\epsilon)$ in (2) gives uniform convergence of $D$ through two derivatives and hence of $U,q,dq/d\ell$ and $1/r$ there. For $m$ use
$$
 m'=(q/U)(\rho-3m).
$$
Beyond $B/b$, $q/U\ge b$ with a uniform upper bound. Subtracting this equation for the two profiles gives a linear equation with damping at least $3b$, initial difference tending to zero and uniformly vanishing forcing. Its integral solution gives uniform convergence of $m$ on the whole end. Equation (3) and the displayed formula for $b_K-v$ finish the argument. There is no claim about an externally imposed expansion cap with zero slack.

## 5. What a finite laboratory can identify

All target coefficients agree on $`f<A/b`$. The volume primitive $W$, the proper distance integral starting at zero, and the mass integral in (3) use only inner values. Thus on the specified ball the reading calibration, all matter fields, spatial metric and extrinsic curvature coincide exactly when the same expansion sign is chosen. The two central predictions in [Two measurements](../Sourced-Room/TwoMeasurements.md) are

```math
 k_c=-b^2a^2-\frac{5s^2}{27a^2},\qquad
 D_c=-w^2\partial_T^2\log J\big|_c
     =3a^2+s^2/a^2+6b^2a^2 .
```

Here $D_c$ denotes a clock measurement, distinct from the volume ratio $D(f)$. With $a=w=b=s=1$, both models give $k_c=-32/27$ and $D_c=10$.

Local uniqueness and finite propagation give the same evolution, up to gauge, on common domains of dependence while the field values stay in the agreement region and smooth solutions exist. A compact interior laboratory has such an interval by continuity. Experiments that reach other readings or receive signals from outside the common initial patch need separate analysis. The quantifiers matter. Each specified finite reading ball admits its own indistinguishable extension. A single radial metric agreeing on all finite balls would agree everywhere.

Both complete examples have infinite volume and total matter energy. A finite density ceiling and bounded expansion do not ensure unrestricted two-way access or global existence of the evolution. Additional assumptions such as homogeneity, or new observations probing the shell, could exclude this particular extension.

## 6. Numerical checks

Run [local.py](../../collection/Reading-Law/local.py) with standard Python. It uses $a=w=b=s=F=1$, $A=1.25$, $B=2.25$, and the upper value $\epsilon=0.00035499971253$ in (1). Composite Simpson integration gives $\Delta\simeq0.002210174244$. The code integrates the volume correction and the Einstein mass separately. It compares all sampled profiles to a run with $\epsilon=0$ through $f=1.25$, checks the zero-source control, and evaluates derivatives in both constraints by centred fourth-order differences.

| Reading $f$ | Target radial curvature | $D-D_{\rm hyp}$ | $D'$ | $\rho$ | $v$ | $b_K$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | −1.000000 | 0 | 0.2267 | 2.042185 | 1.358613 | 1.357321 |
| 1.50 | −1.009449 | −6.44e−5 | 0.1441 | 2.071491 | 1.359564 | 1.365151 |
| 1.75 | −0.988640 | −1.891e−4 | 0.1107 | 2.083077 | 1.358821 | 1.351980 |
| 2.25 | −1.000000 | 1.004e−4 | 0.05889 | 2.099436 | 1.359832 | 1.361906 |
| 10 | −1.000000 | 1.822e−11 | 7.417e−8 | 2.116200 | 1.362107 | 1.362107 |

Maximum absolute constraint residuals on $1/4\le f\le10-2/n$ with mesh $1/n$ are shown below.

| $n$ | Hamiltonian | Momentum |
|---:|---:|---:|
| 128 | 2.64e−6 | 1.16e−6 |
| 256 | 1.70e−7 | 7.49e−8 |
| 512 | 1.07e−8 | 4.74e−9 |
| 1024 | 6.73e−10 | 2.97e−10 |

The predicted limits are $\rho_\infty\simeq2.11620046$ and $v_\infty=b_{K,\infty}\simeq1.36210682$ on the expanding branch. The table tests numerical consistency over a finite interval. The infinite-tail and exact local-agreement statements follow from the construction.

## 7. Even the sharp expansion budget allows nonhomogeneous geometry

Now adopt the expense in [Budget](Budget.md), namely $`H_*=\sup|\theta|/3`$ under a local density ceiling $\rho_{\rm cap}>\rho_0$. Fix $s\ne0$ and put

```math
 t_*=\min\{2(\rho_{\rm cap}-\rho_0),\sqrt{3/2}\,|s|\},\quad
 \alpha=t_*/6,\quad k=\frac{|s|}{2\sqrt{t_*}},\quad
 b=k/a,\qquad H^2=k^2+\rho_0/3+\alpha .
```

In particular $k^2\ge\alpha>0$. We will attain $`H_*=H`$. Keep the same shell and matter law, imposing the smaller amplitude

```math
 0<\epsilon\le\frac{\alpha}{1200\,k^2\cosh^2 B}. \tag{4}
```

Choose **all three stretches equal to $a$** in place of the quartic root prescription. Thus $f=a\ell$, $r=S/a=\Sigma/k$, $p=\dot\Sigma$, and $`\phi^*G=a^2h`$. This choice preserves the required Jacobian. Both metrics change curvature on the shell. The shifted field still has divergence $s$ and takes the radial value $sD/a$. Let

```math
 z=kr=\Sigma,\qquad j=2bD=2d,\qquad
 u=1-j^2,\qquad \bar u(z)=\frac3{z^3}\int_0^z u(t)t^2\,dt .
```

Here $0\le j<1$. Hence $`|\widehat B|^2=t_*j^2`$ and
$$
 \rho=\rho_\infty-3\alpha u,\qquad
 \rho_\infty=\rho_0+3\alpha\le\rho_{\rm cap},\qquad
 m=\mu/r^3=\rho_\infty/3-\alpha\bar u .
$$
Use (3) on the expanding branch, with this new density and geometry. The resulting initial data solve the constraints and exactly match the corresponding **radial homothetic** hyperbolic data inside the test ball. Their central $k_c=-k^2$ differs from the finite-ball energy minimum in §5.

**An estimate for the average deficit.** From $\dot j=2(1-cj)$ we get $`z\,dj/dz=2(1/c-j)`$. Thus

```math
 z\,du/dz+2u=2[(j-1/c)^2+1-1/c^2]>0.
```

Consequently $z^2u$ increases and $\bar u\le3u$. Since also $\bar u\le1$, we have $\bar u^2\le3u$. This compares the deficit in the mass integral to the local deficit even arbitrarily far from the shell.

**Control the shell in the constraint.** Define
$$
 e=\frac{p^2-1}{r^2}-k^2,\qquad
 \frac{e}{k^2}=c^2-\Sigma^{-2}-1,\qquad
 r e_r=2k^2(\ddot\Sigma/\Sigma-1)-2e.
$$
Both $e$ and $r e_r$ vanish off the shell. On it $j<1/c\le\tanh B$ by §2, so $u\ge1/\cosh^2 B$. From the bump bounds,

```math
 \begin{aligned}
 |e|/k^2
 &\le 2\epsilon\coth x\,|\dot\beta|+\epsilon^2\dot\beta^2+
       (1-e^{-2\epsilon\beta})\mathrm{csch}^2x\le68\epsilon,\\
 |\ddot\Sigma/\Sigma-1|&\le129\epsilon .
 \end{aligned}
```

Using (4) gives the following estimates everywhere,
$$
 |e|\le\alpha u/16,\qquad
 |r e_r|\le\alpha u/3,\qquad
 |e+r e_r/3|\le\alpha u/8 .
$$
For the last bound use $e+r e_r/3=[e+2k^2(\ddot\Sigma/\Sigma-1)]/3$.

**No overshoot.** Equation (3) gives
$$
 v^2=k^2+e+m=H^2+e-\alpha\bar u,\qquad
 \frac{\theta}{3}=v+\frac{\rho-3m+r e_r}{6v}.
$$
Here $v^2\ge15\alpha/16$, and $\rho-3m\ge0$ by monotonicity of $\rho$. These bounds give $\theta>0$. Since $H^2\ge2\alpha$, also $H+v>(7/3)\sqrt\alpha$. Therefore
$$
 (H-v)^2=\frac{(\alpha\bar u-e)^2}{(H+v)^2}
 \le\frac{9}{49}(\sqrt3+1/16)^2\alpha u<\frac35\alpha u .
$$
The identity
$$
 2v(H-\theta/3)
 =\alpha u-(H-v)^2-e-\frac{r e_r}{3}
 >\frac14\alpha u
$$
proves $`\theta/3<H`$ at every finite radius. On the end $u,\bar u\to0$ and $e=r e_r=0$, so $v,b_K,\theta/3\to H$. Thus

```math
 \boxed{H_*^2=\rho_0/3+t_*/6+s^2/(4t_*) .}
```

The contracting sign gives the same expense. This proves attainment directly. Its optimality across the full comparison class uses the separate lower bound in [Budget](Budget.md). Even imposing that optimum cannot force global constant curvature within the stated smooth class. The deficit can stay positive on every finite ball and vanish at infinity.

For a numerical check [local.py](../../collection/Reading-Law/local.py) takes $a=b=w=k=1$, $s^2=24\alpha$, $F=1$, (4) at equality and $\rho_{\rm cap}=\rho_0+3\alpha$. The two choices below cover a tight cap and the transition to the generous regime. The code evaluates the constraints and the positive margin above using a separate mass quadrature.

| $\alpha$ | $\epsilon$ | $H$ | $H-\theta(10)/3$ | Largest sampled residual at $n=1024$ |
|---:|---:|---:|---:|---:|
| 0.25 | 9.05519e−6 | 1.384437310 | 1.41e−8 | 1.73e−11 |
| 1 | 3.62208e−5 | 1.632993162 | 4.80e−8 | 6.82e−11 |
