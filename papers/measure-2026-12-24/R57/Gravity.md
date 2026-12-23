# The canonical gravity calculation

**R57 · Algebra reused from Joint Geometry, 21 December, with the new input separated**  
[Single-field test](Slice.md) · [Initial data](Data.md) · [Finite dimensional Lean argument](Rigid.lean) · [Compiler output](Rigid-log.txt)

The formulas below reproduce the bracket computation and the algebraic part of the earlier programme argument. The [single-field test](Slice.md) supplies the two identities below in a new way. Use the normalized representative in this calculation. The parameter $\beta$ in the classification is constant, equal to one in the normalized units. In the first section the computation of flux works before normalization as well.

## 1. The useful curvature variable

In an orthonormal frame at one point let $E$ be the six-dimensional real space of symmetric three-by-three matrices with the trace pairing. Put
$$X=\pi/\sqrt h,\qquad Y=\mathrm{Ric}-\tfrac12 R I,\qquad
F=F(X,Y),\qquad A=F_X,\quad D=F_Y.$$
Index positions are identified in this frame. $\pi$ is the symmetric canonical momentum density. The time-independent gravitational constraint density is $\sqrt h F$. Use the bilinear polarization of the cofactor,

```math
C(U)V=U\times V=\tfrac12[UV+VU-(\mathrm{tr}\,U)V-(\mathrm{tr}\,V)U
+(\mathrm{tr}\,U\,\mathrm{tr}\,V-\mathrm{tr}(UV))I].
```

It is commutative, $C(U)$ is self-adjoint, and $`C(I)V=(\mathrm{tr}\,V\,I-V)/2`$ is invertible as a map of $V$. In particular no assumption about commuting momentum and curvature matrices enters here.

To check the bracket, differentiate a metric variation $K_{ij}=\delta h_{ij}$. The terms with derivatives on $K$ in the variation of Ricci are

```math
\tfrac12(\nabla^l\nabla_i K_{lj}+\nabla^l\nabla_j K_{li}
-\nabla^l\nabla_l K_{ij}-\nabla_i\nabla_j\mathrm{tr}\,K).
```

Contract $\delta Y$ against $D$. In the displayed Ricci formula the corresponding multiplier is $D-\tfrac12\mathrm{tr}(D)I$. Replacing the two covariant derivatives by $n_i n_j$ gives exactly $n^T(C(D)K)n$. Commuting the derivatives adds only algebraic curvature terms, which drop out of the antisymmetrized bracket. The metric contractions are covariantly constant. Two integrations by parts in the variation and one in the bracket give gravitational flux
$$\mathcal G^j=\sum_i [C(D)\nabla_i A-C(A)\nabla_i D]^{ij}.$$
For a direct sign check insert $K=MA$ in the differentiated variation, multiply by $N$ and antisymmetrize. Writing $`V=N\,dM-M\,dN`$, the terms are $(C(D)A)^{ij}\nabla_i V_j+2V_j[C(D)\nabla_i A]^{ij}$ up to the antisymmetric derivative of the two lapses, which contracts to zero. Integrate the first term once to recover the displayed difference.

For $F=F(X,R)$ one has $D=-2F_R I$, which reproduces the earlier sign and trace subtraction.

## 2. Inputs from the one-field preparation

Write the two coefficients on the space of point values at fixed metric as
$$G_X(U)=C(D)A_X U-C(A)D_X U,\qquad
G_Y(W)=C(D)A_Y W-C(A)D_Y W.$$
Then the following **two** identities are the hypotheses here for all symmetric $U,W$ and unit $n$:
$$\boxed{G_X(U)=-2\beta U,\qquad n^T G_Y(W)n=0\quad\text{if }Wn=0.} \tag{1}$$
It would be wrong to treat all derivatives of $Y$ as independent. The contracted Bianchi identity imposes $\nabla_iY^{ij}=0$. The transverse tests in (1) avoid that step.

## 3. Rank dichotomy without a prescribed kinetic term

At a point put $U=A_X$, $V=D_X$ and $t=-2\beta$. These are maps $E\to E$ except for the scalar $t$. The first part of (1) is
$$C(D)U-C(A)V=t I_E .\tag{2}$$
Differentiate in the two momentum directions $u,v$ and antisymmetrize. Second derivatives of $A,D$ cancel, and commutativity gives
$$C(Vu)Uv=C(Vv)Uu.\tag{3}$$

We claim $U$ is zero or invertible. Two elementary facts about the cofactor product are useful.

1. For $Z\ne0$ the kernel dimension of $C(Z)$ is at most three. Diagonalize $Z$ by an orthogonal matrix. On the three off-diagonal slots $C(Z)$ has eigenvalues $-z_i/2$ indexed by the omitted axis. On the diagonal slots it has zero diagonal with off-diagonal entries $z_i/2$ indexed in the same way. When all $z_i$ are nonzero the diagonal block has determinant $z_1 z_2 z_3/4$. When one or two are nonzero it has rank two. Thus kernel dimension is respectively 0, 2, 3 for $Z$ of rank 3, 2, 1.
2. A linear space of symmetric matrices every one of which has rank at most one has dimension at most one. Two independent nonzero such matrices are scalar multiples of $uu^T,vv^T$ with independent vectors. Their sum has rank two, even for opposite coefficients.

Suppose $U$ has nonzero kernel and nonzero image. By (2), $V$ is injective on $\ker U$. Thus $M=V(\ker U)$ and $`N=\mathrm{image}\,U`$ have dimensions summing to six. Equation (3) says $M\times N=0$. By the first fact each has dimension at most three, so both have dimension three. Every nonzero element of $M$ then has rank one, contradicting the second fact. The [Lean proof](Rigid.lean) checks this dimension argument for $\beta=1$ given the two kernel facts and the linear identities. Any positive $\beta$ is reduced to this case by rescaling $A,D$ together by $\beta^{-1/2}$.

## 4. Excluding an open branch linear in momentum

Suppose $U=0$ on an open product neighbourhood. Then $A=A(Y)$, $F=A(Y):X+f(Y)$ and $`V=A_Y^*`$ by equality of mixed partials. Equation (2) gives
$$V=-t C(A)^{-1}=A_Y,$$
an invertible self-adjoint map. In particular $V$ depends only on $Y$.

Differentiate $G_Y(W)$ in the momentum direction $u$. Using $C(A)V=-tI_E$ differentiated in $Y$ gives
$$\partial_{X,u}G_Y(W)=C(Vu)VW-C(A)(\partial_{Y,W}V)u=2(Vu)\times(VW).$$
At the point diagonalize $A$. Invertibility of $C(A)$ implies all three eigenvalues of $A$ are nonzero. Set $n=e_3$ and take $W$ supported on the symmetric 12 off-diagonal slot with entries one. Then $VW$ is a nonzero multiple of $W$. Choose $u$ with $Vu=W$. The 33 entry of $W\times W$ is $-1$, contradicting the derivative of the transverse test in (1). No such open branch exists.

## 5. Integrating the full-rank branch

Where $U$ is invertible put $L=VU^{-1}$. Equation (3) becomes
$$(Lu)\times v=(Lv)\times u.$$
Setting $v=I$ shows $L=C(I)^{-1}C(LI)$. Diagonalize $LI$. On the three off-diagonal slots $L$ then multiplies by the three omitted eigenvalues. Two distinct such slots have nonzero cross product, so the three eigenvalues must coincide. Therefore $V=\sigma U$ for a scalar function $\sigma$.

Holding $Y$ fixed, the differentials obey $`d_X D=\sigma\,d_X A`$. Since the components of $A$ are local coordinates in $X$, equality of mixed derivatives forces $d_X\sigma=0$. Consequently $D=\sigma(Y)A+Z(Y)$ locally. Substituting back into (2) gives
$$C(Z)U=t I_E.$$
Thus $U$ depends only on $Y$. Symmetry of the Hessian of $F$ gives $`A_Y=V^*=\sigma U`$, independent of $X$. Commuting the derivatives in $A$ now gives $\partial_Y U=0$. Hence also $Z$ is constant, because $Z\mapsto C(Z)$ is injective. Applying the same mixed-derivative argument in $Y$ to $A_Y=\sigma U$ gives constant $\sigma$.

Spatial covariance implies $Z=cI$ with $c\ne0$. The argument needs only small rotations of the point values inside the neighbourhood. The constant part of $A$ must likewise be isotropic. Thus, setting $`Q(K)=\mathrm{tr}(K^2)-(\mathrm{tr}\,K)^2/2`$, integration yields

```math
\boxed{F=-\frac{t}{c}Q(X+\sigma Y)+\ell\,\mathrm{tr}(X+\sigma Y)+c\,\mathrm{tr}\,Y+c_0.}\tag{4}
```

Indeed the Hessian of $Q$ is $-C(I)^{-1}$, and $F_Y-\sigma F_X=cI$. These constants extend on a connected regular region. Each connected component of the full-rank set has constant invertible $U$ and so is relatively closed by continuity and local connectedness. It is also open. There is a full-rank point by sections 3–4. This rules out a thin exceptional singular set.

## 6. Does the directional dependence describe new physics?

In three dimensions $`\mathrm{tr}\,Y=-R/2`$. On a closed patch or with compactly supported variations, the functional derivative of $`\int\sqrt h\, R`$ with respect to the lower-index metric is $`-\sqrt h\,Y^{ij}`$. Consequently $X\mapsto X+\sigma Y$ lifts to the canonical translation $\pi\mapsto\pi+\delta S/\delta h$ for $S=-\sigma\int\sqrt h R$. It leaves the momentum constraint unchanged by the contracted Bianchi identity. A constant translation by the identity removes the linear trace term by the volume functional. Boundary terms or quantum representations need their own treatment.

With $\gamma=c/2$ on the branch with positive kinetic term for trace-free momenta $c>0$, (4) in the translated momenta is exactly
$$F=\frac{\beta}{\gamma}Q(X)-\gamma R+\text{constant}.$$
This gives the same homogeneous square-root branch as derived in [the rate calculation](Rate.md). The sign and normalization of the gravitational kinetic term and the remaining constant are still free. We did not assume a quadratic kinetic polynomial, time reversal or a scalar-only curvature dependence.

**Scope.** This derivation does not establish the full matter constraint algebra under just one lapse. It uses three spatial dimensions crucially in the cofactor product. It does not select that dimension, rule out additional fields, momentum derivatives or nonlocality, or explain why all required local preparations are possible. Its physical interpretation requires a link from actual measurements to canonical constraint preservation.
