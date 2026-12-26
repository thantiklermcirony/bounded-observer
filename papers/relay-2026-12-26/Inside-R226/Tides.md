# Can three shapes certify a gravitational tide?

**Daniel John Murray · The Bounded Observer · R226 · Analytical draft for independent review**

[Guide](README.md) · [Local geometry](Tangent.md) · [Scale](Scale.md) · [Matter and focusing](Gravity.md) · [Calculations](tides.py)

Follow one narrow bundle of signals. Compare the shape of its cross section at three places, discarding the size each time. A distortion inherited before the first measurement can keep growing even if there is no further tidal shear. How do we tell whether anything along **this part** of the journey forced the shape to change?

**The three readings are points in a hyperbolic plane. If the middle one misses the segment between the others, some Weyl curvature acted inside the measured interval.** The test survives arbitrary changes of local length unit, a fixed unknown linear calibration at launch and an unknown rate of travel. It needs no gravity equation. With a further bound on an optical size ratio, the miss gives a sharp lower bound on peak tidal shear.

There is a complementary inverse result. Forward and backward angular maps together give an exact differential formula for the two tidal components on a ray. Five distinct directions at one event recover the full four-dimensional Weyl tensor in a specified frame. The number five counts **directional curvature readings**, each requiring more than a single arrival time. A sixth gives an independent consistency test.

There is also a sharp limitation. Even a continuum of rays between finitely many observation layers can agree exactly with flat geometry while the curvature **at a sampled event** differs. With regularity bounds the pointwise inverse has a quantitative resolution limit.

## 1 · Observations and assumptions

Assume the common tangent cones of [this edition](Tangent.md) give a smooth Lorentzian conformal structure in four dimensions. Assume signals trace its null geodesics, neighbouring paths and their tangent directions are identifiable in local event charts, and there is one resolved branch with no caustic on the measured interval. These are geometric optics and access assumptions. A refracting medium, anisotropic detector, unresolved multiple paths or wavelength effects can invalidate the test. We do not assume Einstein's equation or vacuum.

For positive screen lengths use signature $(-+++)$, the negative of the representative in [Scale](Scale.md), with the same curvature convention $`R^\rho{}_{\sigma\mu\nu}=\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}+\cdots`$. This sign change keeps the connection and changes the sign of all-lowered curvature. Fix an arbitrary smooth increasing label $t$ with nonzero derivative along a central ray $\gamma$, and put $K=d\gamma/dt$. Its screen is the two-dimensional space $K^\perp/\mathbb R K$. Orthogonality is determined by the cone. Choose any metric representative and orthonormal screen axes. The representative assigns units that will cancel.

For a fixed launch event $P$ and a cut $Q=\gamma(t)$ define two real two-by-two differential maps.

* $F$ sends the screen part of a change of initial tangent $K_P$ to the screen displacement at $Q$.
* $G$ sends the screen part of a change of initial tangent $-K_Q$ on the past cone of $Q$ to the displacement at $P$.

A shift along the central ray drops out on the screen, so the transverse cuts need not be simultaneous in any metric. With an observed unit angle one must multiply it by the local magnitude of the chosen tangent relative to the local time axis to get a tangent variation. Arbitrary independent angle gains at every cut would change the inverse. The past map uses incoming directions of signals from nearby emission events. It requires no signal sent backwards in time.

Write

$$
 \rho_F=\sqrt{|\det F|},\qquad \rho_G=\sqrt{|\det G|},\qquad
 M=F/\rho_F,\qquad S=M^\top M,\qquad H=\rho_F\rho_G .
 \tag{1}
$$

The positive shape matrix $S$ has determinant one. It is indexed by the launch axes, which stay fixed. Under $g\mapsto\Omega^2g$, components of output displacements scale by the unit factor at the output, while one unit of input vector scales inversely at the input. Thus $F,G$ acquire opposite factors $\Omega_Q/\Omega_P,\Omega_P/\Omega_Q$ respectively. The matrices $S,M$ and the scalar $H$ are unchanged up to the choices of axes. Independent rotations of the receiving axes leave $S$ unchanged. A common invertible relabelling of launch perturbations $F\mapsto F L$ sends every shape to $L^\top S L/|\det L|$.

In particular no calibrated luminosity, mass, affine distance or source intensity enters (1). Obtaining these maps from a finite number of nearby rays still has aperture and position errors. Section 5 describes the error model.

## 2 · A local formula away from the vertex

The answer in the receiving axes is

$$
 \boxed{\quad W=-\tfrac12 M^{-T}
 \left[S''-S'S^{-1}S'+(\log H)' S'\right]M^{-1}.\quad}
 \tag{2}
$$

Primes denote $d/dt$. The target is $W_{AB}=C(e_A,K,e_B,K)$ with $C$ the all-lowered Weyl tensor. It is symmetric and trace free. Fixing the tangent $K$ makes this quantity conformally invariant in the unit screen axes. Changing the rate of $t$ changes the result quadratically as it must. Indeed under $t=t(\tau)$ the two maps divide by $\dot t(P)$ and $\dot t(Q)$, so the extra second-derivative term in $S_{\tau\tau}$ cancels with the change of $`(\log H)_\tau S_\tau`$. One need not track the orientation of receiving axes between cuts. Only the central $M$ in the desired output frame enters (2).

**Derivation.** The Jacobi map and its reciprocity are established tools of geometric optics. See [Grasso, Korzyński and Serbenta](https://arxiv.org/abs/1811.10284) and [Korzyński and Uzun on bilocal symmetries](https://arxiv.org/abs/2405.05105). Here is the calculation with the normalization in (1).

Choose a computational affine parameter $\lambda$ so $\alpha=d\lambda/dt=1$ at $P$. Let $k=d\gamma/d\lambda$. In parallel screen frames, variation of $\nabla_k k=0$ with commuting variation vector $J$ gives $\nabla_k^2J=R(k,J)k$. For the matrix $D$ of transverse variations this says

$$
 D_{\lambda\lambda}+T D=0,\qquad D(P)=0,\quad D_\lambda(P)=I,
 \qquad T_{AB}=R(e_A,k,e_B,k).
$$

The curvature decomposition gives $T=C(\cdot,k,\cdot,k)+\mathrm{Ric}(k,k)I/2$ on the screen. In these axes $F=D$. For the backward solution with value zero at $Q$ and $\lambda$ derivative $-I/\alpha(Q)$ there, constancy of the Wronskian $D^\top J_\lambda-D_\lambda^\top J$ gives $G=D^\top/\alpha(Q)$. The factor comes from launching with $-K_Q$ instead of $-k_Q$. In particular

$$
 H=\rho_F^2/\alpha .
$$

The same Wronskian with $J=D$ shows $D'D^{-1}$ is symmetric. Put $B=M'M^{-1}$ in the parallel frames. It is symmetric trace free, hence $B^2$ is scalar in two dimensions. Taking the trace-free part of

$$
 D''-(\log\alpha)'D'+\alpha^2 T D=0
$$

after right multiplication by $D^{-1}$ gives $W=-B'-(\log H)'B$. Finally $S'=2M^\top B M$ and $S''-S'S^{-1}S'=2M^\top B'M$. This proves (2) including for noncommuting tides. Returning to the observed axes rotates both sides together.

**Why a scalar supplement matters.** Shape alone at a remote cut generally misses one term. Replace a given $D$ in affine time by $e^{f(t)}D$ with $f$ zero near the launch. Shape stays fixed. The inferred tidal matrix $-\widetilde D''\widetilde D^{-1}$ remains symmetric and its trace-free part changes by $-2 f' B$. Every smooth symmetric profile $T(u)$ so constructed is realized along the central ray of

```math
 g=-2\,du\,dv+d x^\top d x-x^\top T(u)x\,du^2,\qquad x\in\mathbb R^2 .
 \tag{3}
```

Indeed $u$ is affine and the transverse geodesic equation is $x''+T x=0$. A scalar magnification change cannot in general be ignored in differentiating a sheared bundle. The product $H$ removes that ambiguity without fixing a spacetime ruler.

## 3 · A finite test using only three shapes

On the determinant-one positive symmetric matrices put

$$
 d(A,B)=\mathrm{arcosh}\left(\tfrac12\mathrm{tr}(A^{-1}B)\right).
$$

Writing $`S=\left(\begin{smallmatrix}x+y&z\\ z&x-y\end{smallmatrix}\right)`$ gives $x^2-y^2-z^2=1$, $x>0$. The argument of arcosh is the Lorentz inner product with time positive. Thus this is the unit hyperbolic plane with tangent norm

```math
 |V|_S^2=\tfrac12\mathrm{tr}(S^{-1}V S^{-1}V).
```

For example, the distance from the round shape is $\log r$ for a major-to-minor axis ratio $r$. It equals $2\mathrm{artanh}((r-1)/(r+1))$. Here the hyperbolic geometry is **the geometry of relative image distortions**. No negative spatial curvature has been imposed or inferred. The launch relabelling after (1) is an isometry.

Take cuts at $`t_A<t_B<t_C`$ with shapes $`A,B,C_*`$ respectively. Write $`b=d(B,[A,C_*])`$ for the distance to the closed geodesic segment, allowing $`A=C_*`$. This requires only the three matrices. In hyperboloid coordinates the segment of length $l>0$ has points

```math
 \Gamma(r)=\frac{\sinh(l-r)}{\sinh l}A+
           \frac{\sinh r}{\sinh l}C_* ,\qquad 0\le r\le l .
```

Minimise the Lorentz product with $B$ there and apply arcosh. Equivalently $b>0$ precisely when $`d(A,B)+d(B,C_*)>d(A,C_*)`$.

**Three-cut bound.** If $b>0$, then $W$ was nonzero somewhere between the first and last cuts. If also $`0<H_{\min}\le H\le H_{\max}`$ throughout the interval, then for the operator norm

```math
 \boxed{\qquad
 \sup_{[t_A,t_C]}\|W\|\ \ge\
 \frac{4 b}{(t_C-t_A)^2}
 \left(\frac{H_{\min}}{H_{\max}}\right)^2 .\qquad}
 \tag{4}
```

The qualitative result needs no readings of $H$. For the numerical bound the two endpoint sizes alone cannot supply the interval bounds. If shape distances from the reported values are at most $\epsilon_A,\epsilon_B,\epsilon_C$, replace $b$ on the right by

```math
 [b_{\rm reported}-\epsilon_B-\max(\epsilon_A,\epsilon_C)]_+ .
```

**Proof.** Reparametrise by $d\sigma=dt/H$, starting at zero and ending at $L_0$. Write $s$ for the value at $t_B$. In the shape metric the covariant acceleration is

```math
 \mathcal A=S_{\sigma\sigma}-S_\sigma S^{-1}S_\sigma
          =-2 H^2 M^\top W M,\qquad |\mathcal A|_S=2H^2\|W\| .
```

For the first equality with the intrinsic acceleration, the subtracted term is $`|S_\sigma|_S^2 S`$ by the trace-free two-dimensional square identity. This is exactly the normal part in the hyperboloid embedding. Thus vanishing $W$ makes the shapes follow a single geodesic at constant $\sigma$ speed, even if the incoming beam had shear.

Let $z(\sigma)$ be the distance to the point at parameter $\sigma$ on the constant-speed geodesic joining the same endpoints. Wherever $z>0$, $`z''\ge-|\mathcal A|_S`$. To see this, the second derivative of distance for **two geodesics** is nonnegative. Place their current points at $(1,0,0)$ and $(\cosh z,\sinh z,0)$. With parallel unit longitudinal axes and transverse velocity components $v,w$, differentiating the Lorentz product twice gives

```math
 z''=\frac{\cosh z\,(v^2+w^2)-2vw}{\sinh z}\ge0 .
```

Longitudinal velocities cancel. A non-geodesic first curve adds its acceleration projected onto a unit direction, giving the inequality. This computation also proves convexity of separation of geodesics including a meeting point, where the one-sided slope can only jump upwards. In particular a geodesic segment moved at its endpoints by at most $\epsilon$ moves everywhere by at most $\epsilon$ at equal parameter fraction. This proves the error rule.

Since $z$ vanishes at the ends, comparison with a parabola on each component where $z>0$ gives

```math
 b\le z(s)\le s(L_0-s)\sup H^2\|W\|
 \le \frac{(t_C-t_A)^2 H_{\max}^2}{4 H_{\min}^2}\sup\|W\| .
```

This proves (4).

**Sharpness and failure of the converse.** Work in affine time on $0\le t\le1$. Take $\rho_F=1$ and $M=\mathrm{diag}(e^{f/2},e^{-f/2})$ with $f=a t(1-t)$, $a>0$. Equation (3) realizes $T=-D''D^{-1}$, $D=M$. This can be joined smoothly before the interval to a vertex bundle by interpolating the two log diagonal entries to $\log(t-t_P)$ near an earlier launch $t_P<0$. Then $H=1$, $`\|W\|=a`$ and the midpoint miss is $a/4$. Thus the factor four is attained. Trace curvature is unrestricted here. Conversely one can change $f$ between the cuts without changing any of their values. A zero miss never proves a tide-free interval.

Three distinct shapes in geodesic order can always be fitted with $W=0$ there if the rate is free. Choose a smooth $\sigma$ with positive derivative hitting the required distances, then set $H=1/\sigma'$ and $\rho_F=\sqrt H$ in affine time. Extend the shape smoothly back to $I$ near a prior launch and set $\rho_F=t-t_P$ there. To realize any such shape path solve $M'=M S^{-1} S'/2$ from $I$. Uniqueness for the induced linear equation on $M^\top M$ gives $M^\top M=S$. Then $M'M^{-1}$ is symmetric, so $D=\rho_F M$ gives a symmetric $T=-D''D^{-1}$ in (3). Equation (2) makes $W=0$ on the required interval. A repeated shape followed by a different one already excludes constant-speed geodesic motion even if the miss is zero.

## 4 · Five directions at one event

Each (2) determines two real components. The relation between the sky pattern and local Weyl curvature is classical. See [Chrobok and Perlick on image distortions and Petrov types](https://arxiv.org/abs/gr-qc/0012088). Here we spell out the inverse, including a design and noise factor.

Choose an oriented orthonormal tetrad at the target in the selected representative. Normalize each ray there to $K=e_0+n$ with $|n|=1$, dividing the earlier reading by its time component squared if necessary. Define

$$
 E_{ij}=C_{0i0j},\quad B_{ij}=\tfrac12\epsilon_{ikl} C_{kl0j},
 \qquad Q=E-iB .
$$

The curvature symmetries and trace identities make $E,B$ real symmetric trace free. In detail the cyclic identity kills the trace of $B$, and the mixed trace of $C$ kills its antisymmetric part. Dualising the spatial block on each pair gives a symmetric matrix whose trace minus itself equals $E$ in the sense $`(\mathrm{tr}\,U)I-U=E`$. Hence $U=-E$. Thus

$$
 C_{ij0k}=\epsilon_{ija}B_{ak},\qquad
 C_{ijkl}=-\epsilon_{ija}\epsilon_{klb} E_{ab}.
$$

Conversely these formulas and the pair symmetries give a Weyl tensor for every such $E,B$. For a right-handed spatial triad $a,b,n$ put $m=(a+ib)/\sqrt2$. Using $n\times m=-im$, ordinary bilinear contraction gives

$$
 w=W_{aa}+iW_{ab}=C(K,m,K,m)=2m^\top Qm .
$$

In a stereographic sky chart choose

$$
 n=\frac{(2\Re z,2\Im z,1-|z|^2)}{1+|z|^2},\quad
 d=(1-z^2,i(1+z^2),-2z)^\top,\quad
 m=\frac{d}{\sqrt2(1+|z|^2)} .
$$

A rotation of the chart can keep all sampled directions finite. The quantity

$$
 p(z)=(1+|z|^2)^2 w(z)=d^\top Qd
$$

is a complex quartic. In ascending order its coefficients are

$$
 \left(Q_{xx}-Q_{yy}+2iQ_{xy},\
 -4(Q_{xz}+iQ_{yz}),\
 6Q_{zz},\
 4(Q_{xz}-iQ_{yz}),\
 Q_{xx}-Q_{yy}-2iQ_{xy}\right).
$$

This invertible list shows that any five distinct directions suffice. Four can never suffice in this directional measurement model. A nonzero polynomial of degree at most four can vanish on all four, and the inverse list supplies the missing tensor. This is a pointwise algebraic statement with no field equations assumed. Nearly coincident rays can be badly conditioned.

**Five equatorial directions.** For $z_j=\exp(2\pi i j/5)$ take $p_r=(4/5)\sum_j w(z_j)z_j^{-r}$. Direct substitution gives

```math
 \|\delta Q\|_F^2=\sum_{r=0}^4\frac{|\delta p_r|^2}{4\binom4r}
 \le 4\eta^2\quad\text{if each }|\delta w_j|\le\eta .
```

The estimate follows from Fourier orthogonality and is attained by equal errors in all five complex readings. A sixth direction has prediction error at most $4\eta$ since $m$ has Hermitian norm one. Add the sixth instrument's own uncertainty before testing disagreement. The screens and directions here must be registered in the same target frame. The bound concerns errors after this registration. It does not establish an absolute curvature unit. Rescaling the tetrad normalization scales the normalized directional components together.

## 5 · A finite reconstruction with error bars

For each ray take forward maps at $t-h,t,t+h$ and backward maps at the two outer cuts. All share the same launch event. These data estimate (2) by replacing first and second derivatives with the centred differences, then projecting onto the symmetric trace-free part. Use operator norms throughout this section.

**Aperture.** For either map a column can be estimated by sampling displaced paths at launch offsets $\pm r$ along the corresponding axis. If the third derivative of the registered output with respect to that offset has norm at most $J$ and each position has error at most $\epsilon$, the column error is at most $Jr^2/6+\epsilon/r$. This follows from Taylor's theorem and the triangle inequality. Multiply the maximum column error by $\sqrt2$ for a matrix bound $e$. This presumes controlled tangent offsets, cuts and screen registration. Additional errors in them require their own allowance.

For a measured $\widehat F$ with $`\kappa=e\|\widehat F^{-1}\|<1`$, the singular values of $F\widehat F^{-1}$ lie between $1-\kappa$ and $1+\kappa$. Thus the error in $\log\rho_F$ is at most $-\log(1-\kappa)$. Apply the same rule to $G$ and add for $\ell=\log H$ in a fixed unit. Also

```math
 \|M-\widehat M\|\le
 m_0=\frac{e/\widehat\rho_F+\kappa\|\widehat M\|}{1-\kappa},
 \qquad
 \|S-\widehat S\|\le m_0(2\|\widehat M\|+m_0).
```

For the test in section 3 there is a shorter route. The eigenvalues of $\widehat S^{-1} S$ are the squared singular values of $F\widehat F^{-1}$ divided by the product of those singular values. Consequently $d(\widehat S,S)\le\log((1+\kappa)/(1-\kappa))$.

**Radial differences.** Let $\delta$ bound each error in $S,M,\ell$ used in the stencil. Let $c_3,c_4,c_\ell$ bound $`\|S^{(3)}\|,\|S^{(4)}\|,|\ell^{(3)}|`$ throughout it. The centred estimates $P,U,q$ of $S',S'',\ell'$ have errors at most

$$
 e_1=c_3 h^2/6+\delta/h,\qquad
 e_2=c_4 h^2/12+4\delta/h^2,\qquad
 e_\ell=c_\ell h^2/6+\delta/h .
$$

Set $X=\widehat S^{-1}$, $N=\widehat M^{-1}$ at the centre, $Z=U-P X P+q P$, and $`x=\|X\|`$, $`n=\|N\|`$, $`p=\|P\|`$. Require $\max(x,n)\delta<1$. Put $x_+=x/(1-x\delta)$ and $n_+=n/(1-n\delta)$. An error bound for the final reading is

```math
 \begin{aligned}
 e_Z&=e_2+e_1 x_+(2p+e_1)+p^2 x x_+\delta+(p+e_1)e_\ell+|q|e_1,\\
 e_W&=\tfrac12\left[n_+^2 e_Z+(n+n_+)n n_+\delta\,\|Z\|\right].
 \end{aligned}
 \tag{5}
```

Indeed the inverse perturbation identity bounds the true inverses by $x_+,n_+$ and their errors by $x x_+\delta,n n_+\delta$. Expand the two products in (2) one factor at a time. Symmetrization cannot increase operator norm. Removing half the trace from a symmetric two-by-two matrix leaves eigenvalues equal up to sign to half the original eigenvalue difference, another contraction. Thus $e_W$ bounds the complex error in section 4 as well.

Away from ill-conditioned maps with uniform regularity and derivative bounds the error is $O(h^2+\delta/h^2)$ as $h,\delta$ decrease with $\delta\le h^2$. At $h$ proportional to $\delta^{1/4}$ this gives $O(\sqrt\delta)$. The derivative bounds are inputs. A good fit to three cuts does not certify them.

## 6 · A curved metric invisible at every sampled layer

Here is an obstruction even with perfect angular resolution. Use plane wave coordinates as in [Harte on exact optical propagation](https://arxiv.org/abs/1502.03658). For a smooth real function $p$ with $1+p'>0$ put

```math
 g=-2\,du\,dv+a(u)^2 dx^2+dy^2,\qquad
 a=(1+p')^{-1/2}.
```

Take any finite set of sampled values of $u$ and a designated one, translated to zero. Require $p,p',p''$ to vanish at every sample. This still allows arbitrary $p'''(0)$. Multiply a cubic by a smooth cutoff equal to one near zero and restrict its support to a sufficiently narrow interval. The metric and its first derivatives at all those layers are then the flat ones.

Between any two distinct layers use $u$ as affine parameter. The constants of motion $P_x=a^2x'$ and $P_y=y'$ and the null condition give

$$
 \Delta x=P_x(\Delta u+\Delta p),\quad
 \Delta y=P_y\Delta u,\quad
 2\Delta v=P_x^2(\Delta u+\Delta p)+P_y^2\Delta u .
$$

Thus all inter-layer null incidences, endpoint tangents and transverse differential maps agree with flat space. In fact the whole map from initial ray to endpoint and final direction agrees since $\Delta p=0$ and $a=1$ at both ends. Rays with constant $u$ on a layer run along $v$ as in flat space. The agreement concerns sampled layers. Varying layer position continuously adds information.

Yet along the central ray $K=\partial_u$ the transverse profile in a parallel unit screen is $\mathrm{diag}(-a''/a,0)$. One sees this directly since the separation of paths with constant coordinate difference in $x$ is proportional to $a$. At zero

$$
 W=\tfrac14 p'''(0)\mathrm{diag}(1,-1).
$$

The curvature can differ arbitrarily there. This also shows why five directions in section 4 must provide local tidal readings. Raw angular maps from five sources at fixed distances cannot substitute for derivatives.

**Matching resolution limit.** Let $\phi$ be a smooth bump supported in $(-1,1)$ equal to $x^3$ near zero and take $p(u)=d^5\phi(u/d)$ for small $d$. The desired signal at zero has norm $3d^2/2$. For a source at $u=-1$ and cuts $|u|\le1/2$, the central affine ray has

$$
 F=G^\top=\mathrm{diag}\big(a(u)(1+u+p(u)),1+u\big).
$$

The changes from flat values of $M,S,\ell$ are uniformly $O(d^4)$ because $p'=O(d^4)$. The first four derivatives of these data are uniformly bounded since $p^{(5)}=O(1)$ and the determinants stay clear of zero. Two consequences follow.

* Take $d=h$ on a grid of spacing $h$ containing zero. All sampled maps agree exactly, so some error of order $h^2$ is unavoidable in the worst case.
* Take $d$ a sufficiently small fixed multiple of $\delta^{1/4}$. Even with continuous cuts the two records can be made identical within per-reading error $\delta$. One common record must have estimation error at least half the separation of the two true tides, of order $\sqrt\delta$.

This matches the exponents of (5) for the stated local map data and smoothness class. The construction imposes no stress or energy condition. An independent dynamical restriction or a higher-derivative observable could change the inverse problem.

## 7 · What changes if the scale is fixed?

Suppose an independent observation such as the [field test](Scale.md) fixes a metric up to one constant. We can now use an affine parameter $\lambda$ starting at the vertex, a terminal cut $L>0$ before the first caustic, and the normalized area radius $\rho=\sqrt{\det D}$ with $\rho'(0)=1$. A change of affine unit scales both $\rho$ and $\lambda$ equally. The additional data needed below are the affine fractions of sampled cuts and $\rho(L)/L$.

Here there is a **one-sided test of weighted Ricci curvature from finitely many shapes and one terminal area**. Compare the distinct angular-distance and parallax test of [Korzyński and Serbenta](https://arxiv.org/abs/2111.12789). Define

$$
 s=\log\frac{\lambda}{L-\lambda},\qquad
 f=\log\frac{\rho}{\lambda},\qquad
 q=\frac{d\lambda}{ds}=\lambda(L-\lambda)/L .
$$

Then for any ordered interior cuts with shapes $S_i$ and labels $s_i$,

```math
 \boxed{
 \frac12\int_0^L q\,\mathrm{Ric}(k,k)\,d\lambda
 \le -\log\frac{\rho(L)}{L}
 -\frac14\sum_i\frac{d(S_i,S_{i+1})^2}{s_{i+1}-s_i}.}
 \tag{6}
```

Thus if the right side is strictly negative even after allowing for errors, the weighted null convergence is negative. This is a geometry test. Converting it into a statement about matter requires a gravitational field equation. If $\mathrm{Ric}(k,k)\ge0$ along the ray, any measured shape change forces a definite area loss. Equality $\rho(L)=L$ then forces both $\mathrm{Ric}(k,k)=0$ and $W=0$ along the whole ray. The hidden layer of section 6 with nonzero projected tide and flat terminal area must violate this extra condition somewhere along that ray.

**Derivation.** Taking the trace of the affine matrix equation in section 2 gives the optical focusing equation

```math
 \rho_{\lambda\lambda}/\rho=
 -\mathrm{Ric}(k,k)/2-|S_\lambda|_S^2/4 .
```

Indeed $`|S_\lambda|_S^2=2\mathrm{tr}(B^2)`$ in affine time. Substitute $\rho=\lambda e^f$ and use $2q/\lambda-dq/d\lambda=1$. The result is

```math
 f_{ss}+f_s+f_s^2=-q^2\mathrm{Ric}(k,k)/2-|S_s|_S^2/4 .
```

The derivative $f_s$ vanishes at both ends by regularity, using $D=\lambda I+O(\lambda^3)$ at launch. Hence the exact identity

```math
 -\log\frac{\rho(L)}L
 =\int_{-\infty}^{\infty}
 \left(f_s^2+\tfrac14|S_s|_S^2\right)ds
 +\tfrac12\int_0^L q\,\mathrm{Ric}(k,k)\,d\lambda
```

gives (6) by applying Cauchy–Schwarz to shape path length on each sampled interval. With nonnegative Ricci contraction, zero total loss makes both squares vanish and (2) gives the claim.

**A cross-check on the [matter and focusing law](Gravity.md).** If independent material records predict $\mathrm{Ric}(k,k)=\kappa T_{\rm matter}(k,k)$ along the segment with constant coupling $\kappa$, insert $`\kappa\int q T_{\rm matter}(k,k)\,d\lambda/2`$ on the left of (6). A positive weighted material integral then gives an upper bound on the coupling, even if the incoming shear is unknown at the first interior cut. With continuous shape and area records the preceding identity gives the coupling from first derivatives and integrals alone when that material integral is nonzero. Multiple rays can disagree. Agreement of finitely many integrals cannot establish a pointwise field law, and the pure metric term vanishes on every null direction.

The coefficient $1/4$ cannot be increased uniformly, even among vacuum plane waves. Choose $S=\mathrm{diag}(e^\psi,e^{-\psi})$ with $\psi_s=\epsilon b(s)$ for a smooth bump supported in one sampled interval and $\psi=0$ before it. Solve $\rho_{\lambda\lambda}=-\psi_\lambda^2\rho/4$ with vertex data. For small $\epsilon$, $\rho$ stays positive after launch and $f_\lambda=O(\epsilon^2)$ uniformly, by integrating twice on the fixed compact interval away from launch and continuing linearly afterwards. Set $D=\rho\mathrm{diag}(e^{\psi/2},e^{-\psi/2})$. Then $-D_{\lambda\lambda}D^{-1}$ is symmetric trace free and (3) gives a vacuum plane wave since its only possible Ricci component is $`\mathrm{Ric}_{uu}=\mathrm{tr}\,T`$. The integral of $f_s^2$ is $O(\epsilon^4)$ while the shape term is $\epsilon^2\int b^2 ds/4$. Send $\epsilon$ to zero and approximate the constant one on the interval by smooth interior bumps in squared integral. This approaches equality in the shape cost.

## 8 · Reproducible checks and scope

Run [tides.py](tides.py) with Python, NumPy and assertions enabled. All inputs are synthetic.

* The sharp example of (4) gives **0.600** after a fixed anisotropic distortion of the launch coordinates. A shape error radius of 0.002 at each cut leaves **0.584** with the stated $H$ bounds.
* An independent forward and reverse integration of (3) uses rotating tidal axes, nonaffine time, moving camera axes and variable unit gains. Halving the cut interval from 0.12 to 0.015 in three steps gives operator errors about 0.00666, 0.00166, 0.000413 and 0.000103. Omitting the $\log H$ term leaves 0.379 at the last spacing.
* A noisy analytic stencil gives error 0.00445 within the 0.01063 allowance rounded up from (5). A direct four-index contraction checks recovery from five directions, a sixth prediction and the sharp error factor two.
* The hidden-layer test uses a compact polynomial of finite sufficient regularity. Halving the layer width twice reduces its hidden tide from 0.060 to 0.015 to 0.00375. The largest sampled shape discrepancy along the continuous-cut test grid falls by about sixteen each time.
* A constant vacuum profile $\mathrm{diag}(1.7^2,-1.7^2)$ gives a terminal logarithmic loss of 0.04836 at $L=1$. Four intermediate shapes account for at least 0.04278 by (6). Numerical quadrature checks the integrated identity.

Every conformal rescaling preserves the relevant unparameterised rays. Even a full Weyl reconstruction therefore leaves the Ricci curvature and the absolute scale undetermined by the angular data alone. Section 7 explicitly adds information. A positive miss in the finite shape test says that pre-existing shear alone cannot account for the change under the stated propagation assumptions. It supplies neither a source for the curvature nor a law of gravity.
