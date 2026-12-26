# Does focusing carry an independent record?

**Daniel John Murray · The Bounded Observer · R226 · Analytical draft for review**

[Guide](README.md) · [Reproducible checks](gravity.py)

Two nearby beams see the same material loading to first order. Could their change of direction or launch time still be read from how differently they focus? If so, the focusing supplies a local distinction absent from the material record. The actual question is about **area focusing at the vertex**. Shape changes farther along the beam can carry independent information even in empty Einstein spacetime.

Here is a conditional answer in four spacetime dimensions. Give three readers with linearly independent four-velocities their own clocks and angular scans. If none can make a first-order distinction of this kind, the Ricci tensor is proportional to the matter tensor at that event, up to a metric term. Let readers also compare directions across neighbouring instants of **their own** histories. Five suitably placed families suffice to make the coupling constant on connected active matter. Four can fail, even in free fall with smooth conserved positive dust. With stress conservation the contracted Bianchi identity then gives the Einstein equation with a cosmological constant.

No entropy formula, area temperature, metric action, rule that stress depends only on curvature, or right to vary every matter preparation is needed. The new physical input is a strong restriction on which changes the two instruments can distinguish. It can be tested without first guessing the coupling. Bounded memory alone does not establish it.

## 1 · Which records?

Assume a smooth time-oriented metric $g$ of signature $(-+++)$, with physical scale already selected, its Levi-Civita connection, and a smooth independently identified symmetric total stress tensor $T$. Curvature signs are fixed by the optical equation below. Let a reader have unit future velocity $u$. For each future null direction take the unique tangent $k$ with $-g(u,k)=1$. Define

```math
 S_u=T_{ab}k^ak^b,\qquad F_u=\mathrm{Ric}_{ab}k^ak^b .
```

* A material interpretation of $S_u$ uses streams with proper number densities $n_i$, four-velocities $w_i$ and masses $m_i$. Their crossings per null sheet element are weighted by $n_i(-w_i\cdot k)$. Weight each crossing again by $m_i(-w_i\cdot k)$. The sum is precisely $S_u$ for $`T=\sum_i m_i n_i\, w_i^\flat\otimes w_i^\flat`$. Interactions, fields and apparatus stores must be included if they contribute to the total. Replacing the total by the energy of just the luminous particles changes the question.
* For $F_u$ use a vertex pencil of null geodesics affinely parameterized by $\ell$ with this initial $k$. In a parallel screen basis its Jacobi matrix obeys $D''=-\mathcal A D$, $D(0)=0$, $D'(0)=I_2$, $`\mathrm{tr}\,\mathcal A(0)=F_u`$. The optical tidal matrix is the screen restriction of geodesic deviation. The trace is the Ricci contraction because the remaining terms in a null-frame metric contraction contain a repeated null tangent in an antisymmetric curvature pair. For the geometric formalism see [the Jacobi map and the exponential map](https://arxiv.org/abs/1211.5114). Thus $F_u$ can be read from
$$
 F_u=\lim_{\ell\downarrow0}\frac{6}{\ell^2}
           \left(1-\frac{\det D(\ell)}{\ell^2}\right).
$$
Section 6 gives the finite-length error. Uncalibrated affine range, refractive matter, unknown magnification or a drifting scale can spoil this reading. The inference uses a physical optics model.

The two probes use the same event, null direction, scale and normalization. No equality between their readings has been assumed. In particular the definition of $T$ must not come from the measured curvature.

## 2 · One first-order comparison

Take the reader's parameters to be two local sky coordinates and, when specified, its proper time along a trajectory. Smooth choices of spatial frame suffice. Suppose the instruments have regular binary response probabilities $s=a(S_u)$ and $f=b(F_u)$ strictly between zero and one. The calibrations may be different and unknown, with nonzero derivatives, stable over the comparison. They may differ from reader to reader. The rule is

$$
 \boxed{ ds(\xi)=0\quad\Longrightarrow\quad df(\xi)=0
         \quad\text{for each infinitesimal choice }\xi .} \tag{1}
$$

For two close settings the total variation distance between binary records is just the absolute probability change. Rule (1) says that a setting difference invisible to first order in the material bit cannot be read to first order from the optical bit. Equivalently $\ker dS_u\subseteq\ker dF_u$. In particular $dS_u\wedge dF_u=0$. At a stationary material reading the full implication has extra content.

A possible **source** of (1) is a shared local transfer. If a physical binary event has probability $r$ and both readouts are fixed stochastic channels of that event with $s=s_0+(s_1-s_0)r$, $f=f_0+(f_1-f_0)r$, $s_1\ne s_0$, the implication follows. More generally it holds if the second probability is a differentiable function of the first. A microscopic derivation would have to identify that restriction for the actual stress and area probes. Having only two finite-output instruments gives no such theorem. Even a single qubit with Bloch components $(x,0,z)$ in an open disk can supply the two probabilities $(1+x)/2,(1+z)/2$ in separate trials. They can distinguish independent changes.

### A random setting experiment

Hide a fair choice $Z=\pm1$ of two close settings $\theta\pm h\xi$ from the receiver. For any regular binary record $Y$ with success probability $p$ the mutual information in nats obeys

$$
 I(Z;Y)=\frac{h^2}{2}\frac{[dp(\xi)]^2}{p(1-p)}+o(h^2).
$$

Indeed subtract the mean of the two binary entropies from the entropy at the mean probability and use the second derivative $-1/[p(1-p)]$. Thus (1) is equivalent at each setting to the existence of a finite factor $C$ such that, in every direction, the leading optical information is bounded by $C$ times the leading material information. Necessity follows because two linear functionals with the stated kernel inclusion are proportional unless both are zero. No value of $C$ is specified, and this comparison can use separate runs.

A stronger sufficient condition can be tested when **both** records are available on the same run. Write them as $Y_S,Y_F$. If adding the optical record after the material one gains only $I(Z;Y_F\mid Y_S)=o(h^2)$, the chain rule gives the comparison with $C=1$. A fixed stochastic processing of the material bit gives exactly zero conditional gain. At a direction with $ds(\xi)=0$, a nonzero optical slope conversely forces conditional gain of at least
$h^2[df(\xi)]^2/[2f(1-f)]+o(h^2)$.
This last restriction is stronger than the field equation. Two independent noisy copies of the **same** underlying quantity can improve precision when combined. They need not have zero conditional gain. The theorem needs only the first-order kernel inclusion.

For an angularly nonconstant material sky the proof of local proportionality needs only the wedge equation. This is weaker than (1). For example it follows if no two independent small controls can vary the pair of probabilities over an open patch in their output plane, by the submersion theorem. Conversely, absence of independent first-order changes still permits a negative or zero slope. A single positive response calibration in a connected active region fixes the attractive sign.

## 3 · Three motions at one event

Use one reader's rest coordinates, a unit direction $n=(x,y,z)$ and $k=(1,n)$. Write $S=S_u$ and $F=F_u$. Both are polynomials of degree at most two on the unit sphere. Another reader $u'$ normalizes by $U=-g(u',k)>0$, so its records on the same projective sky are $S/U^2,F/U^2$. Aberration changes the coordinates on this sky but leaves the zero of a differential two-form unchanged.

For angular differentials put $`\alpha=S\,dF-F\,dS`$. Direct expansion gives

```math
 U^5\,d(S/U^2)\wedge d(F/U^2)
 = U\,dS\wedge dF-2\,dU\wedge\alpha . \tag{2}
```

Take three linearly independent four-velocities. The first has $U=1$, so $dS\wedge dF=0$. The other two have independent spatial velocity vectors in its frame. Their two $dU$ forms are independent on the sphere except where $n$ is in the plane of those vectors. Thus $\alpha=0$ off that great circle and by continuity everywhere. If $S$ is not identically zero, $F/S$ is constant on a nonempty open patch. Restricting quadratic polynomials to the connected analytic sphere extends the equality $F=\kappa S$ to the whole sky, including all zeros. No sign or analyticity of the spacetime fields is needed.

A symmetric tensor vanishing on all null squares is proportional to $g$. Compare $n$ and $-n$ to remove its time-space entries, then evaluate the spatial form on the sphere. It follows that

$$
 \mathrm{Ric}=\kappa(x)T+\phi(x)g. \tag{3}
$$

If $S\equiv0$, $T$ is a metric multiple. The full (1) gives constant $F$ on each reader's sky. If that constant were nonzero for the first reader, division by a nonconstant $U^2$ for the second would contradict constancy there. Thus $F\equiv0$ too. The same argument shows that at a point with $T$ not a metric multiple, **at most one** future unit velocity sees an angularly constant $S_u$. Call these points with nontrivial null stress active. On the open active set $\kappa$ is unique and smooth, by taking any local nonzero sky reading for the denominator.

**Two readers can agree and still be wrong.** Let their distinct unit timelike velocities be $u_0,u_1$ and use the pointwise tensors

```math
 T=u_0^\flat\otimes u_0^\flat+c\,u_1^\flat\otimes u_1^\flat,
 \qquad R=u_0^\flat\otimes u_0^\flat+d\,u_1^\flat\otimes u_1^\flat
```

for different $c,d>0$. In the first sky $S=1+cU^2$, $F=1+dU^2$ if $R$ is the Ricci tensor. In the second sky they are $U^{-2}+c,U^{-2}+d$. Both even preserve strict ordering, including ties. No $\kappa$ fits both tensors modulo the metric. This is a possible Ricci tensor at a point. For example at a point with zero conformal-factor gradient the metric $e^{2w}\eta$ has Ricci $-2w_{ab}-\eta_{ab}\Box_\eta w$, an invertible linear function of the Hessian there.

## 4 · Why compare along a reader's own history?

At an active event use a trajectory whose sky is nonconstant in $S_u$. Choose a direction and angular tangent $a$ with $`S_u\,\partial_a S_u\ne0`$. Such a direction exists by smoothness, moving slightly from a regular zero if needed. Along its history (3) gives

```math
 (dS_u\wedge dF_u)(\partial_\tau,a)
   =-S_u\,(\partial_a S_u)\,\partial_\tau\kappa . \tag{4}
```

Here $\partial_\tau$ is proper-time differentiation at any smoothly carried sky direction. The rotation or acceleration of the reader cancels in the determinant. A concrete control changes the launch time while steering by $-(\partial_\tau S_u)/(\partial_a S_u)$ along $a$, leaving the material reading unchanged to first order. Rule (1) requires the optical reading also to remain unchanged, so $u^b\nabla_b\kappa=0$. **One such adjustment per useful motion** suffices once (3) holds throughout the neighbourhood.

Four independent useful four-velocities force $d\kappa=0$. They can be chosen after inspecting the skies. For a fixed list, take five smooth timelike reader fields with any four independent at each point. At most one is angularly constant on the active set, so this list always suffices. These are families of histories covering the region. Five isolated trajectories do not cover spacetime.

Suppose the active set is nonempty and connected in a connected region and the timing tests hold there. Then $\kappa$ is a single constant and (3) holds also on inactive points since both tensors there are metric multiples. More generally the same conclusion holds if the active component constants agree. The function $\phi$ is smooth throughout, given by the trace of the difference divided by four. With $\nabla^aT_{ab}=0$, contraction of the geometric Bianchi identity now gives $d(\phi-R_{\rm sc}/2)=0$, where $R_{\rm sc}$ is scalar curvature. Thus

```math
 \boxed{G_{ab}+\Lambda g_{ab}=\kappa T_{ab},
 \quad G_{ab}=\mathrm{Ric}_{ab}-\tfrac12 R_{\rm sc} g_{ab}.} \tag{5}
```

Conversely (5) implies (1) in every such frame and history, for these calibrations. Neither $\kappa$ nor $\Lambda$ is predicted. A constant addition to material vacuum energy shifts the fitted cosmological term. If the active set is empty there is a cosmological equation and no measurement of $\kappa$.

### Four independent histories can miss a varying coupling

Use the spatially flat metric $ds^2=-dt^2+t^2(dx^2+dy^2+dz^2)$ on $t>0$ and conserved dust $T=e^{c x}t^{-3}dt^2$ with $c>1$. Indeed the comoving velocity $\partial_t$ is geodesic and the density times $t^3$ is constant along each such line. The only nonzero Ricci entries are $`\mathrm{Ric}_{ij}=2\delta_{ij}`$ in the spatial coordinates, from $\Gamma^t_{ij}=t\delta_{ij}$ and $\Gamma^i_{tj}=\delta^i_j/t$. Every null ray has

$$
 \frac{F}{S}=\kappa(t,x)=2t e^{-cx}.
$$

The comoving reader sees no angular change. Its signals are $e^{cx}t^{-3}$ and $2t^{-2}$, both strictly decreasing with time on its own worldline. It passes (1). Add three observers with constant **physical** velocities $(1/c,0,0),(1/c,b,0),(1/c,0,b)$ in the comoving tetrad, with $`0<b<\sqrt{1-1/c^2}`$. Their coordinate velocities are these divided by $t$. Each has $dx/dt=1/(ct)$, hence sees constant $\kappa$ along its own path. They pass all the time and sky tests too. The four velocities are independent yet (5) fails. A fifth moving reader with a different first component exposes the failure by (4). This is a smooth counterexample for unrestricted timelike readers, some accelerated. It is not asserted to solve a preselected gravitational field equation.

**Free fall does not close this gap.** Replace $t$ in the spatial scale factor by a smooth positive $a(t)$, set $H=\dot a/a$, and take $T=e^x a^{-3}dt^2$. Again the dust is conserved. The Ricci components $R_{tt}=-3(\dot H+H^2)$ and $R_{ij}=a^2(\dot H+3H^2)\delta_{ij}$ give $\kappa=-2\dot H a^3e^{-x}$. Use one comoving family and three freely falling families with conserved spatial covectors

$$
 (1,1,0),\qquad (1,-1,0),\qquad(1,0,1).
$$

These are independent in space. Each covector is $a^2d\mathbf x/d\tau$, constant by spatial translation symmetry. Unit normalization gives $dx/dt=1/(a\sqrt{a^2+2})=v(t)$ for all three. Choose the scale factor locally by

$$
 \dot a=Ha,\qquad \ddot H=(v(t)-3H)\dot H,\qquad
 (a,H,\dot H)(0)=(1,1,-1).
$$

This smooth ordinary differential system has a solution near zero. Along each moving family $d\log\kappa/dt=\ddot H/\dot H+3H-v(t)=0$. Along the comoving family both records decrease strictly near zero since $H>0$ and $\ddot H>0$. All four independent free-fall families pass (1), while $\partial_x\kappa=-\kappa\ne0$. For illustration, integration from the common initial coordinate $x=0$ to $t=0.2$ gives $\kappa=2$ on the three moving paths and about $2.21445$ on the comoving path. This establishes the failure of a guarantee based on independence of four families alone. It does not preclude using four selected after verifying that none has an isotropic material sky.

### Separated matter can reset the coupling

A finite-order zero of the material record cannot reset it. Write $`A=T-(\mathrm{tr}_gT)g/4`$ and $B=\mathrm{Ric}-R_{\rm sc}g/4$. Suppose at every point some component of $A$ has a nonzero derivative of some finite order, allowing order zero. Then the active set is dense, but it need not be connected. In a chart where a chosen partial derivative $\partial^I A_{ij}$ stays nonzero, the ratio $\partial^I B_{ij}/\partial^I A_{ij}$ is smooth and equals the local constant on every active component, by differentiating $B=\kappa A$ within that component. These local ratios agree by density. Their differentials vanish by the same density argument, giving one constant on the connected region. In particular this works for a real analytic nontrivial $A$. A genuine open vacuum gap does not satisfy the derivative hypothesis.

Take the wave metric $`ds^2=-2du\,dv+dx^2+dy^2-A(u)(x^2+y^2)du^2`$. The covector $du$ is parallel and $`\mathrm{Ric}=2A\,du^2`$ by the transverse Laplacian of the $du^2$ coefficient. Choose smooth positive bumps $\rho_1,\rho_2$ on two disjoint closed-support intervals with an open gap. Put
$$
 T=(\rho_1+\rho_2)du^2,\qquad 2A=\kappa_1\rho_1+\kappa_2\rho_2 .
$$
The stress is conserved since its coefficient is independent of $v$. Every local test passes for every reader, including at the edges of the pulses. Different positive $\kappa_i$ are possible. The histories are local tests of first derivatives, not arbitrary comparisons across the full path. A comparison of equally normalized, equal nonzero stress readings between the pulses would test whether the two constants agree. A connected chain of such comparisons with common calibration would suffice more generally.

## 5 · A finite angular certificate with an error bound

The all-sky argument has a finite version for $3+1$ dimensions. It tests local **first-order directions** at ten rays per reader. It does not certify an open region from ten events. The angular derivatives can be taken in a common sky chart using the known change of frame. For calibrated quadratics nine values per sky already allow interpolation. The derivative version avoids knowing the detailed response curves when only the exact zero test is needed.

Take the first frame at rest, the other two boosted along $x,y$ with speed $3/5$. At $k=(1,x,y,z)$ use tangent displacements $a=(0,z,0,-x)$ and $b=(0,0,z,-y)$. Write $S_a=dS(a)$ and similarly for the other derivatives. The three minors at a node are

$$
 m_1=S F_a-F S_a,\qquad
 m_2=S F_b-F S_b,\qquad
 m_3=S_a F_b-S_b F_a .
$$

For an observer with normalization $U$ put $\Delta_U=(dS_u\wedge dF_u)(a,b)$. By (2),

$$
 U^5\Delta_U=U m_3+2U_bm_1-2U_a m_2 .
$$

The rest frame gives $m_3$. The other normalizations are $(5-3x)/4$ and $(5-3y)/4$. They give the other two minors separately provided $z\ne0$. More generally rotate the chart so any two independent boost vectors span the $xy$ plane. The two-by-two extraction is then invertible at the same nodes. Unknown regular readout slopes multiply each determinant by a nonzero number, preserving its zero but changing its magnitude.

Use the following directions $(x,y,z)=(i,j,k)/r$ with integer rows $(i,j,k,r)$:

```math
 \begin{array}{rrrr}
 2&3&-6&7\\ 3&-2&6&7\\ 0&-3&-4&5\\ -2&1&-2&3\\
 0&-3&4&5\\ 1&2&2&3\\ -1&2&-2&3\\ 2&3&6&7\\
 -6&-2&3&7\\ 3&0&-4&5
 \end{array}
```

Use the Euclidean component Frobenius norm in the specified rest tetrad for **conditioning only**. Write $s_0,f_0$ for the orthogonal projections of the two symmetric component matrices $T,\mathrm{Ric}$ off the line spanned by $g=\mathrm{diag}(-1,1,1,1)$. This is the nine-dimensional space $V=g^\perp$. Let $m$ collect the thirty measured minors. For $s_0\ne0$ we claim

```math
 \boxed{\ \min_\kappa\|f_0-\kappa s_0\|
         \le \frac{6\sqrt3\,\|m\|_2}{\|s_0\|}.\ } \tag{6}
```

This gives a stable conclusion from calibrated derivatives. It also proves the finite zero test, except when $s_0=0$. The wedge vanishes trivially in that case. Use the full rule (1). In fact the ten sets of rest-frame angular derivatives of $F$ then vanish, so $F$ is constant on the entire rest sky by the same finite test applied with the auxiliary polynomial $S=1$. Vanishing boosted derivatives give zero for that constant.

### Exact certificate and proof

Use the exterior-square norm with orthonormal pairs of basis vectors having norm one. At each node put

$$
 L_0=kk^T,\qquad L_1=ak^T+ka^T,\qquad L_2=bk^T+kb^T.
$$

These are in $V$. Their three pairwise wedges are rows of a $30$ by $36$ linear measurement map $\mathcal M$ on $\Lambda^2 V$ with $m=\mathcal M(s_0\wedge f_0)$. The row Gram matrix has rational entries since

$$
 \langle A\wedge B,C\wedge D\rangle
 =\langle A,C\rangle\langle B,D\rangle-\langle A,D\rangle\langle B,C\rangle.
$$

[Exact rational elimination](gravity.py) gives strictly positive pivots for $\mathcal M\mathcal M^T-I_{30}/36$. It also verifies positive definiteness of the Gram matrix of the first nine $L_0$'s. Thus the rows have rank thirty and the least nonzero singular value exceeds $1/6$. No floating-point rank decision is used.

There are six unobservable directions in the linearized **exterior space**. Why do they not hide a real pair of tensors? Write $E_{ai}=(e_ae_i^T+e_i e_a^T)/2$, with indices $0,\ldots,3$ and $\epsilon_a=g_{aa}$. Put

```math
 P_{ij}=\sum_a \epsilon_a E_{ai}\wedge E_{aj},\qquad i<j .
```

Contraction with $g$ vanishes, so these lie in $\Lambda^2 V$. They are pairwise orthogonal with squared norms $3/2$. Indeed each pair has two terms of squared norm $1/2$ and two of squared norm $1/4$ in distinct orthogonal coordinate wedges. To check invisibility, evaluate the one-form corresponding to $m_1,m_2$ on a variable null $k$. For $P_{ij}$ it is

```math
 \sum_a\epsilon_a k_a^2(k_i\,dk_j-k_j\,dk_i)=0 .
```

Its exterior derivative on the cone is zero as well and gives twice the third minor. Hence the six directions span the entire kernel. In particular no number of additional rays will recover those six entries of an arbitrary exterior vector. Ten is minimal for obtaining this **linear rank** with three rows per node. It need not be the minimum when using nonlinear constraints on actual pairs.

For coefficients $\beta_{ij}$ put $`P(\beta)=\sum_{i<j}\beta_{ij}P_{ij}`$ and extend $\beta$ to an antisymmetric matrix. For any Frobenius-orthonormal symmetric matrices $X,Y\in V$,

```math
 |\langle X\wedge Y,P(\beta)\rangle|
 =\left|\sum_{aij}\epsilon_a X_{ai}\beta_{ij}Y_{aj}\right|
 \le\|\beta\|_{\rm op}
 \le\left(\sum_{i<j}\beta_{ij}^2\right)^{1/2}.
```

The last inequality follows since nonzero singular values of a real skew matrix occur in equal pairs. Consequently a unit decomposable wedge projects into the kernel with norm at most $\sqrt{2/3}$. Its orthogonal component has norm at least $1/\sqrt3$. Every nonzero wedge of two vectors can be normalized to $X\wedge Y$ by orthogonalization. Therefore
$`\|m\|_2\ge\|s_0\wedge f_0\|/(6\sqrt3)`$.
Divide by $`\|s_0\|`$ to obtain (6).

If each of the thirty recovered minors has error at most $\eta$, use $`\|m_{\rm obs}\|_2+\sqrt{30}\eta`$ in the numerator in place of $`\|m\|_2`$ and a positive lower bound on $`\|s_0\|`$ in the denominator. Small null stress makes the inverse problem poorly conditioned. For the time comparison (4), once exact proportionality on a neighbourhood is supplied, a measured upper bound on the magnitude of the mixed determinant bounds $|u^b\nabla_b\kappa|$ after division by $|S_u\partial_a S_u|$. A pointwise bound (6) alone gives no bound on derivatives of the residual.

## 6 · A finite-length warning

A detector sees a finite beam. Put $`M=\sup\|\mathcal A(s)\|`$, $`L=\sup\|\mathcal A'(s)\|`$ over $0\le s\le\ell$. Suppose $\delta=M\ell^2/6<1$ and use signed area in the initial orientation. Integrating the optical equation twice gives

```math
 D(s)=sI-\int_0^s(s-r)\mathcal A(r)D(r)\,dr .
```

Taking the supremum of $`\|D(s)/s\|`$ gives at most $1/(1-\delta)$, then $`\|D(s)-sI\|\le Ms^3/[6(1-\delta)]`$. In the trace estimator $6(2-\mathrm{tr}(D(\ell)/\ell))/\ell^2$, replacing $\mathcal A(r)$ by its central value in the linear term costs at most $L\ell$ using $`|\mathrm{tr}\,X|\le2\|X\|`$. The remainder from $D(r)-rI$ costs at most $M^2\ell^2/[10(1-\delta)]$. Write $D(\ell)/\ell=I+B$. The remaining area term is $\det B$, bounded by $\delta^2/(1-\delta)^2$. Hence

$$
 \left|\frac{6}{\ell^2}\left(1-\frac{\det D(\ell)}{\ell^2}\right)-F_u\right|
 \le L\ell+\frac{M^2\ell^2}{10(1-\delta)}
       +\frac{6\delta^2}{\ell^2(1-\delta)^2}. \tag{7}
$$

For this range there is no caustic. Indeed, if a nonzero vector $v$ had $D(s)v=0$ for some $s\le\ell$, integration by parts for the Jacobi field $Y=Dv$ with zero endpoints would imply $\int |Y'|^2\le M\int|Y|^2$. The interval Poincaré inequality gives $M s^2\ge\pi^2$, contradicting $M\ell^2<6$. An absolute error $\nu$ in normalized area adds $6\nu/\ell^2$. Shrinking the apparatus indefinitely at fixed resolution eventually hurts. To use (7) for the angular test one can interpolate the nine calibrated values and propagate that finite matrix error. No derivative bound follows from independent pointwise errors without the sky model or additional regularity.

A constant screen tide $\mathcal A=\mathrm{diag}(a,-a)$, $a>0$, has zero Ricci trace. Its normalized area is $`\sin w\,\sinh w/w^2`$ with $`w=\sqrt a\,\ell`$. The finite area estimator nevertheless reads $a^2\ell^2/15+O(a^4\ell^6)$. Thus even a vacuum tidal field can fool an uncorrected finite test. The shear is independent information. The criterion concerns the limiting local area coefficient, not the full image, all curvature, or a prohibition on gravitational radiation.

### A finite rejection test

If the two sky readings are calibrated in tensor units, keep nine nodes from section 5 by omitting the third row, $(0,-3,-4,5)$. The script also checks by exact positive pivots that the least singular value of this scalar evaluation matrix exceeds $1/6$. With errors at most $e_S,e_F$ per direction, the reconstructed matrices $\widehat s,\widehat f$ then have Frobenius errors bounded by $\delta_S=18e_S$, $\delta_F=18e_F$, since each nine-vector error is at most three times the per-direction error. Use (7) and the detector error when budgeting $e_F$.

Necessary for any proportionality is

```math
 \sqrt{\|\widehat s\|^2\|\widehat f\|^2-\langle\widehat s,\widehat f\rangle^2}
 \ \le\
 \delta_S\|\widehat f\|+\delta_F\|\widehat s\|+\delta_S\delta_F.
```

Indeed the left side is the norm of the estimated wedge, and the true wedge is zero. Exceeding this budget rejects (3) at the event given the stated calibration and optical bounds. Passing does not certify (5). This version uses a single calibrated frame, whereas the three-reader proof uses qualitative first-order distinctions that survive unknown regular changes of readout.

## 7 · How this differs from earlier routes

[Jacobson's local horizon derivation](https://arxiv.org/abs/gr-qc/9504004) supplies a heat and entropy balance. [His entanglement equilibrium proposal](https://arxiv.org/abs/1505.04753) uses a fixed-volume extremum. Here the final passage from null contractions to (5) is familiar. The conditional step under test is the comparison of distinguishable changes in two measured sky records. No heat interpretation or comparison of neighbouring vacuum states is used.

The programme's earlier *BALANCE* test restricted a response function across independently variable discrete stress rows. *JointLaw* imposed a local metric and electromagnetic derivative class and reciprocity tests. R104–120 investigated physical choices of volume, clock, preparation and directional loading, including inverse ambiguities in homogeneous systems. R174–176 investigated the consistency of canonical gravitational dynamics. The present test scans null directions and proper time within one solution, with the physical requirement of access to the total matter stress and the vertex area record. A previously hidden component of the stress, an unstable calibration or a nonmetric force on the pencil can all invalidate the interpretation.

No existence theorem for the measuring apparatus, numerical value for a coupling, or argument that finite observers must obey (1) is supplied. What has been isolated is an operational condition strong enough to select the local response and an explicit way for that selection to fail globally. The calculations in [gravity.py](gravity.py) are algebraic checks and synthetic cases. They are not observations of gravity in nature.
