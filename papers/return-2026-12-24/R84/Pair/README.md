# One interaction rule for isolated collisions and a writer

[Overview](../README.md) · [Integer counts](../Integer/README.md) · [R82 interaction theorem](../../R82/Synthesis/README.md) · [R83 calibration](../../R83/Calibration/Recovery.md) · [Algebra](Pair.lean) · [Axioms](Lean-log.txt) · [Exact check](check.py) · [Output](results.txt)

A scale-free radial scatterer has energy-independent reflection phases. A single such pair cannot directly give the varying exchange curve inferred in R82. There is a precise place to add a scale. The singlet has zero triplet-projector weight and admits a choice at the origin. A nonnegative contact condition there produces the rational exchange curve. The four-spin recorder can use the same operator rule with no active zero mode.

This is a family of devices sharing one mathematical form. The number of spins, the link multiplicities, a contact scale, the incoming state and a common radial coordinate are supplied. No mechanism here assembles the larger device from collisions.

## The operator rule

On a half-line take $\mathcal H=(-\partial_r^2+M/r^2)/2$ with $M=w\sum n_{ij}T_{ij}$, integer multiplicities $n_{ij}\ge0$ and $T=(I+P)/2$ the triplet projector. On zero eigenmodes impose $\psi'(0)=\gamma\psi(0)$ for a fixed $\gamma>0$. Require positive modes in the examples to have eigenvalues at least $3/4$, so their self-adjoint realizations are fixed. The zero-mode condition is the ordinary scalar Robin extension. Its quadratic form adds $\gamma|\psi(0)|^2$ to the derivative norm squared before division by two. A negative sign for $\gamma$ would admit the decaying bound state at energy $-\gamma^2/2$.

For context on extensions and scattering of this one-dimensional operator see [Dereziński and Richard](https://arxiv.org/abs/1604.03340). For the rational matrix itself see [Yang's R-matrix, section 3.1](https://arxiv.org/pdf/1606.02947#page=16). These are established ingredients.

## A single link

Use one edge of weight $w$. In the singlet, substitution of $e^{-ikr}+s_S e^{ikr}$ at $r=0$ gives

$$
ik(s_S-1)=\gamma(1+s_S),\qquad s_S(k)=\frac{k-i\gamma}{k+i\gamma},\quad k>0 .
$$

For the triplet, the regular solution is proportional to $\sqrt{kr}J_\nu(kr)$, $\nu=\sqrt{w+1/4}$. The [large-argument cosine asymptote](https://dlmf.nist.gov/10.17.E3) gives $s_T=e^{-i\pi(\nu+1/2)}$ in this incoming plane-wave convention. The packet convention in Escape differs by a common phase. To have the same phase on the two sectors at large $k$, the triplet must reflect with $s_T=1$. Therefore

$$
\nu=3/2+2n,\qquad w=(2n+1)(2n+2)=2,12,30,56,\ldots .
$$

The smallest weight is **two** under these hypotheses. At $w=2$ one can check the regular wave directly as $\sin(kr)/(kr)-\cos(kr)$. It vanishes quadratically at the origin and approaches $-\cos(kr)$ at infinity. Requiring no exchange at high momentum is a supplied condition. With Dirichlet reflection in the zero sector the relative phase would be independent of momentum.

The reflected spin matrix on the two slots, after factoring the common phase, is

$$
U=T+s_SS=R(-k/\gamma),\qquad R(x)=(xI-iP)/(x-i).
$$

For opposite labels the exchange probability is $\gamma^2/(k^2+\gamma^2)$. The two asymptotic labels belong to the ports defined by the reflection problem. Converting between ordered particle labels and trajectory labels can add a swap and must be specified separately in an implementation.

Take nonrelativistic equal masses in a common normalization. The relative momentum magnitudes for three ordered momenta can be defined as $k_{ij}=(p_i-p_j)/\sqrt2$ for $`i<j`$ with $p_1>p_2>p_3$. They obey $k_{13}=k_{12}+k_{23}$. The [symbolic replay](check.py) verifies the full eight-dimensional Yang–Baxter identity and the two-body matrix. [PairLaw.recovered](Pair.lean) imports the R83 and R82 equivalence to obtain a zero calibrated residual for the sign $-1$ and a positive linear magnitude. This applies to an ideal network of independently composed pair operations. The algebra does not construct the three-body Hamiltonian or prove independent collisions.

## Four spins with the same weight unit

Use six terms at the smallest weight, with multiplicities $n_{12}=n_{34}=1$, $n_{13}=n_{23}=2$ and all others zero. In the [Selection coordinates](../Selection/README.md), $d=e=f=z=1$, $x=y=0$. The active eigenvalues are $8\pm2\sqrt2$, giving indices $2\sqrt2\pm1/2$. The singlet product is an eigenvector. This is an asymptotically perfect label writer. It stores the answer through outward motion, with no time sequence applied to the spins. The full sixteen-state spectrum has minimum $8-2\sqrt2$, so the contact condition is inactive here.

**A uniform boundary prescription.** At the integer unit $w=2$ one can use the same nonnegative quadratic form for all graphs. Add the derivative norm squared, the integral of $\langle\psi,M\psi\rangle/r^2$ and $`\gamma\|\psi(0)\|^2`$, then divide by two. Work on half-line $H^1$ functions with finite potential integral. Continuity forces the endpoint value into the kernel of $M$. In that kernel the form gives the Robin rule by integration by parts. On all other modes the endpoint rule is fixed. Indeed, if two edges meet, $(I+P_{12})+(I+P_{13})\ge I$ after relabelling, since the sum of those swaps has eigenvalues $2,1,-1$ on three spin halves. If the active edges are disjoint, the projectors commute and positive eigenvalues are at least two. Thus no positive eigenvalue here lies between zero and the floor. The contact parameter is inactive whenever two edges meet.

A lone edge of weight two and a common radius for the four-spin aggregate are different physical circumstances. Adding two terms on one pair at the same radius doubles the potential. It does not mean sequential collisions. This construction does not derive which terms or relative separations occur. Its six-term design also differs from the continuous-weight optimum that drives the R83 bound to zero. See the [discrete calculation](../Integer/README.md).

There is also a locality check. Two disjoint single edges sharing one radius have angular eigenvalues $0,2,2,4$ on $SS,ST,TS,TT$. In the plane-wave convention their phases are the Robin reflection, $1,1$ and $\exp[-i\pi(\sqrt{17}+1)/2]$. Generally their cross product does not factor as required for two independent scatterers. These are collectively coupled through the coordinate. Separate laboratories need their own physical coordinates, and the rule for creating or splitting such coordinates is open. See the [two-group readout](../Read/README.md) for the six-term device.

## A sharp failure at relativistic doubling

A positive additive momentum coordinate is not automatically the relative rapidity used in the relativistic interpretation of R82. For equal masses, opposite rapidities $\pm u/2$ in their center-of-momentum frame have momentum magnitude proportional to $\sinh(u/2)$. Doubling $u$ then multiplies that magnitude by $2\cosh(u/2)>2$.

At $u=\log4$ calibrate $k/\gamma=3/2$, which gives isolated exchange $4/13$. Linear dependence on rapidity predicts $1/10$ at $2u$. Directly inserting center-of-momentum magnitude into the present contact rule gives $k(2u)/\gamma=15/4$ and exchange $16/241$. These are different. This is a failed extrapolation, not evidence that either rate has been measured. The nonrelativistic kinetic operator cannot be promoted to the desired relativistic theory by simply renaming its spectral argument. Relativistic normalization, crossing and space-time dynamics remain to be derived.
