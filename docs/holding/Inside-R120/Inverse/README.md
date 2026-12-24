[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R120/Inverse/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Which way can an internal gravity experiment see?

**R120 · Directional loading in a spatially homogeneous universe**

[Comparison with the quantum reading](../Bridge/README.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R120/Inverse/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R120/Inverse/check.txt) · [Lean algebra](../../../../papers/records-2026-12-25/Inside-R120/Inverse/Load.lean) · [Dependency report](../../../../papers/records-2026-12-25/Inside-R120/Inverse/Load-log.txt)

Place a wave along each of several directions. Change the energy stored in a spatial gradient while paying for it from a moving scalar field. Which wave responds first?

The homogeneous Einstein equations give a curious answer. **At leading order the wave along the added gradient is blind to it. A transverse wave detects it.** The response is proportional to the squared area spanned by the two wave covectors, using the geometry measured by the waves themselves. The same-direction cancellation pertains to an instantaneous change with fixed energy density. Over time even that wave can change.

The converse is more restrictive than a fit to an expansion curve. Assume a canonical metric dynamics as specified below, ordinary scalar probes, and the same cancellation on an open connected set of states. In three spatial dimensions only a constant, a linear term, the Einstein kinetic term and a cubic survive in suitable momentum coordinates. The cubic predicts a direction-dependent area coefficient at any shearing state. **One full area measurement at such a state can eliminate it.** An alternative hypothesis of time reversal on a common symmetric domain also eliminates it.

This determines a homogeneous kinetic law within that class. It leaves an arbitrary cosmological term, a measured coupling, and the whole question of spatial curvature dynamics. The null response is an extra physical premise to test. Bounded observation alone has not supplied it.

## 1. Why a whole passive history can give the wrong answer

Start with any solution of Einstein gravity with coupling $\kappa$ and minimally coupled matter, including the observer, its clock and all measuring fields. Keep the cosmological term fixed. Make $n$ noninteracting copies of the matter action coupled to the **same** metric and replace $\kappa$ by $\kappa/n$. Give all copies identical initial data. Their field equations are unchanged. The total stress is multiplied by $n$, so the very same metric solves all the gravitational equations, including the constraints. Every passive record made by one copy can coincide for its entire history. This applies to the four records of R119 and even to perfect knowledge of the metric.

The twin explains why identifying the slope in R119 required a restriction on the other stresses. An extra sector tracking every field can imitate the entire slope while preserving the rest of the equations. There is no negative energy in the construction if each original sector has positive energy.

An intervention can separate these models **if it acts on only the visible sector**. The other sectors may respond through the geometry. Their ordinary stress cannot jump directly with an independently controlled pressure. A copy that repeats every chosen intervention remains indistinguishable. The independence of the intervention is a genuine physical input.

## 2. Six waves supply a geometry

Use a homogeneous flat three-torus, coordinate cell of volume one, with line element
$$
 ds^2=-dt^2+G_{ij}(t)dx^i dx^j,\qquad V=\sqrt{\det G}.
$$
The positive matrix $G$ may be nondiagonal. Coordinate periods and wavenumber conventions must agree. A homogeneous freely moving massless scalar $r$ serves as time. Put
$$
 \Lambda=V\dot r>0,\qquad N=dt/dr=V/\Lambda,\qquad
 H=\tfrac12G^{-1}\dot G,\qquad L=NH,\qquad B=N^2G^{-1}.
$$
A dot is a proper-time derivative, a prime an $r$ derivative. All these fields gravitate. For a covector $v$, take a pair of free scalar waves with values
$$
 w_v(t)(\cos(v\cdot x),\sin(v\cdot x)).
$$
The paired stress is homogeneous with vanishing momentum density. The common expansion term cancels against $\ddot r/\dot r$, giving
$$
 w_v''=-b_v w_v,\qquad b_v=v^TBv .
$$
Thus the six directions $e_i$ and $e_i+e_j$ for $`i<j`$ measure every entry of $B$ by polarization wherever the amplitudes are nonzero. An overall common wavenumber can be included. Throughout, wave amplitudes and their clock readings are the assumed observables. These pairs describe matter in an idealized universe. They do not model a microscopic detector writing each sample to memory.

From $V=\Lambda N$ one recovers
$$
 N^2=\Lambda\sqrt{\det B},\qquad
 L=\tfrac14(\log\det B)'I-\tfrac12 B'B^{-1}.
$$
The missing common scale cancels in $L$. A measured free homogeneous massive scalar $z$ adds $-z''/z=m^2N^2$. This determines $m^2\Lambda$ and all lengths in mass units. Knowing $m$ fixes $\Lambda$. Without a mass calibration the common scale ambiguity survives. For example, an interaction previously measured as $\eta/\Lambda^2$ can now be reported as $m^4\eta$.

## 3. What the directional test measures

### Gravity hypotheses

Write the gravitational action in canonical form with lapse $n$ and arbitrary time parameter $\tau$,

```math
 S_g=\int d\tau\,\big[\pi^{ij}\partial_\tau G_{ij}+ n V U(X)\big],
 \qquad Y^i{}_j=2\pi^{ik}G_{kj}/V,\quad
 X=P^{-1}(Y),\quad P(A)=(\mathrm{tr}\, A)I-A .
```

Here $P^{-1}(Y)=\tfrac12\mathrm{tr}(Y)I-Y$. These are invertible linear coordinates on the momentum at each fixed metric. They impose no quadratic form on $U$. Identify self-adjoint matrices at a point using the **measured** spatial metric. Contractions on symmetric matrices use the trace pairing. Allow any $C^4$ scalar $U$ of this matrix, with no preferred spatial tensor, additional gravitational momentum, explicit clock or cell-volume dependence. This is an assumption of a local metric law restricted to homogeneous spatially flat data. The action does not impose a hypersurface-deformation algebra. The presence of a spatial metric, the time constraint, minimal coupling and the choice of degrees of freedom are substantive inputs.

The matter Hamiltonian is $nV\rho$. With proper time lapse one, variation of $n$ and $\pi$ gives
$$
 \rho=U(X),\qquad H=-P^{-1}\nabla U(X).
$$
Write $\Sigma$ for the spatial stress in an orthonormal frame at the event. The matter contribution to $\dot\pi^{ij}$ is $V\Sigma^{ij}/2$ by spatial metric variation. Hence the matter contribution to $\dot Y$ is $\Sigma$. Other terms depend only on the gravitational state. The matrix identities below compare responses at the same $G,X$ and clock velocity.

### An energy-balanced load

Add an independent homogeneous canonical scalar $s$ and a wound scalar $\chi=u\cdot x$ with kinetic coefficient $K(s)>0$ in the Lagrangian $-K(s)(\partial\chi)^2/2$. Compact scalar periods permit the winding. Let $u_o=G^{-1/2}u$ denote the components in a physical orthonormal frame. Raise $K$ by $\Delta K$ while reducing the kinetic energy density of $s$ by $`\Delta K\,|u_o|^2/2`$. The density stays fixed. The extra winding stress is $\Delta K(u_o u_o^T-|u_o|^2 I/2)$ and the lost kinetic pressure contributes another $`-\Delta K\,|u_o|^2 I/2`$. Thus
$$
 \Delta\Sigma=-P(u_o u_o^T)\Delta K,\quad
 \Delta\dot X=-u_o u_o^T\Delta K,\quad
 \Delta\dot H=P^{-1}\big(D^2 U(X)[u_o u_o^T]\big)\Delta K .
$$
The last Hessian is viewed as a linear operator. This is an exact change in the vector field at fixed gravitational state. The energetic compensation preserves the lapse constraint. The momentum constraint is zero in both preparations. At any state with $U(X)>0$ allowing the requisite matter, choose the measuring amplitudes, winding baseline and clock energies small enough to leave positive kinetic energy for the trigger. The load can then be arbitrarily small and nonzero. This supplies constraint-compatible initial data in the model. Launching such data in nature and identifying an open set of momenta experimentally are separate demands.

Use $B'=2P(L)B$ and $L'=N^2(\dot H+\mathrm{tr}(H)H)$. At fixed state, $\Delta B''=2P(\Delta L')B$. Put $\tilde v=NG^{-1/2}v$, so $\tilde v\cdot\tilde u=v^TBu$ is available without absolute scale. Twice differentiate the wave equation. Its lower derivatives agree at the two matched states. This proves the measured response identity

```math
 \boxed{\quad
 {\cal R}_X(v,u)=-\frac{\Delta w_v''''}{2w_v\Delta K}
   =D^2U(X)[\tilde v\tilde v^T,\tilde u\tilde u^T].
 \quad} \tag{1}
```

Other regular stresses at the event cancel when their data are held fixed. They may have arbitrary anisotropy. Reciprocity follows from the existence of the Hamiltonian. Six probe and six loading dyads spanning the symmetric matrices recover all 36 entries of the bilinear response, including 15 reciprocity checks. The common orthonormal frame is determined only up to a rotation. No rotation choice changes the tests.

For $U=c+\kappa e_2(X)$, $`e_2(X)=((\mathrm{tr}\,X)^2-\mathrm{tr}(X^2))/2`$, (1) becomes

```math
 {\cal R}_X(v,u)=\kappa\big[b_v b_u-(v^TBu)^2\big]. \tag{2}
```

The bracket is the squared area of the two calibrated wave covectors. It vanishes along a common line. A density-changing load would give a different answer. Both the paid pressure and the freely evolving scalar time are essential to this form.

## 4. The converse

### A longitudinal null law

Assume $\mathcal R_X(u,u)=0$ in every direction on an open connected region of the canonical momentum. At any one state, six by six measurements in (1) already reconstruct the quartic polynomial in $u$. Alternatively its vanishing follows from the fifteen parallel tests $(1,i,j)$ with nonnegative integers $i+j\le4$. Indeed set the first coordinate to one and use ordinary triangular interpolation in the other two. On the row $j=0$ the polynomial of degree at most four vanishes at five points, so it has the factor $j$. Continue row by row for the remaining factors. Homogeneity recovers the first-coordinate-zero plane. These are coordinate windings, so applying any nonsingular wave metric causes no loss of rank. Six diagonal tests alone are insufficient.

**Algebraic conclusion, before imposing isotropy.** On that region there are constants $c,\beta$ and fixed symmetric matrices $A,D$ such that

```math
 U(X)=c+A:X+D:\mathrm{cof}\, X+\beta\det X . \tag{3}
```

Here $A:X=\mathrm{tr}(AX)$. This is a finite-dimensional rank-one affine classification. The connection between affine behavior and minors has precedents in the theory of [null Lagrangians](https://www.sciencedirect.com/science/article/pii/0022123681900859). We give a direct proof in three dimensions.

1. Write $T_m=D^mU(X)$. The null condition is $T_2[uu^T,uu^T]=0$ in orthonormal components. Differentiating with respect to $X$ gives the same condition in the first two slots of $T_3,T_4$ with the other slots arbitrary. All slots are symmetric. For $m\ge3$ this implies vanishing on **any three coplanar vectors** inserted as dyads. Indeed if the first two independent vectors are $u,v$, write the third as $au+bv$. The two square terms vanish. The mixed term with $uv^T+vu^T$ vanishes by differentiating the two equal slots at $u$ along $v$ with $vv^T$ in a remaining slot. Dependent first vectors are immediate.
2. For three independent vectors in the first slots of $T_4$, the evaluation on a fourth dyad $ss^T$ is a quadratic polynomial in $s$. It vanishes on all three distinct planes spanned by the pairs. Each plane gives a distinct linear factor, so the quadratic vanishes identically. By continuity and spanning by dyads, $T_4=0$.
3. Thus the third derivative is constant on the connected region. The polynomial $T_3[uu^T,vv^T,ww^T]$ is symmetric under permutations of the vectors, quadratic in each, and zero when they are coplanar. It is divisible by $\det[u,v,w]$. To see divisibility, treat it as a polynomial in $w$ over the field of rational functions of $u,v$. It vanishes on the plane with normal $u\times v$, hence has that linear factor. The three components of this normal have no common nonconstant polynomial factor, so clearing denominators preserves divisibility by the primitive linear polynomial. The quotient is alternating and linear in each vector, therefore a multiple of the same determinant. This squared determinant equals $D^3\det[uu^T,vv^T,ww^T]$ by expanding $\det(tuu^T+svv^T+rww^T)$. Subtract the corresponding cubic.
4. The remaining constant symmetric Hessian has 21 components. Its evaluation on two copies of a dyad is a quartic with 15 independent coefficients, since every quartic monomial is a product of two quadratic monomials. The six free components are exactly supplied by $`D:\mathrm{cof}\, X`$. On two dyads its mixed derivative is $(u\times v)^T D(u\times v)$, by expanding the two-by-two minors. This is injective as a function of $D$ and vanishes on a repeated direction. What remains is affine. The [exact rank calculation](../../../../papers/records-2026-12-25/Inside-R120/Inverse/check.py) independently obtains nullities 6, 1 and 0 for orders two through four.

### The cubic is a real alternative

With spatial covariance and no preferred tensor, small rotations at each interior point leave $U$ unchanged. The polynomial identity on any open overlap holds for all matrices, forcing $A=a I$ and $D=\kappa I$. Hence

```math
 U=c+a\mathrm{tr}\,X+\kappa e_2(X)+\beta\det X,\quad
 {\cal R}_X(v,u)=z^T(\kappa I+\beta X)z,\quad
 z=\tilde v\times\tilde u . \tag{4}
```

The second equality uses the determinant expansion above. The same-direction cancellation and reciprocity hold for **every** $\beta$. A small cubic can even preserve positivity of all transverse responses on a bounded region. One can also see the four-term list directly on a spectral box. A separately affine function of the three eigenvalues that is symmetric under permutations is a linear combination of their elementary symmetric polynomials. [The Lean cube lemma](../../../../papers/records-2026-12-25/Inside-R120/Inverse/Load.lean) checks the even interpolation identity on normalized axes assuming those affine relations.

Two ways to remove the cubic give different physical tests.

* A time-reversal invariant $U$ in a fixed momentum convention on a common connected symmetric domain removes both odd terms. If the accessible expanding and contracting domains are disconnected, parity can link two opposite cubics. Applying this argument across the gap requires an additional common extension.
* At **one state with shear**, test (2) with one common nonzero positive $`\kappa_*`$ on the full reconstructed response. Every normal $z$ occurs. Thus $`\kappa I+\beta X=\kappa_* I`$. A scalar $X$ would make $H$ scalar by covariance. Shear is visible in $L$, so $X$ has unequal eigenvalues. Consequently $\beta=0$ and $`\kappa=\kappa_*`$. At an isotropic state the cubic only shifts the apparent coupling and escapes this test.

The second route requires neither reversal nor direct readings of $X$. Both routes require longitudinal cancellation across the specified open set. One experiment cannot establish that universal premise. A smooth modification supported entirely outside sampled states leaves every finite test on those states unchanged.

There is also a direct rival to the null law. Add $`\epsilon(\mathrm{tr}\,X)^2/2`$ to the even Einstein kinetic function. The response gains $\epsilon b_v b_u$. A common direction now has response $\epsilon b_v^2$. For small $\epsilon$ there remain open regular positive-density states with the same free reference fields and well-defined local evolution. Having working bounded probes by itself therefore does not imply silence. For the cubic rival, take $X=\mathrm{diag}(1,2,3)$ in physical components. In units of area, the three responses with normals along the coordinate axes are $\kappa+\beta,\kappa+2\beta,\kappa+3\beta$. All longitudinal responses vanish, but the three calibrations disagree as soon as $\beta\ne0$.

### What survives as gravity

For the surviving quadratic with $\kappa\ne0$, $H=-\kappa X-aI/2$. Eliminating the momentum in the action gives

```math
 S_g=\int d\tau\, nV\left[c_*-\frac{e_2(H)}{\kappa}
                       -\frac a\kappa\mathrm{tr}\,H\right],\qquad
 c_*=c-\frac{3a^2}{4\kappa}.
```

The last term integrates to a boundary change of $V$. This is the spatially flat homogeneous restriction of the [canonical Einstein action](https://arxiv.org/abs/gr-qc/0405109), with our convention $H=G^{-1}\dot G/2$. In particular, putting $`\Lambda_g=-\kappa c_*`$ and using mixed spatial components gives

```math
 e_2(H)=\kappa\rho+\Lambda_g,\qquad
 \dot H+\mathrm{tr}(H)H=
 \kappa\left[\Sigma+\tfrac12(\rho-\mathrm{tr}\,\Sigma)I\right]+\Lambda_g I .
```

For a direct variation use $J=G^{-1}\delta G/2$. Then $`\delta V=V\mathrm{tr}\,J`$ and $\delta H=\dot J+2[H,J]$ at fixed lapse. The commutator has zero contraction with $P(H)$. Integrating the first term by parts and adding $V\mathrm{tr}(\Sigma J)$ gives $`P(\dot H+\mathrm{tr}(H)H)=(e_2(H)-\kappa c_*)I-\kappa\Sigma`$. The lapse variation gives the first equation, completing the check.

The clock normalization $\Lambda$ and cosmological term $\Lambda_g$ are different quantities. A vanishing quadratic coefficient would be degenerate and is excluded by the positive transverse calibration. Arbitrary spatial-curvature terms vanishing in this homogeneous flat truncation remain untested. A full canonical reconstruction requires additional hypotheses of the kind studied in [Gomes and Shyam](https://arxiv.org/abs/1608.08236) and separately in the programme's earlier constraint calculations.

### A dimension limit and a finite-accuracy statement

In $d\ge2$ dimensions replace $P^{-1}(Y)$ by $\mathrm{tr}(Y)I/(d-1)-Y$. The same directional derivative calculation applies. On a common spectral box, longitudinal silence gives separate affinity in every eigenvalue. With permutation symmetry only the elementary symmetric polynomials $e_0,\dots,e_d$ remain. They all pass, since every principal minor is affine under a rank-one change. Reversal leaves the even terms. **Three is the largest dimension in which these two tests alone reduce this class to a constant and $e_2$.** Starting in dimension four, $e_4$ survives both. This counts residual freedom under specified assumptions. It does not determine the dimension of space.

There is a quantitative version for the even three-dimensional case. Suppose the spectral box is $[-R,R]^3$ and each pure second coordinate derivative has absolute value at most $\delta$. Endpoint interpolation on one axis has error at most $\delta R^2/2$. Successive interpolation contracts the sup norm, so the multilinear interpolant differs by at most $3\delta R^2/2$. Permutation and reversal symmetry make the interpolant exactly $c+\kappa e_2$. This bounds the **value** of the kinetic function. It supplies no comparable Hessian error bound without further regularity. If measurements cover a known momentum grid of spacing $b$ including its endpoints and the Hessian is Lipschitz with constant $J$, one can add $\sqrt3 J b/2$ to a grid residual. Mapping observed expansion histories to such a momentum grid requires a calibration of its own.

## 5. One trajectory with finite pressure changes

Use a single trigger $s$ and six wound fields with known positive coefficients $K_j(s)=K_{0j}+\delta K_j(s)$. Give each $\delta K_j$ a separate short plateau of height $A_0>0$. Use a seventh plateau with a known mixture of all six. The controls are fixed parts of the matter action. They depend on $s$, with no external time parameter. Smooth finite ramps connect them. The trigger obeys

```math
 s''=-\tfrac12\sum_j b_j\,\partial_s K_j,\qquad
 E_s=\tfrac12(s'^2+\sum_j b_j\delta K_j),\qquad
 E_s'=\tfrac12\sum_j b_j'\delta K_j .
```

The changing gradient energy is paid by the trigger, with geometric work accounted for by the last equation. In particular, if $\delta K_j$ vanish at preparation, a sufficient bound for $s'^2\ge d_0>0$ throughout the campaign is

```math
 s_0'^2\ \ge\ d_0+\sum_j \|\delta K_j\|_\infty
       \left(\sup b_j+\int |b_j'|\,dr\right).
```

The integral and supremum here refer to the campaign interval. On a regular compact region they may be bounded in advance. With fixed finite pulse heights, separated plateaux of width proportional to $h$ in $s$ then occupy a total interval $O(h)$ in $r$. As $h$ shrinks, the required slopes in the material law grow. The finite simulation does not require a zero-width pulse.

### Reading the response without an instantaneous switch

Eliminate $s'^2$ using $E_s$. The pressure splits exactly into a smooth background and the compensated changes in section 3. The background variables include $G,X,N,E_s$, the other fields and their velocities. Their first derivatives remain bounded on a common compact regular set because only bounded $\delta K_j$ occur in these equations. The rapidly changing derivative of $K_j$ occurs in the original $s''$, eliminated here. This uses no other direct coupling to $s$ or the wound fields. Hidden stresses can evolve through the metric with bounded rates. A hidden sector watching the control directly violates this premise.

Consequently

```math
 w_i''''(r)=d_i(r)-2\sum_j w_i(r)\,{\cal R}_{X(r)}(v_i,u_j)\,\delta K_j(s(r))
```

with $d_i$ and $`w_i{\cal R}_{ij}`$ Lipschitz independently of $h$. No differentiation of $K_j$ is needed in this formula. Take five samples on a plateau with spacing $d$ in $r$. Their centered fourth difference divided by $d^4$ is a positive weighted average of $w_i''''$ over the stencil, by four applications of the fundamental theorem of calculus. Call it $D_{ij}$ and use a zero-load stencil $D_{i0}$ at time zero. Then

```math
 \widehat{\cal R}_{ij}=(D_{i0}-D_{ij})/(2 A_0 w_i(0)).
```

If the whole campaign has $|r|\le T$, and the Lipschitz constants of $`d_i,w_i{\cal R}_{ij}`$ are $L_0,L_1$, the ideal error is at most $(L_0+A_0 L_1)T/(A_0|w_i(0)|)$. Each stencil's coefficient magnitudes sum to $16/d^4$. Absolute amplitude error $\epsilon$ adds at most $16\epsilon/(A_0 |w_i(0)|d^4)$ with exact normalization. If the measured denominator is also noisy, replace $|w_i(0)|$ by $|w_i(0)|-\epsilon>0$ throughout and add $`\epsilon |{\cal R}_{ij}|/(|w_i(0)|-\epsilon)`$. These estimates require correct clock sampling and that all stencil points lie on the assigned plateaux. Geometry from second differences has its own error. With exact normalization it is bounded entrywise for $b_i$ by $(d^2\sup |w_i''''|/12+4\epsilon/d^2)/|w_i(0)|$.

Thus compressing the campaign helps isolate the response in the mathematical limit, **and it can ruin the measurement in noise**. For a fixed shape with $T$ proportional to $d$, the competing bounds in the fourth difference are proportional to $d$ and $\epsilon/d^4$. Balancing gives a spacing proportional to $\epsilon^{1/5}$ at fixed other constants. The precision required in the shortest simulations below is extreme. A test of two named models can use raw amplitudes over a longer interval instead.

## 6. Numerical challenge

The [script](../../../../papers/records-2026-12-25/Inside-R120/Inverse/check.py) includes six visible wave pairs, a seventh unobserved pair with direction $(1,-2,1)$, a massive mode, clock, trigger and windings. The seventh direction also carries a fixed winding. A nondiagonal initial $B$ is supplied only to the forward solver. The inverse recovers it from six wave amplitudes and checks the scale using $m=0.9$. The expanding initial rate satisfies the Hamiltonian constraint including all sources. The cosmological term is set to zero in this example.

For transparency, with $\kappa_0=0.8$ and $n$ synchronized matter sectors, the forward evolution uses

```math
 \begin{aligned}
 C&=\kappa_0\left[\sum_j(w_j^2+K_{0j}+\delta K_j/n)v_jv_j^T
                         +\tfrac12 m^2N^2 z^2 B^{-1}\right],\\
 B''&=2[\mathrm{tr}(BC)B-BCB]+B'B^{-1}B',\\
 w_j''&=-b_jw_j,\qquad z''=-m^2N^2 z .
 \end{aligned}
```

In these formulas $L'=BC$ and the expression for $B''$ follows by differentiating $B'=2P(L)B$. Only the visible sector has the pulsed coefficients. The passive copies have free triggers and the same fixed winding baselines. Their other fields do evolve identically because they share the geometry. The code evolves $E_s$ and the positive branch of $s'$, checking the constraint separately. Each plateau uses a twice continuously differentiable quintic ramp, 55-digit decimal arithmetic and fourth-order Runge–Kutta.

| Sectors | Width in trigger | Actual coupling | Fit from one transverse entry | Largest diagonal | Largest discrepancy in 36 entries | Held-out mixture error |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.000004 | 0.8 | 0.80170662 | 0.0107 | 0.0107 | 0.00122 |
| 1 | 0.000001 | 0.8 | 0.80042665 | 0.00268 | 0.00268 | 0.000305 |
| 2 | 0.000004 | 0.4 | 0.40166654 | 0.0106 | 0.0106 | 0.00100 |
| 2 | 0.000001 | 0.4 | 0.40041663 | 0.00265 | 0.00265 | 0.000251 |

The error in the 36 entries compares the inferred array with (2) using the single fitted coupling. The seventh control compares a measured mixture with the linear combination of the six measured columns. No true metric or injected coupling is passed to the estimator. The recovered clock momentum rounds to 0.70000000 in all six runs including the middle width. Errors decrease approximately linearly with pulse width. The tiny constraint residuals check consistency of the integration and do not certify accuracy of every sample.

**A lower precision way to distinguish these two specific models.** Keep the same pre-pulse preparation and use the broader width 0.01. At clock reading $r=0.5$ the raw wave in direction $(1,0,1)$ measures 0.12198546951 in one sector and 0.12208365331 in two. Halving the integration step changes these numerical values by less than $2\times10^{-10}$. Their gap is about $9.82\times10^{-5}$. If preparation, theory and measurement errors combined were below $0.00004$ per prediction, the two intervals would be disjoint. These are numerical targets, without a rigorous integration enclosure or laboratory evidence. The threshold assumes the specific matched initial data. It is not a universal bound on hidden matter.

### Audit

Run **python -B check.py** with Python 3.12. The calculation uses only the standard library. It includes exact rational ranks and 200 integer checks of the mixed derivatives and directional identities, alongside six narrow campaigns and two grid comparisons of the broader campaign. The [five Lean statements](../../../../papers/records-2026-12-25/Inside-R120/Inverse/Load.lean) cover the even cube identity, trace compensation, the area identity, a scalar test excluding the cubic and the lapse rearrangement. Their [dependency report](../../../../papers/records-2026-12-25/Inside-R120/Inverse/Load-log.txt) is separate from the written classification and dynamical argument.

The route requires a classical metric and ordinary gravitating fields. It leaves the physical origin of the longitudinal law open. Genuine alternatives include the cubic, a direct response by uncounted reference material, a noncanonical gravitational degree of freedom, a curvature-dependent term outside the flat sector, or a change in the equations that calibrate the probes. The measured signature is a conditional prediction of the Einstein sector itself.
