# What one running material clock can force with full spatial curvature

**R176 · A smooth local argument on a connected branch**  
[Exact finite checks](control.py) · [Recorded output](control.txt)

An initial slice may contain highly uneven curvature. Could the law couple its different directions to the momenta and the clock in an arbitrary way, yet preserve the constraint whenever that clock advances? On the branch below there is very little freedom. The extra curvature dependence is a canonical momentum translation. The gravitational coefficient cannot depend on the material.

The new input beyond a nonzero response is one preparation where a real linear combination of the two gradient matrices is definite, or where the matrices have three distinct generalized eigenvalues, possibly complex or infinite. Either condition is invariant under changing the constraint by a regular factor. It need only hold **somewhere** on the connected branch. A clock by itself cannot do the whole job. Section 8 gives a full-rank curvature example where a different clock exposes a failure.

## 1. Statement and clock chart

Take the three-dimensional smooth canonical metric and scalar model of R175, with positive dynamical spatial metric, no external backgrounds, usual spatial generator and a smooth constraint per volume

$$
 \mathcal F(x,y,\phi,q,k;h)=0,\quad
 x=\pi/\sqrt{\det h},\quad y=\mathrm{Ric}-Rh/2,\quad
 q_A=p_A/\sqrt{\det h},\quad k^A=d\phi^A.
$$

Use an orthonormal frame, the trace pairing on symmetric matrices and the orientation if desired. The independent momentum equation is $`2\,\mathrm{div}\,x=\sum_A q_A k^A`$. Require first-order preservation on an open set of admissible local data under zero shift and **unit advance of one fixed reading** $T(\phi)$ with nonzero normal response. No initial synchronization is required. The derivative tests below need open variation of the free derivatives. This includes the setting with matrix rank at least two for $\mathcal F_y$. The clock chart removes the need to impose that rank in the jet construction.

Choose field coordinates $\phi^0=T$, transforming momenta by the cotangent rule. Solve for the conjugate momentum,

$$
 q_0+H(x,y,\phi,q_a,k)=0,\qquad a\ne0.
$$

The new representative has unit lapse. In the original representative the lapse is $1/\mathcal F_{q_0}$ on the constraint. The two generators agree there, including their first-order action on the constraint. This step **uses** a prescribed rate and tests its consistency.

Use the polarized cofactor $C(U)V=U\times V$, with

$$
 2U\times V=UV+VU-\mathrm{tr}(U)V-\mathrm{tr}(V)U+
       (\mathrm{tr}(U)\mathrm{tr}(V)-\mathrm{tr}(UV))I.
$$

Here $\times$ on vectors will have its usual vector meaning. Put $A=H_x$, $D=H_y$ and use a matrix-valued one-form on point variables

$$
 P=D\times dA-A\times dD.
$$

By the metric variation in R57, *The canonical gravity calculation* §1, and the scalar variation in R175, *What one running clock can force* §1, the preservation test is

```math
 \mathrm{div}\,J=0,\qquad
 J^j=\sum_i [P(\nabla_i)]_{ij}
             + H_{k^0_j}+\sum_a H_{q_a}H_{k^a_j}.                       \tag{1}
```

In $P(\nabla_i)$ differentiate the point arguments covariantly in direction $i$. Indeed the differentiated metric variation paired against a metric increment $U$ has symbol $n^T(D\times U)n$. Antisymmetrizing the two smears and integrating gives $D\times\nabla A-A\times\nabla D$. All undifferentiated variations cancel. For a lapse $N$ the corresponding test is $\mathrm{div}(N^2J)=0$. Multiplying a defining constraint by a smooth factor multiplies its current by the square of that factor on a solution, since the differentiated factor cancels in $P$.

Define $`\tau=\mathrm{Tr}_{\mathrm{Sym}_3}(P_x)/6`$, using the operator trace on the six-dimensional symmetric matrices. On a connected open set suppose

* $\tau\ne0$ throughout,
* at **one** point a real linear combination of $A,D$ is definite or the binary cubic $\det(tA+uD)$ has three distinct projective roots.

Then locally, up to regular rescaling, constant $r,c$ with $c\ne0$, $`s=\mathrm{sign}\,\tau`$, a scalar $b(\phi)$ and a material function $M$ give the constraint

```math
 -\frac{s}{c} Q(x+r y+bI)+c\,\mathrm{tr}\,y+M(\phi,q,k)=0,\qquad
 Q(z)=\mathrm{tr}(z^2)-\tfrac12(\mathrm{tr}\,z)^2 .                    \tag{2}
```

The full current vanishes on the constraints. The derivatives of $M$ obey the corresponding matter equation. Section 7 gives the sign and normalization. Neither sign, a choice of matter, nor experimental access to all these preparations follows from the proof.

## 2. Highest derivatives and the part invisible to a divergence

The point variables $x,y,\phi,q_a,k$ are free locally. Choose the metric, scalar fields and $q_a$ smoothly, substitute $q_0=-H$ and solve the three momentum equations for $x$. For example prescribe $x^{22}-x^{11},x^{33}-x^{11},x^{23}$. The system in $x^{11},x^{12},x^{13}$ with direction 1 as evolution has identity principal matrix there and symmetric transverse principal matrices coupling the first unknown to the second and third respectively. The right side is smooth and algebraic in the unknowns. Local smooth existence and the derivative recursion are the momentum part of R175, *From pointwise derivatives to actual smooth initial data*, §§3–4. Giving compatible jets and the transverse traces realizes the specified jets.

For derivative order $j=0,1,2$, a change $L(n\cdot X)^{j+2}/(j+2)!$ in the metric in normal coordinates $X$ changes $\nabla^j y$ by $n^{\otimes j}\otimes C(nn^T)L$ at fixed lower orders. For $n\ne0$ the last factor ranges over all symmetric $U$ with $Un=0$, as seen by putting $n$ on axis 3. These variations span all values for $j=0$ and the kernel of the divergence contraction for $j=1,2$ by the polynomial argument in R175, *From pointwise derivatives to actual smooth initial data* §5. The identity $`\mathrm{div}\,y=0`$ holds exactly. Changes to higher derivatives of $x$ can enforce the differentiated momentum equation.

Varying second derivatives of $x,y,q_a$ and third derivatives of the fields in (1) yields

```math
 \begin{aligned}
 P_x[U]&=B U+U B^T,\qquad P_y[V]=E V+V E^T,\\
 P_{q_a}&=0,\qquad n^T P_{k^A}[n]n=0 .
 \end{aligned}                                                       \tag{3}
```

Indeed $n^T P_x[U]n=0$ if $Un=0$, and likewise for $y$. For the adjoint image $`P_x^*(nn^T)`$ the transverse block vanishes. Each diagonal entry is divisible by the corresponding $n_i$. Testing $n_j e_i-n_i e_j$ gives the off-diagonal entries, so the image equals $n(B^T n)^T+(B^T n)n^T$ for a unique matrix $B$. Neither $B$ nor $E$ is assumed symmetric.

At fixed material arguments introduce the skew matrix one-form

$$
 K[U,V]=BU-UB^T+EV-VE^T.
$$

In the current the $x,y$ terms are exactly $`2B\,\mathrm{div}\,x+2E\,\mathrm{div}\,y`$ plus the contraction of $K$ with the derivatives. Substitute the two divergences before differentiating. A skew contraction against the second derivatives gives only a curvature commutator. The only part quadratic in the first derivatives of $x,y$ is therefore the contraction of $dK$ with those derivatives. Test the mixed coefficient for changes $n\otimes aa^T$ and $m\otimes bb^T$ in either slot, where $n\perp a,m\perp b$. It is, up to sign,

$$
 n^T dK(aa^T,bb^T)m=0 .
$$

For independent $a,b$, the products $n\times m$ span three dimensions. In a frame with $a$ on axis 1 and $b$ in plane 12, use the common axis 3 and the two different in-plane perpendiculars. Continuity covers dependent pairs. Rank-one symmetric matrices span the domain. Hence $dK=0$ in $x,y$.

One consequence suffices. Modulo scalar multiples of $I$, there are matrices $S,T_1,T_2,L$ at the point such that

$$
 B_x[U]\equiv U S,\quad E_x[U]\equiv U T_1,\quad
 B_y[V]\equiv V T_2,\quad E_y[V]\equiv V L .                         \tag{4}
$$

For example closure equates $(B_y[aa^T]b)\wedge b$ with $(E_x[bb^T]a)\wedge a$, using the skew matrix of the wedge. Thus $B_y[aa^T]b$ lies in $\mathrm{span}(a,b)$ for independent $a,b$. A linear map with this property preserves the line $a$ by taking limits and acts as a scalar on its quotient. Hence $B_y[aa^T]=\lambda I+a v^T$. In each column $j$ either off-diagonal polynomial $a_i v_j$ is divisible by $a_i$ because it vanishes on $a_i=0$. Its quotient is linear in $a$ and agrees with the other quotient on a dense set. Thus $v$ is linear and polarization gives (4). The other three derivatives follow from the two pure and one mixed closure identities.

## 3. Why the two matrices must be scalar

First work at a point with three distinct projective roots. This is an open condition. Put $\mathcal L_B(U)=BU+UB^T$. By Hessian symmetry the operator

$$
 \mathcal L_B C(D)-\mathcal L_E C(A)                                  \tag{5}
$$

is self-adjoint. Indeed it is the Hessian in $x,y$ compressed by the row $[C(D),-C(A)]$ and its transpose.

For this algebra we can arrange $D=I$, $A=\mathrm{diag}(a_1,a_2,a_3)$ with distinct $a_i$. If needed, first make a constant invertible linear change of the **pair** $(x,y)$ so that the second gradient is invertible. Under such a change $P$ acquires an inverse determinant factor, and $B,E$ are replaced by invertible linear combinations up to that common factor. Then apply a simultaneous congruence $A,D\mapsto g(A,D)g^T$ with the dual change $x,y\mapsto g^{-T}(x,y)g^{-1}$. The cofactor product transforms by $\det(g)^2$ times this dual change. Thus $B,E$ transform by simultaneous similarity with $g^{-T}$ and the same scalar factor. Equations (3)–(5) and closure in the two slots retain their form. The generalized eigenvectors for distinct roots are orthogonal for the nondegenerate bilinear form $D$, hence have nonzero self-pairings and can be normalized over the complex numbers. These changes are constant changes of the algebraic tensors at the point, including their derivatives. They require no complex or analytic extension of the law. Transposes are bilinear.

For distinct $i,j,k$, evaluating (5) on diagonal and off-diagonal symmetric basis matrices gives

$$
 B_{ij}=a_k E_{ij}=a_i E_{ij},\qquad
 B_{ii}-B_{jj}=a_k(E_{ii}-E_{jj}).
$$

In detail, pair $e_i e_i^T$ with the symmetric $ij$ slot to get the first equality. Pair $e_k e_k^T$ with that slot, then pair the $ik$ and $jk$ slots. These give the vanishing sum and difference of $B_{ij}-a_i E_{ij}$ and $B_{ji}-a_j E_{ji}$. Pairing two different diagonal slots gives the last relation. Hence $B,E$ are diagonal. Either both are scalar or the three entries of $E$ are distinct, since equality of two forces equality of the third by the displayed relations.

In particular $[B,E]=[E,D^{-1}A]=0$ in a neighborhood in the fixed coordinates. These are basis-independent consequences of the pointwise calculation, valid wherever $D$ is invertible in those coordinates. Suppose the second possibility holds. Differentiating $[B,E]=0$ gives

```math
 (\delta B)_{ij}=a_k(\delta E)_{ij}\qquad(i\ne j).
```

For $\delta x=U$, (4) implies $`(U(S-a_k T_1))_{ij}=0`$ for every symmetric $U$. Row $i$ is arbitrary. For each column $j$ the two choices of $i$ give different $a_k$, forcing that column of both $S,T_1$ to vanish. The same argument kills $T_2,L$. Thus $\delta E$ is scalar in all $x,y$ directions. Differentiating the second commutator now gives $\delta A_{ij}=a_j\delta D_{ij}$ for each off-diagonal entry. Symmetry and distinctness give $\delta A_{ij}=\delta D_{ij}=0$. Then every value of $P_x,P_y$ is diagonal. By (3) each pairwise sum of entries of the diagonal $E$ must vanish, which contradicts distinctness. We have proved

```math
 P_x=\tau\,\mathrm{Id},\qquad P_y=\sigma\,\mathrm{Id}.                 \tag{6}
```

## 4. Integrating the two scalar coefficients

This step uses (6) on an open set with $\tau\ne0$, independently of the root condition. Hold all material variables fixed. For each constant symmetric $U$ use the vector field

$$
 Z_U=(D\times U,-A\times U)
$$

on $x,y$. Hessian symmetry gives $dA(Z_U)=\tau U$, $dD(Z_U)=\sigma U$. The fields commute by commutativity of the cofactor product. Apply their commutator to $A,D$ and choose independent $U,V$ to get $d\tau(Z_U)=d\sigma(Z_U)=0$. Evaluate $dP$ on $Z_U$ and an arbitrary variation. Using (6) on one side and the definition of $P$ on the other gives

```math
 2(\sigma\,dA-\tau\,dD)=-D\,d\tau+A\,d\sigma .
```

Here equality after cofactor multiplication by every $U$ implies equality by taking $U=I$. Put

$$
 r=\sigma/\tau,\quad l=\sqrt{|\tau|},\quad W=A/l,\quad Z=(D-rA)/l .
$$

It follows that $`dZ=-3W\,dr/2`$. A second exterior derivative yields $dW\wedge dr=0$. Evaluate on $Z_U$ and any variation. Since $dr(Z_U)=0$ and $dW(Z_U)=(\tau/l)U$, this forces $dr=0$ and hence $dZ=0$ in $x,y$. Now

```math
 C(Z)dW=s(dx+r\,dy).
```

In particular $C(Z)$ is onto, so $Z$ is invertible by the diagonal formula for $C(Z)$. There is a symmetric translation $w$ independent of $x,y$ such that

```math
 z=x+r y+w,\qquad W=s C(Z)^{-1}z,\qquad
 G=\tfrac{s}{2}\, z:C(Z)^{-1}z+Z:y .
```

The differential of $H$ in $x,y$ is $`l\,dG`$. Since $G$ is regular, $H$ is locally a function of $G$ and the material variables, with $H_G=l>0$. The constraint is equivalently $G+M=0$ for a smooth $M(\phi,q,k)$ with $M_{q_0}=1/l$ on the surface. At this stage $r,Z,w$ may depend on $\phi,q_a,k$.

## 5. Removing material dependence from the curvature coefficients

For any material direction $m$ at fixed $x,y$, the exact derivative formula is

$$
 l^{-2}P_m=s w_m+(s y-W\times W)r_m-2W\times Z_m .                    \tag{7}
$$

The cancellation of $dl$ in $P$ is important. The matrices $W,y$ vary independently. From $P_{q_a}=0$, varying $y$ and then $W$ gives $r_{q_a}=Z_{q_a}=w_{q_a}=0$. In the last equality of (3), vary $y$ at fixed $W$ to get $r_{k^A}=0$.

There is a stronger mixed test. With (6), replace the $x,y$ part of the current by $`\tau\,\mathrm{div}\,x`$ using the two divergence laws. The mixed coefficient of $n\otimes aa^T$ in $\nabla x$ or $\nabla y$, $n\perp a$, and $m\otimes m$ in the Hessian of a field is exactly

```math
 n^T \big(\partial_{x\ \mathrm{or}\ y}[aa^T]\,P_{k^A}[m]\big)m=0 .
```

The vector paired with $n$ must be parallel to $a$. By differentiating (3) it is also perpendicular to $m$. For $a\cdot m\ne0$ it vanishes, hence it always vanishes. A tensor symmetric in its first two slots and antisymmetric in its last two is zero, by cycling the slots. Polarizing therefore gives $\partial_x P_{k^A}=\partial_y P_{k^A}=0$.

At fixed $G$ the matrix $W$ is free since $Z:y$ can compensate any small change of the quadratic. Then $l$ is fixed. Equation (7) forces $Z_{k^A}=0$, by varying $W$. Spatial covariance now gives $Z=c(\phi) I$ and $r=r(\phi)$, with $c\ne0$. The coefficient $P_k=s l^2 w_k$ is independent of $x,y$ even if $l$ itself varies.

## 6. The lower orders

Let $`R_*=\sum_A r_{,\phi^A} k^A`$, $`C_*=\sum_A c_{,\phi^A} k^A`$, $\mu_A=M_{q_A}$. Write the current as an algebraic vector $V$ plus the contraction of $P_k$ with the scalar Hessians. By (7) and the material derivative of $G+M$,

```math
 \begin{aligned}
 l^{-2}V={}&\tfrac{s}{2}\sum_A q_A k^A+(s y-W\times W)R_*
       -2(W\times I)C_*+s\sum_A w_{,\phi^A}k^A\\
       &+\sum_A\mu_A(M_{k^A}+W:w_{k^A}).
 \end{aligned}                                                       \tag{8}
```

Here $W:w_{k^A}$ is a spatial vector of trace contractions. All $q_0$ occurrences are evaluated at $-H$.

The terms of $`\mathrm{div}\,J`$ linear in $\nabla x,\nabla y$ come only from $V$ because $P_k$ is independent of both matrices. Each must factor through the divergence contraction, so $V_x[U]=U v$ and $V_y[U]=U t$ for spatial vectors $v,t$. Commuting derivatives in each slot and across the two shows $v,t$ are independent of $x,y$. Indeed for independent rank-one directions $aa^T,bb^T$ with independent generating vectors the two sides of the mixed derivative identity lie in the two different lines. They vanish, and varying the other direction proves each derivative zero. Thus

$$
 V=x v+y t+d
$$

where the three vector coefficients depend only on $\phi,q_a,k$.

Vary trace-free $y$ at fixed $W$. This fixes $G,q_0,l$ and gives $`t-rv=s l^2 R_*`$. Next vary $W$ freely at fixed $G$, adjusting $`\mathrm{tr}\,y`$. The terms proportional to $y$ cancel by this relation, since $x=s C(cI)W-r y-w$. The only quadratic in $W$ left in (8) is $`-(W\times W)R_*`$. A polynomial identity on an open set gives $`R_*=0`$ by testing its quadratic part at $W=I$. Thus $r$ is constant by open variation of the gradients and $t=rv$.

Now the divergence of the algebraic part is

```math
 (x+r y):\nabla v+\tfrac12 v\cdot\sum_A q_A k^A+\mathrm{div}\,d .
```

In the remaining Hessian part of the current the totally symmetric third derivatives drop out by (3). The commutator contributes a term linear in $y$, since in three dimensions the full spatial curvature is linear in $y$ at fixed metric. All other terms there are independent of $x,y$. Hold fixed the material variables, their free derivatives, the value of $G$ and the trace-free part of $y$. Vary $W$ again. The compensating trace of $y$ is a constant plus a homogeneous quadratic in $W$. The only **linear** term in $W$ is $s C(cI)W:\nabla v$. Consequently $`\mathrm{sym}\,\nabla v=0`$ for all these data. Independent derivatives of $q_a$ give $v_{q_a}=0$. Rank-one scalar Hessians give $\mathrm{sym}(m\otimes v_{k^A}[m])=0$, so $v_{k^A}=0$. A covariant vector of the scalar values alone vanishes. Hence $v=t=0$.

Only the curvature commutator now depends on $y$ in $`\mathrm{div}\,J`$. For clarity, fix one field temporarily and put $T_{ij\ell}=\partial w_{ij}/\partial k_\ell$. The tensor is symmetric in $i,j$ with cyclic sum zero by (3). The term with third derivatives, divided by $s l^2$, is summed over fields and reduces to

$$
 T_{ij\ell}\nabla_j\nabla_i k_\ell
       =\tfrac13 T_{ij\ell}[\nabla_j,\nabla_\ell]k_i .
$$

The factor $s l^2$ is common to every field and nonzero at the point. In extracting curvature coefficients use $P_k$, which is independent of $y$, then divide by that common factor. Let $p_i$ be the row of gradient components in direction $i$ over all labels and let $D_i=p_i\cdot\partial_{p_i}$. Changing only sectional curvature in the 12 plane gives coefficient $(D_2 w_{11}+D_1 w_{22})/2$. This follows by contracting the commutator with the plane curvature tensor, which gives $(T_{112}-T_{211})k_2/3+(T_{221}-T_{122})k_1/3$ per field. It must vanish, as must each other plane coefficient.

The polynomial step is local even when the zero-gradient state is inaccessible. For one gradient variable $p$, the scalar $a^T w(p)a$ is constant on segments parallel to $a$ by (3). For small $d,u$ put $a=u-j t d$, $j=1,2,3$. Then

$$
 a^T w(p+t d)a=a^T w(p+u/j)a .
$$

The weights $3,-3,1$ on the left extract the constant term in $j$, namely $u^T w(p+t d)u$. The right sides are quadratic in $t$. Hence $w$ is locally polynomial of degree at most two in each field gradient separately. Interpolation in the finite list gives a joint polynomial. Now $w_{11}$ is independent of $p_1$ by (3), and setting $p_1=0$ in the plane equations gives $D_2 w_{11}=D_3 w_{11}=0$. These polynomial identities make $w_{11}$ independent of every gradient. Rotate and polarize to get $w_k=0$. Covariance gives $w=b(\phi)I$.

Finally $V=d$ is independent of $W$ at fixed $G$. Comparing the linear coefficient in (8) gives $`C_*=0`$ and $c$ constant. This proves (2).

## 7. Normalization and the connected branch

The translation $`x'=x+r y+bI,\ q'=q+2\,db`$ preserves the momentum constraint and is canonical. It adds the functional derivatives of $`\int\sqrt{\det h}\,(2b-rR)`$, locally with compactly supported variations. Multiply (2) by $-2/c$, use $`\mathrm{tr}\,y=-R/2`$ and absorb the material shift. The result is

$$
 R-\gamma Q(x')+m(\phi,q',k)=0,\qquad \gamma=-2s/c^2 .
$$

The same reading still runs at unit rate when the lapse is transformed accordingly. The data admit free $q'$ and gradients and their first derivatives in these coordinates. The scalar constraint fixes the trace of $y$ and its derivative once $x'$ and the material data are given. The trace derivative can be prescribed even with $`\mathrm{div}\,y=0`$, by using transverse changes $n\otimes aa^T$ with $a$ a unit vector perpendicular to $n$. First choose the derivatives of $x'$ with the prescribed divergence. After choosing the derivatives of $y$ as just indicated, undo the translation of $x'$ and use §2 to realize these jets. R175, *A single matter clock rules out a hidden circulating current* §§1–2, now gives

```math
 \sum_A m_{q'_A}m_{k^A}=\gamma\sum_A q'_A k^A .
```

Here is the final cancellation explicitly. Regard $v=m_{q'}$, $l_i=m_{k_i}$ and $k_i$ as columns in the field index, and write $\nu=v^0\ne0$, $K_i=k_i^0$. The residual $F_i=v\cdot l_i-\gamma q'\cdot k_i$ satisfies $\mathrm{div}(F/\nu^2)=0$. Thus $J_0=F/\nu^2$ is independent of $q'$ by varying its first derivatives. Varying scalar Hessians makes $`\partial (J_0)_i/\partial k^A_j`$ skew in $i,j$. Repeated differentiation alternates the output with every differentiated spatial slot. The third derivative consequently vanishes in dimension three. Rotations exclude constant vectors and invariant skew matrices. The quadratic term has the form $`(J_0)_i=\tfrac12\varepsilon_{ijh}\Omega(k_j,k_h)`$ with a skew form $\Omega$ depending on $\phi$.

Put $X_i=l_i\cdot\partial_{q'}+v\cdot\partial_{k_i}$ and $U_j=\Omega(v,k_j)$. Mixed derivatives give
$$
 X_i v=\partial_{q'}F_i+\gamma k_i,\qquad
 X_i F_j-X_j F_i=\gamma(k_i\cdot l_j-k_j\cdot l_i)=0,
$$
the last equality by spatial covariance of $m$. Since $X_iJ_0=e_i\times U$, substituting $F=\nu^2J_0$ gives $\nu U=\gamma K\times J_0$. At a point with $J_0\ne0$ fix a nonzero direction $d$ perpendicular to both $K,J_0$ and write $X_d=\sum d_i X_i$. At that point $X_d\nu=X_dJ_0=0$, $X_dK=\nu d$ and $X_d U=\gamma J_0\times d$. Differentiate the identity for $\nu U$ along this **fixed** direction. It gives $\nu\gamma J_0\times d=\nu\gamma d\times J_0$, impossible. Hence the material current cancels the metric current and first-order preservation holds for every lapse.

The positive sign $\gamma>0$ requires $\tau<0$. For that sign the gravitational part after normalization is $`\sqrt{\gamma}\,Q(x')-R/\sqrt{\gamma}`$. The sign requires a separate physical comparison.

**Why one preparation with distinct roots suffices.** Let $\Delta$ be the binary cubic discriminant of $\det(tA+uD)$, using $`\prod_{i<j}(\alpha_i\beta_j-\alpha_j\beta_i)^2`$ for a product of linear forms $\alpha_i t+\beta_i u$. On the open set $\Delta\ne0$ just analyzed,

```math
 \Delta/|\tau|^6=64\,\mathrm{disc}(x+r y),
```

where $\mathrm{disc}$ is the squared product of eigenvalue differences. Indeed $A=lW$, $D=l(rW+cI)$ and the eigenvalue differences of $W$ are $-2s/c$ times those of $x+r y$. Along any fixed $x$ direction $U$ with three distinct eigenvalues, the sixth derivative of the left side is $`64\cdot6!\,\mathrm{disc}(U)\ne0`$. Here $r$ is constant locally. This nonzero derivative persists at every limit point of the open set inside $\tau\ne0$, and remains nonzero in a neighborhood of each such point. Consequently the zero set of $\Delta$ has empty interior in that neighborhood. The closure of $`\{\Delta\ne0\}`$ is both open and closed on the branch. By connectedness it fills the branch. Equation (6) extends by continuity with $\sigma=\mathrm{Tr}(P_y)/6$, and §§4–7 apply locally everywhere. This argument needs smoothness, with no analytic continuation.

**A definite combination at just one preparation is an alternative sufficient input.** Suppose a real linear combination of $A,D$ is definite somewhere. In particular, if the patch includes one preparation with $x,y$ both scalar matrices and every $k^A=0$, covariance gives scalar $A,D$ there. At least one is nonzero since otherwise $P=0$, contrary to $\tau\ne0$. Thus either $A$ or $D$ is definite there. Take a constant pair change as in §3 to arrange $D$ positive definite nearby. The transformed $B,E$ cannot vanish together since this would give $\tau=0$ in the original coordinates. We show that this neighborhood must contain a point of distinct roots.

Suppose all its pencils have repeated roots. If $A=aD$ throughout, then $`P=(D\times D)\,da`$ has image of dimension at most one. A nonzero map $U\mapsto BU+UB^T$ has rank at least two, as verified below. Thus proportionality throughout is impossible. Restrict to an open set with precisely one double root $a$ and one different root. They vary smoothly by simplicity of the latter and the trace of $D^{-1}A$. We can write

$$
 A-aD=\pm ww^T
$$

locally for a nonzero smooth covector $w$. At a point use $D=I$, $A=\mathrm{diag}(a,a,c_1)$, $c_1\ne a$. The component relations from (5) remain valid with repeated entries. They give $B=aE+fI$ and $E=eI+v w^T$, for scalars $f,e$ and some vector $v$. These forms are invariant under undoing the fixed congruence. For $Z_U$ from §4 the Hessian gives $dA(Z_U)=B^TU+UB$ and $dD(Z_U)=E^TU+UE$. Differentiating $A-aD$ in this direction gives

$$
 2fU-da(Z_U)D .
$$

Its restriction to the plane $w^\perp$ must vanish by the rank-one formula. Arbitrary $U$ forces $f=0$ throughout.

If $E$ is nonscalar on an open subset, differentiate $B=aE$ in $y$ and apply (4). This gives $V(T_2-aL)\equiv da[V] E$ modulo scalars. For any nonzero matrix $M$ the map $V\mapsto VM$ modulo scalars has rank at least two, since any nonzero column of $M$ ranges under $V$ over all of space and taking the quotient costs at most one dimension. Thus $da[V]=0$ in $y$. The matrix $L$ in (4) is skew. Indeed pure closure for $aa^T,bb^T$ with arbitrary independent vectors gives $a^TLb=-b^TLa$. For any $u$ perpendicular to $w$, differentiating $E=eI+v w^T$ gives

$$
 V L u\in\mathrm{span}(u,v)
$$

for every symmetric $V$. Therefore $L u=0$, and a skew matrix with a two-dimensional kernel vanishes. Now every $y$ derivative of $E$ is scalar, hence every derivative of $v w^T$ is scalar as well. Such a derivative has rank at most two and so vanishes. Since $v\ne0$, the direction of $w$ is fixed in $y$. Together with $d_y a=0$ this implies $d_y(A-aD)$ is a multiple of $ww^T$. By the cofactor identity $`C(ww^T)U\,w=0`$ we get $P_y[V]w=0$ for every $V$. Taking $Vw=0$ first gives $E^Tw=\lambda w$, and then arbitrary $Vw$ gives $E=-\lambda I$, a contradiction.

Hence $E$ and $B$ are scalar. This holds in the original pair too. Apply §§4–7 on the subset with (6) and original $\tau\ne0$. The discriminant formula there contradicts an identically repeated root. Thus a definite combination guarantees the required preparation, and the connected-branch result follows.

For the elementary rank fact used above, if some $v,B^Tv$ are independent, the outputs $(BU+UB^T)v$ for symmetric $U$ with $Uv=0$ span $v^\perp$. They have dimension at least two, already enough to contradict rank at most one. If every $B^Tv$ is parallel to $v$, then $B$ is scalar and a nonzero such map has rank six.

## 8. What a second physical reading can expose

For constant $\rho\ne0$, take fields $T,U,V,S,W_0$ and the autonomous constraint per volume

$$
 q_T+\tfrac12\mathrm{tr}\big((x+\rho y)^2\big)
       +\det(dT,dU,dV)+a(W_0)q_S+\tfrac12(q_{W_0}^2+W_0^2)=0
$$

on an oriented patch, with $a>0$. The determinant uses the metric volume. Here $D=\rho A=\rho(x+\rho y)$ can have rank three, the momentum Hessian in $x$ is the identity and $P=0$. The current is $J=dU\times dV$, divergence free but generally nonzero. The unit $T$ rule passes on all such preparations. The second clock has velocity $dS/dT=a(W_0)$ controlled by an independent internal degree of freedom. Indeed $dW_0/dT=q_{W_0}$ and $`\dot p_{W_0}=-N\sqrt{\det h}\,(W_0+a'(W_0)q_S)`$. Thus the rate has a dynamical source with back reaction. No external time or fixed regraduation of $T$ determines its history. Requiring unit $S$ advance instead would need $N=1/a(W_0)$ and gives

```math
 \mathrm{div}(N^2J)=-2\,a'(W_0)\,a(W_0)^{-3}\det(dW_0,dU,dV).
```

There is a way to specify the discrepancy using only internal labels. Where $(W_0,U,V)$ are local coordinates choose a nonnegative compactly supported weight $\chi(W_0,U,V)$ inside a single chart. For the constraint density $\mathcal C$ the initial derivative of its weighted integral under unit $S$ advance is

```math
 \left.\frac{d}{dt}\int\chi\,\mathcal C\right|_{\mathcal C=0}
 =-2\int\chi\,\sqrt{\det h}\,\frac{a'}{a^2}\det(dW_0,dU,dV).
```

The derivative of the weight multiplies the zero constraint. The remaining integrand comes from $`2\,dN\cdot J+N\,\mathrm{div}\,J`$. It has a fixed nonzero sign on a small oriented patch with $a'\ne0$. For $a=1+W_0$, $W_0=1$ and oriented determinant six the weighted-divergence residual is $-3/2$ and the local derivative per volume is $-3$.

A passive second display merely records the ratio $dS/dT$. Testing this failure physically would require the apparatus to impose the second schedule across the prepared patch and check the constraint independently. The example includes no mechanism enforcing that ability. It lies at $\tau=0$, has a singular matter kinetic matrix and the metric term becomes ultralocal after the canonical translation. It does not refute the active branch above.

The argument leaves open connected nonzero-response branches on which the pencil is **everywhere** degenerate with no definite combination, as well as what happens through $\tau=0$. Neither a single trajectory nor the rank of the curvature gradient alone supplies the hypotheses. These are deductions for the specified canonical model. The checks exercise finite identities, and the continuum argument is a written proof.

