# Does gravity need a prescribed map from curvature to stress?

**R592 · Implicit relations, including one or two unresolved stress components**

[Preparation experiment](../Draft-R591/Response.md) · [Source span](../Draft-R591/Probe.md) · [Gauge count](../Draft-R591/Local.md) · [Tensor kernel](../Draft-R590/Source.md) · [Checks](relation.py) · [Transcript](relation.txt)

What if the local law only says which combinations of geometry and stress are allowed? The geometry might leave an unknown pressure, an unknown strength of coupling, or an entire curved family of possible stresses. We can ask how much of this ambiguity survives the ability to prepare two independent waves.

**Conditional result.** Eight or more independent smooth local relations between curvature and total stress suffice under the resolution conditions below. We do not specify which components they solve for. At the tested states the curvature projection must be regular. On a connected tested spacetime region
$$
 T^{ab}=k G^{ab}+\lambda g^{ab}
$$
with constant coefficients. The conclusion concerns solutions with the required preparation freedom. It neither identifies the constants nor guarantees a nonzero $k$. The derivation below is on paper. The code checks finite algebraic examples.

## 1. Inputs and scope

Use four-dimensional Lorentzian geometry with Levi-Civita connection. In orthonormal frames write $\mathcal R$ for the 20-dimensional space of algebraic curvature tensors, $S$ for the ten-dimensional space of symmetric **contravariant** stresses, and $p=(R,T)$. Assume the following.

* Total stress is conserved. The pairs lie on a common smooth Lorentz-invariant submanifold $M\subset\mathcal R\times S$ of codimension $c\ge8$. Locally write $E(R,T)=0$ with $c$ independent differentials. This allows auxiliary variables if eliminating them gives such a relation locally. No additional preferred tensor, explicit position, derivative or memory enters these equations.
* Let $`V_p=\{Y\in S:(0,Y)\in T_pM\}`$. For some timelike covector $\xi$, the map $Y\mapsto Y\xi$ is injective on $V_p$. In physical terms, at fixed curvature an observer's energy and three momentum densities can distinguish every infinitesimal stress ambiguity of this relation. This is a condition on the model. It does not require all these variations to occur physically. For $c=8$ and $\dim V_p=2$ also require that the images of the matrices in $V_p$ together span at least three dimensions.
* Use the nested preparation assumptions of [R591, sections 1–2](../Draft-R591/Response.md) with the following precise change. In matched normal coordinates write $h,t$ for the order-$`s^2`$ coefficients of metric and **total** stress. Recover the trace-free stress of the newly prepared scalar by a fixed linear map of the jets of $(h,t)$ through orders $(n+2,n)$ and at most $b(n)$ additional scalar data. Indeed subtract the induced companion stress from $t$, then take the background trace-free part. This needs no constitutive graph. The same companion budgets apply.
* Impose the conditions on the original background and throughout neighbourhoods on each first-probed solution where a spare probe is available. Take smooth fields and expansions through the orders used. The first probe must be counted as a companion for the second. The input span and the required order are given below.

For known $\dim V_p\le2$ the observer condition is automatic. A nonzero matrix cannot annihilate every timelike covector. If independent symmetric matrices $A,B$ had $A\xi,B\xi$ dependent on an open set, their wedge would vanish identically. For $`\mathrm{rank}\,A\ge2`$, adding two arguments with independent $A$ images forces the proportionality factors to agree, and comparison with these arguments gives $B$ proportional to $A$ by continuity. For rank one, $B$ must share the image line and symmetry gives the same contradiction. The theorem will itself bound $\dim V_p$ after using the observer condition.

## 2. Count joint metric and stress variations

Write
$$
 N=\binom{n+4}4,\quad P=\binom{n+3}4,\quad
 H=10\binom{n+6}4-4\binom{n+7}4+10.
$$
By [R591](../Draft-R591/Probe.md) the prescribed input jets span $A(n)=10N-4P-1$ dimensions. The allowed radial metric jets have dimension $H$. Choose $n$ so that
$$
 7N-1>H+b(n).
$$

Any $b(n)=O(n^3)$ suffices at high enough order. For $m$ wave companions with stress using derivatives through $r$, the allowance is $b=m[\binom{n+r+3}3+\binom{n+r+2}3]$. For $r=1$ take $n=31+8m$, giving surplus $1319+1145m+332m^2+32m^3$. For $r=2$ take $n=34+8m$, giving $7874+4035m+652m^2+32m^3$.

Let $C(\xi,U)$ be the metric curvature symbol on a symmetric metric amplitude $U$, proportional to $B(\xi,U)$ in [Local, section 1](../Draft-R591/Local.md). For rank-one $U=\eta\otimes\eta$ it is a nonzero constant times $(\xi\wedge\eta)^{\otimes2}$. Consider two symbols on $(U,Y)$,
$$
 D_\xi(U,Y)=Y\xi,\qquad F_\xi(U,Y)=dE_p(C(\xi,U),Y).
$$
We claim $F_\xi$ restricted to $\ker D_\xi$ has generic rank **at most six**. Generic here means outside a proper polynomial zero set. Otherwise choose seven scalar rows of $F$ which together with the four divergence rows are independent over the rational functions of $\xi$.

For each $j=0,\ldots,n$ use the degree-$`j`$ terms of the seven linearized equations and the degree-$`(j-1)`$ terms of conservation, absent at zero. Their top block acts on $(h_{j+2},t_j)$. Connection variations in conservation involve only $h$ through degree $j$ and are lower. In the pairing by differentiation at zero, the transpose of the block multiplies degree-$`j`$ and degree-$`(j-1)`$ polynomial coefficients by the corresponding symbol rows and sums them. Rational independence gives zero kernel. Restricting $h_{j+2}$ to the radial gauge preserves surjectivity since all metric symbols kill symmetric gradients and these complement the radial space by [Local, section 2](../Draft-R591/Local.md). Thus block triangularity costs $7N+4P$ independent coefficients. This would give
$$
 A(n)\le H+10N-7N-4P+b(n),
$$
contradicting our choice. This argument also applies with **additional smooth equations** vanishing throughout the first-probed solution neighbourhoods, even when their differentials are dependent.

For generic $\xi$ the observer condition holds by polynomial nonvanishing. The six transverse stresses $Y\xi=0$ already use six slots in $`F|_{\ker D}`$ since none except zero lies in $V_p$. Consequently every $C(\xi,U)$ has a unique lift $(C(\xi,U),Y)\in T_pM$ with $Y\xi=0$. These curvature symbols span $\mathcal R$ by polarization of sectional values. Thus $M\to\mathcal R$ is a submersion at this point and
$$
 d=\dim V_p=10-c\le2.
$$
In particular $c>10$ is incompatible. This step obtains regular projection without postulating a graph or an open set of physically attainable curvature values.

## 3. A simultaneous linear lift

Fix a linear tangent section $J:\mathcal R\to S$. We seek a single tangent section $L$ obeying $L(C(\xi,U))\xi=0$ for every $\xi,U$. Uniqueness follows from the preceding lift and spanning. If $d=0$ take $J$. Otherwise choose a basis $A_i$ of $V_p$. For generic covectors $u,v$ put
$$
 X=(u\wedge v)^{\otimes2},\qquad B_u=[A_1u,\ldots,A_du].
$$
There are unique coefficients $f,g$ such that $J(X)u=B_u f$ and $J(X)v=B_v g$. In fact $f=g$.


To see this, replace $u$ by $u+tv$ with $X$ unchanged. Subtracting the contribution of $f$ shows $`B_v(g-f)\in\mathrm{im}\,B_{u+tv}`$ for generic $t$. Taking $t\to0$ gives membership in $`\mathrm{im}\,B_u`$ as well. By symmetry of $J(X)$ and $A_i$,
$$
 u^T B_v(g-f)=0.
$$
For $d=1$ the generic scalar $u^TA_1v$ is nonzero. For $d=2$ the planes $`\mathrm{im}\,B_u,\mathrm{im}\,B_v`$ are generically distinct, since otherwise all images would share a fixed plane. If they intersect trivially we are done. Otherwise they meet in a line. Exchanging $u,v$ gives $B_u(g-f)$ on this line and annihilated by $v$. If $g-f$ is nonzero, both vectors are nonzero, and the common line is annihilated by both $u,v$. For fixed generic $u$ the only possible line is $`\mathrm{im}\,B_u\cap\ker u`$, since $u^TA_1u\ne0$ generically. Generic $v$ does not annihilate that fixed line. This proves equality.

Cramer's rule now writes each coefficient with a denominator depending only on $u$ and also one depending only on $v$. The denominators are coprime in the joint polynomial ring, so the coefficients are polynomials. They have bidegree $(2,2)$, are symmetric under interchange and invariant under $v\mapsto v+tu$. In particular $f_i(u,u)=0$ by homogeneity. Each $f_i$ is linear in the simple square $X$. Indeed polarize $f_i(u,v)=Q(u,u;v,v)$ with symmetry within and between pairs. The diagonal identity gives $Q(u,v;u,v)=-f_i(u,v)/2$. The multilinear expression
$$
 \tfrac23[Q(u,r;v,s)-Q(u,s;v,r)]
$$
is alternating in $u,v$ and in $r,s$ and takes value $f_i(u,v)$ at $r=u,s=v$. It therefore defines the required functional $\ell_i(X)$.

Set $L=J-\sum_i A_i\ell_i$. The symbol identity extends to all simple squares by polynomial continuation and all $U$ by polarization. This proves simultaneous lifting.

The space $\mathcal U$ of maps with this symbol identity has dimension ten. Indeed metric lowering and trace-free projection inject it into the ten-dimensional kernel computed in [R590](../Draft-R590/Source.md). A pure-trace map satisfying the full identity vanishes on all simple squares. Conversely ten independent maps are
$$
 L_W(R)^{ab}=\tfrac14\epsilon^{aijk}\epsilon^{blmn}R_{jkmn}W_{il}
$$
for symmetric covariant $W$. On a simple square this is $Z W Z^T$ where $Z^{ai}=\epsilon^{aijk}u_jv_k$. This checks the symbol directly and detects the restriction of $W$ to every two-plane, proving injectivity.

## 4. The spare probe controls the derivative along the lift

For fixed $p$, the equations $dE_p(X,L(X))=0$ for a basis of $X$ are linear in ten parameters of $L\in\mathcal U$. Their coefficient matrix has full column rank by uniqueness. Solve an invertible subsystem to extend $L$ smoothly near $p$ and call the remaining residuals $K$. The spare probe gives $K=0$ throughout first-probed neighbourhoods by sections 2–3. The extension is for differentiation only.

Apply section 2 to equations $(E,K)$ at the original background. The six transverse stress slots are already occupied. The original symbol lifts are unique, so the enlarged equations impose
$$
 dK_p(X,L(X))=0
$$
first on curvature symbols and then on their span. Write $\partial_X$ for differentiation along $(X,L(X))$. Differentiate the full residual $dE_p(Y,L(Y))$ along this direction, then exchange $X,Y$ and subtract. Hessian symmetry gives
$$
 (\partial_XL)(Y)-(\partial_YL)(X)\in V_p.
$$


For generic complementary simple squares $X,Y$ the two terms are supported on complementary two-planes by the double-dual formula, hence their difference is block diagonal in this splitting. A generic splitting admits no nonzero block diagonal member of $V_p$. Indeed pick a covector $\xi$ detecting $V_p$ and two further covectors whose pairings with the independent $A_i\xi$ have rank $d\le2$. They can be chosen independent together with $\xi$ by openness and density. Put $\xi$ in one covector plane and the two others in the complementary plane. Cross-block entries already detect every vertical tensor. Nonvanishing of a minor gives genericity across splittings.

The difference is therefore zero, and the disjoint blocks vanish separately. Continuity gives the same result for all pairs of simple squares. Spanning yields
$$
 \partial_XL=0\qquad(X\in\mathcal R).
$$
This only constrains derivatives along the lift. No regularity of a physically selected section of the original relation was assumed.

## 5. Lorentz covariance leaves two scalars

Along a Lorentz orbit the unique lift transforms equivariantly by its defining property. An infinitesimal orbit vector $(aR,aT)$ decomposes into the lifted vector and a vertical remainder. The previous section shows the derivative of $L$ there factors through $V_p$. Thus the orbit of $L$, equivalently of its symmetric parameter $W$, has tangent dimension at most two.

A symmetric tensor with such a small orbit is invariant. Its spatial rotation orbit has dimension zero, two or three, since a two-dimensional plane in the rotation algebra is not closed under cross product. Three is excluded. For two, rotations span the full orbit tangent. Boosts must then preserve the time-time entry infinitesimally, forcing all mixed entries to vanish. Rotations now preserve the mixed entries too. The boost equations on those entries force the spatial block to be minus the time-time entry times the identity in signature $(+---)$. For zero rotation orbit the mixed entries vanish and the spatial block is already scalar. Unless it has the required value, the three boosts give three independent variations.

Hence $L=kG$ as a map on curvature, since the Einstein contraction is a nonzero invariant member of $\mathcal U$ by contracted Bianchi. Then $a(T-L(R))\in V_p$ for every generator. The same orbit argument gives $T-L(R)=\lambda g^{-1}$. So far $k,\lambda$ are smooth scalar fields on the tested region, locally obtained from the lift and residual.

## 6. Conservation and the first probe force constancy

Along a first preparation, hold those **background** fields fixed. In local orthonormal frames tangency gives the expansion
$$
 T_s=kG_s+\lambda g_s^{-1}+s^2\sum_{i=1}^d\tau_i A_i+o(s^2)
$$
in spacetime components, with $A_i$ a smooth local basis of the background vertical bundle. Indeed the change of curvature lifts by $L=kG$ with a vertical remainder, and the zeroth-order residual vanishes. Frame changes on the remainder contribute only higher orders. We do not need the perturbed solutions to satisfy the final theorem. From conservation and contracted Bianchi,
$$
 \delta G^{ab}\partial_a k+\delta g^{ab}\partial_a\lambda+
 \nabla_a\left(\sum_i\tau_i A_i^{ab}\right)=0.
$$
If $dk\ne0$, for generic non-null $\xi$ the metric symbol of this equation has rank three. The linearized Einstein symbol maps onto all six transverse stresses. On transverse metric amplitudes it is proportional to $`U\mapsto U-g_\perp\mathrm{tr}_\perp U`$ with nonzero factor, invertible in transverse dimension three. Contracting a transverse symmetric tensor with $dk$ independent of $\xi$ reaches all three transverse vectors.


Use degrees $j=0,\ldots,n-1$ of three independent rows. Top inputs are $h_{j+2}$ and $\tau_{j+1}$. The same transpose and radial argument costs $3P$ coefficients. Total stress is recovered from $h$ and the $d$ scalar jets, so
$$
 A(n)\le H+dN-3P+b(n).
$$
For $d\le2$ the excess of the left side is at least the positive surplus of section 2 plus $N-P$. Thus $dk=0$. Background conservation gives $d\lambda=0$.

Non-scalar stress at any tested event rules out $k=0$. So do more than $d$ independent first-probe variations of **total** stress at one event in matched orthonormal frames. The large span of the prescribed probe alone does not assert either observation. For $k\ne0$ the usual cosmological coefficient in $G+\Lambda g^{-1}=k^{-1}T$ is $\Lambda=\lambda/k$.

## 7. What the assumptions buy

* The relation $T=aG+b g^{-1}$ with freely adjustable $a,b$ has codimension eight wherever $G$ and $g^{-1}$ are independent. At generic $G$ it meets both resolution tests. It leaves two free stress parameters at fixed geometry and even its trace-free part need not be a function of curvature. The theorem forces constant coefficients on tested regions. The proof did not select this example as the initial law.
* A real obstruction remains for a two-dimensional vertical space supported on one plane $U$. For example let $V$ be spanned by $e_0e_0^T,e_1e_1^T$. Generically $V\xi=U$. Every linear section with values in $\mathrm{Sym}^2 U$ then passes the first generic lift test, including sections with arbitrary off-diagonal component. Sections differing vertically have the same transverse feasibility. This leaves at least twenty off-diagonal parameters, exceeding the ten available for a simultaneous lift. This is a tangent obstruction to the proof, not a proposed covariant dynamics.
* Higher metric derivatives can change the counting. For example, with the convention $`\nabla^a\nabla_a\nabla_b f=\nabla_b\Box f+\mathrm{Ric}_{ba}\nabla^a f`$, set $s=\mathrm{Scal}$. The tensor $`2s\,\mathrm{Ric}_{ab}-s^2g_{ab}/2+2(g_{ab}\Box-\nabla_a\nabla_b)s`$ has zero divergence. Contracted Bianchi leaves $`2\mathrm{Ric}_{ab}\nabla^a s`$ from the algebraic part, cancelled by the commutator. This illustrates why mere conservation does not exclude more general local dynamics.
* Nothing here derives four dimensions, Lorentzian structure, the number or regularity of local constraints, or the coupled preparation freedom. The advance is to replace the prescribed trace-free graph by conditions on the number and distinguishability of the allowed local ambiguities. The conclusion does not prove the converse existence of a full family of coupled solutions.

[The script](relation.py) tests the order margins and computes ranks modulo 1009. For each vertical example it imposes the polynomial wedge conditions that $J(C(\xi,U))\xi$ and the $A_i\xi$ be linearly dependent, using 67 covectors. It also checks the skew derivative in section 4 modulo $V$. Modular ranks give lower bounds over the rationals. The explicit independent vanishing columns give matching upper bounds in the supported cases. A low finite sample rank in the excluded case is only illustrative. These computations do not check PDE existence or replace the general proof.

