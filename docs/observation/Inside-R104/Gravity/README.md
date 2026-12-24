[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R104/Gravity/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Which gravity can share a clock with its matter?

[R104](../README.md) · [The homogeneous test](../Turn/README.md) · [Matter waves](../Waves/README.md) · [Algebra in Lean](../../../../papers/observation-2026-12-24/Inside-R104/Bridge.lean) · [Exact checks](../../../../papers/observation-2026-12-24/Inside-R104/Gravity/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R104/Gravity/results.txt)

**A conditional local classification.** In the class below, requiring local changes of time to preserve the constraints leaves the Einstein gravitational kinetic term, a constant coefficient, a shift of momenta and one equation for all matter currents. Neither a quadratic momentum ansatz nor a prescribed bracket between two time changes is required. There is a degenerate sector. A common light cone and even the choice of a spatial metric as a canonical variable require additional justification.

Think of initial data written on a sheet. Advancing a small patch and its neighbour in opposite orders may slide the coordinates on the sheet. If either advance destroys a constraint that every valid sheet must obey, the proposed dynamics fails. Checking a perfectly homogeneous universe cannot detect this failure.

## 1. Domain and precise test

Work locally in three spatial dimensions with a positive dynamical spatial metric $h_{ij}$, $s=\sqrt{\det h}$, real scalar fields $\phi^A$, and the usual canonical Poisson brackets. The physical signature of the evolution is initially open. Define

```math
P^{ij}=\pi^{ij}/s,\quad p_A=\pi_A/s,\quad u_i^A=\partial_i\phi^A,\quad
D_i/s=-2\nabla_aP^a{}_i+p_Au_i^A .
```

Repeated field indices are summed. Use compactly supported lapses or a closed slice. Assume the spatial momentum constraint above, and one scalar constraint with no further constraints on the allowed local data,

```math
H[N]=\int N s F(h,P,R,\phi,p,u)\,d^3x .
```

Here $R$ is spatial scalar curvature. Require smooth spatial covariance, at least three continuous derivatives after normalization, and a regular branch $F=0,\ F_R\ne0$. Dependence on the full symmetric $P$, its contractions with gradients, and nonlinear dependence on curvature are allowed. Derivatives of momenta, other curvature tensors, scalar Hessians, additional background structures, and nonlocal terms are excluded. The result is local on open products of variables. Constants agree on connected overlapping patches. Where zero gradients are used we assume such a neighbourhood is accessible.

By the implicit function theorem the sheet is $R=U(h,P,\phi,p,u)$. Locally,

```math
F=\lambda (U-R),\qquad \lambda=-\int_0^1 F_R(h,P,U+t(R-U),\phi,p,u)\,dt\ne0 .
```

Choose a time orientation. On a smooth constrained sheet the functional derivative of the multiplier contributes zero, even after integrating derivatives by parts, since the constraint vanishes throughout the sheet. The normal gauge directions are identical with lapses related by the factor $\lambda$. This statement concerns constrained flows. It gives no off-shell identity for the unnormalized bracket and no equivalence of quantum orderings. A separately specified physical proper-time calibration must transform too.

Use the normalized constraint $C[N]=\int Ns(U-R)$. Our **local consistency test** requires the coefficient of $N\partial M-M\partial N$ in $`\{C[N],C[M]\}`$ to vanish at every spatial jet satisfying $R=U$, $\partial R=\partial U$, and $D=0$. A jet is the list of values and derivatives at a point. This is an explicit local requirement. We do not infer completeness of the space of solutions from homogeneous data or global existence of solutions from a jet. On any actual constrained sheet the coefficient must vanish if the bracket is zero for all test lapses. Integrate one derivative by parts and vary the value and gradient of the other lapse independently.

## 2. Necessity

Use a normal orthonormal frame at the point. This simplifies the algebra without imposing a flat spatial geometry. Define the symmetric matrix $L$ by $\delta_P U=\mathrm{tr}(L\delta P)$ and put $`A=L-I\mathrm{tr}\,L`$. The derivative terms in the metric variation of $-\int Ns R$ are $-s(\nabla^a\nabla^b-h^{ab}\Delta)N$. The scalar variation contributes $-\partial_i(Ns U_{u_i^A})$. Terms without derivatives of the lapse or of its product with a coefficient cancel under antisymmetry. Integration by parts gives

```math
\{C[N],C[M]\}=\int s (N\partial_i M-M\partial_i N)J^i,\qquad
J^i=-\nabla_a A^{ai}+\sum_A U_{p_A}U_{u_i^A}.
```

In particular the term in two first derivatives of the lapses cancels by symmetry of $A$. Spatial covariance gives the other two brackets with spatial generators. All comparisons below use $J=0$ on the specified jets alone.

**Freedom of the jets.** At fixed $P,\phi,p,u$ take arbitrary $\nabla p$ and symmetric scalar Hessians. Choose $\nabla P$ with the prescribed divergence $p_A u_i^A/2$, leaving its kernel free. The scalar constraint and its gradient cost none of these variations. For example choose $h=e^{2\omega}I$ with $\omega=d\omega=0$ at the point. Then $R=-4\Delta\omega$ and $\partial_iR=-4\partial_i\Delta\omega$ there, using ordinary coordinate derivatives. Quadratic and cubic coefficients supply the required four numbers independently. Momenta are specified in undensitized variables. This realizes the finite jets in the test.

**Removing the matter derivatives.** The coefficients of arbitrary $\nabla p$ give $A_p=0$. For each field $T_{aik}=\partial A^{ai}/\partial u_k$ is symmetric in $a,i$. Contraction with every symmetric Hessian in $a,k$ forces antisymmetry in those two slots. Three swaps of each kind return the same entry with opposite sign, so $T=0$. Thus $A$ depends only on the metric, $P$ and $\phi$.

**Determining the metric response.** Write $X_a=\nabla_a P$ and $`D_0(X)_i=\sum_a(X_a)_{ai}`$. The linear map $`X\mapsto\sum_a(d_P A[X_a])_{ai}`$ vanishes on $\ker D_0$ by subtracting two admissible jets. The map $D_0$ is onto, as seen by using only $`(X_i)_{ii}`$. Hence there is a matrix $Q$ such that, for every symmetric $Y$,

$$
d_P A[Y]=YQ .
$$

This follows row by row by varying a single $X_a$ in the factored linear identity. The output is symmetric. Testing $Y=I$ makes $Q$ symmetric. Testing diagonal projectors and symmetric off-diagonal pairs makes it diagonal with equal entries. Write $Q=2bI$. The six independent coordinates of $P$ now obey $\partial_j A_i=2b\delta_{ij}$. Equality of mixed derivatives with $i=j\ne k$ forces every $\partial_k b=0$. By spatial covariance the integration constant is an isotropic tensor. Therefore

```math
A=2b(\phi)P+k(\phi)I,\quad
U=b(\phi)T(P)-\tfrac12 k(\phi)\mathrm{tr}\,P+M_0(h,\phi,p,u),
\quad T(P)=\mathrm{tr}(P^2)-\tfrac12(\mathrm{tr}\,P)^2 .
```

The second formula follows from $L=A-I\mathrm{tr}(A)/2$. In invariant notation use $`P^i{}_j`$ in traces and $h^{-1}$ for the isotropic contravariant tensor. There is no background tensor.

**The remaining scalar equation.** Insert this form in $J=0$ while fixing $D=0$. The only surviving term involving undifferentiated $P$ is $-2P^{ai}\partial_a b$. Vary $P$, adjusting $R$, and use the open set of field gradients. Hence $b$ is constant in the fields as well. We have

```math
\sum_A (M_0)_{p_A}(M_0)_{u_i^A}
=\sum_A (b p_A+k_{,A})u_i^A
```

in a normal frame. In any coordinates raise the spatial index on the right. At $b=0$ there is no quadratic metric kinetic term. The equations just obtained still apply. This degenerate sector does not describe propagating Einstein gravity. For $b\ne0$, set $a=k/(2b)$ and translate

```math
P'=P+a I,\qquad p'_A=p_A+2a_{,A}.
```

This is canonical since the changes of the momentum densities are the variational derivatives of $2\int s a(\phi)$. Their contributions to $D$ cancel. The identity $`T(P+aI)=T(P)-a\mathrm{tr}\,P-3a^2/2`$ gives $M=M_0(h,\phi,p'-2da,u)+3ba^2/2$. Suppress primes from now on.

## 3. Sufficiency and what was fixed

For $b\ne0$ the full answer on this branch is

$$
\boxed{C/s=bT(P)-R+M(h,\phi,p,u),\qquad
\sum_A M_{p_A}M_{u_i^A}=b h^{ij}\sum_A p_Au_j^A .}
$$

Here $C$ without a lapse denotes its density. Substitution gives $J^i=b h^{ij}D_j/s$ **even off the constraint surface**. Thus the normalized representative has the usual spatial deformation bracket up to a constant $b$. This stronger identity is an output. A real common propagating speed picks $b>0$, with speed $\sqrt b$ in normalized lapse units. For example a transverse traceless linear perturbation of the flat vacuum has $\dot h^{TT}=2bP^{TT}$ and $\dot P^{TT}=\Delta h^{TT}/2$. For any $b>0$ the metric part is the canonical Einstein combination up to normalization of the constraint and the gravitational coupling. A constant in $M$ is unrestricted.

For a single scalar $M=(p^2+b|u|^2)/2+V(\phi)$ passes for **every** smooth potential. Even $M=\sqrt{(1+p^2)(1+b|u|^2)}-1$ passes. Its small waves on a homogeneous momentum background have squared speed $b/(1+p^2)$. The bracket alone allows several signal cones. [Waves](../Waves/README.md) asks what one additional demand on propagation does. [Turn](../Turn/README.md) uses a weaker sign test.

## 4. Relation to prior work

Reconstructing gravity from compatibility has a long history. Compare [Hojman, Kuchař and Teitelboim](https://doi.org/10.1016/0003-4916(76)90112-3) on hypersurface deformations, [Gomes and Shyam](https://arxiv.org/abs/1608.08236) on rigidity for quadratic metric momenta without a prescribed algebra, and [Cuttell and Sakellariadou](https://arxiv.org/abs/1812.07530) on all-order scalar–tensor deformations. The latter also discuss bouncing cosmologies. To compare branches, specify the scalar derivative terms, regularity, matter law and which lapse defines the reported clock. [Mukohyama and Noui](https://arxiv.org/abs/1905.02000) explore relaxing spacetime symmetries. No priority or universal impossibility claim is made.

The role here is to check a proposed observer model against an explicit constraint class. We used the proposed three operational directions as motivation. We **assumed** a canonical continuum metric, the curvature restriction, the scalar field content and the local jet test. No counting argument for finite records has yet produced those premises. The calculation does not impose a globally Euclidean distance or select a unique physical theory.

## Appendix · Local realization of the data used in section 2

One can replace the formal test by vanishing of the normalized bracket on **all sufficiently small local constrained sheets**, with test lapses supported inside them. Here is a local existence argument for smooth $U$. It does not require a global extension, prescribed exterior data, or a theorem on time evolution.

Prescribe $\phi,p$ by Taylor polynomials in physical coordinates $x$ with the required values, first derivatives and scalar Hessians. At the origin prescribe $`P^i{}_j=S_0`$ and $`\partial_a P^i{}_j=(X_a)^i{}_j`$ with symmetric matrices in the Euclidean frame and $D_0 X=p_A(0)u^A(0)/2$. On a small ball put $x=\epsilon\xi$ for $\xi$ in the unit ball. Keep tensor components in the $x$ frame. Use $h=e^{2\epsilon^2 f(\xi)}I$ and the symmetric mixed matrix

```math
S=P^i{}_j=S_0+\epsilon\,[X_a\xi_a+(1-j_1)Lw],
\qquad
(Lw)_{ij}=\partial_iw_j+\partial_jw_i-\delta_{ij}\mathrm{div}\,w .
```

Here $j_1$ takes the affine Taylor polynomial at $\xi=0$, and the displayed differential operators on $w,f$ act in $\xi$. Set $u$ equal to the *physical* derivative of the scalar polynomials evaluated at $\epsilon\xi$. Express the contravariant $P$ in $U$ via $S h^{-1}$. With $A_D$ the zero-boundary inverse of the ordinary unit-ball Laplacian, solve

```math
\begin{aligned}
 f&=(1-j_1)A_D[-e^{2\epsilon^2 f}U/4-\epsilon^2|\nabla f|^2/2],\\
 w&=A_D[p_A u^A/2-D_0 X-\epsilon(3S-\mathrm{tr}(S)I)\nabla f].
\end{aligned}
```

Indeed $R=e^{-2\epsilon^2 f}(-4\Delta f-2\epsilon^2|\nabla f|^2)$, and subtracting an affine function leaves the Laplacian unchanged. The divergence of $Lw$ is $\Delta w$. The right side sourcing $\Delta w$ vanishes at the centre since $df(0)=0$ and the prescribed divergence agrees there. Consequently the affine subtraction from $Lw$ contributes no divergence. The correction to ordinary physical divergence of $S$ from the conformal connection is $\epsilon(3S-\mathrm{tr}(S)I)\nabla f$. These are precisely the two constraints. The subtractions preserve the prescribed values and first derivatives, including the normal frame at the origin.

For $0<\alpha<1$ take $f,w$ in $C^{2,\alpha}$ on the closed unit ball. The Taylor projections are bounded on the spaces where they are used. The sources are continuously differentiable functions of these unknowns into $C^{0,\alpha}$ in a neighbourhood of the central data. The bounded inverse $A_D:C^{0,\alpha}\to C^{2,\alpha}$ is the standard Dirichlet estimate and existence result, for example [Guth, theorem 4](https://math.mit.edu/~lguth/Math156/schauderbellswhistles.pdf#page=3). At $\epsilon=0$ the right sides are independent of both unknowns. The derivative of the fixed-point residual in $(f,w)$ is therefore the identity at the unique zero there. The Banach implicit function theorem produces small positive $\epsilon$ solutions. Interior regularity improves by iteration because the sources contain at most first derivatives. Thus the jet variations used for $J$ are available on actual local initial data. This argument is analytic work in the draft. It has not been formalized in Lean.
