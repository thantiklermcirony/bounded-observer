# What gravity can identify about a collisionless gas

**R594 · A constructive inverse and an exact obstruction**

[One scalar example](Evolution.md) · [Finite matrices](invert.py) · [Exact recovery](invert.txt) · [Coupled check](evolution.txt) · [Algebra in Lean](Kernel.lean) · [Scope of the experiment](README.md)

A homogeneous gas can have the same pressure in every direction while hiding a detailed angular structure. The [R593 probe](../Draft-R593/Moments.md) recovered the unoriented lines on one known momentum sphere. Here we let the geometry vary from place to place while leaving the **initial gas uniform**. In the ideal experiment we recover both directions on each line, across an unknown mixture of speeds.

## Statement

Use Einstein gravity with $\kappa>0$, signature $+---$, zero cosmological constant, and collisionless freely falling particles. Supply an initially flat spatial patch, its normal congruence of clocks, a calibrated frame and the spatial pattern of its initial expansion described below. The unknown gas is initially homogeneous in these Cartesian coordinates and has zero total momentum. Define a positive measure on the closed unit ball of initial velocities by

```math
 \int F(v)\,d\nu=\sum_m\int E\,F(p/E)\,d\mu_m(p),
 \qquad E=\sqrt{m^2+|p|^2}.
```

Here $\mu_m$ is the initial coordinate number measure for each species. Allow null particles with positive energy. Assume finite energy and the regularity needed for the indicated derivatives. Finite cold streams before caustics suffice. Smooth distributions with compact momentum support away from zero energy also permit the operations below. The gas energy and the separately specified rest material are calibrated, so a uniform dust component cannot be silently reclassified.

**Finite order.** For every integer $D\ge5$, there is one initial expansion pattern for which the derivatives of the covariant spatial stress $G_{ij}/\kappa$ at a single marked event, through total order $2D-3$, together with the initial data, determine every moment of $\nu$ through degree $D$. Derivatives of the metric through order $2D-1$ suffice. These are coordinate derivatives in a specified physical gauge. A single event's derivatives require ideal access to a neighborhood.

**All orders.** A single smooth preparation can encode a countable set of such comparisons in its derivatives. In the limit of exact derivatives of unbounded order, the measure $\nu$ is uniquely determined. The [upper bound on identification](Limits.md) goes the other way. Preparations with the same $\nu$ are identical to every purely gravitational experiment in the collisionless model with otherwise matched data, regardless of how the species or masses are assigned. Thus the two directions of the argument meet at the same quantity.

The full experiment is conditional on a regular local Einstein evolution. This is a derivation for specified initial data. The general Cauchy problem for kinetic matter has its own hypotheses, reviewed by [Andréasson](https://arxiv.org/abs/1106.1367). Smooth phase densities, cold streams and dust are distinct classes. We do not invoke smooth phase-space existence for delta functions. For finitely many cold streams with analytic germs and positive energies, the local evolution can also be taken in the analytic class. Introduce first spatial derivatives of the metric as variables, evolve the metric and second fundamental form as below and each stream by its first-order continuity and geodesic equations. The equations solve for time derivatives with analytic right sides near the initial event. The analytic local Cauchy theorem applies. Stress conservation and constraint propagation are required as usual.

## 1. Preparing the geometry and its material cost

Use Gaussian time, spatial metric $h(0)=I$, $B=h^{-1}\dot h/2$. Choose $B(0,x)=HI+T(x)$ where $T$ is symmetric, traceless and divergence free in the initial spatial metric. Set

```math
 \rho_r(x)=(3H^2-\mathrm{tr}\, T^2/2)/\kappa-\nu(1)
```

for pressureless material at rest. Choose $H$ and the amplitude so that this is strictly positive. The scalar constraint is $`(\mathrm{tr}\,B)^2-\mathrm{tr}(B^2)=2\kappa(\rho_r+\nu(1))`$, since the initial intrinsic curvature vanishes. The momentum constraint follows from zero momentum and transversality. The rest material stays on normal geodesics. Its covariant spatial stress is exactly zero. Its energy enters the metric evolution.

Near the origin a single term is

```math
 T(x)=A\,z^N/N!,\qquad z=n\cdot x,\qquad |n|=1,\quad An=0,\quad\mathrm{tr}\,A=0.
```

The symmetric matrix $A$ may include the amplitude. Terms with the same $N$ will be superposed. A local pattern can be realized on a flat torus, with compensating rest density, by the construction in section 5. This prescribes initial data, without deriving a device that manufactures them from a homogeneous state.

## 2. The first mixed derivatives

Compare with the spatially homogeneous reference $T=0$ for the same gas and $H$. The reference is allowed to be anisotropic. All the readings we use contain at least one spatial derivative and automatically drop its contribution.

Write $L=h^{-1}$, $J=(\det h)^{-1/2}$ and $E_h^2=m^2+p^TLp$. With $f$ the canonical phase density, the transport equation is

```math
 \partial_t f+\partial_pE_h\cdot\partial_x f=\partial_xE_h\cdot\partial_p f,\qquad
 S_{ij}=J\sum_m\int p_i p_j f_m/E_h\,dp=G_{ij}/\kappa .
```

The momentum derivative on the right acts on $f$. It is a distributional derivative for particles on a shell.

**Leading degree.** The first possible change in $h$ and $f$ has total space-time degree $N+1$. The change in $B$ starts at degree $N$. Indeed the initial shear has degree $N$, and the compensating density changes first at degree $2N$. In the spatial evolution with $K=\dot h/2$,

```math
 \dot K=-\mathrm{Ric}(h)-\mathrm{tr}(LK)K+2KLK+
 \kappa\{S+(\rho-\mathrm{tr}(LS))h/2\},
```

the only term at degree $N-1$ in the difference is the linear second-spatial-derivative part of Ricci. All products with homogeneous time variations, first derivatives or matter changes are higher. In transport, only streaming at $v=p/E$ and the new force times the original momentum derivative survive at degree $N$. One can see the order claims by time induction. A spatial derivative lowers total degree by one, integration in time raises it by one, and two spatial derivatives in the metric equation are followed by two time integrations. Starting from the prescribed data, no lower-degree difference can enter. The leading equations are linear even for finite initial amplitude.

The transverse traceless part of the flat Ricci linearization is $-\Delta/2$ acting on the change in $h$. The linear wave solution is transverse traceless, and uniqueness of the polynomial time recursion settles the other components. With $U$ defined by
$$
 U=\sum_{j=0}^{\lfloor N/2\rfloor}
 \frac{t^{2j+1}z^{N-2j}}{(2j+1)!(N-2j)!},
$$
we have at this degree $\delta h=2A U$, $\delta J=0$, $`\delta E_h=-p^TAp\,U/E`$. For context, free streaming and gravitational tensor modes have long been studied together, for example by [Weinberg](https://arxiv.org/abs/astro-ph/0306304). The question here is which distribution can be inferred from the response.

Set $Q=p^TAp$, $u=v\cdot n$. For $`0\le a<N`$ let $F_a$ be the contribution of one term to the coefficient measured by $\partial_t^{a+1}\partial_z^{N-a}$ on $f$ at the origin, using derivatives rather than power-series coefficients. Then $F_0=0$ and the streaming equation gives

```math
 F_a=-uF_{a-1}-{\bf1}_{a\ \mathrm{odd}}(Q/E)\,\partial_{p_n}\mu,\qquad
 F_a=(-1)^a(Q/E)P_a(u)\,\partial_{p_n}\mu ,
```

where $P_a(u)=u^{a-1}+u^{a-3}+\cdots$ ends at the last nonnegative power and $P_0=0$. Use $\mu$ for the distribution of the species being integrated. For several terms the contribution to the tensor of spatial derivatives is multiplied by $n^{\otimes(N-a)}$.

**Cancellation.** Contract $S$ with a constant symmetric matrix $C$ and write $W=p^TCp$. Integration by parts in momentum gives its mixed reading for this term as

```math
 \int \left[{\bf1}_{a\ \mathrm{even}}\frac{WQ}{E^3}
    +(-1)^{a+1}Q\,\partial_{p_n}\left(\frac{W P_a(u)}{E^2}\right)\right]d\mu .
```

We used $\partial_{p_n}Q=0$. The first term comes from the metric inside the energy denominator. Omitting this term gives the wrong even orders. Since $\partial_{p_n}u=(1-u^2)/E$,

```math
 E^3\partial_{p_n}(u^\ell/E^2)=
 \ell u^{\ell-1}-(\ell+2)u^{\ell+1},\qquad
 E^3\partial_{p_n}(P_a/E^2)={\bf1}_{a\ \mathrm{even}}-(a+1)u^a .
```

For $\ell=0$ the first summand is zero. All interior powers cancel. Crucially, the leftover constant cancels the direct metric term. For $Cn=0$ the entire result is

```math
 \boxed{\quad (-1)^a(a+1)\int (v^TAv)(v^TCv)(v\cdot n)^a\,d\nu .\quad}
```

This extracts a **single homogeneous degree** $a+4$ for any mixture of speeds. For general $C$ add

```math
 2(-1)^{a+1}\int(v^TAv)(n^TCv)P_a(v\cdot n)\,d\nu .
```

The integral vanishes at $a=0$. The [Lean recurrence](Kernel.lean) checks the algebraic cancellation. A [coupled nonlinear Taylor solver](Evolution.md) independently recovered all 108 tested mixed entries from the metric evolution.

## 3. Why no angular component escapes

Take $n$ along the third axis. In this paragraph let $x,y,z$ denote **velocity** components. The transverse products span all quartics in $x,y$. The first factor ranges over $x^2-y^2,xy$ and the second over $x^2,xy,y^2$. For example $x^4=(x^2-y^2)x^2+(xy)^2$. Rotate this family multiplied by $z^a$. It spans all homogeneous polynomials of degree $d=a+4$ in three variables.

Here are details of the rotation argument. On the unit sphere the space of homogeneous degree $d$ polynomials splits into distinct irreducible rotation spaces of degrees $d,d-2,\ldots$ down to zero or one, each present once. This follows from harmonic decomposition and the [rotation action on spherical harmonics](https://www.math.columbia.edu/~woit/qmbook.pdf#page=117). Restriction is injective by homogeneity. It suffices to find a nonzero projection onto each space.

1. For degree zero or one, project $z^a(1-z^2)^2$ onto $1$ or $z$ of matched parity. The integrand is nonnegative and nonzero.
2. For degree two or three, use azimuthal order two, with $z^a(1-z^2)^2 e^{2i\varphi}$. The associated Legendre factor is proportional to $(1-z^2)$ or $z(1-z^2)$. Again the integral cannot vanish.
3. For $4\le l\le d$ of matched parity use azimuthal order four. The projection is proportional to

```math
 \int_{-1}^1 z^a(1-z^2)^4 C_{l-4}^{9/2}(z)\,dz .
```

Indeed the fourth derivative of the Legendre polynomial is proportional to this Gegenbauer polynomial. By [Rodrigues' formula](https://dlmf.nist.gov/18.5#ii) the weighted polynomial is a nonzero multiple of the derivative of order $l-4$ of $(1-z^2)^l$. Integrate by parts $l-4$ times. Boundary terms vanish. The remaining integral of $z^{a-l+4}(1-z^2)^l$ is positive.

Complex functions here combine two available real polynomials. This proves full spanning, including the radial component in each even degree. No angular expansion of the unknown gas was assumed.

For degree three take $a=1$ and $W=p_n p_e$ with $e$ perpendicular to $n$. Subtract the already recovered degree-five term. The remainder is $`\int(v^TAv)v_e\,d\nu`$. For a fixed plane these products span all transverse cubics. Every cube of a linear form occurs in some plane, and cubes span the full symmetric third power by polarization. Orders zero to two are initial energy, momentum and pressure after accounting for the resting material.

## 4. One preparation for any finite cutoff

Take $N=2D-4$ and $M=\binom{D+2}{2}$. Use $M$ terms sharing this $N$, with separately chosen $(n_i,A_i)$. For each $0\le a\le D-4$, the spatial tensors $n_i^{\otimes(N-a)}$ are generically independent. Their degree is at least $D$, hence their dimension is at least $M$. Pure powers span the symmetric tensor space by polarization. Thus a nonzero minor is possible at every required order.

Likewise the preceding span argument supplies a full-rank measurement menu for each degree, with at most $M$ rows needed, each row allowed its own $n,A,C$. A fixed $A$ permits all contractions $C$ as data processing. Parametrize each entry by a rotation of a standard nonzero transverse traceless polarization and choose the contractions in the rotated frame. Nonzero minors are open dense conditions on the connected analytic parameter space of rotations. Intersect these finitely many conditions, including the cubic condition. This gives a **single** choice with simultaneous spatial separation and angular reconstruction. Solve for the coefficients of the independent spatial powers first. Then apply the angular inverses. The derivative order of $S$ is $N+1$.

### A smaller explicit design through degree five

The [rational inverse](invert.py) uses just six integer direction vectors and six trace-free matrices, with $N=3$. For $a=0,1$ unit normalization is unnecessary. Scaling $n$ simply scales the corresponding term by $|n|^3$. The code lists the six pairs and verifies transversality. It builds the actual mixed-derivative matrices by adding their contributions before inversion.

| Derivative block | Measured components | Unknown symmetric moment entries | Exact rank |
|---|---:|---:|---:|
| One time and three spatial | 60 | 15 fourth | 15 |
| Two time and two spatial | 36 | 10 third and 21 fifth | 31 |

For each matrix $M$ the exact rational left inverse $(M^TM)^{-1}M^T$ multiplied by $M$ is the identity. In the units of those matrices the maximum absolute row sum is below 4.886 across the two blocks. For the $xyz$ third moment it is below 1.609. Thus a componentwise error $\epsilon$ in those **stress derivatives** costs less than $1.609\epsilon$ on this entry for positive $\epsilon$. Scaling the shear down by a common factor scales errors in the recovered moments up by its reciprocal.

The test recovered all 46 entries for five sign biases, then recovered them with a second mixture added at several speeds including a null pair. This tests the finite linear system exactly. It does not simulate a three-dimensional experiment. Six terms are minimal **within this particular linear design using the $a=1$ block for 31 arbitrary coefficients**. Five terms can supply at most 30 separated symmetric two-index readings in that block.

## 5. One germ for all orders

A stronger mathematical version can be obtained without fitting a new preparation to each cutoff. Its resolution cost is severe.

Choose a countable list of individual readings $(a_j,n_j,A_j,C_j)$ spanning each required finite degree, including enough mixed readings at $a_j=1$. Use unit directions and bounded matrices. Start with $N_0=0$, choose strictly increasing integers $N_j$ so that
$$
 N_j-a_j>(a_j+1)N_{j-1},\qquad N_1\ge3,
$$
and set $T=\epsilon\sum_j A_j(n_j\cdot x)^{N_j}/N_j!$ near the origin. This is analytic. For row $j$ take $a_j+1$ time derivatives and $N_j-a_j$ spatial derivatives along $n_j$.

**Isolation despite nonlinear evolution.** At time zero give each spatial derivative of order $b$ of $T$ weight $b+1$. Constants have weight zero. Spatial differentiation raises the weight bound by one. The $`r`$th time derivatives of $h,L,J,f$ and of the gas spatial stress are polynomials in the initial jets of weight at most $r$, with coefficients depending on the initial distribution. The corresponding bounds for $B$ and rest density are $r+1$ and $r+2$. To check the induction, the inverse and determinant are expanded at the identity. One time derivative of $h$ uses one $B$. The equation for $B$ uses two spatial derivatives of $h$, a quadratic in $B$, or matter terms including the resting density. The rest density equals its initial quadratic polynomial times $J$. The gas transport equation differentiates the density or metric once in space and introduces no positive weight from the initial uniform gas. Momentum differentiation does not affect the spatial weight. Crucially the rest density contributes **zero** to $S_{ij}$ in these coordinates.

In the $`(a_j+1)`$st time derivative of $S$, products of lower modes therefore have spatial degree at most $(a_j+1)N_{j-1}$. A mode $N_i>N_j$ still has degree at least $N_i-a_j$ after any permitted derivatives on it. A factor of mode $N_j$ can give degree $N_j-a_j$ only if all $a_j$ spatial differentiations act on it and no other positive weight is spent. This is exactly the leading linear term in section 2. The same response therefore survives in the full nonlinear solution, multiplied by $\epsilon$. The [weight inequalities](Kernel.lean) are checked separately. This proves the all-orders assertion, since polynomials are dense in the continuous functions on the compact velocity ball. No convergence of a Taylor series in time is needed to identify its individual derivatives.

**Local extension.** Put $P_{ij}=\delta_{ij}\Delta-\partial_i\partial_j$. The operator

```math
 (\mathcal D U)_{ij}=P_{ik}P_{jl}U_{kl}-\tfrac12 P_{ij}P_{kl}U_{kl}
```

is divergence free and trace free since $P^2=\Delta P$ and $`\mathrm{tr}\,P=2\Delta`$. For unit $n$ and transverse traceless $A$, it takes $A(n\cdot x)^{N+4}/(N+4)!$ to $A(n\cdot x)^N/N!$. Multiply the sum of potentials by a smooth cutoff equal to one near the origin, then apply $\mathcal D$ and periodize inside a larger flat torus. Scale the result for positivity of resting density. Localized gravitational data have a substantial literature, including [Beig and Chruściel](https://arxiv.org/abs/1701.00486). Here it is the initial expansion that is localized. The constraint is satisfied by the explicitly changed matter density.

An orientation and event need calibration. The infinite germ can carry a local marker. Start with three pairwise nonorthogonal, independent axes and linearly independent polarizations, with at least one odd exponent. These may be extra terms before the useful rows. The norm of the sum of the first three terms is bounded below by a positive constant times $|x|^{N_3}$ near zero, by independence and the bound on the largest axial projection. Higher terms cannot erase the isolated zero. Any orthogonal symmetry of the germ there preserves each of the three lines by the distinct homogeneous degrees. Their nonzero pairwise dot products force a common sign. An odd degree excludes inversion. This identifies a frame relative to the prescribed pattern, up to matching it to its known template. It gives no recipe for preparing or reading infinitely many derivatives.

The finite theorem uses a physical length and time standard and a Lorentzian metric. The Cartesian initial slice is an explicit design choice. This construction does not derive spacetime, the Einstein equation, or gravitational coupling from bounded observation.
