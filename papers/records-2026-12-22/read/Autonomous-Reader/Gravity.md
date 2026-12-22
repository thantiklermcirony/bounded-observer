[All studies](../../ORDER.md) · [Original source](../../collection/Autonomous-Reader/Gravity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does gravity spoil the calibration?

**Bounded Observer · A classical small-signal result · 21 December 2026**  
[Guide](README.md) · [Earlier local receiver](../Physical-Reader/Receiver.md) · [Initial constraints](../Physical-Reader/Load.md) · [Reproduction](../../collection/Autonomous-Reader/expansion.py) · [Output](../../collection/Autonomous-Reader/expansion.txt)

A clock and three rods can operate the two probes and specify **where and when to read them** in the same classical spacetime. For smooth radial signals of sufficiently small amplitude $x$, both calibrated readings have error $O(|x|^3)$ against the free comparison defined below. This uses a switch designed for a known expanding background. Keeping the flat design adds a possible $O(H|x|)$ error, where $H$ is the initial expansion rate in units of inverse light crossing time.

The construction includes the Einstein constraints and a finite interval of nonlinear evolution. It works uniformly over probe masses $1/2\le m\le2/3$ for $`0<H\le1/200`$. The explicit interval controls the **linear switch design**. The nonlinear statement is local in input amplitude. A separate corollary gives one-percent accuracy on an explicit amplitude range for sufficiently small expansion, with an unknown expansion threshold. All fields in this paper are classical.

## 1. The record is an observable of the material system

Use the sampling radius as length unit, $c=\hbar=1$ and signature $(-+++)$. Write $G$ for the dimensionless gravitational constant, $(\ell_P/R_{\rm sample})^2$ when restoring units. Work with canonical, minimally coupled scalars in Einstein gravity, zero cosmological constant and no other matter. Define the labels
$$
U=T/t_s,\qquad \mathbf Y=\mathbf R/b_s,\qquad t_s,b_s>0.
$$
For a target $\psi$ and a pair of probes $\boldsymbol\chi$ take
$$
V=\frac{m^2}{2}\left|\boldsymbol\chi-\frac{\mathbf g(U,\mathbf Y)}{m^2}\psi\right|^2 .
$$
The coupling is a fixed smooth function in the Lagrangian. Specifying its shape is an input to the construction. With $D_g=-\Box_g$ for the spacetime metric, the exact equations include

```math
\begin{aligned}
D_g\psi&=\mathbf g\cdot\boldsymbol\chi-|\mathbf g|^2\psi/m^2,\\
(D_g+m^2)\boldsymbol\chi&=\mathbf g\psi,\\
d_a^2D_g Z^a&=\psi\,(\partial_a\mathbf g)\cdot
(\boldsymbol\chi-\mathbf g\psi/m^2),
\qquad Z=(U,\mathbf Y),\quad d_a=(t_s,b_s,b_s,b_s).
\end{aligned}
```

The last line is one equation for each label without summation. The extra force from the square is required for stress conservation. For the [earlier bilinear model](../Physical-Reader/Receiver.md) omit the $|\mathbf g|^2\psi^2/(2m^2)$ term and its forces throughout. The estimates below still apply.

Let $p(u,\mathbf y)$ be the event at which $Z=(u,\mathbf y)$ in the regular patch. For two separate probe species define

```math
\mathcal M_i=-B\int h(\mathbf y)\chi_i(p(3,\mathbf y))\,d^3y,\qquad B=216\pi .
```

The nonnegative smooth weight $h$ integrates to one and has radius at most $0.45$ in rod units. The main example uses $0.25$. The integral uses **label volume**. Using proper volume without compensating for its Jacobian changes the observable.

Use the same initial data in a second evolution with the coupling disabled. Define

```math
\mathcal X_i^{\rm off}=\int f_i(u,\mathbf y)\psi_{\rm off}(p_{\rm off}(u,\mathbf y))\,du\,d^3y .
```

These counterfactual readings use that solution's own labels. Each smooth nonnegative $f_i$ integrates to one, has spatial radius one and lies in the respective window $[0,1/2]$ or $[1,3/2]$. Require $\sup\sum_i f_i\le0.73$, as in the [radial example](../Physical-Reader/Receiver.md). The two integrals are invariant under relabelling the spacetime coordinates. Reading a collective field observable is still an assumption about the final receiver.

## 2. Solve the initial constraints for the actual incoming signal

Set the initial spatial metric to the Euclidean one. With $n$ the future unit normal, prescribe
$$
U=0,\quad nU=1,\quad Y^i=y^i,\qquad
\psi=x F(r),\quad n\psi=x P(r),\qquad
\boldsymbol\chi=n\boldsymbol\chi=0 .
$$
Here $r=|\mathbf y|$ on this slice. The fixed profiles $F,P$ are smooth, radial and compactly supported. The switch and all its derivatives vanish at $U=0$. For general data choose

```math
 nY^i=-\frac{x^2}{b_s^2}P\,\partial_i F .
```

The initial matter momentum cancels pointwise between the rods and target. In the constant-input example take $P=0$ and $F=1$ out to radius five with a smooth taper farther out. The rods then start at rest everywhere.

Write
$$
S=t_s^2+3b_s^2,\qquad H^2=\frac{4\pi G S}{3},\qquad
\rho=\frac{x^2}{2}(P^2+|\nabla F|^2)
 +\frac{x^4}{2b_s^2}P^2|\nabla F|^2 .
$$
The total density is $S/2+\rho$. With positive expansion convention and angular and radial extrinsic curvatures $w,v$, the momentum and Hamiltonian constraints give
$$
v=w+rw',\qquad 4vw+2w^2=6H^2+16\pi G\rho .
$$
The regular expanding solution is

```math
w^2=H^2+\frac{2GM(r)}{r^3},\qquad
M(r)=4\pi\int_0^r z^2\rho(z)\,dz .
```

Regularity follows by writing $M/r^3$ as $`4\pi\int_0^1 z^2\rho(rz)\,dz`$. This is the [spherical constraint solution](../Physical-Reader/Load.md) with a classical source and explicitly compensated initial current. The compact input generally gives a noncompact change in extrinsic curvature. **On the constant plateau both curvatures are exactly $H$**, regardless of the exterior taper. No balancing copies of the probes are needed.

## 3. Design the switch on the zero-signal geometry

At $x=0$ the solution is spatially flat with scale factor $A=1$ initially. Use harmonic time $\tau$ and comoving coordinates $\mathbf y$ so that
$$
ds^2=-A^6d\tau^2+A^2d\mathbf y^2,\qquad
Z=(\tau,\mathbf y),\qquad
\frac{d\log A}{d\tau}=H\sqrt{\lambda+(1-\lambda)A^4},\qquad
\lambda=t_s^2/S .
$$
Indeed the proper clock rate is $A^{-3}$ and the rod gradients are $b_s/A$. This equation is Friedmann's equation with the two corresponding densities. In particular $1\le A^2\le(1-2H\tau)^{-1}$ where the denominator is positive.

Use $L_m=\partial_\tau^2-A^4\Delta+m^2 A^6$, the product of the background Klein–Gordon operator and $A^6$. Its retarded and advanced solutions are transposes in the measure $`d\tau\,d^3y`$. Denote the advanced operator by $\mathcal A_m$. Set

```math
k=A^6\mathbf g,\quad u_j=\mathcal A_0 f_j,\quad
v_0=\mathcal A_m[-B h\,\delta(\tau-3)],\qquad
D_{ji}(k)=v_0\delta_{ji}+\mathcal A_m(k_i u_j)
 -A^{-6}u_j k_i/m^2 .
```

Solve $D(k)k=f$ on the two windows and their unit ball, denoted by $K$, extending $k$ by zero elsewhere. The actual programmed function is $\mathbf g(u,\mathbf y)=A(u)^{-6}k(u,\mathbf y)$ on this support. The known function $A(u)$ is part of the design. It need not be measured during the run. Omit the last term of $D$ for the bilinear model.

At first order the metric and labels have no perturbation. Let $\psi_{\rm in}$ be the freely continued target on this background. The linear coupled target satisfies
$$
 L_0(\psi-\psi_{\rm in})=k\cdot\boldsymbol\chi-A^{-6}|k|^2\psi/m^2,\qquad
 L_m\chi_i=k_i\psi .
$$
Pair the first with $u_j$ and substitute the retarded probes with zero initial data. The result is
$$
\langle f_j,\psi_{\rm in}\rangle
=\left\langle f_j-\sum_i k_i\mathcal A_m(k_i u_j)
 + A^{-6}|k|^2u_j/m^2,\psi\right\rangle
=\langle v_0 k_j,\psi\rangle .
$$
The last expression is precisely the desired probe readout at this order. This identity works for every linear input. Replacing $A$ by one in the design recovers the flat inverse.

### A uniform estimate with expansion

Here are details establishing existence of this inverse, including the small mass end. Write $d\sigma=A^2d\tau$ for conformal time and use primes on $A$ for $\sigma$ derivatives in this paragraph. Then
$$
L_m\phi=A^3(\partial_\sigma^2-\Delta+V_m)(A\phi),\quad
V_m=m^2 A^2-A''/A,\qquad
A''/A=H^2(1-\lambda-\lambda A^{-4}).
$$
Through label time three put

```math
D_*=\frac{300}{97},\quad
\Delta_*=\frac49\left(\frac{100}{97}-1\right)+\frac1{200^2},
\qquad M_*=\frac49+\Delta_* .
```

Thus $`\sigma(3)\le D_*`$, $`|V_m-m^2|\le\Delta_*`$ and $`|V_m|\le M_*`$. Every point in the switch region is strictly inside the past light cone of every final sampling point, since $1+0.45<1.5$.

For clarity, let $G_0$ be the flat retarded wave kernel in conformal time. Its $(n+1)$-fold convolution for $n\ge1$ is supported inside and on the future cone, with interior value

```math
\frac{(\Delta\sigma^2-r^2)^{n-1}}
 {8\pi\,4^{n-1}(n-1)!\,n!}.
```

The first convolution follows by integrating two spherical wave kernels, giving $1/(8\pi)$ inside. Applying the wave operator to each successive power gives the previous kernel with retarded support. The same bounds hold backwards in time. In the potential iteration with $n$ insertions, the product of $V_m$ differs from $(m^2)^n$ by at most $`n\Delta_* M_*^{n-1}`$. Positivity of the massless kernel and the convolution formula bound the total difference of the interior tails by

```math
\frac{\Delta_*}{8\pi}
 \sum_{j\ge0}\frac{(D_*^2M_*/4)^j}{(j!)^2}
\le \frac{\Delta_*}{8\pi}e^{D_*^2M_*/4}.
```

For the constant mass, the negative tail has magnitude at least $`m^2(1/2-m^2 D_*^2/16)/(4\pi)`$ by the alternating series, since $`m^2 D_*^2<8`$. The source delta in harmonic time contributes $1/A(3)$ after transforming the field equation, and the solution has the additional factor $1/A(\tau)$. Consequently

```math
v_0\ge 54\frac{97}{100}
\left[\min_{s=1/4,\,4/9}s(1/2-sD_*^2/16)
-\frac{\Delta_*}{2}e^{D_*^2M_*/4}\right]>3.50 .
```

Concavity in squared mass puts the minimum at an endpoint.

For a bounded volume source the absolute conformal propagator integrated over space at separation $s$ is bounded by $\sinh(\sqrt M s)/\sqrt M\le s\cosh(\sqrt M s)$ when the absolute potential is at most $M$. This follows by iterating the massless spherical average with norm $s$. Factors $1/A$ and $1/A^3$ for the solution and source only decrease the bound. In the windows $d\sigma/d\tau\le a=200/197$. For the target, $M=H^2$. The integral of the positive time separation over the available windows is at most $3/4$ starting in the first window, $1/8$ starting in the second. Thus $\sum_j|u_j|$ is at most

```math
U_* =0.73\,a^2(3/4)\cosh(1.5a/200)<0.565
```

in the first window and $`U_*/6`$ in the second. Use the vector 1-norm and the supremum over $K$. The matrix of advanced terms in $D$ has norm at most $`L_*\|k\|`$ with

```math
 L_* = a^2\cosh(1.5a\sqrt{M_*})U_*\left(\frac18+\frac5{48}\right)<0.22 .
```

The two weights come from the first window and the later one with reduced target bound. The remaining rank-one term costs at most $`4(0.565)\|k\|`$.

Put $J=0.22+4(0.565)$ and $d=3.50-0.275J$. On $`\|k\|\le0.275`$, the map $k\mapsto D(k)^{-1}f$ has norm at most $0.73/d<0.260$ and Lipschitz constant at most $0.73J/d^2<0.23$. This proves the claimed fixed point. The [rational checks](../../collection/Autonomous-Reader/expansion.txt) bound the positive series and verify these margins.

Smoothness follows by differentiating the iteration. In conformal variables, commuting a derivative through the advanced equation introduces derivatives of the smooth time potential multiplying lower derivatives of the solution. For the top derivative of the old iterate the same linear operator bound applies. For each fixed derivative order the differences therefore contract up to bounded multiples of lower-order differences, summable by induction. The targets vanish smoothly at the support boundary. One may extend the weights multiplying them slightly beyond $K$ using invertibility there. This gives smooth compact switches with uniform bounds on each fixed number of derivatives. The argument also works in harmonic time using spatial derivatives first, then differentiating the retarded or advanced integrals in time with the available spatial regularity.

## 4. What remains true with the full moving fields?

Fix smooth input shapes. Define the small quantities
$$
\eta_T=\frac{x^2}{t_s^2},\qquad \eta_R=\frac{x^2}{b_s^2},
\qquad \eta=\eta_T+\eta_R,\qquad \delta=\frac{x^2}{S}.
$$
On the compact experiment region, for sufficiently small $\eta$, the classical solution exists up to and just beyond the readout. In harmonic spacetime coordinates extending the initial coordinates it obeys

```math
\begin{aligned}
U-\tau&=O(\eta_T),\qquad \mathbf Y-\mathbf y=O(\eta_R),\\
g_{\mu\nu}-g_{\mu\nu}^{(0)}
 &=O(H\delta+H^2\delta),\\
(\psi,\boldsymbol\chi)/x-(\psi_1,\boldsymbol\chi_1)&=O(\eta).
\end{aligned}
```

The subscript one indicates the linear coupled solution with unit input amplitude, and $(0)$ the homogeneous metric. On the plateau the metric bound improves to **$O(H^2\delta)$** throughout the required domain. The estimates hold in fixed finite differentiability norms with sufficiently many derivatives of the data. Constants depend on the shapes, support and time interval. They are not error bars for a particular numerical run.

**Why a regular solution lasts this long.** Use [local quasilinear wave evolution and harmonic Einstein constraint propagation, sections 3–4](https://link.springer.com/article/10.12942/lrr-2012-9). In wave coordinates the metric and fields have the common wave principal part. Matter contributes at most first derivatives to the metric sources. The smooth potential contributes no derivatives to the scalar sources. The scalar equations imply conservation of the total stress, so the harmonic constraints propagate from the initial normal and momentum constraints with the initial gauge derivatives imposed. Use lapse one and zero shift initially.

Here the perturbation comparison is on a finite region. For example work through $\tau=13/4$ with coordinate light speeds below $1.1$, possible with a strict margin on the backgrounds above. The initial ball of radius five contains the pasts of the switch and final events with room for small displacements. One can extend smooth reduced data outside a larger ball and restrict the result by finite propagation. Only constraints on the domain of dependence are required.

For the estimates, rescale the signal and probes by $x$ before solving. At zero amplitude the rescaled equations have the regular linear solution of section 3. The unscaled stress of this sector enters Einstein's equation with factor $8\pi G x^2=6H^2\delta$. The reference stresses have bounded coefficients $8\pi G t_s^2,8\pi G b_s^2$. The initial deviation of $w,v$ is $O(H\delta(1+\eta_R))$ by the integral formula, zero inside the plateau. The rescaled system is smooth at zero amplitude. A first-order symmetric hyperbolic reduction and the usual differentiated energy inequality on the fixed slab give a bound of the form

```math
E_s(t)\le C E_s(0)+C\int_0^t(E_s(u)+\eta)\,du .
```

Here $E_s$ is the Sobolev norm of the difference of reduced unknowns, including first derivatives, in a bounded neighbourhood of the smooth comparison solution. Take $s$ high enough for the desired $C^k$ bounds and first derivatives in the coefficient estimates. The terms from varying the principal part multiply derivatives of the smooth comparison solution. The inequality follows by the product estimate and integration by parts for the symmetric system. Gronwall and continuation keep the solution in that neighbourhood for small enough $\eta$. One can cover the slab by finitely many local intervals. The comparison family has bounded norms on the stated compact ranges of $H,\lambda,m$.

For the separate estimates observe that $\tau,\mathbf y$ themselves satisfy the full homogeneous wave equation in harmonic gauge. Subtracting them from the labels gives sources proportional to $\eta_T,\eta_R$ respectively, with the initial rod velocity of order $\eta_R$. The metric difference equation then has matter forcing bounded by a constant times
$$
G(t_s^2\eta_T+b_s^2\eta_R+x^2)=O(H^2\delta)
$$
in addition to terms linear in the metric difference. A second energy estimate gives the displayed bounds. These estimates also hold with the switch removed. At small $\eta$ the label map is a small $C^1$ perturbation of the identity on a slightly larger patch. It is one-to-one there on a convex coordinate region, with a timelike clock gradient and future-directed advance at fixed rods. The inverse exists on the sampling region by the margins in space and time.

**Relational error.** In these coordinates write $Z^a=y^a+\zeta^a$ with $y^0=\tau$. The final probe divided by $x$, evaluated at fixed labels, is
$$
\chi_{1,i}+\left(\chi_i/x-\chi_{1,i}\right)
-\zeta^a\partial_a\chi_{1,i}+O(\eta^2)
$$
at the nominal event, summing over $a$. Both the propagation error and the displacement matter. Applying the same comparison to the free target and using section 3 now gives
$$
\boxed{\quad \mathcal M_i-\mathcal X_i^{\rm off}=O(|x|\eta).\quad}
$$
For the plateau $\mathcal X_i^{\rm off}=x$ exactly. A constant massless target with zero normal derivative remains constant in its domain of dependence. For fixed nonzero slopes the estimate is cubic. The transformation $x\mapsto-x$ reverses the target and probes and leaves the metric and labels unchanged.

If the switch designed at $H=0$ is used unchanged, the coefficients of the **linear** propagation equations differ from their flat values by $O(H)$ in the same coordinates. Continuous dependence with smooth data, applied to both coupled and free solutions, gives the bound $O(|x|(H+\eta))$. For the single plateau family one can also divide each gain by its known linear response $1+O(H)$ for sufficiently small $H$. That scalar correction need not calibrate general input shapes.

**Direct comparison with flat evolution.** For the retuned plateau define $E_i(H)=(\mathcal M_i-x)/x$, extended by continuity at $x=0$. Keep the slopes fixed as gravity varies. Then $|E_i(H)-E_i(0)|=O(H\eta)$. To see the extra small factor, vary the input along the path replacing $x^2$ by $s x^2$, $0\le s\le1$, in the rescaled system. The normalized error vanishes at $s=0$ for every $H$ by the calibration identity. Differentiating in $s$ supplies a factor of $\eta_T,\eta_R$ or $\delta$. A further derivative in $H$ leaves the bound $O(\eta)$. Integrate over the rectangle in $s,H$.

These differentiations use spare spatial derivatives. In the inverse, derivatives in $H$ of the propagators solve forced linear wave equations with smooth coefficients on a fixed harmonic-time slab. The term containing the unknown derivative of $k$ is contracted as before. In the evolution, difference quotients satisfy the linearized wave estimates with differentiated coefficients as sources. Repeating with extra derivatives and taking differences controls the remainders in lower norms. Smooth initial data and smooth profiles permit this finite loss of derivatives.

### A one-percent corollary with an explicit amplitude range

Specialize to the radius-five plateau of section 2 and the specific smooth profiles, gain, output radius $1/4$ and hypotheses of the [flat nonlinear bound](Bound.md). Use either potential with its own inverse. For those fixed shapes there is a number $`H_*>0`$ such that

```math
0\le H<H_*,\qquad
0\le\eta_T,\eta_R\le10^{-4},\qquad
\tfrac12\le m\le\tfrac23
\quad\Longrightarrow\quad
|\mathcal M_i-x|\le0.01|x|\quad(i=1,2).
```

This holds for either the unchanged flat design or the retuned one. The flat design here is the smooth continuum fixed point. The result makes no allowance for errors in numerical interpolation or implementation.

The additional input is the flat proof of regularity, a strict chart margin and a normalized error at most $0.0096$ on this whole parameter set. Its switch belongs to the contraction ball of section 3, so uniqueness identifies the two flat fixed points. Use the rescaled equations on the plateau. The physical parameters lie in the compact closure specified by
$$
0\le\lambda\le1,\qquad \lambda\eta_T=(1-\lambda)\eta_R/3=\delta,
$$
together with the displayed amplitude and mass bounds. No division by a disappearing slope is needed in these variables. At $H=0$ the metric is flat, and the scalar equations extend to the whole closure. The plateau is exactly homogeneous in its initial geometric and reference data there. By local continuation and continuous dependence about each regular flat solution, regularity and an error below $0.01$ persist in a neighbourhood of that parameter point. The strict chart margin permits the small extra time needed to evaluate the displaced final slice. The retuned switch tends smoothly to the flat one by the inverse estimates. A finite subcover yields a common $`H_*`$, which may be decreased to $1/200$ if larger.

For the retuned design the same argument gives more after decreasing $`H_*`$ if necessary. The regular neighbourhoods give uniform bounds for the differentiated estimates above, since the path with squared amplitude scaled by $s$ stays in the compact parameter set. Thus the difference from the flat normalized error is bounded by $C H\eta$ with some finite $C$. Enforce $C H\le2$ and use the flat cubic bound to obtain
$$
|\mathcal M_i-x|\le |x|(74\eta_T+26\eta_R).
$$
This argument depends on the flat bound and the specified plateau experiment. It gives **no numerical lower bound on $`H_*`$**. In particular $1/200$ alone certifies only the linear design. The compactness step does not transfer the one-percent guarantee to arbitrary radial input profiles.

## 5. Two ways the background matters

**A delayed force can remain.** For the plateau the initial label disturbances vanish. In flat spacetime the wave kernel of each label is supported on the cone surface. For small displacements the whole switching support is strictly timelike to each output, so the direct label disturbance vanishes there. On the expanding background the conformal potential for the labels has magnitude at most $H^2$. The same convolution estimate bounds the interior conformal tail by $`H^2 e^{D_*^2 H^2/4}/(8\pi)`$ through nominal time three. Thus at first order in $\eta$ the displacement at the readout is $O(H^2\eta)$ even though it can be $O(\eta)$ during switching. For example, at fixed timelike separation and small $H$ the first interior term is $H^2(1-2\lambda)/(8\pi)+O(H^3)$ in conformal variables. A general vanishing statement in curved spacetime would be false.

**The readout slice can fail to exist.** Even at zero signal the material clock has a finite future range when the rods have nonzero slope. From the homogeneous equation,

```math
\tau_\infty=\frac1H\int_1^\infty\frac{dA}{A\sqrt{\lambda+(1-\lambda)A^4}}
=\frac{\mathrm{atanh}\,\sqrt\lambda}{2H\sqrt\lambda}.
```

If $\tau_\infty\le3$, no finite time has the target reading. For equal slopes, $\lambda=1/4$ and the critical $H$ is about $0.183102$. The switch-design interval is a sufficient range well inside this obstruction. It does not locate an optimal threshold.

For scale only, the [earlier rounded late loads](../Physical-Reader/Load.md) at radius 2.30 mm with $x^2=0.07557968$ give $H\simeq1.45\times10^{-29}$ from the reference fields alone, $\eta_T\simeq1.59\times10^{-5}$ and $\eta_R\simeq2.26\times10^{-7}$. These expansion parameters exclude all other cosmic sources. To certify an error at these particular values would require numerical control of the remainder.

The [standard-library replay](../../collection/Autonomous-Reader/expansion.py) checks the uniform inverse bounds, samples the radial constraints and reproduces the scale comparisons. It does not integrate the nonlinear Einstein equations. The theorem uses smooth classical inputs, a known background for the retuned design, and the usual local Einstein–scalar evolution. Quantum state preparation, stress fluctuations, a finite storage device and calibration at large signal remain separate questions.
