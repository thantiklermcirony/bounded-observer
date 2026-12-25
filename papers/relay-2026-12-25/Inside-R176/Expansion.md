# Can one clock rule out hidden tensor curvature?

**R176 · Analytic expansion around an isotropic preparation**  
Daniel John Murray · Bounded Observer research programme  
[Exact finite checks](expansion.py) · [Replay output](expansion.txt)

A spatial slice can bend differently in different directions. If an observer has to be able to advance that slice consistently somewhere around every prepared point, can the directional bends enter the law independently of momentum?

**Within the regular branch below the answer is very restricted.** The entire spatial Einstein tensor can hide inside one constant shift of the metric momentum. That shift is canonical. In the shifted variables the Einstein kinetic term returns, with its coefficient and sign still free. The argument allows unrestricted analytic mixing of the indicated gravity and scalar variables at the start. It also gives two exceptional cases that lack the same independent momentum response.

The useful test is to vary the first derivatives of momentum and curvature together. The two independently variable matrices owe their availability to a material degree of freedom with nonzero response. A single lapse is allowed to depend on the whole preparation in an unspecified way. It must preserve the constraints to first order throughout a neighborhood. Adjusting a clock at just one point is a weaker requirement.

**A way to tell the answers apart.** In §8 compare the fractional growth of a small volume per tick of the same scalar reading on slices of different spatial curvature, matching all the material variables. Its square must be affine in curvature. The sign of the slope distinguishes the usual Einstein sign from its opposite, and both exceptional cases give zero slope. This is a prediction for matched initial data in this model class. Only synthetic examples have been checked here.

## 1. Assumptions and result

Use a three-dimensional dynamical positive spatial metric $h$, canonical momenta $\pi^{ij}$ and $p_A$, and real scalar fields $\phi^A$, with finitely many labels including $0$. Write

$$
 s=\sqrt{\det h},\quad u=\pi/s,\quad q_A=p_A/s,\quad k^A=d\phi^A,\quad
 Y=\mathrm{Ric}(h)-\tfrac12 R(h)h .
$$

Raise indices with $h$ as needed. In orthonormal frames use the trace pairing for matrices. Use the ordinary canonical brackets, scalar constraint density $sF(u,Y,\phi,q,k;h)$ and spatial transport constraint

```math
 2\mathrm{div}\,u=\sum_A q_A k^A,\qquad \mathrm{div}\,Y=0 .
```

The latter identity is contracted Bianchi. The scalar $F$ is spatially covariant and real analytic with no extra backgrounds, derivatives or fields. Proper rotations must be respected. Reflection symmetry is optional under the response condition below.

Work near a solution in point values $u=\alpha I$, $Y=yI$, $k=0$ where $F_Y$ is a nonzero scalar times $I$ and $F_{q_0}\ne0$. Keep $\alpha,y$ and the remaining momenta $`q'_*`$ fixed as $\phi$ varies in an open set. Solve for the central $`q_{0*}(\phi)`$. Allow the local analytic initial data of §3. Require for each of them some nonzero $C^1$ lapse on a neighborhood of its marked point preserving the scalar constraint to first order there. There is no uniform bound on the lapse derivatives and no common lapse rule.

For the possible oriented current assume at least one of the following.

* The scalar law is reflection invariant with ordinary scalar fields.
* There are at most two fields.
* At the central state the span of $v=F_q$ and $F_{qq}(\ker v^T)$ has codimension at most one in field velocity space. This persists locally. A definite momentum Hessian suffices. Restricting the Hessian inputs to $v^T\eta=0$ makes the test invariant under regular changes of defining function.

Set $`Q(W)=\mathrm{tr}(W^2)-(\mathrm{tr}\,W)^2/2`$. Write $\mathrm{tf}$ for traceless part and $\ell_{,A}$ for the field derivative of a scalar coefficient. Statements concern the germ of the constraint surface, so a representative may be multiplied by a nonvanishing analytic factor. On the open regular cases specified in §§4–7 the alternatives are as follows.

**I. Independent kinetic response.** With constants $\tau,C$, $C\ne0$, set $W=u+\tau Y$. A representative and its required material law are

```math
 F=\mathrm{tr}\,Y+\ell(\phi)\mathrm{tr}\,W-C Q(W)+M(\phi,q,k),\qquad
 \sum_A M_{q_A}M_{k^A}=-\sum_A\left(\ell_{,A}+\tfrac C2 q_A\right)k^A .
 \tag{1}
```

**II. Trace momentum only.** With constant $K\ne0$ one obtains

```math
 F=\mathrm{tr}\,u+\ell(\phi)\mathrm{tr}\,Y-K Q(Y)+M(\phi,q,k),\qquad
 \sum_A M_{q_A}M_{k^A}=\sum_A\ell_{,A} k^A .
 \tag{2}
```

**III. A single matrix combination.** With $Z_0=Y+a(\phi)u$ one obtains

```math
 F=\mathrm{tr}\,Z_0+g(\mathrm{tf}Z_0,\phi,q,k),\qquad
 \sum_A g_{q_A}g_{k^A}=-(D\times D)\sum_A a_{,A}k^A,\qquad D=I+g_{\mathrm{tf}Z_0}.
 \tag{3}
```

The product in (3) is defined below. Equation (3) allows traceless momentum dependence through $Z_0$. It leaves a functional equation for $g$. It has no independent second matrix input. For example $`F=\mathrm{tr}\,Z_0+\lambda\mathrm{tr}((\mathrm{tf}Z_0)^2)+q_0`$ works for constant $a,\lambda$. Equation (2) with constant $\ell$ and $M=q_0$ works too, choosing the isotropic curvature away from $F_Y=0$. Hence clock response alone does not select (1).

Every displayed form with its identity has zero constraint current on the initial constraints. In particular all lapse choices then pass this first-order test. This conclusion uses neither long-time evolution nor an observation of the sign or size of a coupling.

## 2. Current and normalization

For symmetric matrices set

```math
 U\times V=\tfrac12[UV+VU-\mathrm{tr}(U)V-\mathrm{tr}(V)U
 +(\mathrm{tr}\,U\mathrm{tr}\,V-\mathrm{tr}(UV))I],
 \quad P(U)=\mathrm{tr}(U)I-2U .
```

Then $I\times P(U)=U$, $I\times I=I$, and $-Q_U=P(U)$. Write $A_0=F_u$, $D_0=F_Y$. The scalar bracket paired with compact smearings $N,L$ is the integral of $`s(N\,dL-L\,dN)(J)`$, with

$$
 J^j=\sum_i[D_0\times\nabla_i A_0-A_0\times\nabla_i D_0]^{ij}
        +\sum_A F_{q_A} F_{k^A_j} .
 \tag{4}
$$

Indeed the two-derivative part of the metric variation of $Y$ paired with $D_0$, on a metric variation $H$ and formal derivative $n$, is $n^T(D_0\times H)n$. This follows by tracing and subtracting half the trace of the Ricci symbol
$(nn^TH+Hnn^T-|n|^2H-\mathrm{tr}(H)nn^T)/2$.
Insert $LA_0$ for $H$ and antisymmetrize. One integration by parts differentiates $D_0\times A_0$ and the two derivatives of the product supply $2D_0\times\nabla A_0$. The scalar field variation contributes the last term in (4). Undifferentiated and commutator terms cancel. There was no separation assumption on $F$.

Arbitrary $L$ localizes the required preservation to

$$
 \mathrm{div}(N^2J)=0 .
 \tag{5}
$$

On the constraint surface multiplying $F$ by $w\ne0$ multiplies $J$ by $w^2$. Derivatives of $w$ cancel in (4). Thus the property of admitting some nonzero lapse is unchanged. A fixed physical time convention would have to be translated.

Let $U=u-\alpha I$, $V=Y-yI$. At the central solution set $`a(\phi)I=F_u/( \mathrm{tr}\,F_Y/3)`$. Use the matrix variables

$$
 Z=V+aU,\qquad X=U+\sigma Z,\qquad b=1+a\sigma .
 \tag{6}
$$

Initially take $\sigma=0$. A second choice depending only on $\phi$ will be made in §4. This is a determinant-one change in two matrix arguments for algebraic analysis. No canonical status is presumed. At the center the derivative at fixed $Z$ in $X$ is zero, and the derivative at fixed $X$ in $Z$ is the old $F_Y$. Solve for $`\mathrm{tr}\,Z`$ to choose the representative

```math
 F=\mathrm{tr}\,Z+f(X,\mathrm{tf}Z,\phi,q,k),\qquad
 A=f_X,\quad D=I+E,\quad E=f_{\mathrm{tf}Z}.
 \tag{7}
```

Here $E$ is traceless and $A,E$ both vanish at the center. All partial derivatives of $f$ use the independent arguments shown. The original matrix derivatives of this representative are $A_0=bA+aD$, $D_0=\sigma A+D$. For an arbitrary differential the exact matrix identity is

```math
 D_0\times dA_0-A_0\times dD_0
 =D\times dA-A\times dD+(D_0\times D_0)\,da-(A\times A)\,d\sigma .
 \tag{8}
```

Derivatives along the slice are contracted in their first spatial index as in (4). In particular a matrix multiplying $da$ acts on $\sum_A a_{,A}k^A$.

For expansions on the surface use independent coordinates

```math
 T=(X,Z,q'-q'_*,k),\qquad q'=(q_A)_{A\ne0}.
```

The equation in (7) determines $q_0$ analytically. The change between $T$ and $`(X,\mathrm{tf}Z,q-q_*,k)`$ is locally invertible at fixed $\phi$, with linear relation $`\mathrm{tr}\,Z+f_q\cdot(q-q_*)=0`$. In particular the linear change in $q_0$ is independent of $X$. Evaluate $A,E$ on that surface before expanding in total degree in $T$, with coefficients depending on $\phi$. The functions $A,E$ thereby still contain their full information since neither depends independently on $`\mathrm{tr}\,Z`$ in (7).

## 3. Available data and the first nonzero order

Use a local constant sectional curvature $-y$ metric in normal coordinates, giving $Y=yI$. Add an arbitrary symmetric homogeneous quintic metric perturbation $H$. In an orthonormal frame equal to the coordinate frame at the origin and differing by $O(|x|^2)$, the leading term of $V$ is the cubic

```math
 V^{ij}_{[3]}=\tfrac12\epsilon^{irc}\epsilon^{jtd}\partial_r\partial_t H_{cd}.
```

This follows from the symbol in §2. The isotropic part $yI$ is subtracted in the actual metric. Lower powers do not appear. Choose a divergence-free homogeneous cubic for the leading $U$, independent cubics for $`q'-q'_*`$, and $`\phi=\phi_*+\psi`$ with arbitrary homogeneous quartics $\psi^A$. Solve $F=0$ algebraically for $q_0$. For the actual contravariant $U$ prescribe its tangential block as the desired cubic and prescribe its $1j$ entries on $x^1=0$ from that cubic. The three momentum equations solve directly for $\partial_1 U^{1j}$, with the remaining derivatives tangential and $q_0$ entering algebraically. The analytic Cauchy–Kowalevski theorem gives local solutions. The cubic has ordinary divergence zero, $q k$ starts in order three, and connection terms are $O(|x|)U$. Comparing successive coefficients through degree three gives the requested $U$ up to $O(|x|^4)$.

We may take both leading matrices in (6) to be independent double curls of quintics because (6) is invertible and the momentum cubic can be chosen from the same range. No claim of independence of every curvature derivative is needed.

The following tests concern these homogeneous polynomials at a unit vector $z$.

* Their values are arbitrary. A scalar quintic times $I$ produces the trace reversal of a Hessian up to a constant. In coordinates with $z=e_3$ use transverse monomials of degree at most two times powers of $x^3$ to prescribe any Hessian. Scalar cubic values and quartic gradient values are free as well.
* Given $n\perp z$, derivatives of order $j=1,2$ of either matrix cubic can be changed by $n^{\otimes j}L$ for symmetric $Ln=0$, fixing lower derivatives. Use the double curl of a constant matrix times $(n\cdot x)^{j+2}(z\cdot x)^{3-j}/(j+2)!$. Cross product with $n$ is invertible in its transverse plane.
* The same derivatives of a scalar cubic can be changed by $n^{\otimes j}$ using $(n\cdot x)^j(z\cdot x)^{3-j}/j!$. For a gradient slot the change is $n^{\otimes j}n$ using the corresponding quartic with powers $j+1,3-j$ and factorial $(j+1)!$.

Choose $z$ perpendicular to one or two given derivative directions as needed. Two first-derivative changes are compared by taking the coefficient of the product of their amplitudes. Induced changes of second derivatives linear in those amplitudes drop out.

If $J$ starts no earlier than spatial degree $d\ge1$, (5) implies the ordinary divergence of its degree-$`d`$ part is zero. Lapse derivatives are multiplied by $J$ itself and $N(0)\ne0$. This is a polynomial identity evaluated at $z$, even if each lapse works on a different small neighborhood.

## 4. The first matrix coefficients

With $\sigma=0$, $A,E$ have no constant terms and the material vector is zero at $T=0$ by covariance. The order-two current is the ordinary divergence of $I\times A_1$ evaluated on the cubic profiles. Subscripts here denote homogeneous degrees in $T$. Its double divergence test uses the second-derivative changes in §3.

On a matrix slot rotation covariance gives the linear map $L\mapsto sL+t\mathrm{tr}(L)I$ for $I\times A_1$. The contraction with $nn^T$ for $Ln=0$ kills $t$. An arbitrary scalar cubic Hessian kills any scalar slot. There is no rotation-covariant linear map from a vector to a symmetric matrix, even allowing orientation. These elementary invariant tensor assertions follow from half turns and signed axis permutations, with a $45$ degree rotation in a coordinate plane relating the all-equal and paired four-index entries. Thus

$$
 A_1=c(\phi)P(U)+d(\phi)P(Z) .
$$

On an open region where $c\ne0$ choose $\sigma=d/c$ in (6). In (7) use the new trace representative again. Before renormalizing, the derivatives in the new variables are $A,D-\sigma A$. Normalizing their second trace divides both by $1-\sigma\mathrm{tr}(A)/3$ on the surface. This leaves the linear part of $A$ unchanged as a tensor, so in the new variables $A_1=cP(X)$. If $c=0$ identically use $\sigma=0$ for now. The possibility $d\ne0$ then fails the next mixed test.

## 5. Why the first traceless correction must vanish

First suppose $c\ne0$. Put $B=A-cP(X)$. In (8) split derivatives of the surface functions into $T$ derivatives and explicit field derivatives at fixed $T$. For example $d_T A$ acts on the covariant derivatives of $T$. On the initial constraints

```math
 J=\left[I\times d_T B+ E\times d_T A-A\times d_T E\right]_{\rm contracted}+G ,
 \tag{9}
```

where all terms of $G$ are algebraic in the point values. Explicitly, with field subscripts on the pulled-back $A,B,E$ taken at fixed $T$,

```math
 \begin{aligned}
 G={}& c\left(\tfrac b2\sum_A q_A k^A+\sigma U\,da+Z\,d\sigma\right)+X\,dc\\
 &+\sum_L [I\times B_{,\phi^L}+E\times A_{,\phi^L}-A\times E_{,\phi^L}]k^L\\
 &+(D_0\times D_0)\,da-(A\times A)\,d\sigma+\sum_L f_{q_L}f_{k^L}.
 \end{aligned}
```

The first line uses the exact divergence of $X$. The last derivatives of $f$ are the original partials in (7), evaluated on the solution. In particular no implicit differentiation of $q_0$ is used in that last product.

The order-three test gives $`\mathrm{div}\,G_1=0`$ on the profiles, hence $G_1=0$ by §6. For $r\ge2$ suppose $B_j=0$ for $`j<r`$, $E_j=0$ for $`j<r-1`$ and $G_j=0$ for $`j<r`$. Then $E_{r-1}$ is independent of $X$. Indeed in the independent coordinates of (7), equality through degree $r-1$ of $f_X$ with $cP(X)$ implies $\partial_X f_{\mathrm{tf}Z}=\partial_{\mathrm{tf}Z}f_X$ vanishes through degree $r-2$. The linear change of coordinates to $T$ does not mix $X$ into $q_0$.

The degree $3r-1$ current on the cubics gives the following identity with $H=I\times B_r$ and $`E_*=E_{r-1}`$, summing over $i,j$.

```math
 \partial_i\partial_j H^{ij}
 +c\left[E_*\times P(\partial_i\partial_j X)
       -P(X)\times\partial_i\partial_j E_*\right]^{ij}=0 .
 \tag{10}
```

The products of first derivatives of $`E_*`$ and $X$ cancel by commutativity and symmetry of the matrix output. Geometry and higher terms in the initial profiles enter later. The derivatives in (10) are ordinary derivatives of the composite polynomials. In particular $`\partial_i\partial_j E_*`$ may contain terms quadratic in first derivatives of its own slots.

Take another slot variation $t$ in $Z,q'$ or $k$ with allowed derivative direction $m$ as in §3. Hold the point values arbitrary. Put $L=xx^T$ and $n\perp x$. Comparing a second derivative of $X$ along $n$ and then differentiating in the **value** direction $t$ gives

```math
 n^T[H_{Xt}[L,t]+c\,E_{*,t}[t]\times P(L)]n=0 .
```

Here $H_{Xt}[L,t]$ denotes the mixed derivative in the two indicated slots. The mixed difference of first derivatives, changing $X$ along $n$ by $L$ and the other slot along $m$ by $t$, gives

$$
 n^T H_{Xt}[L,t]m=0 .
$$

There is no mixed derivative of $`E_*`$ involving $X$. For $x\perp m$ polarize the first identity in $n$ on $x^\perp$ and use the second. Thus

```math
 (E_{*,t}[t]\times P(xx^T))m\ \text{is parallel to }x
 \quad\text{for every }x\perp m .
 \tag{11}
```

Write $`S=E_{*,t}[t]`$ and take unit $m=e_3$. For $x=e_1$ the second and third entries in (11) are $S_{23}/2$ and $(S_{11}-S_{22})/2$. Rotating $x$ in the transverse plane forces both mixed entries with $e_3$ to vanish and the plane block to be scalar. Since $S$ is traceless, it lies in the line spanned by $\mathrm{tf}(mm^T)$.

* For $t=ww^T$ in $Z$, take two independent $m\perp w$. Their lines intersect only in zero. Rank-one inputs span the matrix slot.
* For $q'$ the direction $m$ is arbitrary.
* For a gradient slot $t=m$ the output is linear in $m$. Applying the line condition to coordinate axes and their pairwise sums kills it. The sum of diagonal matrices has no off-diagonal entry while the axial matrix for a sum does.

Hence $`E_*=0`$ by homogeneity. This leaves just the double divergence of $H$ in (10).

**The case $c=0$, $d\ne0$ on an open set.** For this step alone use $Z$ as the active matrix and $U$ as the other one. Subtract $dP(Z)$ from $A$, using $`\mathrm{div}\,Z=a\sum q_Ak^A/2+U\,da`$ for the algebraic term. The order-three vector again vanishes by §6. At $r=2$ the argument of (10)–(11) works with $d$ in place of $c$ because $E_1$ is linear. Its mixed second derivative is zero even when it depends on both matrices. Thus $`(E_1)_U=0`$. But (7) gives $`(E_1)_U[L]=d\,\mathrm{tf}(P(L))`$ by equality of mixed partials. This is a contradiction.

**The case $c=d=0$ throughout the region.** Use $\sigma=0$ and $B=A$. With $A_j=0$ for $`j<r`$, all products involving $E$ in the differentiated part start later than order $3r-1$, since $E$ has no constant term. Thus only the double divergence of $I\times A_r$ needs testing. No vanishing of $E$ is asserted in this case.

## 6. Removing the remaining tensor and vector terms

**Tensor.** For $r\ge2$ polarize the homogeneous $H$ of degree $r$ into slots, taking each matrix input rank one $xx^T$ and each gradient input a field vector times a spatial vector $p$. Let $W$ denote the matrix output. Associate to each slot the direction space allowed by §3, namely $x^\perp$ for a matrix, the full space for a scalar and the line through $p$ for a gradient.

Varying a second derivative gives $n^TWn=0$ on each slot's direction space. The mixed difference of two first derivatives gives $n^TWm=0$ across any two slots. These assertions follow by extracting the remaining amplitude coefficients in the double divergence of $H$. Independent copies of the same field are allowed in polarization. Therefore the symmetric form vanishes on the sum of all the direction spaces. Generically that sum is three-dimensional whenever a matrix or scalar occurs, or when at least three gradient slots occur. By polynomial continuation all those outputs vanish. For two gradient slots the rotation-covariant answer is a linear combination of $(p\cdot p')I$ and $p(p')^T+p'p^T$ by the four-index argument in §4. Perpendicular inputs and the mixed contraction kill the second term. Equal inputs kill the first. Hence $H=0$ and $B_r=0$.

**Vector.** The next unknown differentiated term starts no earlier than spatial degree $3r+2$, including the case $c=d=0$. Equation (5) thus gives $`\mathrm{div}\,G_r=0`$ on the homogeneous profiles at order $3r$ of the current. The same argument works for the initial $G_1$. A single first derivative variation in each polarized slot makes the vector output orthogonal to its direction space. On one matrix slot alone there is no invariant vector-valued linear map of a symmetric matrix. On one gradient slot a covariant linear map is scalar and orthogonality kills it. This leaves only

```math
 G_2=\tfrac12\sum_{A,B}\omega_{AB}\,k^A\times_{\rm vec} k^B,\qquad
 \omega_{AB}=-\omega_{BA}.
 \tag{12}
```

The subscript denotes the ordinary vector cross product. This is a genuine divergence-free term in frozen flat coefficients. It would obstruct the induction at the next step.

**Removing (12).** Put $m(\phi,q,k)=f(0,0,\phi,q,k)$ in (7) and fix the central fields and momenta. At zero gradients write $v=m_q$, which may differ from the original $F_q$ by a nonzero factor. The cubic term of $m$ has form
$\frac16 L_{ABC} k^A\cdot(k^B\times_{\rm vec} k^C)$
with alternating $L$. There is no linear gradient term. At $`X=Z=0,q'=q'_*`$ the implicit change in $q_0$ starts at quadratic order in gradients. The terms in $G$ involving gravitational coefficients cannot supply a pure degree-two vector here. At zero matrices rotational covariance forbids a linear gradient in any symmetric matrix or scalar coefficient, and the explicit terms multiply a gradient. Thus
$\omega_{AB}=\sum_C v_C L_{CAB}$, so $\omega(v,s_1)=0$ for every field vector $s_1$. Under reflections or at most two fields this already gives zero.

For the rank condition use **only during the degree-three step** the profiles

$$
 \psi=v\psi_1+s_1\psi_2
$$

with the central $v,s_1$ fixed and arbitrary homogeneous quartics $\psi_1,\psi_2$. The whole degree-six current contribution from (12) vanishes. Its coefficient varies through $\phi$ only in spatial degree four, so its earliest remaining contribution is degree ten. This remains true with the actual raised gradients, since all field labels still lie in the same two-dimensional span. The degree-eight differentiated test of §5 is therefore available on this restricted space. It removes $E_2$ there when $c\ne0$ and removes $B_3$ there in either case. The degree-nine vector test likewise gives $G_3=0$ there. For clarity, the restrictions have been imposed at fixed central $\phi$. The degree-eight differential tensor that vanishes on those profiles can reappear from its coefficient variation only at order twelve or higher. The next differentiated Taylor degree starts at eleven.

To extract a useful component of $G_3$, keep $X=\mathrm{tf}Z=0$ and set $`\mathrm{tr}\,Z=-m(\phi,q,k)`$, with $q$ now free. This analytic reparametrization preserves the vanishing through degree three on the restricted gradient space. At fixed $q$ there is still no term linear in gradients in any scalar or symmetric matrix coefficient at zero matrices, including a field partial taken at fixed $T$. Consequently the coefficient linear in $\delta q=\eta$ and quadratic in the two restricted gradients comes solely from $m_q m_k$. It gives

```math
 (d_q\omega[\eta])(v,s_1)=0,\qquad
 \omega(q)_{AB}=\sum_C m_{q_C}(\phi,q,0)L_{CAB}(\phi,q).
```

Differentiate the algebraic identity $\omega(q)(m_q(\phi,q,0),s_1)=0$ to obtain $\omega(m_{qq}\eta,s_1)=0$. This holds for every $\eta$, in particular the tangent directions $v^T\eta=0$. On those directions replacing $F$ by $wF$ adds to the rescaled Hessian action only a multiple of $v$ at the central solution. The condition in §1 therefore forces the kernel of $\omega$ to have codimension at most one. An alternating two-form on the remaining quotient is zero.

This proves $G_2=0$ on the full space of profiles for every nearby central field value. Repeat degree three without restriction and continue the induction. Coefficients vanishing below the current step vanish as functions on that open set. Thus replacing the leading cubics by the exact analytic profiles creates no earlier term. This use of the neighborhood test needs no estimate on how $N$ varies between different preparations.

## 7. Integrating and interpreting the alternatives

Analyticity and the invertible coordinate change of §2 now yield $A=cP(X)$, $E=0$ when $c\ne0$. Integrating (7) gives

```math
 F=\mathrm{tr}\,Z-c(\phi)Q(X)+m(\phi,q,k).
```

The remaining vector $G$ is identically zero. By (8) it reads

```math
 0=\sum_A m_{q_A}m_{k^A}+\tfrac{cb}{2}\sum_A q_A k^A+da
  +X(dc+3\sigma c\,da)
  +c[Z-c\,P(X)\times P(X)]\,(d\sigma-\sigma^2 da).
 \tag{13}
```

At fixed $X,q,k,\phi$ the traceless part of $Z$ is free. Equation (13) first forces $d\sigma=\sigma^2 da$ since the gradients are independent. Varying $X$ then forces $`dc=-3\sigma c\,da`$. These are identities of field derivatives. In particular $`db=\sigma b\, da`$, so on a connected such patch $b$ is everywhere zero or nowhere zero.

* If $b\ne0$, $\tau=\sigma/b$ and $C=cb^3$ are constant. Multiply $F$ by $b$ and use $X=b(U+\tau V)$ to get $`\mathrm{tr}\,V+ab\mathrm{tr}(U+\tau V)-C Q(U+\tau V)+bm`$. Restoring the origins gives (1) since $\ell=ab-C(\alpha+\tau y)$ and $d\ell=b^2 da$. Constant and field-only terms are absorbed in $M$.
* If $b=0$, $\sigma=-1/a$ and $K=c/a^3$ is constant. Divide by $a$ to get $`\mathrm{tr}\,U+a^{-1}\mathrm{tr}\,V-KQ(V)+m/a`$. Restoring the origins gives (2) with $\ell=1/a-Ky$.
* If $c$ vanishes on the open region, §5 excludes any open region of nonzero $d$. Then $A=0$, $\sigma=0$ and (7) is (3) after absorbing the scalar origin shift. Equation (8) yields exactly the displayed identity for $g$.

For the converses substitute (1)–(3) in (4). In (1) the matrix part is $`d\ell+C\mathrm{div}\,W`$ with $`\mathrm{div}\,W=\sum q_A k^A/2`$. In (2) it is $`-d\ell-K\mathrm{div}\,Y=-d\ell`$. In (3) it is $(D\times D)da$. The material identity cancels each one. The classification uses open case regions. At zeros of $c$ bordering a nonzero region, continuity of the current gives its vanishing there. A displayed representative needing division by a vanishing function is not asserted to continue regularly across that boundary.

**Which shift is physical?** In (1) the shift by $\tau Y$ of momentum per volume is generated by adding the functional derivative of $-\tau\int sR$ to the momenta, with compact variations or suitable boundary conditions. Indeed the lower-metric derivative is $+\tau sY^{ij}$. The constancy of $\tau$ matters. A field-dependent coefficient inside that integral would add metric derivatives of the coefficient and an extra scalar momentum shift. It cannot simply be dropped. The trace translation generated by $\int 2s\ell/C$ now gives

```math
 u'=W+\ell I/C,\qquad q'=q+2\,\partial_\phi\ell/C .
```

Here $q'$ denotes the translated full scalar momentum vector. The spatial constraint is preserved. Put $`\bar M=M(\phi,q'-2\,\partial_\phi\ell/C,k)-3\ell^2/(2C)`$ and $\gamma=-2C$. Multiplication by $-2$ gives $R-\gamma Q(u')-2\bar M$. For $\gamma>0$ the representative with the usual Einstein sign is

```math
 \frac{C_{\rm norm}}s=\kappa Q(u')-\frac R\kappa+\mathcal H,\qquad
 \kappa=\sqrt{\gamma},\quad \mathcal H=2\bar M/\kappa,\quad
 \sum_A \mathcal H_{q'_A}\mathcal H_{k^A}=\sum_A q'_A k^A .
```

Neither that sign nor $\kappa$ follows from the existence of a lapse.

### Continuation through a zero of the kinetic coefficient

The regular statements also give a local analytic description near the boundary mentioned above. Here $\alpha,y$ still denote the **fixed** expansion origins. On a region of case I set $\lambda=1-\tau a$ and $p=a-\lambda C(\alpha+\tau y)$. Then $\lambda=1/b$ and $p=\lambda\ell$. A representative with derivative $F_Y=I$ at the central data is

```math
 \widehat F=\lambda\mathrm{tr}\,Y+p\mathrm{tr}\,W-\lambda C Q(W)+\widehat M.
```

Both coefficients are analytic through $\lambda=0$. To define $\widehat M$ there, fix $u=\alpha I$ and $\mathrm{tf}Y=0$, solve the original constraint for $`\mathrm{tr}\,Y`$ as an analytic function of $\phi,q,k$ and take the negative of the other three terms on this solution. On the regular region this equals $\lambda M$. The identity theorem applied to the original solved graph now gives $\widehat F=0$ on that graph throughout a sufficiently small connected chart. Its central $Y$ derivative is still $I$, so this is an equivalent representative also at a zero of $\lambda$. The continued material law is
$\sum_A\widehat M_{q_A}\widehat M_{k^A}=-da-\frac12\lambda^2 C\sum_A q_A k^A$.

For case II use instead
$`\widehat F=a\mathrm{tr}\,u+(1-aKy)\mathrm{tr}\,Y-aK Q(Y)+\widehat M`$.
On the regular region $\widehat M=a M$. The same graph construction extends through $a=0$ with $F_Y=I$ at the center and material law $\sum_A\widehat M_{q_A}\widehat M_{k^A}=-da$. One regular open subset in the connected central chart suffices for the corresponding analytic continuation. These continuations do not permit a singular division to obtain Einstein normalization right at a degenerate point.

## 8. A lapse-independent way to distinguish the branches

Consider several homogeneous initial slices with the **same** scalar values and momenta per volume, zero scalar gradients and different spatial curvature. Write $u=\alpha_1 I$, $Y=y_1 I$, so $y_1=-R/6$. Choose the same reading $\phi^0$ in every preparation. At zero shift let

```math
 L=\frac{\partial_t\log s}{\partial_t\phi^0}
   =\frac{\mathrm{tr}\,F_u}{2 F_{q_0}} .
 \tag{14}
```

This is the instantaneous fractional rate of volume change per change of the material reading. The equality follows from $`\dot h_{ij}=N(F_u)_{ij}`$ and $\dot\phi^0=NF_{q_0}$. One may equivalently use rates along the normal. The lapse and any regular multiplier of $F$ cancel. Each preparation supplies only a first-order rate. No long-time solution or absolute time unit is needed in the comparison.

In (1) put $w=\alpha_1+\tau y_1$. The constraint and the rate give

$$
 3y_1+3\ell w+\tfrac32 Cw^2+M=0,\qquad
 L^2=\frac{9}{4 M_{q_0}^2}
 \left(\ell^2-2 C y_1-\tfrac{2C}{3}M\right).
$$

The constants in this comparison are evaluated at the fixed material state. In (2) the rate is $3/(2 M_{q_0})$ for all such $y_1$. In (3) it is $3a/(2g_{q_0})$ evaluated at $\mathrm{tf}Z_0=0$, again independent of $y_1$. Consequently for any two available preparations at distinct curvature,

```math
 \boxed{\frac{\Delta L^2}{\Delta(-R/6)}
  =\begin{cases}
    9\gamma/(4M_{q_0}^2) &\text{in (1)},\\
    0 &\text{in (2) or (3)} .
   \end{cases}}
 \tag{15}
```

A strictly positive slope selects case I with the Einstein sign. A negative slope selects its opposite sign. Three or more matched preparations additionally test exact affinity. A change of scalar clock units common to the preparations can rescale the slope, while preserving this sign test. At degeneracies such as $a=0$ in (3) there might be no two different curvatures at the same material state. In that event there is no measured slope. A finite difference from a single evolving universe with different matter densities would not implement this comparison. Ordinary Einstein gravity already gives the positive-branch relation. It is a way to distinguish the mathematical alternatives, with no claim here of an empirical anomaly.

There is also a diagnostic directly on the graph of the constraint if the canonical coordinates are available. Let $q_0=B_0(\alpha_1,y_1,\phi,q')$ on these isotropic data and set $`z=(B_0)_{\alpha_1}/(B_0)_{y_1}`$. This is the ratio of the scalar coefficients of $F_u$ and $F_Y$ because both implicit derivatives have the common factor $-3/F_{q_0}$. In (1) one has $z=(\ell+Cw)/(1+\tau(\ell+Cw))$ and

$$
 z_{\alpha_1}=\frac{C}{(1+\tau(\ell+Cw))^2},\qquad
 \tau=\frac{z_{y_1}}{z_{\alpha_1}},\qquad
 C=\frac{z_{\alpha_1}}{(1-\tau z)^2}.
$$

In (2), $z=1/(\ell+K y_1)$ has zero $\alpha_1$ derivative and nonzero $y_1$ derivative. In (3), $z=a$ has both derivatives zero. All results refer to the respective regular cases. The value of $\tau$ depends on the canonical convention. In contrast (15) does not require reading out the metric momentum.

## 9. What this settles and where to press next

The tensor curvature restriction can be removed in this analytic neighborhood test. The key physical input paying for it is freedom to vary two matrices independently while one scalar momentum adjusts to the energy equation. The data have to be realizable on a whole neighborhood. The argument does not establish that real clocks, their fields and their energy budgets can prepare them.

The next operational question is whether one apparatus, including its own stress and clock, can prepare the matched states of (15) and measure the local volume and intrinsic curvature with the same conventions in each. This requires controlling the full material state, beyond merely matching its energy density. There are further open regimes at $F_{q_A}=0$ for every field on an open patch, charts away from isotropic preparations, smooth laws flat to all Taylor orders, additional derivatives or fields, and oriented degenerate matter outside the response condition. This is a conditional local classification, with no derivation here of the spatial dimension, canonical variables, matter spectrum or cosmology.

**Replay.** Run `python expansion.py` with standard Python 3 and assertions enabled. The script computes rational ranks of the metric profile map and the mixed test in (11), checks the axial null, and verifies cofactor, multiplier, shear and normal-form identities on fixed rational examples. It also compares synthetic slopes in (15) at matched scalar states. Its transcript is [expansion.txt](expansion.txt). The local existence step, unrestricted degree induction and interpretation are written arguments. The finite calculations alone do not certify them.
