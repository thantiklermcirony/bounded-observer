# An exact nonlinear launch for the transverse test

**R601 · Periodic constraint data, the shift of the mean and the odd response**

[Linear launch](../Draft-R600/Transverse.md) · [The ratio](../Draft-R600/Ratio.md) · [Material action](../Draft-R595/Material.md) · [Checks](launch.py) · [Output](launch.txt) · [Supporting Lean](Launch.lean)

The drive in R600 is tangent to a family of real nonlinear initial data. The mean expansion must move at second order if the free shear, spatial metric, stream data and number of reader elements are kept fixed as below. Holding all those inputs **and** the mean expansion fixed would obstruct this experiment.

The distinction matters for a reversal test. The second-order change cancels on subtracting opposite drives. The first remaining contamination of the fundamental, divided by the drive amplitude, is of order amplitude squared. We give explicit bounds at launch and an analytic small-data argument up to the material stopping events. The latter gives no numerical amplitude threshold for a finished experiment.

## 1. Real data on the original torus

Write $X=rx$, $C=\cos X$, $Z=\cos4z$, with $`0<r\le1`$ fitting a nonconstant periodic mode. For example take $r=2\pi/L$ in [Room](../Draft-R600/Room.md), and an axial period divisible by $\pi$. Work in dimensionless units with $H=9/8$, $s=3/4$, $\kappa=1/3$ and

```math
 Q(z)=\begin{pmatrix}\cos4z&\sin4z&0\\ \sin4z&-\cos4z&0\\0&0&0\end{pmatrix}.
```

Set the initial metric equal to $I$ exactly. Keep the streams and their weights at launch unchanged. Use the initial material labels of the background, one unit of reader number per coordinate volume, and the same internal state with mean coupling $1/16$. Choose reader momentum per coordinate volume
$$
 j=(J,0,0),\qquad J=\partial_x(\lambda C)/\kappa=-3\lambda r\sin X .
$$
This is the real part of the normalized complex drive times $\lambda$. Its mean vanishes exactly. A translated launch gives the other quadrature.

Let $D$ be proper reader density and $\Gamma$ the Lorentz factor. Number conservation gives $D\Gamma=1$ on this flat slice. From the [perfect-fluid stress](../Draft-R595/Material.md), with $c=3/8$,
$$
 \mu(D)=999/1024+(3D^2-4cD+c^2)/16,\qquad p(D)=D^2(D-c)/8 ,
$$
$$
 J=\mu(D)\Gamma v_x,\quad
 D=(1+J^2/\mu(D)^2)^{-1/2},\quad
 \rho_{\rm normal}=\mu(D)/D-p(D).
$$
Here $\mu$ is the derivative of the rest energy density. At rest $\rho_{\rm normal}=1$. Write $d=\rho_{\rm normal}-1$. In particular $D-1$ and $d$ are even in $\lambda$ and of order $\lambda^2 r^2$. Fixing **proper** density to one exactly in addition to the same flat volume and particle count is impossible for a nonzero velocity field, since the integral of $D\Gamma$ would increase. Our launch agrees with the R600 density condition to first order. The starting event at finite amplitude is the specified initial slice.

## 2. Exact constraint equations

Let $\mathcal L_r$ send a scalar Fourier coefficient at frequency $k=(mr,0,2j)$ to $kk^T/|k|^2$ times that coefficient. At $(m,j)=(0,0)$ use $I/3$. These are frequencies of the fixed phase variables $(X,2z)$. The initial mixed expansion is $H I+sQ+T$. Take

```math
 U=\lambda C\,\mathrm{diag}(-1,1/2,1/2),\qquad
 T=U+\mathcal L_r\Theta .
```

The perturbation has trace $\Theta$ including its mean. There is no free transverse traceless addition or new homogeneous traceless tensor. The exact momentum constraint is satisfied, because $`\mathrm{div}\, U=-\kappa j`$ and $`\mathrm{div}\,\mathcal L_r\Theta=\nabla\Theta`$. The background divergence vanishes. This works at every order because the spatial metric is exactly flat and the current is specified directly.

The remaining Hamiltonian constraint is
$$
 2H\Theta-sQ:T+\tfrac12(\Theta^2-T:T)=\kappa d .
$$
In particular all the quadratic terms can be kept by the single iteration
$$
 \boxed{\quad\Theta\longmapsto
 \tfrac13 Q:T+\tfrac4{27}d+\tfrac29(T:T-\Theta^2).\quad} \tag{1}
$$
All data are independent of $y$. The tensor $T$ has no $xy$ or $yz$ entry. Its $xz$ entry is needed at finite $r$.

### Uniform existence and explicit bounds

Use the sum of the absolute Fourier coefficients with weights $w^{|m|+|j|}$, $w=9/8$. For tensors use the Frobenius norm of each coefficient. The weights are submultiplicative, so products and contractions have the usual product bound. The multiplier $\mathcal L_r$ has norm at most one. Also $Q:\mathcal L_r$ has norm at most $w^2$, since it multiplies by $\cos4z$ after the scalar multiplier $(mr)^2/((mr)^2+4j^2)$, taken as zero on the constant mode. These bounds are uniform down to arbitrarily small positive $r$.

Allow complex $\lambda$ with $|\lambda|\le .01$ for estimates. In the ball $`\|D-1\|\le .002`$ one has $`\|\mu^{-1}\|<1`$ and $`\|\mu'\|<.29`$ by expansion about $\mu(1)=69/64$. Put $x_0=(3w/100)^2$. The inverse-square-root iteration in section 1 stays within $x_0/(1-x_0)<.002$ of one, using the absolute binomial series. Its Lipschitz constant is at most $2x_0(.29)/(1-x_0)^2<.001$. Also $`\|d\|<.0035`$ by substitution. For real drives $d\ge0$, since $D\le1$ and $\partial_D(\mu/D-p)=\mu'(1/D-D)-\mu/D^2<0$ in this interval.

For $`\|\Theta\|\le .02`$, $`\|U\|<.014`$, $`\|T\|<.034`$. The image norm in (1) is bounded by
$$
 w^2(.02)/3+w^3(.01)/2+4(.0035)/27+2(.034^2+.02^2)/9<.017 .
$$
The Lipschitz constant is at most $w^2/3+4(.034+.02)/9<.45$. The real periodic solution is unique in this ball in the specified chart. Iteration also proves analyticity in $\lambda$ and uniform spatial analyticity in the two phase variables. The [rational checks](launch.py) use strict bounds before rounding.

### A compulsory correction

Let bars denote average over both phase variables. One has $\overline{Q:T}=0$. The $m=0$ terms of $\mathcal L_r$ are axial or pure trace. The squared norm of each nonzero tensor multiplier equals one, and the constant multiplier has squared norm $1/3$. Finally $\overline{U:\mathcal L_r\Theta}=-\lambda\overline{C\Theta}$. The averaged exact constraint is therefore
$$
 (2H+\bar\Theta/3)\bar\Theta
 =\kappa\bar d+3\lambda^2/8-\lambda\overline{C\Theta}. \tag{2}
$$

Let $`\Theta_1=\partial_\lambda\Theta|_0`$. Its first iterate is $b_1=-CZ/2$. The next correction has unweighted Fourier sum at most $r^2/[6(16+r^2)]$ because the first shifted modes have axial frequency four. The remaining linear iteration contracts by $1/3$. Hence

```math
 \|\Theta_1-b_1\|_{\ell^1}\le r^2/64.
```

Only the odd part contributes to $\overline{C\Theta}$, since drive reversal is translation by $\pi$ in $X$. Cauchy's estimate at radius $.01$ gives

```math
 \left\|\frac{\Theta(\lambda)-\Theta(-\lambda)}{2\lambda}-\Theta_1\right\|
 \le 2\frac{(100|\lambda|)^2}{1-(100|\lambda|)^2}. \tag{3}
```

For $0<|\lambda|\le .001$, $1/64+2/99<1/25$ and $\overline{Cb_1}=0$. Thus (2) implies
$$
 \boxed{\quad \bar\Theta>\lambda^2/7.\quad}
$$
Forcing the original mean would violate this constraint. The bound applies in the specified free-data section. Changing the metric, matter or freely chosen shear can change it.

## 3. Closed form as the wavelength grows

The positive-$`r`$ multipliers converge coefficient by coefficient as $r\downarrow0$. In this continuation use the axial projector for $j\ne0$, the $x$ projector for $j=0,m\ne0$ and $I/3$ at the origin. The maps are uniformly bounded, so dominated convergence on a fixed input and the uniform contraction prove convergence of the solutions. The nonconstant slow variable $X$ is kept throughout. Setting the physical wave number to zero at the outset would lose it.

Define
$$
 Y=\sqrt{\lambda^2/8+\sqrt{H^4+\lambda^4/64}},\qquad
 b=Y-H,\qquad W=b+\lambda C/2,
$$
$$
 E=\frac{W^2-2HW}{2(H+W)},\qquad G=\frac{s(E-2W)}{2H+E}.
$$
Then the **exact continued launch** is
$$
 T_{xx}=E-W,\qquad T_{yy}=W,\qquad T_{zz}=W+G Z,\qquad
 T_{ij}=0\quad (i\ne j).
$$
Indeed $d\to0$. The constant and $Z$ parts of the Hamiltonian constraint are $2H(E+W)+2EW-W^2=0$ and $(2H+E)G=s(E-2W)$. Also $E+W=3W^2/[2(H+W)]$. The trace condition $\bar\Theta=3b$ requires
$$
 Y=H^2/\sqrt{Y^2-\lambda^2/4},
$$
using the average of $(Y+\lambda\cos X/2)^{-1}$, obtained by $t=\tan(X/2)$. Its positive root is the displayed $Y$. Thus the mean, slow and axial components have precisely the assigned projectors. The formulas are analytic near zero and equal the unique small branch there. They extend along the real interval $|\lambda|\le.01$ by analytic continuation.

In cosine-amplitude convention the resulting expansion trace satisfies
$$
 \bar\Theta=\lambda^2/6+O(\lambda^4),\qquad
 [C]\Theta=-\lambda^3/27+O(\lambda^5),\qquad
 [CZ]\Theta=-\lambda/2+\lambda^3/54+O(\lambda^5).
$$
These are **launch coefficients**, separate from the material action accumulated during subsequent evolution. In particular reversing the drive does not cancel the cubic term.

## 4. Reaching the material clock

Here is a small-data continuation argument for this particular transverse test. The purpose is to justify an order estimate for the *final action*. The launch radius $.01$ is **not** a certified radius for the evolution. The following argument takes an unspecified smaller radius uniform for sufficiently small $r$ and all six classical backgrounds.

Continue the active formula $f(D)=(D-c)^2$ analytically a short distance past the background crossing time $t_\beta$. This is a construction on which to locate the stopping surface. On the compact interval $[0,T_\beta]$, $T_\beta>t_\beta$, the continued central solution is regular and $p_D/\mu$ stays strictly between zero and one, by [Material](../Draft-R595/Material.md) and continuity. In particular $p_D(c)=2c^2/16>0$ on this side. Keep the same classical streams, omitting zero-weight ones. The material has uniform advected expectation $1/16$, so its stress is exactly barotropic. The internal phase is read along the material trajectories and requires no inference from the stress.

### 4.1 A common analytic interval

Use the nonlinear relative wave gauge $g^{\alpha\beta}(\Gamma^\mu_{\alpha\beta}-\bar\Gamma^\mu_{\alpha\beta})=0$ with the central spacetime as reference. At launch choose unit lapse and zero shift. The gauge conditions fix their time derivatives algebraically using the prescribed metric derivatives. The reduced Einstein equations have wave principal part on each metric component, with lower terms analytic in the metric, its first derivatives and matter on a neighborhood of the background. Introduce the time derivative and three **physical coordinate** derivatives of each metric component as separate unknowns, evolving the latter by differentiating the time derivative. In phase variables the derivatives are $r\partial_X,0,2\partial_{2z}$. The first-order reduction uses no division by $r$. The derivative compatibility identities propagate. The gauge residual and its normal derivative vanish initially by the gauge choice and the exact constraints. Taking the divergence of the reduced equations with conserved matter stress yields a homogeneous linear wave system for the residual, so the resulting solution satisfies the Einstein equations.

We spell out the analytic estimate since uniformity as $r\to0$ and the pressureless streams both matter. Subtract the central solution. Use the following changes of variables on the linear principal part in the axial direction, in the same spirit as [R600, section 4](../Draft-R600/Transverse.md).

* For each metric component the combination of time and axial derivatives has characteristic speeds $\pm1/a_3(t)$ since the background has no mixed axial block. The transverse derivative variables have only transverse derivatives in their principal equations. Keep the undifferentiated metric as well.
* Use reader density and velocity, with axial orthonormal velocity component $v$. At rest the two axial principal terms are $(D/a_3)\partial_z v$ and $(p_D/(D\mu a_3))\partial_z D$. Their characteristic speeds are $\pm\sqrt{p_D/\mu}/a_3$. The transverse velocity components have zero axial speed. The change of basis is bounded and time dependent. First derivatives of the metric enter the force as algebraic variables.
* For a stream take coordinate covariant spatial momentum and conserved number per coordinate volume. With the positive-energy Hamiltonian and transport velocity $v_s$, momentum is advected with a force algebraic in momenta and the metric variables. Number obeys $\partial_t w_s+\partial_i(w_s v_s^i)=0$. The background axial velocity is time-only on each stream. Thus both diagonal speeds are time-only. The extra axial derivative in the number equation is a bounded coefficient times a momentum derivative, since a metric derivative in $\partial_i v_s^i$ is already a variable. Multiply the number **perturbation** of every stream by a small constant $\delta>0$. This makes the extra principal coefficient $O(\delta)$. The feedback into the metric source can grow as $1/\delta$, but contains no derivative. We choose $\delta$ once before choosing the perturbation size. Vanishing density of a stream never enters a denominator.

The nonlinear coefficients have convergent power series about the background in a common spatial analytic norm. To see this, all central fields are time-only coefficients times finite trigonometric polynomials in $2z$. Nonzero denominators and square roots of the metric inverse, stream energies, reader enthalpy and velocity normalization have background values bounded away from zero, independent of $z$. Equivalently one can express vectors in the rotating frame with its fixed trigonometric rotation. The Euler time matrix is invertible at rest by $\mu>0,D>0$, and its local inverse is analytic. Expanding products and reciprocals by absolutely convergent series on a sufficiently small ball gives a common bound for each coefficient and a Lipschitz bound there. Derivatives of the background and of the fixed basis changes enter as lower-order coefficients.

For the resulting perturbation $u$, let $E_\sigma$ be the component sum of Fourier norms weighted by $e^{\sigma(|m|+|j|)}$ on $(X,2z)$. Let $F_\sigma$ insert one extra factor $|m|+|j|$. For $0<\sigma\le\sigma_0<\log(9/8)$, while $E_\sigma$ is small, the upper right derivative for a shrinking radius satisfies
$$
 \frac{d^+}{dt}E_{\sigma(t)}
 \le C_\delta E_{\sigma(t)}+
 \big[\dot\sigma+C_0\delta+C_\delta r+C_\delta E_{\sigma(t)}\big]F_{\sigma(t)} . \tag{4}
$$
Indeed the real diagonal time-only axial speeds multiply individual Fourier components by imaginary scalars, costing nothing in the derivative of their moduli. Use the product estimate for the small remaining stream coefficient, all horizontal derivatives, and the difference of every principal coefficient from its central value. Lower-order perturbations vanish at zero. This proves (4) first for Fourier projection after evaluation of the right hand side, with constants independent of the projection.

Set $T=\max_\beta T_\beta$, $\sigma(t)=\sigma_0(1-t/(2T))$. First choose $\delta$ so $C_0\delta<\sigma_0/(8T)$, then take $r$ small enough that $C_\delta r<\sigma_0/(8T)$, then restrict the amplitude so $C_\delta E_\sigma<\sigma_0/(8T)$ throughout. The last step is a bootstrap using $E_{\sigma(0)}\le C|\lambda|$ from sections 1 and 2 and $E_{\sigma(t)}\le E_{\sigma(0)}e^{C_\delta T}$. These choices can be made over the finite set of backgrounds. The bounds work for complex $\lambda$, with the diagonal speeds always those of the *real central* system.

For clarity, the projected systems are finite-dimensional analytic differential equations. Uniform bounds on a positive strip control all spatial derivatives on a smaller strip by the exponential tails. Their equations then bound first time derivatives there. On compact smaller amplitude disks the Cauchy estimate also bounds amplitude derivatives. Coefficientwise compactness followed by the tail bound gives a subsequential limit satisfying the full equations and holomorphic in $\lambda$. Uniqueness in this class follows by applying (4) to a difference on a slightly smaller shrinking strip. The extra term from a coefficient difference multiplies a bounded first derivative of the other solution there, so adds only a lower-order term. The strict margins in (4) allow a small fixed loss of strip. The same proof on short overlapping intervals gives uniqueness for analytic changes of coordinates and the homogeneous gauge residual.

### 4.2 First stopping events

The solution has a uniform complex time neighborhood of the central crossing for small data. One direct justification is to restart the projected systems at $t_\beta$ and follow short complex time rays. The background coefficients and basis changes extend analytically there by their regular ordinary differential equations. Allow also the diagonal axial terms to cost a constant times $F_\sigma$, choose a larger fixed shrinkage rate and shorten the ray length to retain a positive strip. This gives a common disk by continuation of the finite systems, with the same compactness argument for the limit.

Follow a reader element from its initial label using its coordinate velocity, with $\dot X=r v^x_{\rm coord}$, $\dot z=v^z_{\rm coord}$ and proper-time increment $dt/u^0$. The velocity perturbations and their spatial derivatives are uniformly small on an interior strip. For sufficiently small complex amplitude the trajectories stay in that strip over the required real times and a smaller final time disk. Existence, uniqueness and analytic dependence follow by successive short ordinary differential equation iterations there. For real data the trajectories remain regular and the label map is invertible.

Along the central trajectories the crossing is simple, $\dot D=-\theta D<0$. It remains simple with a uniformly analytic crossing time near $t_\beta$, by the scalar implicit equation and the uniform strip bounds. Earlier times outside this crossing neighborhood stay on the active side by compactness. The stopping surface is spacelike for small real amplitudes. Its time graph has spatial derivatives $O(|\lambda|)$ and the metric is close to the central one. More explicitly, in a whole neighborhood of the crossing the coordinate derivative $\partial_t D$ stays strictly negative and the spatial gradient is small compared to it in the causal speed bound. Thus $D$ decreases along every future causal curve there. Every event strictly before the stopping surface has only active events in its past back to the initial slice. The active continuation beyond the surface sends no information into the region we use.

Consequently the action **at first stopping**, in material coordinates,

```math
 S_\beta(\lambda,r)=\int_0^{t_{\rm stop}}(D-c)^2\,dt/u^0
```

is holomorphic in a uniform amplitude disk and uniformly bounded there. For the complex continuation take the final short integral inside the time disk. This proves an order estimate up to and including the stopping event. It asserts neither regular post-cutoff evolution for arbitrary future time nor protection against later recompression.

## 5. What reversing the drive removes

### Up to six simultaneous transverse drives on the full torus

Take $1\le d_0\le6$ allowed nonzero horizontal wave vectors $q_i$ with $r_i=|q_i|\le5/4$, arbitrary azimuths $\phi_i$, and phases $X_i=q_i\cdot(x,y)+\alpha_i$. Write $n_i=q_i/r_i$ as a three-vector with last entry zero and put
$$
 F=\sum_i\lambda_i\cos X_i,\qquad A=\sum_i|\lambda_i|,\qquad
 j=3\nabla F,\qquad U=\sum_i\lambda_i\cos X_i(I/2-3n_i n_i^T/2).
$$
No average over directions is taken. The drive is a gradient on the initial flat torus. Each summand has divergence minus its contribution to $\nabla F$. Use the vector $j$ in the reader equations, replacing $J^2$ by $j\cdot j$ without conjugation in the analytic extension. The normal number density remains one and the total momentum vanishes.

First work with independent phase arguments $(X_i,2z)$. For Fourier multi-index $(m,j_z)$ use the multiplier $\mathcal L$ with
$$
 k=\left(\sum_i m_i q_i,\ 2 j_z\right),
$$
taking $I/3$ for **every** $k=0$, including an exact horizontal resonance. Frequencies arbitrarily close to zero are permitted since the projector norm is one. For a nonzero horizontal sum of azimuth $\phi$, $Q:\mathcal L$ multiplies a mode by $|k_\perp|^2/|k|^2$ and shifts axially by the cosine $\cos(4z-2\phi)$. For zero horizontal sum it vanishes. Thus the norm bound $w^2$ still holds with weights $w^{\sum |m_i|+|j_z|}$. Restrict the resulting functions to the physical phase arguments. Terms that coincide there have identical multipliers, and products commute with restriction. This constructs exact periodic data on the original three-torus even for commensurate or resonant drives. It does not require a continuous rotation symmetry of that torus.

For $A\le.008$ the vector current norm is at most $3w(5/4)A\le3w(.01)$, the free tensor norm is at most $`\sqrt{3/2}\,w A`$, and the bound for $`\|Q:U\|`$ is $(3/2)w^3 A$. All the **existence** bounds of section 2 apply without change. The single-tone odd estimate (3) now applies to scaling all the drives together with amplitude radius $.008$ in place of $.01$ and prefactor $.02/.008$ in place of two. It need not hold for measuring one drive while the others stay fixed.

Here is also a uniform mean obstruction for simultaneous real tones. Merge duplicates up to sign and phase first, so the $q_i$ are distinct up to sign. In (2) replace $\lambda^2$ by $\sum_i\lambda_i^2$ and $\lambda C$ by $F$. This follows by orthogonality on the physical torus and the projector in the direction of each separate input. The linear trace $\Theta_{\rm lin}$ obeys $\overline{F\Theta_{\rm lin}}\le0$. Indeed, for each tone the first iterate is $-\lambda_i\cos X_i\cos(4z-2\phi_i)/2$. After shifting the axial origin for that tone, each further linear iteration multiplies by a nonnegative frequency factor followed by a cosine shift with positive coefficients. The zero axial coefficient therefore has the indicated sign relative to its own cosine. Distinct horizontal frequencies do not mix at this order. Quadratic resonances are allowed in the remainder. The geometric Cauchy tail gives

```math
 |\overline{F(\Theta-\Theta_{\rm lin})}|
 \le\frac{.02\, A^3}{.008^2(1-A/.008)}
 \le\frac{1875\,A}{1-125 A}\sum_i\lambda_i^2 .
```

For $`0<A\le10^{-5}`$ the factor is below $1/25$. Thus the mean shift exceeds $\sum_i\lambda_i^2/7$. This includes all choices of directions within the stated band.

### Propagation at finite wave number

For the same simultaneous experiment the active evolution argument extends uniformly to $`0<r_i\le 5/4`$, after a further reduction of the amplitude disk. Use separate Fourier radii $\rho(t)$ for **all** horizontal phase arguments and $\sigma(t)$ for $2z$, giving weights $e^{\rho\sum|m_i|+\sigma|j_z|}$. The horizontal derivatives are $\sum_i q_{i,x}\partial_{X_i}$ and $\sum_i q_{i,y}\partial_{X_i}$. Their cost is at most $(5/4)\sum_i |m_i|$ each. Every central coefficient is independent of the horizontal arguments, so the coefficient constants are independent of $\rho$. Estimate (4) now reads
$$
 \dot E\le C_\delta E+
 [\dot\sigma+C_0\delta+C_\delta E] F_z+
 [\dot\rho+C_\delta(5/4)(1+E)] F_X ,
$$
where $F_z,F_X$ insert $|j_z|,\sum_i|m_i|$, respectively, and constants absorb the fixed coordinate factors. Choose $\delta,\sigma$ as before and $\rho(t)=1+(1+5C_\delta/2)(T-t)$. The initial estimate with radius $\rho(0)$ follows by replacing the factor $w$ on each horizontal cosine and sine by $e^{\rho(0)}$ and reducing $A$ correspondingly. The contraction factor from $Q:\mathcal L$ depends only on the axial radius. For example $A\le .008 w e^{-\rho(0)}$ suffices at the initial solve. Reduce it again to close the energy bootstrap and the endpoint estimates. The two radii can both be shrunk on the short complex time rays in section 4.2. The trajectory equations have $\dot X_i=q_i\cdot v_{\rm coord}$, uniformly bounded by the same velocity control. The stopping surface remains spacelike since both horizontal gradient components and the vertical derivative of its time graph are small. The proof applies on the physical torus after restricting the analytic functions to the actual phases.

In particular, scaling all drive amplitudes with one parameter gives an analytic final action on a common nonzero disk independent of the wave numbers and room size. Taking the odd part in that parameter and dividing by it produces the sum of the individual first variations plus a uniform second-order error in that parameter. For commensurate waves one must retain all resonant contributions at higher orders. The numerical radius **at launch** is explicit. The smaller radius for **reaching the stopping surface** is an existence statement.

For a single transverse wave an azimuth change rotates both horizontal components into the wave frame and replaces $2z$ by $2z-\phi$ in the coframe. The stream momenta rotate with the same coframe. This coordinate operation on the universal cover recovers the same initial tensors and the shifted linear action of R600. Transform the complex Fourier phases back to the original frame before combining different azimuths. The following formulas use $\phi=0$.

### The fundamental

Let $f(\lambda,r)$ be one complex Fourier coefficient of $S_\beta$ at the positive input wave number or either displacement by $\pm4$ along $z$, in the original material labels. Use normalized complex Fourier series, so a cosine contributes one half at each sign. Reversing $\lambda$ is translation by $\pi$ in $X$. Hence $f(-\lambda,r)=-f(\lambda,r)$ exactly. In ideal measurements the subtraction is redundant for these coefficients. Experimentally it tests the claimed odd symmetry and rejects a static offset.

Write $g(r)=\partial_\lambda f(0,r)$. The linearization on the input Fourier plane is analytic also in complex $r$ near zero. Indeed only $m=\pm1$ is used. The launch multipliers are rational functions with denominators $r^2+4j^2$ for $j\ne0$, and the $j=0$ projector is the constant $x$ projector on this continuation. The geometric constraint inversion converges uniformly on a small complex disk. For the linear equations the horizontal derivatives on this plane are just bounded multipliers $\pm ir$. Thus the strip estimate, or the convergent harmonic evolution of [R600](../Draft-R600/Transverse.md), gives analytic dependence on $r$ through the linear endpoint functional. This argument does not assume a uniform complex $r$ disk for all nonlinear horizontal harmonics.

The linear response is even in $r$. At fixed slow coordinate $X$, reversing the two horizontal coordinate axes changes $r$ to $-r$, flips the horizontal drive components and permutes the streams with the same weights. The centered metric and scalar action are preserved. Thus $g(r)=g(0)+O(r^2)$. The R600 transverse limit then gives, with $P,S_+,S_-$ in the order of [Ratio](../Draft-R600/Ratio.md),
$$
 \frac{(P,S_+,S_-)}{\lambda}
 =\tfrac14(-A_\beta,B_\beta,B_\beta)+O(\lambda^2+r^2).
$$
There is one factor of $1/2$ from the complex response at transverse alignment, and one from using a real input cosine. All three leading coefficients are nonzero. The constants in the order estimate can be taken uniform over the six preparations. Consequently there are simultaneous small-amplitude, long-wavelength windows separating the six ratios in this model, given sufficiently accurate observation of the three **separate** material coefficients. The argument controls the nonlinear order without placing a numerical radius on the finished test.

### Two-step error reduction

For an even function $v$ define $\mathcal R_x v(x)=(4v(x/2)-v(x))/3$. Apply it first in amplitude to $D(\lambda,r)=(f(\lambda,r)-f(-\lambda,r))/(2\lambda)$ and then in wave number. The result approximates $g(0)$ with error $O(\lambda^4+r^4)$. One may use modes $r$ and $r/2$ of the same sufficiently large room in separate preparations. Each drive starts from its own correctly constrained initial data, including its mean expansion shift.

More precisely, let $|f|\le M_a$ on $`|\lambda|\le a_*`$ uniformly for the small real wave numbers used and $|g|\le M_r$ on $`|r|\le r_*`$ in the complex linear continuation. Put $`x=|\lambda|/a_*<1`$, $`y=r/r_*<1`$ and
$$
 E(t)=\frac{t^4}{4(1-t^2)(1-t^2/4)} .
$$
Then

```math
 |\mathcal R_r\mathcal R_\lambda D-g(0)|
 \le \frac{5 M_a}{3a_*}E(x)+M_r E(y).
```

Indeed the constant is retained and the quadratic cancels, after which the sum of absolute Cauchy factors is $\sum_{j\ge2}(1-4^{1-j})t^{2j}/3=E(t)$. The additional factor $5/3$ is the norm of the second extrapolation. No joint power series is needed.

If each raw coefficient has absolute error at most $\sigma$ in fixed common gain and phase units, the extrapolated error has an additional term at most $5\sigma/|\lambda|$. The amplitude correction alone costs $3\sigma/|\lambda|$. Gains, origins and drive amplitudes must be consistent across trials or calibrated before combining coefficients. Ever smaller drive at fixed sensor precision eventually worsens the error. The existence proof does not itself measure the constants $`a_*,r_*,M_a,M_r`$, nor the sensor noise.

## 6. Checks and limits

The simultaneous test uses the three-torus with $L=26$ and integer pairs $(5,0),(0,5),(3,4),(4,-3),(2,0),(3,0)$ multiplied by $2\pi/26$. Its longest wave number is about 1.2083. The equality $(2,0)+(3,0)=(5,0)$ creates a quadratic resonance. At individual amplitudes $.001$, the trace cosine coefficient at $(5,0)$ has an even part about $1.10\cdot10^{-7}$ and an odd part about $-7.00\cdot10^{-6}$. The reversal now matters even at the fundamental. On two grids the constraint residuals are below $10^{-12}$. The sum of amplitudes $.006$ lies inside the explicit launch bound. No numerical assertion about the smaller disk for completed action measurements follows.

[launch.py](launch.py) first checks rational bounds for the nonlinear fixed point and mean obstruction. It separately solves 56 real launches by Fourier collocation, with both drive signs, two amplitudes, two grid sizes and seven wave numbers including the continuation at zero. The Hamiltonian and momentum residuals or limiting closed-form errors are below $3\cdot10^{-13}$ on the grids. The finite grid calculations support the algebra and do not certify a nonlinear spacetime evolution. The [transcript](launch.txt) lists launch trace coefficients in cosine convention. [Launch.lean](Launch.lean) and its [trace](Launch-log.txt) check ten supporting algebraic statements. The convergence, analytic propagation, causal stopping and error estimates are paper arguments.

The construction imposes the same continuum stress and clock as the original material model. It prescribes a family of initial states. It does not explain how a finite local actuator would prepare the correlated geometry, select a global start time or read the integrated material phase. Nor does a classical response calculation extend the R600 quantum decoder to nonlinear backreaction.
