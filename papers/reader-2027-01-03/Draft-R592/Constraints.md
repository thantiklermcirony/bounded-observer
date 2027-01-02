# Holding the initial geometry fixed while changing the pressures

**R592 · A finite directional test and an exact nonlinear preparation**

[Two probes](../Draft-R591/Response.md) · [Scalar profiles](../Draft-R591/Probe.md) · [Curvature classification](../Draft-R590/Source.md) · [Checks](constraints.py) · [Replay](constraints.txt)

Can the initial shape and motion of a universe be held fixed while a local wave is added? **Yes on a specific open class of nonvacuum data.** The energy and momentum for the wave must come from somewhere. Four ordinary scalar fields with independent spacetime gradients can supply exactly the difference, point by point. The fields remain dynamical throughout. In a closed example, the same initial radius, expansion, density and momentum allow either sign of the initial acceleration.

There are two logically separate results.

* **Necessity within a class.** For an unknown local gravitational response, six independent changes of spatial stress on each of ten spacelike slices through one event, repeated about the resulting solutions, select the nonzero Einstein form. This test uses changes of curvature at the event alone. It trades the high derivative preparations in R591 for stronger control of the initial state.
* **Consistency of the preparations.** Nonlinear Einstein gravity with massive scalar fields realizes this test and, with two spare fields, both nested R591 preparations. A second compact example admits both R591 probes starting from vacuum with no companion fields. Another vacuum obstructs the global preparation. Realizability in a known model does not establish that every candidate law permits the test or that nature provides the controls.

## 1. Conditional theorem for an unknown law

Adopt the first hypothesis of [R591](../Draft-R591/Response.md). Use four smooth spacetime dimensions with signature $(+---)$, Levi-Civita curvature, conserved total stress and a common twice continuously differentiable, frame-equivariant algebraic response on a neighbourhood of the tested curvatures,

```math
 T^\circ=\Phi_g(R),\qquad T^\circ=T-\tfrac14(\mathrm{tr}_g T)g .
```

No extra variable occurs in this relation. No field equation for the metric is specified beyond that. Work in orthonormal frames, using the same choice of normal and spatial axes for comparisons on a given slice.

**Preparation condition.** At each event being tested, for an open patch of future unit timelike normals $n$, take a spacelike slice with that normal. About the given solution there are differentiable curves of actual solutions that to first order

1. preserve the induced positive metric $h$ through its second spatial derivatives and the second fundamental form $K$ through its first spatial derivatives at the event,
2. preserve $\rho=T(n,n)$ and $J_i=T(n,e_i)$ there,
3. give variations spanning all six entries of $S_{ij}=T(e_i,e_j)$ there.

The curves can differ between slices. Require that at the comparison event on every sufficiently small member of these families the same test is available once more. All quantities include any compensating matter. One cannot replace total stress by the stress of a subsystem.

**Conclusion.** On each connected spacetime region satisfying this condition,

```math
 T^\circ=k\,\mathrm{Ric}^{\circ},\qquad G+\Lambda g=k^{-1}T,\qquad k\ne0 ,
```

with constant $k,\Lambda$. Their values and the sign of $k$ are undetermined.

**Proof.** Write $d=n^\flat$ and $L=d\Phi_R$. By Gauss and Codazzi, condition 1 fixes six purely spatial and eight single-normal curvature components. The latter are a spatial tensor antisymmetric in two indices with vanishing cyclic sum, hence have dimension $3\cdot3-1$. Only the six entries $\delta R(n,e_i,n,e_j)$ can change. Their space is exactly

```math
 \mathcal E_d=\{B(d,H): H=H^\top\},\qquad
 B(d,H)_{ijkl}=d_i d_k H_{jl}-d_j d_k H_{il}-d_i d_l H_{jk}+d_j d_l H_{ik}.
```

Trace removal is injective on the six-dimensional space of symmetric tensors annihilating $n$, since no nonzero multiple of $g$ annihilates $n$. Conditions 2 and 3 therefore give six independent outputs of $L$ on $\mathcal E_d$. The measured curvature variations span that entire input space. Every output there maps $n$ to a multiple of $d$. Consequently

```math
 \mathcal C(L)(d,H)=d\wedge [L(B(d,H))\,g^{-1}d]=0 .
```

This is homogeneous quartic in $d$. Scaling the patch gives an open cone, so the polynomial vanishes identically. This deduction used only variations along solutions.

Now write $F(R)=\mathcal C(d\Phi_R)$ with the output interpreted as polynomial coefficients. Repetition of the test gives $F=0$ along each first family, so $dF_R$ kills its curvature variations, hence all of $\mathcal E_d$ for every tested $d$. These spaces together span all twenty curvature components. Indeed a functional killing them vanishes on $B(d,H)$ for every $d$ by polynomial continuation. Taking $H=u\otimes u$ tests all sectional values, which determine an algebraic curvature by polarization. An independent finite rank check follows below. Thus

$$
 \mathcal C(d\Phi_R)=0,\qquad
 \mathcal C(d^2\Phi_R[X,\cdot])=0\quad\text{for every }X .
$$

This is precisely the input to [R591, section 5](../Draft-R591/Response.md). The [R590 calculation](../Draft-R590/Source.md) puts $L$ in the ten-dimensional family of trace-free double-dual contractions. Symmetry of the Hessian forces it to vanish by the rank-200 mixed derivative test. Differentiating equivariance along changes of frame then makes $L$ invariant, hence $`L=k\,\mathrm{Ric}^\circ`$ as a linear map. The invariant trace-free offset $\Phi(R)-L(R)$ is zero. The rank-six result excludes $k=0$. The vanishing Hessian makes $k$ constant along the tested region in parallel frames. Conservation and contracted Bianchi give $d\Lambda=0$ for $`\Lambda=(\mathrm{Scal}+\mathrm{tr}_g T/k)/4`$. This argument requires neither an open set of reachable curvature values nor the simultaneous variation of twenty coordinates.

### Ten normals suffice, and nine cannot supply this rank

In one orthonormal frame substitute the following covectors $d=(5,v)$ up to normalization, with $n=g^{-1}d/\sqrt{g^{-1}(d,d)}$.

```math
\begin{aligned}
v\in\{&(0,0,0),(1,1,-1),(-1,0,2),(0,1,2),(2,-1,1),\\
      &(1,-1,1),(-2,-1,-1),(1,1,0),(1,0,1),(0,1,1)\}.
\end{aligned}
```

Each covector is timelike. [The integer check](constraints.py) uses the three independent $0i$ components of the wedge for six inputs per normal. In the 180 coordinates of $L$, the cumulative ranks modulo 1009 are

$$
18,\ 36,\ 54,\ 72,\ 90,\ 108,\ 126,\ 144,\ 160,\ 170 .
$$

This is a real rank lower bound. The ten universal kernel vectors in R590 give the matching upper bound. The 60 input directions themselves have rank 20. Accordingly these choices suffice for both steps. Nine normals give at most $9\cdot18=162$ equations for this unrestricted linear test. This minimality is specific to the rank argument. It is not a lower bound on all experiments using additional structure. Full rank is a nonvanishing minor condition, so generic ten-tuples in any small open patch of normals work too. Actual derivatives and a repeated test are still required, even with a finite number of directions.

## 2. Four fields solve the initial constraints pointwise

Now specialize to the **known** Einstein system $G=\kappa T$ with $\kappa>0$, zero cosmological constant and finitely many real, minimally coupled fields satisfying $(\Box+m_A^2)F^A=0$ with positive masses. Use $K=\tfrac12\mathcal L_n h$ in Gaussian time. The required energy and momentum on the slice obey

```math
 2\kappa\rho_g=\mathrm{Scal}(h)+(\mathrm{tr}_h K)^2-|K|_h^2,\qquad
 \kappa J_g=\mathrm{div}_h K-d\,\mathrm{tr}_h K .
```

These are the Einstein constraints in our conventions. Compare [Choquet-Bruhat, Isenberg and Pollack, equations (4)–(5)](https://arxiv.org/pdf/gr-qc/0610045#page=3), with the opposite convention for $K$. Solving constraints with four reference fields has a precedent in [Giesel and Vetter](https://arxiv.org/abs/1610.07422). Here the use is a local preparation on a compact initial surface, without identifying any field with a global coordinate.

Choose four labelled fields. In local slice coordinates form the three-by-four matrix $E_i{}^A=\partial_i F^A$, the four-vector $P^A=n(F^A)$, $M=EE^\top$ and $V=\tfrac12\sum_A m_A^2(F^A)^2$. The positive internal dot product is a kinetic assumption of this matter model. Their contributions to stress are

```math
 \rho=\tfrac12(|P|^2+\mathrm{tr}_hM)+V,\quad J=EP,\quad
 S=M+(\rho-\mathrm{tr}_hM-2V)h .
```

Subtract the other fields' prescribed contributions from $\rho_g,J_g$ to obtain the targets $`\rho_*,J_*`$. Assume the four spacetime covectors $dF^A$ are linearly independent on the preparation patch. Equivalently, at the background solution $M>0$ and

```math
 D=2(\rho_*-V)-\mathrm{tr}_h M-J_*^\top M^{-1}J_*>0 .
```

Indeed $D$ is the squared length of the projection of $P$ onto the one-dimensional null space of $E$. Let $\nu$ be a smooth unit vector there, oriented to match the original projection. The exact solution is

```math
 P=E^\top M^{-1}J_*+\sqrt D\,\nu .
```

The two summands are orthogonal. This verifies both constraints directly. For perturbed data the orientation can be chosen by projecting the old $P$ onto the new null line and normalizing. No choice outside the patch is needed. The matrix of the four constraints with respect to the four velocities has rows $P^\top,E$ up to constant factors and is invertible. In particular, an adjoint constraint multiplier annihilating all compactly supported variations must vanish on this patch. A spacetime Killing field preserving all four labelled fields would also vanish there. Neither statement rules out isometries of the metric alone.

Take any smooth changes of $h,K,F$ or the remaining fields' initial data supported in a compact subset of the regular patch. For sufficiently small changes in the required spatial derivatives the strict inequalities persist on that compact set. The formula returns exactly the old data wherever the inputs are unchanged. This gives a smooth, localized nonlinear constraint solution without an elliptic correction elsewhere.

**Realizing section 1.** Hold $h,K$ fixed on the whole slice, leave other fields unchanged, and keep the values of $F$ at the event. For any prescribed symmetric $Q$ use

```math
 \delta E=\tfrac12 Q M^{-1} E,\qquad
 \delta M=Q,\qquad \delta S=Q-(\mathrm{tr}_h Q)h .
```

A linear function vanishing at the event times a bump realizes each gradient change. Recompute $P$ exactly. The final map has eigenvalues $1$ on traceless matrices and $-2$ on multiples of $h$, so all six pressures and shears are available. Independence of the covectors is an open spacetime condition, valid also on nearby tilted slices. Small bump deformations of a compact spacelike Cauchy surface realize an open patch of normals through the event. The solution theory below justifies repetition on every sufficiently small perturbed development.

This last construction would work for an **unknown** dynamics if fixing the initial geometry and total $\rho,J$ permitted all these redistributions and differentiable developments, without further restrictions. Such freedom is substantial. A candidate with extra constraints involving the spatial stresses may fail it. The conditional theorem did not assume the Einstein formulas for $\rho_g,J_g$.

## 3. The two R591 probes are actual coupled solutions

**Proposition.** Start with smooth constrained data on a compact boundaryless Cauchy surface, four regular fields on an open patch as above, and two additional massive scalar components initially zero. The R591 nested preparations hold locally in a spacetime neighbourhood of the patch, after shrinking around any chosen interior point. Initial differences can have support strictly inside the patch. For the R591 count take the unused field to vanish identically.

**Preparation.** Prescribe arbitrary smooth compactly supported data $(s f,s a)$ for the first spare scalar, including its normal derivative. Its energy and momentum are quadratic in $s$. Hold the geometry, the four field values and any other companions' initial data fixed. Recomputing $P$ by section 2 changes it smoothly and evenly by $O(s^2)$. The second spare field stays zero. About each resulting solution do the same with $(t q,t b)$ for the second field, treating the first as a companion. On the same slice both corrections can also be made together. The available amplitudes may depend on the profiles. No uniform amplitude across unbounded derivatives is needed.

**Evolution and dependence on parameters.** Choose a wave gauge relative to a smooth background connection. Take the same initial lapse and shift, for example one and zero. The spatial metric and $K$ give the initial spatial metric time derivative. The four zero gauge-source conditions determine the remaining time derivatives of the metric smoothly. In this gauge the metric and scalar components have the common wave principal part $g^{ab}\partial_a\partial_b$ and smooth lower-order terms. The scalar equations imply conservation. Contracted Bianchi then gives a homogeneous linear wave equation for the gauge constraint on the reduced solution. Its initial value vanishes by construction. The four normal Einstein constraints give vanishing initial normal derivative, since tangential derivatives of the gauge constraint already vanish. Uniqueness propagates the gauge. For the reduced Einstein-scalar system and the role of conservation see [Kurylev, Lassas and Uhlmann, sections 1 and 2.1.3](https://arxiv.org/pdf/1405.3384#page=11).

For clarity, one can obtain smooth parameter dependence without claiming differentiability of the evolution map on a fixed Sobolev space. First reduce the quasilinear waves to first-order symmetric hyperbolic form using field values and normal and spatial derivatives. Treat each small preparation parameter as an extra spatial coordinate on a compact circle, extending the initial family smoothly by cutting off its parameter inside the allowed interval. Use **zero** derivative matrices in the added directions. The time matrix is still positive and all spatial matrices symmetric. Smooth local existence on the enlarged product follows by the [symmetric hyperbolic Cauchy theorem of Kato](https://doi.org/10.1007/BF00280740), localized in finitely many charts with uniqueness on overlaps. For any specified finite order one can take initial Sobolev regularity above that order plus the embedding margin in the enlarged dimension. The equations recover time derivatives. Restriction to each parameter gives the desired solution by uniqueness. This argument applies also to the finite collection of controls in section 1.

Finite speed confines changes to the causal development influenced by the initial support in the comparison gauge. In particular, agreement holds in domains of dependence of unchanged data. This is a statement about different initial states, not the ability to produce an arbitrary state by a future intervention performed inside the same solution.

**Local germs and parity.** Strict independence persists on a short spacetime tube. Use nearby Cauchy surfaces through any event in it. A prescribed local linear Klein–Gordon solution gives data on a small piece of such a surface. Multiply by a smooth cutoff equal to one near the event. Domain of dependence reproduces its germ. Conversely the finite Taylor data of [R591 Probe](../Draft-R591/Probe.md) are realized directly by polynomials times cutoffs. If the probe must start on the original surface, evolve these linear data backwards on the background, shrinking the tube so the causal footprint stays in the regular patch.

The symmetry $s\mapsto -s$ reverses only the new scalar. Uniqueness makes the remaining fields and metric even. Its first derivative solves the prescribed Klein–Gordon equation because the unperturbed probe is zero. The parity and expansions persist in matched normal coordinates by smooth dependence of the orthonormal frame and exponential map on the metric. All compensating fields obey the ordinary homogeneous equations during evolution. They enter the companion response and carry no independent forcing in the comparison. The unused component stays zero by uniqueness, also after the first preparation. This verifies the neighbourhood and repetition clauses.

For just four original fields and the two spares, the numbers of responding companion fields in [R591, sections 2–3](../Draft-R591/Response.md) are $m=4,5$. The sufficient orders $8m+23$ are **55 and 63**. The first derivative stress budget is $m[\binom{n+4}{3}+\binom{n+3}{3}]$. These are mathematical statements about smooth initial data. Access by a finite measuring device remains a separate question.

## 4. A compact example with opposite accelerations

Take the round unit three-sphere, $K=0$, $\kappa=1$, all masses one. Write $\omega$ for the inclusion of the sphere in $\mathbb R^4$ and set

```math
 F=\omega,\qquad P=\sqrt{2}\,\omega .
```

Here $M=h$, $V=1/2$, $J=0$, $\rho=3$, $S=0$ and $\mathrm{Scal}(h)=6$. Both constraints hold, $D=2$ everywhere and the normal line is spanned by $\omega$. The inclusion is only an explicit field configuration. The construction does not posit an ambient Euclidean space for physical spacetime.

For probes with data $(s_i f_i,s_i a_i)$ define

```math
 L_0=\sum_i s_i^2(a_i^2+|df_i|_h^2+f_i^2),\qquad
 j=\sum_i s_i^2 a_i\,df_i .
```

The exact replacement velocity and total spatial stress difference are

```math
 \begin{aligned}
 P' &= \sqrt{2-L_0-|j|_h^2}\,\omega-d\omega(j^\sharp),\\
 \Delta S &= \sum_i s_i^2\big[df_i\otimes df_i-(|df_i|_h^2+f_i^2)h\big] .
 \end{aligned}
```

The square root must stay positive. The normal kinetic costs cancel in the total pressure. For one homogeneous probe with initial value $s$ and zero velocity, all trials have the same initial geometry and density. The pressure is $p=-s^2$. For the scale factor $a$ of the homogeneous metric,

$$
 a(0)=1,\qquad \dot a(0)=0,\qquad
 \ddot a(0)=-\tfrac16(\rho+3p)=\tfrac12(s^2-1),\qquad 0\le s^2<2 .
$$

One preparation starts contracting and another starts expanding. At $s^2=1$ only the initial acceleration vanishes. The example does not assert a static solution or a cosmological explanation for our universe.

To see that this is a consistent restriction of the nonlinear dynamics, set $F=A(t)\omega$ and take homogeneous probe $B(t)$. The sphere Laplacian on $\omega$ is $-3\omega$. With $H=\dot a/a$ the evolution is

```math
 \begin{aligned}
 \ddot A+3H\dot A+(1+3/a^2)A&=0,\quad \ddot B+3H\dot B+B=0,\\
 \rho&=(\dot A^2+\dot B^2+A^2+B^2+3A^2/a^2)/2,\\
 p&=(\dot A^2+\dot B^2-A^2-B^2-A^2/a^2)/2,\\
 \dot H&=a^{-2}-(\rho+p)/2,\quad 3(H^2+a^{-2})=\rho .
 \end{aligned}
```

[The replay](constraints.txt) checks four cases through time $0.1$ by classical fourth-order Runge–Kutta. The exact sign change follows from the initial equation alone. The script also checks the Codazzi rank and its elementary inverse, the pressure map and twelve two-probe constraint adjustments. The numerical integrations are consistency checks. The local existence result uses the Cauchy theorem above.

## 5. Two fields alone suffice if the geometry may react globally

There is a second, independent way to realize [R591](../Draft-R591/Response.md). It needs **only the two massive probe fields**, both initially zero. It does not give the fixed-geometry test of section 1.

Start with any closed hyperbolic three-manifold $(\Sigma,\gamma)$ of sectional curvature $-1$, $h=\gamma$, $K=\gamma$. These are vacuum data since $-6+9-3=0$. Their spacetime development is locally flat, with metric $dt^2-t^2\gamma$ near $t=1$. In contrast to the flat torus below there is no nonzero global Killing initial datum. In fact the spatial part $X$ and lapse $N$ of a spacetime Killing field must obey $\mathcal L_X\gamma+2N\gamma=0$. Define

```math
 (\mathcal D X)_{ij}=\nabla_i X_j+\nabla_j X_i-\tfrac23(\mathrm{div}X)\gamma_{ij}.
```

Taking the trace-free part gives $\mathcal D X=0$. By integration by parts and $\mathrm{Ric}(\gamma)=-2\gamma$,

$$
 -\int_\Sigma X\cdot\mathrm{div}\mathcal D X
 =\int_\Sigma\left(|\nabla X|^2+\tfrac13|\mathrm{div}X|^2+2|X|^2\right).
$$

Thus $X=0$ and then $N=0$. This also proves that the self-adjoint elliptic vector operator $\mathrm{div}\mathcal D$ is invertible on the closed slice.

**Explicit constraint solve.** Prescribe small scalar values $u_i$ and rescaled velocities $p_i$. Use

$$
 h=\varphi^4\gamma,\qquad K=h+\varphi^{-2}\mathcal D W,\qquad n(F_i)=\varphi^{-6}p_i .
$$

The trace of $K$ is three. With all derivatives, norms and the nonpositive Laplacian taken in $\gamma$, substitution gives

```math
 \begin{aligned}
 \mathrm{div}\mathcal D W&=\kappa\sum_i p_i\,du_i ,\\
 0&=-8\Delta\varphi-6\varphi+6\varphi^5-\varphi^{-7}|\mathcal D W|^2\\
 &\quad-\kappa\sum_i(\varphi^{-7}p_i^2+\varphi|du_i|^2+\varphi^5 m_i^2u_i^2).
 \end{aligned}
```

For example the scalar curvature is $\varphi^{-5}(-8\Delta\varphi-6\varphi)$, and the trace-free extrinsic term has norm squared $\varphi^{-12}|\mathcal D W|^2$. The divergence of the rescaled trace-free term gains precisely $\varphi^{-6}$. Compare [Choquet-Bruhat, Isenberg and Pollack, equations (8)–(13)](https://arxiv.org/pdf/gr-qc/0610045#page=4) with our convention for $K$.

At the background $(W,\varphi)=(0,1)$ the linearized operator in these unknowns is block diagonal with entries $\mathrm{div}\mathcal D$ and $-8\Delta+24$. Both are isomorphisms from $C^{r+2,\alpha}$ to $C^{r,\alpha}$ on the respective bundles for integer $r\ge0$, $0<\alpha<1$, by elliptic Fredholm theory and the displayed positivity. With $(u_i,p_i)$ in $C^{r+1,\alpha}\times C^{r,\alpha}$ the equations are smooth between these spaces for $\varphi>0$. The implicit function theorem gives a unique nearby positive branch depending smoothly on the data. Elliptic regularity gives smoothness for smooth data. One can take $r$ as high as needed for the finite-order comparisons.

For a direct check, take homogeneous unit-mass probes of values $s,t$ and zero velocity, with $\kappa=1$. Then $W=0$ and $\varphi^4=[1-(s^2+t^2)/6]^{-1}$ solve both constraints exactly near zero. The intrinsic scalar curvature becomes $-6+s^2+t^2$, while the extrinsic contribution stays six.

**Nested availability.** Take $(u_1,p_1)=s(f,a)$, $(u_2,p_2)=t(q,b)$. The elliptic solution is even in each parameter independently, including around each sufficiently small fixed first preparation at $t=0$. Hence the metric and first scalar's physical Cauchy data change by $O(t^2)$ at that step. To give the second field prescribed first-order normal velocity $c$ on that background choose $b=\varphi(s,0)^6 c$. The development and parity argument of section 3 applies. To realize a local wave at any event in a short common slab, extend its data with a cutoff on a surface through that event and solve the linear wave backwards or forwards to the original slice on the appropriate background. All smooth Cauchy profiles are allowed there after amplitude scaling. The elliptic geometry correction may extend over the entire slice. There is no claim of compact support for that correction.

Here $m=0$ responding companions in the first experiment and $m=1$ in the second. The R591 sufficient derivative orders drop to **23 and 31**. The same argument works for finitely many additional sufficiently small scalar data by continuity of the elliptic inverse. Either preparation differs sharply from adding positive energy to a compact static vacuum while forbidding first-order changes throughout the slice.

### General closed slices with trivial adjoint kernel

The explicit example belongs to a wider sufficient class. Let $\mathcal A$ be the linearization of the Hamiltonian and momentum residuals in section 2, acting on the geometry and all **existing** scalar data, keeping both zero probes separate. Suppose the only smooth scalar and one-form pair in $`\ker\mathcal A^*`$ is zero, with adjoint taken using the fixed background volume and metric. This specifies the exact absence-of-obstruction condition needed here. At vacuum it is the familiar absence of Killing initial data, up to normalizations of the multipliers. Using the adjoint condition directly avoids assuming a correspondence theorem for general coupled matter. For context on constraint surjectivity see [Chruściel and Delay](https://arxiv.org/abs/gr-qc/0301073). The following compact-slice argument requires no noncompact or weighted estimate.

Restrict the corrections initially to $\delta h=w h$, $\delta K=\mathcal D_h X$, where $\mathcal D_h$ is the same trace-free symmetrized derivative as above. The restricted linearized operator $P$ on $(w,X)$ has diagonal second-order part

```math
 -2\Delta_h w,\qquad \Delta_h X+\tfrac13\nabla\mathrm{div}_h X .
```

Indeed scalar curvature contributes $`\mathrm{div}\,\mathrm{div}\,\delta h-\Delta\mathrm{tr}\,\delta h`$, and the momentum constraint differentiates the trace-free $\delta K$. The mixed terms have order at most one. Matter contributes no second derivatives. Use residuals with geometric coefficients normalized as in section 2 before division by $\kappa$ or $2\kappa$.

For integer $r\ge 3$, $P:H^{r+2}\to H^r$ is elliptic Fredholm on the closed slice. Its finite-dimensional cokernel is represented by smooth elements of $`\ker P^*`$ by elliptic regularity. The images under $\mathcal A$ of all smooth corrections must span that cokernel after projection. Otherwise a nonzero smooth cokernel representative would annihilate all such images, contradicting $`\ker\mathcal A^*=0`$. Select finitely many smooth corrections whose projections form a basis. Augment the restricted corrections by their scalar coefficients, and require $(w,X)$ orthogonal to $\ker P$. The resulting linearized constraint map is now an isomorphism onto $H^r$.

Add these corrections to the original initial data. The nonlinear residual map is smooth between the stated spaces near the original data, since $H^r$ is an algebra, $K$ uses at most one derivative of $X$, and the metric remains positive for small changes. Apply the implicit function theorem with the two probes' smooth Cauchy profiles as parameters. For any prescribed finite regularity use $r$ sufficiently large. Smooth data give smooth corrections also by elliptic bootstrapping, since ellipticity persists near the background. The correction is even in each probe amplitude by uniqueness. The same local inverse remains available about every sufficiently small first preparation. Prescribe the second probe's actual normal velocity directly in this version. Section 3 then supplies the coupled developments and the backward extension of linear data for tests at nearby events. This proves the nested R591 hypotheses for this class with possibly global changes to the geometry and companions.

## 6. A compact obstruction and its scope

On the flat three-torus take $K=0$, all fields zero, $\Lambda=0$, $\kappa>0$. Demand a family on the **whole** initial surface with $h_s=h_0+s^2 b+o(s^2)$ through two spatial derivatives and $K_s=O(s^2)$. Give one positive-mass scalar leading data $s(f,a)$ with at least one nonzero datum. The Hamiltonian constraint at order $s^2$ requires

```math
 \partial_i\partial_j b_{ij}-\Delta\mathrm{tr}\,b
 =\kappa(a^2+|df|^2+m^2f^2)
```

when all companions start at second order. Additional first-order ordinary scalar fields can only increase the right side. Integration gives zero on the left and a strictly positive number on the right. Such a family is impossible. The same contradiction applies to a preparation confined to a patch with unchanged exterior and the quadratic expansion everywhere in between. Compare the classical compact-space instability of [Brill and Deser](https://doi.org/10.1007/BF01645610). The displayed matter obstruction is a direct calculation.

The order and support restrictions matter. With unit mass, $\kappa=1$, homogeneous field $s$ and zero velocity, the flat metric with $K_s=(s/\sqrt6)h_0$ satisfies both constraints exactly. It uses a **first-order** change of the slice expansion. A global obstruction with fixed initial slicing does not by itself exclude the weaker local normal-coordinate comparison in R591. It also does not prove that four compensating fields are necessary. They suffice for this particular pointwise solution using velocities alone.

The vacuum spacetimes of sections 5 and 6 have **the same local curvature tensor, zero**, yet different answers to the global preparation question. They differ in slicing and global identification. Local curvature alone cannot certify availability of the global protocol.

## Scope of the result

The argument identifies a concrete physical resource for the hypotheses, namely the freedom to trade local energy and momentum among dynamical components while varying pressure. It establishes a conditional selection law and gives exact solutions realizing its premises. It leaves open the derivation of the Lorentzian stage, the matter fields, their availability to bounded observers, the local algebraic response hypothesis, the constants and empirical tests. A candidate dynamics must justify its own admissible initial data before the selection theorem can be applied.

