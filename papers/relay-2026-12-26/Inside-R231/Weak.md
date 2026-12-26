# Testing gravity without taking four derivatives of a recovered metric

**Daniel John Murray · The Bounded Observer · R231 · Analytical draft for review**

[Guide](README.md) · [Arithmetic and quadrature](weak.py) · [Replay](weak.txt)

The issue is how many digits of a clock reading survive a reconstruction of gravity. One can ask for the field equation at a single event, or ask how the action changes under smooth variations over a small region. The second question is enough to distinguish a finite family of competing laws. It can be far less sensitive to clock errors.

## Results

Take deterministic absolute phase errors at most $\epsilon$ and a common bound on the first seven derivatives of the phase **rates** in calibrated material coordinates. Work on a compact regular patch as specified below.

* A fixed smooth integral of a projected metric response can be recovered to $O(\epsilon^{3/4})$ from a finite grid. There is a matching lower bound for one such response even if every phase in the patch is available with that error. These statements concern the wave-to-response map before imposing gravity.
* Four regular marked regions and 32 smooth tests suffice for polynomial actions through degree three in four curvature arguments, modulo three invisible terms. Assuming a nonsingular response, coefficient errors are $O(\epsilon^{3/4})$ for fixed windows. The lower bound for individual integral measurements need not be sharp for fitted coefficients.
* For unrestricted smooth actions with known derivative bounds through order $k+1$, $k\ge3$, a larger family of finite tests recovers the same 32 derivatives at a target curvature with error $O(\epsilon^{3(k-2)/(4(k+3))})$. This is a sufficient rate. The regions shrink and the number of test functions grows with the chosen order.

By comparison, the R230 pointwise procedure with these regularity assumptions loses precision as $\epsilon^{1/8}$ in its highest-order response. The price here is sampling a region of fixed positive extent as precision increases. Around $O(\epsilon^{-1/2})$ phase locations per channel suffice in four coordinates. There is no assertion that these constants or sample costs are experimentally acceptable.

Weak testing is a familiar idea in equation discovery. See [Messenger and Bortz](https://arxiv.org/abs/2007.02848) for a weak identification method and [Iyer and Wald, section 3](https://arxiv.org/pdf/gr-qc/9403028) for geometric first variations. The bounds below use the particular phase inverse and deterministic errors specified here.

## 1 · Which measurements enter?

Use signature $+---$ and the Levi-Civita connection, with $`R^a{}_{bcd}`$ given by $\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}$ plus the corresponding connection products. Write

```math
 I=(R,P,G,Q),\quad Q=\mathrm{Ric}_{ab}\mathrm{Ric}^{ab},\quad
 G=R_{abcd}R^{abcd}-4Q+R^2,\quad P=\tfrac12\varepsilon^{abcd}R_{ab}{}^{ef}R_{cdef}.
```

Fix the orientation. In material coordinates $(t,y)$ let $U=\partial_t/\sqrt{g_{tt}}$. Fourteen fields satisfy $(\Box_g+\mathcal V)\Phi_i=0$ with the same potential. Take $U(t)=\lambda\Phi_0^2$, $U(\theta_i)=\lambda\Phi_i^2$ with a constant positive $\lambda$. The measured rates are $f_i=\partial_t\theta_i=r_i^2$, where $r_i=\Phi_i/\Phi_0$ and $r_0=1$. Assume the local branches are known and all rates stay separated from zero. Signs of individual fields can be chosen locally.

Subtracting wave equations gives $\partial_a(M^{ab}\partial_b r_i)=0$ with $`M=\sqrt{|\det g|}\,g^{-1}/\sqrt{g_{tt}}`$. Assume $M^{tt}>0$. Normalize $N=M/M^{tt}$, $`v=(\mathrm{div}\,M)/M^{tt}`$ and $l=\log M^{tt}$. Assume the thirteen rows

$$
 N^{ab}\partial_{ab}r_i+v^a\partial_a r_i=0,\qquad i=1,\ldots,13
$$

determine the other thirteen unknowns with $N^{tt}=1$. Thus $N,v$ are smooth functions of $j^2 f$, the list of rate derivatives through order two. With $D=N^{-1}$ one has

```math
 \nabla_{\rm coord} l=A(j^3 f)=D(v-\mathrm{div}\,N),\qquad
 g=e^{2l}D_{tt}D/|\det D|.
```

Here the first operator just lists partial derivatives. Assume a common compact range of the jets through order seven, regular denominators and uniform positive lower bounds on the absolute pivots used. These bounds, and the precision of line labels and coordinate steps, are assumptions. They cannot be certified by the noisy phases alone.

**How the unit is fixed matters.** Choose a nonnegative smooth anchor $\eta$ with compact interior support and coordinate integral one. Fix $\int\eta l=c$ by choosing the single metric unit or supplying a common calibration. On a convex patch,

```math
 l(x)=c+\mathcal T A(x),\qquad
 \mathcal T A(x)=\int \eta(y)\int_0^1 (x-y)\cdot A(y+s(x-y))\,ds\,dy .
```

This follows by integrating the gradient along the segment. Independently setting one arbitrary unit in each disjoint box would lose relative scales. Use a single regular convex patch covering the experiments or supply consistent integral calibrations per box. A fixed point calibration is a different error problem.

For any smooth symmetric contravariant tensor $J$ put $z=J^{ab}U_aU_b$, $d=J^{ab}g_{ab}$, and define

```math
 \Pi J=J-z\,U\otimes U-\frac{d-z}{3}(g^{-1}-U\otimes U).
```

Both contractions vanish after projection. This leaves an eight-dimensional space of tests. Write $\psi_i=r_i g_{tt}^{-1/4}$ and $K=\sum_i d\psi_i\otimes d\psi_i$. Assume the only other stresses are multiples of $g$ and $U^\flat\otimes U^\flat$. Normalize the positive constant on $K$ to one by rescaling the fitted action.

## 2 · Take the variation before moving derivatives

Hold $B=w\Pi J$ fixed at its reconstructed value in the variation, for a smooth compactly supported scalar window $w$. For $\mathcal L_F=\sqrt{|\det g|}F(I)$ and inverse metric variation $\delta g^{-1}=B$, define

```math
 T_F=\int\delta_B\mathcal L_F\,dx
 =\int\sqrt{|\det g|}\,\mathcal E_{ab}(F)B^{ab}\,dx,\qquad
 S=\int\sqrt{|\det g|}\,K_{ab}B^{ab}\,dx .
```

The equality is integration by parts with no boundary term. The fitted equation requires $T_F=S$. In computing the first expression directly, the variation of the volume vanishes by projection. The other terms contain only $F_i(I)$ times the variation of $I_i$ and the volume density. Differentiating the coordinate curvature formula requires the metric and $B$ only through order two, including derivatives of $\Pi J$ in space and time. Each derivative of $l$ required is obtained locally from $A$ and its first derivatives. Thus the integrand is a smooth function of

$$
 x,\quad j^4 f(x),\quad c+\mathcal T A(x),\quad j^2w(x) .
$$

It is linear in the window and its derivatives. The source uses $j^3 f$. No differentiated gravitational response is needed. Under noisy data the gradient identity may not hold exactly. The estimator plugs in $A,\partial A$ at the derivative slots of $l$ and uses $\mathcal T$ only for its value. It need not reconstruct an exactly admissible metric.

## 3 · A finite error bound with cancellation

Let $h=\epsilon^{1/8}$ in fixed units. Include a buffer around all supports. On a four-dimensional grid of spacing $h$ measure the thirteen phases and form forward time increments divided by $h$. Their errors are bounded by $2\epsilon/h$. Each noiseless increment gives the average rate over one time cell.

At each grid node reconstruct a polynomial of degree six in each coordinate from seven consecutive nodes per axis. Interpolate the time-cell averages and invert the unit forward-average operator in scaled time. It is triangular with ones on the diagonal in the monomial basis. [The script](weak.py) verifies the one-dimensional identities exactly. Their tensor product reproduces every polynomial of total degree at most six. Blend the local polynomials with a fixed smooth partition on the unit grid scaled by $h$, using bounded overlap and support within a fixed multiple of $h$ of each node. For example normalize translates of a positive interior bump supported on $(-1,1)$ in each rescaled coordinate.

For the smooth reconstruction $\widehat f$ put $e=\widehat f-f$. Taylor expansion to degree six on each stencil, bounded inverse coefficients in scaled variables and differentiation of the blend give

```math
 \|D^j e\|_\infty\le C h^{-j}(h^7+2\epsilon/h)=O(h^{7-j}),\quad 0\le j\le4.
```

Each active local comparison uses the same Taylor polynomial at the evaluated point, so differentiating the partition does not create a consistency term.

The elementary pointwise estimate for the weak integrand would lose $O(h^3)$. There is a stronger bound on its **integral**. Taylor expand in $j^4 f,l$ around the true history. The perturbation of $l$ is $O(h^4)$, since $A$ uses order three. The integrated quadratic remainder is $O(h^6)$. Expand the occurrence of $A$ inside $\mathcal T$ to first order as well, at an additional cost $O(h^8)$. All first-order terms are now of the form

```math
 \int a_\beta D^\beta e\quad (|\beta|\le4),\qquad
 \int b\,\mathcal T\left(\sum_{|\gamma|\le3}c_\gamma D^\gamma e\right).
```

The coefficients evaluated on the true history have bounded derivatives through order three. The windows provide interior support. For the second integral move $\mathcal T$ onto $b$ by interchanging integrations. Its adjoint sends a smooth compactly supported input to a vector supported in the compact convex hull of the two supports. It obeys

```math
 \|D^j\mathcal T^* b\|_1\le C_\eta\sum_{i=0}^j\|D^i b\|_1,\qquad 0\le j\le3 .
```

Indeed in the segment formula change $y$ to the intermediate point for $s\le1/2$ and $x$ to that point for $s\ge1/2$. All inverse scale factors are at most two. Derivatives land only on the smooth anchor, the linear displacement and $b$. Integration and the bounded patch diameter give the estimate.

Move up to three derivatives from $e$ onto these coefficients by integration by parts. Only $e$ or $De$ remains, bounded by $O(h^7)$ or $O(h^6)$. Consequently

$$
 |\widehat T_F-T_F|+|\widehat S-S|=O(h^6)=O(\epsilon^{3/4}).
$$

This estimate uses a fixed smooth law with bounded derivatives as needed in the Taylor expansion, for example through order five on a compact invariant range. Fixed polynomial families suffice below. Numerical integration can use the reconstructed smooth functions alone. With bounded denominators one can subdivide the compact supports until the quadrature error is below the same tolerance, using first derivative bounds on the constructed integrands. The sample count concerns measurements, not the number of numerical quadrature operations.

## 4 · From weak readings to a law

Here are explicit geometric inputs for the conditional inverse. At four marks $x_j$ assume $`I(x_j)=I_*`$, each derivative $D I(x_j)$ is invertible, and each mark admits eight independent projections $\Pi J$. Use a smooth choice of eight seeds locally, fixed in the chosen coordinates once selected. For a curvature multi-index $\alpha$ write $`H_\alpha=(I-I_*)^\alpha/\alpha!`$. The 32 observable entries are

* first derivatives in $R,Q$,
* all ten second and all twenty third derivatives in $R,P,G,Q$.

Indeed the constant term is isotropic and the linear $P,G$ terms have zero bulk variation in four dimensions by the curvature Bianchi identity for the two characteristic forms. The local Euler equation for a second derivative Lagrangian differentiates each $F_i$ at most twice. Thus no derivatives of the law past third order enter. Assume that the $32\times32$ matrix of projected response densities to the 32 corresponding monomials at these four centres is invertible. Use $`H_R=R-R_*`$ and $`H_Q=Q-Q_*`$ for the two degree-one columns. Let the blocks of this matrix be $M_j$.

These are conditions on the test, not on the unknown law. R230 provided an analytical Einstein, scalar and fluid construction with these central ranks. This note takes the ranks as hypotheses and needs wave rank over the reconstruction patches as well. The rank check or known inverse margin must be supplied for any numerical application.

There is a way to keep a common anchor in the small-bend version of that construction. On its initial slice at zero phase bend the spatial phases are linear. In radial and tangent rows the six distinct spatial Hessian dyads span the symmetric matrices, and the two triples of wave vectors span the gradient and mixed columns by their respective zero and unit ratios of speed to amplitude. The two constant fields separate value and time since the reference speed is positive. Its variable mixed derivatives do not affect those pivots. Thus wave rank holds across the compact segment of marks. With the spacing fixed sufficiently small, uniform continuity preserves it for all sufficiently small bends and in a thin tube. One can use a convex material coordinate box there. The separate determinant argument of R230 gives nonzero central action rank for sufficiently small nonzero bends, although conditioning deteriorates. This connection uses that construction's rank results as inputs.

**Fixed cubic family.** Integrate each projected equation against a smooth nonnegative window of unit coordinate mass supported around its mark. As the window radii decrease, the exact weak matrix for these fixed polynomial laws tends to the nonsingular central matrix. Thus some fixed positive radii work. At these radii solve the linear system using section 3. In particular there is no need to differentiate a noisy coefficient field or find events of precisely equal curvature after measurement. The centre used to define polynomial coordinates can be prescribed in advance. A nearby centre just makes an invertible change of polynomial basis modulo the invisible terms.

For a possibly rectangular estimated matrix $\widehat M$, choose $T\widehat M=1$ and put $\widehat z=T\widehat b$. If $Mz=b+r$, and $d_M,d_b,d_r$ bound the matrix error, source error and residual respectively in maximum row-sum and vector maximum norm, then

```math
 \|z-\widehat z\|_\infty\le
 \frac{\|T\|_\infty(d_b+d_r+d_M\|\widehat z\|_\infty)}
 {1-\|T\|_\infty d_M}
```

whenever the denominator is positive. This follows by placing the unknown error in $z$ on the left. For a cubic family $d_r=0$. The same argument applies to another finite family with independent weak columns, and locally to a smooth finite parameterization with nonsingular derivative after choosing independent rows and having a neighbourhood of quantitative invertibility. A large inverse norm can erase practical gains at finite precision.

**Smooth laws beyond cubics.** Let $k\ge3$ be a fixed integer and assume a uniform bound on the action through derivative order $k+1$ near the target. Choose a small radius $\delta$ in material coordinates, $\xi=(x-x_j)/\delta$, and use the windows

$$
 w_{\beta,j}(x)=\delta^{-4}\omega(\xi)\xi^\beta,\qquad |\beta|\le k-3,
$$

where $\omega$ is smooth, compactly supported in the unit ball and positive on an open subball. Use all eight projections per window. The signed windows can be computed from the same records. Form a trial basis consisting of the 32 columns above and the higher columns $\delta^{3-|\alpha|}H_\alpha$ for $4\le|\alpha|\le k$. Thus the fitted unknowns for degrees above three are rescaled derivatives $`\delta^{|\alpha|-3}\partial^\alpha F(I_*)`$.

The local Euler operator applied to the Taylor remainder is $O(\delta^{k-2})$, since $`I-I_*=O(\delta)`$ and only the first three derivatives of the law enter after projection. The data factors multiplying them stay bounded by regularity. The windows have bounded integral norm, so the same order suffices for $d_r$. This argument only uses the strong operator for controlling the bias in the mathematical proof.

**Why the enlarged system has independent columns.** Examine the exact response in the limit $\delta\to0$ using the strong form. Terms above degree three vanish in the first- and second-derivative slots. In the third-derivative slots they give the third derivatives of the polynomial $P$ with the corresponding coefficients in the scaled variable $`u=(I-I_*)/\delta`$, evaluated at $u=D I(x_j)\xi$. Thus a null vector makes every moment of

```math
 M_j\,[z_1,z_2,z_3+D^3P(D I(x_j)\xi)]
```

zero against the stated windows in $\xi$. Here $P$ contains only degrees four through $k$, and $z_1,z_2,z_3$ are the constant slots. Each row is a polynomial of degree at most $k-3$. Testing against itself shows it vanishes identically. For each $j$ change the variable to $u=D I(x_j)\xi$. The same vector of polynomials now appears in every block. Central invertibility kills the entire vector for every $u$. In particular $D^3P$ is constant and vanishes at zero, which forces $P=0$. This proves injectivity of the limit and a bounded left inverse for all sufficiently small radii. It also works for families approaching the same regular limit when the central invariant mismatches are $o(\delta)$ in common units.

**Noise as the windows shrink.** For $\delta\ge h$ the invariant interpolation error $O(h^3)$ is smaller than the window scale. In the weak integrand the normalized higher basis elements have first derivatives in $I$ of size $O(\delta^2)$, second derivatives $O(\delta)$ and third derivatives $O(1)$ on the relevant ball. The linearization coefficients of section 3 involve at most the second derivatives of the trial laws. Applying $j$ further coordinate derivatives costs at most $\delta^{-j}$, for $j\le3$. The window derivatives already present have integral norm at most $C\delta^{-2}$. The resulting coefficient bounds in integral norm are therefore $C\delta^{-2-j}$, including after the adjoint step. The quadratic Taylor remainders cost at most $C\delta^{-2}h^6$. Hence $d_M+d_b=O(h^6\delta^{-5})$.

Balance this with the bias using $\delta=h^{6/(k+3)}$. The bounded left inverse then gives

```math
 \|\widehat z-z\|_\infty=
 O(\delta^{k-2}+h^6\delta^{-5})
 =O\!\left(\epsilon^{\,3(k-2)/(4(k+3))}\right).
```

The 32 desired entries are unscaled. Recovering the actual higher derivatives would require undoing their separate scale factors.

| Taylor order | Unknowns | Integrated tests | Sufficient exponent |
| ---: | ---: | ---: | ---: |
| 3 | 32 | 32 | $1/8$ |
| 4 | 67 | 160 | $3/14$ |
| 5 | 123 | 480 | $9/32$ |
| 8 | 492 | 4,032 | $9/22$ |

These rows allow unknown higher terms. When the law is exactly cubic the fixed-window exponent is $3/4$. For increasing $k$ the constants and condition numbers need not be uniform. One cannot send $k$ to infinity in this bound and assert the fixed-window rate for arbitrary smooth laws.

## 5 · Why even a smooth integral has a limit

Here is a lower bound within the calibrated wave class. It does not assume the complete fluid and gravitational dynamics. Work near $|t|\le 0.3$ on a small spatial patch. Set $r_0=1$, $r_1=1+t$ and take six pairs

$$
 A_k(t)\big(\cos(k\cdot y+\pi/4),\sin(k\cdot y+\pi/4)\big)
$$

for $k$ the three coordinate covectors and the three distinct pairwise sums. The base amplitudes are $\cos t$ for the axes and $\cos(\sqrt2 t)+\sin(\sqrt2t)/\sqrt2$ for the sums. Let $p$ be a smooth nonzero bump supported on $[-1/4,1/4]$. Change only the first axis amplitude to

```math
 A=\cos t\,[1+n^{-7}p(t)\cos(nt)] .
```

All rates have bounded derivatives through order seven uniformly for large $n$. Their time integrals from a common starting slice differ by at most $C n^{-8}$ on the whole patch. For the oscillatory part integrate once by parts, and the squared term is $O(n^{-14})$ directly.

Set $q=-A''/A$ and use the spatial matrix

```math
 E=\begin{pmatrix}1&-1/2&-1/2\\-1/2&0&0\\-1/2&0&0\end{pmatrix},
 \qquad C=1+(q-1)E .
```

Here $1$ in a matrix formula denotes the identity. For all six pairs $k^TCk=-A_k''/A_k$. Thus $M=\mathrm{diag}(1,-C)$ gives all thirteen ratio equations and the common gauge $l=0$. The metric is $g=(\det C)\mathrm{diag}(1,-C^{-1})$. The fields $\Phi_i=r_i g_{tt}^{-1/4}$ obey the common wave equation with potential $-\Box_g\Phi_0/\Phi_0$. The matrix $C$ stays positive definite. Wave rank holds throughout the smaller patch. Rotate the pair rows into radial and tangent directions at each point. The radial rows span the six spatial Hessians. The homogeneous row fixes the time column. The tangent rows span the spatial and mixed columns since the axis triple and pairwise-sum triple each span space and their two base logarithmic slopes differ throughout the given interval. These pivots persist under the small perturbation.

Take $F=Q$, $J^{ij}=\mathrm{diag}(1,-1,0)$ with vanishing time entries and use the projection in section 1. Choose a time gate identically one on the support of $p$ and compact inside the patch, and a smooth spatial weight of integral one. Spatial derivatives of the test integrate to zero by homogeneity. Outside the perturbation the background is flat and the first variation of $Q$ vanishes.

Write $g=N^2dt^2-h_{ij}dy^i dy^j$ here, reusing $h$ for the spatial metric. Put $S_0=1-E$, $H=h''$. Differentiating the amplitudes gives

$$
 h=1+O(n^{-5}),\quad h'=O(n^{-4}),\qquad
 H=S_0 q''+O(n^{-8}),\quad q''=-n^{-3}p(t)\cos(nt)+O(n^{-4}).
$$

For verification set $k=h^{-1}h'/(2N)$ and $v=k'/N$. Direct contraction of the temporal and spatial Ricci blocks gives

```math
 Q=(\mathrm{tr}\,v+\mathrm{tr}\,k^2)^2+
       \mathrm{tr}\big[(v+(\mathrm{tr}\,k)k)^2\big].
```

The inverse metric variation gives $\delta N=0$ and $\delta h=hJh-\mathrm{tr}(hJ)h/3$. Its volume variation vanishes. Keeping terms through order $n^{-6}$ uses only

```math
 \tfrac14\left[(\mathrm{tr}\,h^{-1}H)^2+\mathrm{tr}\big((h^{-1}H)^2\big)\right]
```

in $Q$. Indeed the terms involving products of first derivatives cost $O(n^{-8})$ before crossing with $H$, and the lapse correction to the coefficient is $O(n^{-5})$. The same estimates apply after variation since the time gate is constant here. To leading order

```math
 \delta(h^{-1}H)=HJ-\mathrm{tr}(HJ)\,1/3+O(n^{-8}).
```

This has zero leading trace. The variation density is therefore

$$
 \tfrac12\big[\mathrm{tr}(H^2J)-\mathrm{tr}(H)\mathrm{tr}(HJ)/3\big]
 +O(n^{-11})=-\tfrac1{24}(q'')^2+O(n^{-11}).
$$

Integrating, the difference from the flat response is

```math
 T_Q=-\frac{n^{-6}}{48}\int p(t)^2\,dt + O(n^{-7}).
```

The same reported phase function can be the midpoint of the two true histories everywhere. At phase tolerance $\epsilon$ choose $n$ of order $\epsilon^{-1/8}$ large enough for this common report. At least one of the two estimates must then miss by half the separation, of order $\epsilon^{3/4}$. This matches section 3 for a smooth projected integral, including the same wave and calibration constraints. An estimator exploiting a fully specified potential, a gravity equation, or a prior restricted to a lower-dimensional family could do better.

**Replay.** [weak.py](weak.py) checks the interpolation identities and the rational leading coefficient. It separately evaluates the full homogeneous first variation by diagonalizing $E$ and retaining the lapse terms. The off-diagonal entries of the rotated $J$ cannot contribute linearly at a diagonal background. The bump is $\exp(1-1/(1-16t^2))$ inside its support and zero elsewhere, with a negligible numerical tail omitted. Uniform midpoint quadrature at $2n$ and $4n$ points is compared. At $n=2048$ the normalized value $n^6T_Q/\int p^2$ is about $-0.0208402$, versus the limit $-1/48$. [Saved output](weak.txt) includes the refinement check.

The numerical example tests the cancellation and scaling for one column. The general error estimates and the injectivity of the scaled moment system are analytical. No finite noise tolerance or material cost for the full 32-column experiment has been established.

