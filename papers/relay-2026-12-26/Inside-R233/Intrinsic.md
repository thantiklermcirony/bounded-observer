# When the geometry of a slice fixes its matter flux

**Daniel John Murray · The Bounded Observer · R233 · Analytical draft for review**

[Overview](README.md) · [Exact algebra checks](intrinsic.py) · [Saved results](intrinsic.txt)

## What changed

Imagine making two copies of the shape of space and its instantaneous rate of change. In the second, rearrange the velocities of a gas. Keep its energy and net momentum the same, but change its pressure in different directions. Now let observers moving relative to the gas take their own slices through each history.

Suppose the shape and rate on **each** slice suffice to infer the total material energy and momentum through it. What must happen when the pressure changes?

**Result.** In four-dimensional Lorentzian spacetime, under the precise local smoothness and preparation hypotheses below, the stress of every admitted history satisfies

$$
 T_{ab}=aG_{ab}+b g_{ab},\qquad a\ne0 .
$$

Here $G$ is the Einstein tensor. The coefficients are constant along connected smooth families of records. The hypotheses leave their numerical values and the sign of the matter coupling free.

This route uses **no collection of Einstein reference histories**. It begins with a property of actual spatial data. The spatial readout may initially use arbitrarily many spatial derivatives. We assume no spacetime field equation for the metric, Hamiltonian, action, differential order for a spacetime response, off-shell conservation identity or open set of realizable metric derivatives. The conclusion constrains histories. Additional equations could further restrict which of them occur.

The key physical input is substantial. A slice is allowed to omit the six stresses within it while settling the four components through it. A hidden gravitational degree of freedom can invalidate precisely that distinction. Sections 7 and 8 give controls in both directions.

## 1 · Exact hypotheses

Use signature $+---$, the metric connection and $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\cdots`$. A history supplies a smooth spacetime metric and a symmetric material stress tensor $T$. The definition of material stress must be fixed in advance, counting the measuring apparatus. On a spacelike slice use Gaussian time $\tau$ and spatial coordinates $x$, so that

$$
 g=d\tau^2-h_{ij}dx^i dx^j,\qquad K=\tfrac12\partial_\tau h .
$$

Here $h$ is the positive spatial metric and $K$ its first normal rate in this convention. For the unit future normal $n$, write

$$
 \rho=T(n,n),\quad J_i=T(n,\partial_i),\quad S_{ij}=T(\partial_i,\partial_j).
$$

We require three properties on the sector being compared.

1. **Changes of slice.** Near every event one can use all nearby spacelike slices of the same history and relabel spatial coordinates. In particular the graphs $\tau=\epsilon q(x)$ are admitted for every smooth local $q$ and sufficiently small $\epsilon$. All the hypotheses apply again on the new slices, including in the alternative histories of item 3.
2. **Geometric readout.** Every admitted slice has $(\rho,J)=(H[h,K],P[h,K])$ for the same smooth local functionals. Local means dependence on the *germ* at a point, the data on an arbitrarily small neighborhood. The functionals are natural under spatial relabelling. They have smooth extensions to nearby arbitrary spatial inputs, where their values need have no physical interpretation. We use linear differentials on arbitrary smooth variations of the data, the chain and product rules, symmetric mixed derivatives, and smooth dependence of these differentials on the spatial point and on smooth parameter families. Ordinary smooth functions of finitely many spatial derivatives are examples. The proof imposes no chosen maximum order. The same argument works throughout with real analytic germs and variations, with the same differentiability requirements.
3. **Pressure substitutions.** At each marked point admit six pairs of histories sharing the given $h,K$ on a neighborhood. Write $\Delta_s$ for the difference in pair $s$. The six $\Delta_s S$ are linearly independent at the point. One common baseline is allowed. No derivative of $S$ is prescribed, and the different accelerations of the geometry need not be supplied as inputs.

The readout is a condition of unique inferability from spatial geometry. It does not say that a finite device can accurately access an entire germ. It is stronger than ordinary deterministic evolution of a metric **and** its matter from complete initial data. The pressure assumption concerns actual gravitational histories, beyond the kinematics of mixing velocities. These are testable restrictions on candidate models. Finite observer capacity alone has not established either restriction.

## 2 · A tilt forces the accelerations to span

Compare the tilted graphs in the original spatial chart by pulling data back along $x\mapsto(\epsilon q(x),x)$. A dot denotes a Gaussian time derivative of the untilted coordinate components. At $\epsilon=0$ the variations are

```math
 \begin{aligned}
 \delta h &= 2qK,& \delta K&=q\dot K+\mathrm{Hess}_h q,\\
 \delta\rho&=q\dot\rho+2J_iD^i q,&
 \delta J_i&=q\dot J_i+S_{ij}D^j q+\rho\,\partial_i q .
 \end{aligned} \tag{1}
```

Indeed the normal changes to $`\partial_\tau+\epsilon D^i q\,\partial_i`$ and the tangent vectors to $`\partial_i+\epsilon\partial_i q\,\partial_\tau`$ to first order. Inserting these into $K_{ij}=-g(\nabla_i n,\partial_j)$ gives the positive Hessian sign. The terms with $q$ evaluate functions at the new event.

Write $W_s=\Delta_s\dot K$ and hold the base spatial data fixed in the differential $L=D_K(H,P)$. Subtraction within each pair cancels the variation of $h$, the Hessian and all common matter flux terms. On a smaller patch,

```math
 L(q W_s)=q\,\Delta_s(\dot\rho,\dot J)+(0,\Delta_s S\,Dq). \tag{2}
```

**First, the $W_s$ form a basis on a dense open set.** Shrink the patch so the $\Delta_s S$ stay independent. If the $W_s$ lost rank throughout an open set, choose a subpatch of constant maximal rank there. A nonzero smooth relation $\sum_s f_s W_s=0$ then exists locally by solving with a nonvanishing minor. Apply (2) to the sum with multipliers $q f_s$. At a point where $q=0$, arbitrary $Dq$ forces $\sum_s f_s\Delta_s S=0$. Thus all $f_s$ vanish. This contradiction proves density.

**Second, isolated singularities cannot remain.** At a regular point write any variation $V$ as a local combination of the $W_s$. Equation (2) gives $D_K H[V]$ using only $V$ at that point and $D_K P[V]$ using only $V$ and its first spatial derivatives. The coefficients of this representation extend smoothly through possible rank losses. In a fixed chart evaluate $L$ on the six constant symmetric basis fields $E_\alpha$, then on $x^iE_\alpha$ and subtract $x^i L(E_\alpha)$. These give the value and first derivative coefficients wherever the frame is regular. The assumed spatial smoothness and equality on a dense set give the same formula for each smooth $V$ everywhere. At a putative singular point a nonzero constant combination of the $W_s$ vanishes there. Multiply it by a $q$ vanishing at that point. Its value and first derivative both vanish. Equation (2) again contradicts independence of $\Delta_s S$. Hence the frame is regular everywhere.

We have learned that changes of the six pressures force independent changes of the six metric accelerations. Also,

```math
 \left.D_K H[V]\right|_p=0\qquad\text{whenever }V(p)=0. \tag{3}
```

## 3 · Why derivatives can be taken without freely prescribing spatial data

The next argument avoids assigning arbitrary geometric data to actual universes. Fix a chart and a marked point. Let $\Psi$ be any smooth scalar expression in the spatial germs there that vanishes on all admitted data nearby. It may be a coordinate component of an expression and can use fixed test fields. The graph derivative of the identity $\Psi=0$, subtracted within each pressure pair, gives $D_K\Psi[qW_s]=0$. By the frame result,

$$
 D_K\Psi[V]=0\quad\text{for every }V,\qquad D_h\Psi[2qK]=0 .
$$

The second equality follows from the single graph derivative in (1). Both are now identities on the admitted data. Apply the first conclusion to the second identity, and apply the second conclusion to the first with $V$ held fixed. This yields

$$
 D_KD_h\Psi[V,2qK]+D_h\Psi[2qV]=0,\qquad
 D_hD_K\Psi[2qK,V]=0 .
$$

Mixed derivatives commute. Hence $D_h\Psi[2qV]=0$, and taking $q=1/2$ proves **every first data derivative of a vanishing identity vanishes on the admitted data**. The argument can be iterated for smooth expressions. It also holds with added independent frame variables, by ordinary differentiation in those variables.

In particular, two smooth extensions that agree on the admitted data have identical derivatives of every finite order there. Apply the argument repeatedly to their difference. Thus the derivative values used below cannot be changed by an arbitrary choice of smooth extension.

This conclusion concerns differentials at actual records. It does not assert that arbitrary finite excursions, much less arbitrary spacetime histories, are achievable. In particular it does not require the alternative histories to depend smoothly on the base data.

**Consequence for spatial derivatives.** For $q(p)=0$ and $dq(p)=0$, equation (1) gives at $p$

```math
 D_h H[2qK]+D_K H[\mathrm{Hess}_h q]=0 .
```

Differentiate this identity in $K$ along any fixed $V$ with $V(p)=0$. The mixed term and the pure second $K$ derivative vanish by differentiating (3) and using symmetry. Therefore $D_h H[qV]=0$. Any variation of $h$ vanishing through second spatial derivatives at $p$ is a sum of these products. In coordinates centered there, Taylor's formula with integral remainder writes each component as a sum of $x^i x^j x^k$ times smooth functions. Use $q=x^ix^j$ and put the remaining factor into $V$.

Thus $DH$ uses at most the second spatial derivatives of $h$ and the value of $K$. This conclusion about the differential is sufficient.

## 4 · From a spatial record to six curvature entries

Choose an orthonormal spatial frame $e_1,e_2,e_3$. Regard the frame orientation as an independent variable, expressed using a smooth orthonormalization of the coordinate basis followed by a rotation. Define

$$
 D_1=e_2\wedge e_3,\quad D_2=e_3\wedge e_1,\quad D_3=e_1\wedge e_2,
 \qquad C_{ij}=R(D_i,D_j).
$$

We use $R(u\wedge v,w\wedge z)=R_{abcd}u^av^bw^cz^d$. By Gauss, $C$ is a symmetric three by three matrix determined by the spatial two-jet of $h$ and the value of $K$. A two-jet consists of values and derivatives through order two. Our convention gives $`G(n,n)=-\mathrm{tr}\,C`$ by contracting the scalar curvature. For the underlying slice identities see [Gourgoulhon, chapter 3](https://arxiv.org/abs/gr-qc/0703035), with signature and normal sign adjusted as above.

We claim at each admitted datum that $DC$ is onto and

$$
 DH[V]=\Lambda(DC[V]) \tag{4}
$$

for a linear functional $\Lambda$ on the six entries, where $V$ now varies the full data including the frame. Here and below $D$ applied to a functional denotes a data derivative. The claim follows by removing every variation in the kernel.

* Spatial coordinate changes fixing the point, with the frame transported by the same relabelling, remove variations of $h(p)$, the frame and the first derivatives of $h$. The first derivatives of the coordinate change adjust the frame and hence its metric. The second derivatives adjust the symmetric Christoffel symbols arbitrarily.
* A graph with $q=dq=0$ at the point changes $K(p)$ by an arbitrary Hessian. It leaves both $H$ and $C$ unchanged there because point, tangent space, normal and frame stay fixed. This removes the variation of $K(p)$, including its accompanying change of the second derivatives of $h$.
* The 36 remaining metric second derivatives map onto six curvature entries. Their 30-dimensional kernel consists of cubic coordinate changes. The principal curvature formula is

```math
 2\,\delta R^h_{ijkl}=\delta h_{il,jk}+\delta h_{jk,il}
 -\delta h_{ik,jl}-\delta h_{jl,ik}.
```

  The tangential spacetime block has the opposite principal sign with our convention. The map on cubic changes $\delta h_{ij,kl}=A_{i,jkl}+A_{j,ikl}$ uses $A$ symmetric in its last three slots. It is injective because the corresponding change of $\partial_l\Gamma^i_{jk}$ recovers $`A^i{}_{jkl}`$ in this frame. It maps to zero curvature, and the six independent curvatures can be prescribed by the normal-coordinate quadratic term. [The rational calculation](intrinsic.py) also verifies both ranks and the zero composition directly.
* Higher variations are invisible to $DH$ by section 3. Pure changes of frame leave $H$ invariant. In the first step the coordinate change is chosen to cancel the **combined** variation of the point metric and the frame, preserving the components of $C$.

These operations prove the claim. A smooth local right inverse to $DC$ exists by choosing six independent quadratic variations of $h$ in a chart and inverting their six by six matrix near the datum. Composing $DH$ with it supplies a smooth extension of $\Lambda$ for differentiation.

**Why the next two derivatives factor too.** Differentiate (4) as a vanishing identity by section 3, then antisymmetrize the two variations. Symmetry of second derivatives implies

$$
 (D\Lambda[V])(DC[W])=(D\Lambda[W])(DC[V]) .
$$

Surjectivity makes $D\Lambda$ vanish on $\ker DC$. It gives a symmetric bilinear form $B$ with $D\Lambda[V]=B(DC[V],\cdot)$. Choose its smooth extension with the same right inverse. Differentiating this last identity and repeating the symmetry argument gives $DB[V]=Z(DC[V],\cdot,\cdot)$ for a symmetric trilinear form $Z$. This uses only identities on actual data. Along every smooth path of admitted framed slices, with primes denoting differentiation in the path parameter,

$$
 H'''=\Lambda(C''')+3B(C',C'')+Z(C',C',C'). \tag{5}
$$

## 5 · Moving observers remove the nonlinear terms

At one event boost $n,e_1$ through rapidity $t$, leaving $e_2,e_3$ fixed. For example $n(t)=\cosh(t)n+\sinh(t)e_1$. These tangent planes can be realized by nearby graph slices through the event. Symmetry and bilinearity of the single tensor $T$ give

$$
 H(t)=T(n(t),n(t)),\qquad H'''(0)=4H'(0).
$$

This is an identity of a boost. It uses no field equation. On the curvature side $D_1$ stays fixed. For $i=2,3$ the boosted bivectors are $\cosh(t)D_i+\sinh(t)F_i$, with $F_2=e_3\wedge n$, $F_3=n\wedge e_2$. Write

$$
 A_{ij}=R(n\wedge e_i,n\wedge e_j),\qquad
 M_{ij}=R(n\wedge e_i,D_j).
$$

The Gauss and Codazzi identities fix $C$ and $M$ for all histories sharing $h,K$. Only $A$ changes among the curvature blocks. In Gaussian coordinates $`R_{0i0j}=\dot K_{ij}-K_{ik}K^k{}_j`$, with the spatial index raised by $h$. Section 2 therefore supplies six independent changes of $A$.

All dependence of the boosted $C(t)$ on $A$ is proportional to $\sinh^2 t$ in the transverse two by two block. Thus $C'$ and $C'''$ at zero are common to each pair. The changes of $C''$ span all symmetric matrices supported in that transverse plane. Subtract (5) for each pair and use $H'''=4H'$ to get

$$
 B(C',V)=0 \qquad\text{for every symmetric }V\text{ supported in the }23\text{ plane}. \tag{6}
$$

To vary $C'$ independently, notice that it is already a function of the spatial data through $M$. In the $23$ block its three entries in order $22,23,33$ are

$$
 -2M_{32},\qquad M_{22}-M_{33},\qquad 2M_{23}.
$$

Changing the first spatial derivatives of $K$ while holding $K(p)$ fixed changes $M$ through every trace-free three by three matrix. Indeed $R_{0ijk}=D_jK_{ik}-D_kK_{ij}$ in our convention. The kernel of this 18-variable map consists of totally symmetric three-index tensors of dimension ten. The image has dimension eight and the trace vanishes by the first Bianchi identity. The three transverse entries above can be chosen freely with the other entries of $C'$ zero. In detail $`C'_{11}=0`$, $`C'_{12}=-M_{31}`$, $`C'_{13}=M_{21}`$, so leave $M_{31}$ and $M_{21}$ unchanged.

Differentiate the vanishing identity (6) by section 3 in those spatial directions. They have $\delta C=0$, hence $\delta B=0$ by section 4. This proves $B(U,V)=0$ for **every pair** supported on the transverse plane. Boosting in other directions gives all planes. Given any two three-vectors $v,w$, some plane contains both. Thus $B(vv^T,ww^T)=0$. Such rank-one matrices span all symmetric matrices by polarization, forcing $B=0$.

There is a finite check of the last step. The squares of $e_1,e_2,e_3,e_1+e_2,e_1+e_3,e_2+e_3$ form a basis. Their pairwise spans use nine distinct planes. The [exact test](intrinsic.txt) obtains rank 21 for the 21 unknown entries of a symmetric bilinear form. This is a finite algebraic check, not a count of individual physical observations.

## 6 · Recover the equation

We have $D\Lambda=0$ at all admitted data. Changing just the frame acts on $C$ by orthogonal conjugation. Surjectivity in (4) gives the corresponding dual transformation for $\Lambda$. It is also constant along frame rotations, so it must be a multiple of trace, say $`\Lambda=-a\,\mathrm{tr}`$. For example, rotations reversing two axes annihilate the off-diagonal coefficients, and rotations permuting the axes equalize the diagonal coefficients. Also $D(H-\Lambda(C))=0$. Consequently $a$ and $b=H-\Lambda(C)$ are constant along smooth paths in the admitted data, including motion of the marked point, changes of slice and normal, and relabellings. Local coordinate translations recenter the data when the point moves. Histories sharing the same spatial germ have the same coefficients by construction.

Hence $T(n,n)=aG(n,n)+b$ for every nearby unit normal at the event. A symmetric tensor whose quadratic form vanishes on an open cone is zero. We conclude $T=aG+bg$ on the sector. If $a=0$, the same $h,K$ would force the same $b$ and equal spatial stresses, contradicting section 1. Equivalently $G+(b/a)g=(1/a)T$.

This conclusion is local. The argument fixes a common pair of constants on each family connected by piecewise smooth paths and identifications of the same data. It does not tie together separate sectors. It also does not prove that every solution of the resulting equation is admitted.

## 7 · A consistent example with positive matter

We give a local analytic realization of the assumptions. Only here do we use Einstein dynamics to supply example histories. Take ten independently conserved timelike dust streams. In Gaussian coordinates choose initial affine velocities and positive weights

$$
 p_\alpha=(1,v_\alpha),\quad
 T^{ab}=\sum_\alpha d_\alpha p_\alpha^a p_\alpha^b,\quad
 p_\alpha^a\nabla_a p_\alpha^b=0,\quad
 \nabla_a(d_\alpha p_\alpha^a)=0 .
$$

Normalizing each timelike velocity to unit length and multiplying its weight by $g(p_\alpha,p_\alpha)$ leaves the stress unchanged. The norm is constant along the stream. At the origin take $h=I$ and velocities

```math
 0,\quad \pm e_i/4\ (1\le i\le3),\quad
 (e_i+e_j)/4\ (1\le i<j\le3).
```

The ten columns $`(1,v_i,v_i v_j)_{i\le j}`$, listing the scalar, three linear and six quadratic entries, are independent. A polynomial of degree at most two vanishing on these velocities has zero constant term from the origin, zero individual linear and square terms from the axis pairs and zero cross terms from the remaining points. Assign weight one to the origin, one and three respectively to each positive and negative axis velocity and one to each remaining velocity. The total energy is 16 with zero flux. Each of the six spatial stresses can be shifted either way by $1/64$ with the others and the normal flux fixed, leaving a minimum weight of $3/4$. These are [exact arithmetic results](intrinsic.txt).

For $T=G$, take initially $h=I$, $K=h$ throughout a patch. Then $G_{00}=3$, $G_{0i}=0$. Multiply all weights by $3/16$. More generally, if $T=aG+bg$ with $a\ne0$, a slice of constant spatial sectional curvature $k$ and $K=c h$ has $T_{00}=3a(k+c^2)+b$ and $T_{0i}=0$. Choose $k$ so the energy is positive and adapt the weights. This shows why the signs and scales remain free. On a sufficiently small patch use an analytic orthonormal frame. At nearby slices the stream moment matrix stays invertible and the weights positive. In fact a change of frame acts invertibly on the ten stress components, and dividing each new velocity by its positive time component merely rescales each column. Invert this matrix pointwise for small analytic pressure substitutions at fixed energy and momentum. The neighborhood may shrink. The geometric constraints are unchanged.

Here are details of local existence for these constructions and the control below. The six spatial equations in Gaussian gauge determine $\dot K$ since their principal map is $`X\mapsto X-h\,\mathrm{tr}_h X`$, invertible in three spatial dimensions. The geodesic equations solve for velocity time derivatives since $p^0>0$, then continuity solves for each weight derivative. Adjoin spatial derivatives of $h$, propagating them by $\partial_\tau\partial_i h=2\partial_i K$. The resulting first-order analytic system in normal form has local solutions by the Cauchy–Kovalevskaya theorem. See [Garay, introduction](https://amj.math.stonybrook.edu/html-articles/Files-2015-2024/16-50/) for the analytic initial value setting. Reality and the defining spatial derivative relations follow by uniqueness. The metric residual minus matter is divergence-free by Bianchi and the stream equations. With the spatial residual zero, its four normal components satisfy a homogeneous first-order system with identity principal time coefficient after raising both indices. Their initial zeros persist by analytic uniqueness. Timelikeness, strict positivity and invertibility persist on a small patch. The analytic argument invokes analytic slices, relabellings and test variations throughout.

Thus pressure changes are possible in an actual coupled system, without negative weights. This model establishes consistency, leaving open how to bring about such changes using finite laboratory resources.

## 8 · Two independent ways the inference can fail

### A · The same spatial record with different energy

Take metric gravity $F(R)=R+\lambda R^2$, $\lambda\ne0$, with the same streams. For context on its scalar representation see [De Felice and Tsujikawa, sections 2 and 3](https://arxiv.org/abs/1002.4928). In our conventions put $s=1+2\lambda R$ and $U(s)=(s-1)^2/(4\lambda)$. The equivalent equations near $s=1$ are

$$
 sG_{ab}+\tfrac12 U g_{ab}+(g_{ab}\Box-\nabla_a\nabla_b)s=T_{ab},
 \qquad R=U'(s).
$$

The divergence of the left side is $(U'-R)\nabla_b s/2$. Its normal energy is

```math
 sG_{00}+U/2+\mathrm{tr}_h K\,\dot s-\Delta_h s .
```

Keep $h=I$, $K=h$ and $s=1$ throughout the initial patch. Choose constant $\dot s=0$ or $1/6$. The two normal energies are **3 and 7/2**. The momentum is zero in both. Rescale the same ten positive weights to fit either set of constraints.

These are actual local solutions. The scalar equation determines $`\mathrm{tr}_h\dot K`$ because the principal normal part of $R$ is $`-2\mathrm{tr}_h\dot K`$. The trace-free spatial equations determine the trace-free part of $\dot K$ with coefficient $s$. The remaining trace determines $\ddot s$ with coefficient $-3$. Adjoin the first derivatives of $s$ and use the same analytic evolution and constraint propagation as in section 7. On all nearby slices one can vary the pressure keeping the geometric and scalar initial data fixed, since only the four normal source components enter the constraints. These histories satisfy the preparation condition and defeat the geometric readout. The additional memory here is in the curvature and its rate.

### B · A geometric readout without pressure freedom

Restrict the histories to the flat expanding metric with spatial scale factor $\tau^{2/3}$ for $\tau>0$ and its changes of slice. With $U=\partial_\tau$ one computes $`G=r\,U^\flat U^\flat`$ where $r=4/(3\tau^2)$. Choose material stress

$$
 T=r^2(2U^\flat U^\flat-g)
$$

in fixed normalized units. This is a stiff fluid with energy and pressure $r^2$. Conservation holds because $\partial_\tau(r^2)+6(\dot a_{\rm sky}/a_{\rm sky})r^2=0$ and $U$ is geodesic with no spatial pressure gradient. The symbol $a_{\rm sky}$ denotes the scale factor.

For *any* slice, $Y=G(n,\cdot)$ is computable from $h,K$ by Gauss and Codazzi. Its normal and tangential components determine $Y^2$ with the Lorentz metric. Then

$$
 r=Y^2/Y(n),\qquad U^\flat=Y/\sqrt{Y^2}.
$$

Thus the material flux has a smooth local geometric readout near these data. The same reconstruction determines the entire spatial stress, so the pressure substitutions are impossible. Constant $a,b$ cannot give $T=aG+bg$ on this family since its comoving material pressure varies while $G$ has zero spatial pressure. This example tests the logic of the preparation assumption. It is a restricted family of conserved sources and geometries, with no claim of a general theory of this fluid.

## 9 · Relation to prior work and remaining boundary

[Hojman, Kuchař and Teitelboim](https://www.sciencedirect.com/science/article/abs/pii/0003491676901123) study the canonical representation of changes of spacelike surface. The [Lovelock classification](https://arxiv.org/abs/1005.2386) concerns second-order natural symmetric divergence-free tensors. [Jacobson](https://arxiv.org/abs/1108.1496) explains why in general covariant theories initial constraints need not be the normal metric equations alone. Our argument is conditional on the particular material flux readout in section 1. We make no priority claim.

The programme's earlier initial-data argument stipulated a spacetime curvature response and compared stress **rates**. R232 instead used families of Einstein records and allowed higher-order competing metric laws. Here six pressure substitutions, a common geometric readout and repeated changes of slice constrain the actual histories directly. The projection to a low-order response arises within the proof. The [calculation](intrinsic.py) tests finite linear algebra and examples. The functional argument, existence reasoning and interpretation are analytical work requiring independent review.

The central unresolved question is why matter and geometry should admit **both** the stated readout and the repeated substitutions. This work moves the selection question to those two properties. It does not settle the spacetime dimension, available matter, validity of classical stress at microscopic scales, or physical preparation of the comparison histories.
