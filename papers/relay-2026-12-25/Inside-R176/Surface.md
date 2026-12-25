# A running scalar and the whole spatial Ricci tensor

**R176 · Local classification on the constraint surface**  
[Guide](README.md) · [Exact algebra checks](surface.py) · [Recorded run](surface.txt)

Give the law access to every component of spatial curvature. Allow any smooth mixing with the momentum of the metric and the readings, momenta and spatial gradients of scalar fields. Even with these freedoms there is a way to expose the gravitational law. Solve the scalar constraint for the **momentum of a running reading**. This leaves the six components of curvature and the six components of metric momentum independently variable at a point.

On a branch with a nonzero response to momentum transport, the apparent mixing reduces to a change of representative and two canonical shifts. The positive sign test then gives the Einstein kinetic and curvature terms. The test can use two rate prescriptions for **the same** reading. They replace a demand that every rate work from the start. The calculation also exhibits an exact quadratic-curvature alternative when the momentum response vanishes.

## 1. Model and result

Use a dynamical positive metric $h$ on a three-dimensional spatial patch, its canonical momentum $\pi$, finitely many real scalar fields $\phi^a$ and their momenta $p_a$. Write
$$
 \rho=\sqrt{\det h},\qquad u=\pi/\rho,\qquad q_a=p_a/\rho,\qquad
 k^a=d\phi^a,\qquad Y=\mathrm{Ric}-\tfrac12 R h .
$$
Use the canonical Poisson bracket, $R$ positive on a round sphere and the constraints

```math
 \rho F(u,Y,\phi,q,k;h)=0,\qquad 2\,\mathrm{div}\,u=\sum_a q_a k^a .
```

Indices are moved by $h$. All matrix calculations use orthonormal frames at a point. The scalar $F$ is smooth and spatially covariant, with an orientation allowed. There are no higher derivatives or other fields or background tensors. No homogeneity, analyticity, material Hessian test, separation of matter or rank condition on $F_Y$ is imposed.

Restrict to a local open chart where $F_{q_0}\ne0$. A regular reading $T(\phi)$ can be used as the coordinate $\phi^0$ by the corresponding canonical change of scalar variables. Let $r$ denote the momenta other than $q_0$. Use the equivalent representative
$$
 G=q_0+H(u,Y,\phi,r,k;h).
$$
The lapse for this representative is the coordinate rate of $\phi^0$ at zero shift. Require first-order preservation on an open family of local initial data admitting the variations in §3. Either of the following tests suffices for the classification where $(t,s)\ne(0,0)$, with the coefficients defined in §3.

* Every lapse preserves the constraint to first order, equivalently $J=0$ on these data.
* At zero shift the two prescriptions $N=1$ and $N=b(\phi^0)$ both preserve it, where $b$ and $b'$ are nonzero on the interval. For instance test unit advance of $\phi^0$ and unit advance of a smooth regraduation with derivative $1/b$. Both apply to the same initial preparations, without synchronizing the clocks first.

The second test is a stronger input than a single specified evolution. Only the first derivatives of the relative rates enter. A constant change of units would give no additional information.

There is an equivalent pointwise test for the transport branch. In the solved chart take the pair $(H_u,H_Y)$ and differentiate it in the six independent $u$ directions. If these seven pairs are linearly independent the transport result holds. Conversely the transport result forces this independence. This uses no preparation with a preferred eigenvalue pattern. Section 9 proves the criterion even at possible branch boundaries.

**Transport branch.** Wherever $t\ne0$, after canonical shifts and a nonvanishing change of representative the answer is

```math
 -\frac{\epsilon}{c}\,Q(u')+c\,\mathrm{tr}Y+\widetilde m(\phi,q',k;h)=0,
 \qquad Q(X)=\mathrm{tr}(X^2)-\tfrac12(\mathrm{tr}X)^2 ,
```

```math
 \sum_a\widetilde m_{q'_a}\widetilde m_{k^a}
       =-\frac{\epsilon}{2}\sum_a q'_a k^a,\qquad
 \epsilon=\mathrm{sign}(t),\quad c\ne0\ \text{constant}.
```

The shifts are $u'=u+\sigma Y+a(\phi)I$, $`q'=q+2\,d_\phi a`$, with **constant** $\sigma$. A positive matter flux coefficient selects $\epsilon=-1$. Multiply by $\sqrt2$ and write $\kappa=\sqrt2/c$ to get

```math
 \kappa Q(u')-R/\kappa+\mathcal H_{\rm mat}=0,\qquad
 \sum_a(\mathcal H_{\rm mat})_{q'_a}(\mathcal H_{\rm mat})_{k^a}
       =\sum_a q'_a k^a .
```

The opposite relative sign remains possible without the sign input. Neither the coupling, the material Hamiltonian nor the vacuum term is fixed.

**Curvature branch.** Where $t=0$ and $s\ne0$ the answer instead has the form

```math
 -\frac{\epsilon}{c}Q(Y)+d(\phi)\,\mathrm{tr}Y+c\,\mathrm{tr}u+m(\phi,q,k;h)=0,\qquad
 \sum_a m_{q_a}m_{k^a}=c\sum_a d_{,a}k^a,\quad \epsilon=-\mathrm{sign}(s).
```

Here $c$ is again a nonzero constant. The flux has zero derivative with respect to material momentum. The vanishing of both coefficients, the absence of a running reading and the physical choice of a rate test are separate issues.

## 2. Current and change of representative

On the space $E$ of real symmetric three-by-three matrices use the trace pairing and the symmetric cofactor polarization
$$
 C(U)V=U\times V=\tfrac12\left[UV+VU-(\mathrm{tr}U)V-(\mathrm{tr}V)U+
    ((\mathrm{tr}U)(\mathrm{tr}V)-\mathrm{tr}(UV))I\right].
$$
It is commutative, $C(U)$ is self-adjoint and $L=C(I)^{-1}$ acts by $LX=(\mathrm{tr}X)I-2X$. Set $A=G_u$, $D=G_Y$. For the moment $G$ may be any representative. At fixed metric define the matrix-valued one-form
$$
 \Omega=D\times dA-A\times dD .
$$
The current and bracket with compact test functions are

```math
 J^j=\sum_i[D\times\nabla_i A-A\times\nabla_i D]^{ij}
             +\sum_a G_{q_a}G_{k^a_j},\qquad
 \{C_G[N],C_G[M]\}=\int\rho\,(N\,dM-M\,dN)\cdot J,
 \quad C_G[N]=\int\rho N G .
```

Indeed, for a lower-metric perturbation $K$, contracting the differentiated variation of $Y$ with $D$ and replacing $\partial_i\partial_j$ by $n_i n_j$ gives $n^T C(D)K n$. Insert $K=MA$, multiply by $N$ and antisymmetrize. With $`V=N\,dM-M\,dN`$ the terms are $(D\times A)^{ij}\nabla_i V_j+2V_j(D\times\nabla_i A)^{ij}$. Integration by parts gives the difference above. The gradient variation of each scalar contributes $-\partial_i(\rho N G_{k^a_i})$ paired with $M G_{q_a}$. Undifferentiated lapse terms cancel. This is the R57 bracket with the scalar terms retained.

The preservation test is $\mathrm{div}(N^2J)=0$ for a given nonzero lapse, by localization in $M$. Varying the lapse and its first derivatives independently would require $J=0$. In the two-rate test subtraction gives
$$
 \mathrm{div}J=0,\qquad K\cdot J=0,\qquad K=k^0
$$
in the representative $G=q_0+H$, which we use henceforth. If a defining function is multiplied by a nonvanishing smooth factor $f$, the current on solutions scales by $f^2$. Derivatives multiplying the constraint or its spatial derivative vanish, and the two derivatives of $f$ inside the cofactor difference cancel. The lapse must be divided by $f$ to keep the same rate. This also covers state dependence in the prescriptions, since the variations of the lapse itself multiply the constraint. The regular implicit function theorem and division in the $q_0$ coordinate justify the passage from $F$ to $G$.

## 3. Which derivatives are free

In normal coordinates at a point take $u,Y,\phi,r,k$ in open sets, with $q_0=-H$. Every $Y$ is attainable by choosing $h=e^{2w}I$ with $w=dw=0$ at the point, giving $Y=-\partial^2w+I\Delta w$. The metric, $\phi$ and $r$ profiles can now be fixed freely. In the momentum constraint prescribe $u^{22}-u^{11},u^{33}-u^{11},u^{23}$ as smooth functions. The remaining unknown $U=(u^{11},u^{12},u^{13})$ satisfies
$$
 \partial_1 U+B^2\partial_2 U+B^3\partial_3 U=S(x,U)
$$
where $B^j$ has ones at $(1,j),(j,1)$ and zeros elsewhere. All dependence on prescribed derivatives and on $H$ is in the smooth source. This is the constant-principal-part symmetric hyperbolic construction of R175, Data §§3–4, using the [local existence theorem of Métivier](https://www.math.u-bordeaux.fr/~gmetivie/NLO2008.pdf#page=23). Choose the tangential data to prescribe their jets. Differentiation of the equations determines exactly the remaining normal derivatives. This realizes the indicated compatible variations by smooth local solutions. The auxiliary spatial Cauchy direction has no dynamical interpretation.

At fixed lower values change $\nabla u$ by $n\otimes V$ with $Vn=0$, or $\nabla^2u$ by $n^{\otimes2}\otimes V$ at fixed first derivatives. These variations preserve the required divergence equations at the tested orders. For $Y$ the same changes come from the cubic or quartic metric increments $P(n\cdot x)^j/j!$, $j=3,4$, with unit $n$. In the plane perpendicular to $n$ the resulting $V$ is $(\mathrm{tr}(P_\perp)I_\perp-P_\perp)/2$, which ranges over every symmetric transverse block. The contracted Bianchi identity gives $\mathrm{div}Y=0$. A change in $\nabla Y$ can require a compensating higher jet of $u$, irrelevant for $J$. The Hessians of $r$ and third coordinate derivatives of $\phi$ are free as well, since they leave the first derivative of the momentum constraint unchanged.

Write $T=\Omega_u$ or $\Omega_Y$. Testing the highest derivatives in $\mathrm{div}J$ and the first derivatives in $K\cdot J$ gives
$$
 n^T T[V]n=K^T T[V]n=0\qquad(Vn=0).
$$
Take $V=xx^T$. First the block of $T[V]$ on $x^\perp$ vanishes. Thus $T[V]=xw^T+wx^T$ for some $w$. For $K\cdot x\ne0$ the second test gives $w$ parallel to $x$. Extend by continuity in $x$ and in the gradient $K$ across zero. A linear endomorphism sending every $xx^T$ to a multiple of itself is scalar. Apply it to the coordinate axes and their pairwise sums and differences to see this. Free Hessians of $r$ give $\Omega_r=0$. Consequently
$$
 \boxed{\Omega_u=t I_E,\qquad \Omega_Y=s I_E,\qquad\Omega_r=0.}
$$
Both $t$ and $s$ may initially depend on all the arguments. The coefficient $t$ measures how the metric part of the bracket responds to a change of momentum divergence. The $s$ term contracts with the identically zero divergence of $Y$. Finally the free third derivatives and Hessians of each scalar give
$$
 n^T\Omega_{k^a}[n]n=K^T\Omega_{k^a}[n]n=0.                 \tag{1}
$$
In deriving these equations $q_0$ and its derivatives are already eliminated. Treating $q_0$ as an independent derivative here would add spurious conditions.

## 4. The normalized tensor calculation

Work first where $t\ne0$. Define
$$
 \lambda=\sqrt{|t|},\quad \epsilon=\mathrm{sign}(t),\quad
 P=A/\lambda,\quad B=D/\lambda,\quad
 \omega=B\times dP-P\times dB=\Omega/|t|.
$$
Then $\omega_u=\epsilon I_E$, $\omega_Y=\eta I_E$ with $\eta=s/|t|$, and $\omega_r=0$. In the $u,Y$ variables
$$
 \beta=P:du+B:dY,\qquad \lambda\beta=d_{u,Y}H,\qquad
 d_{u,Y}\beta=-d_{u,Y}\log\lambda\wedge\beta .                 \tag{2}
$$
Thus $d_{u,Y}\beta$ has rank at most two. This is the integrability information retained when the rescaled pair ceases to be an exact gradient.

### A rank dichotomy

With $U=P_u$, $V=B_u$,
$$
 C(B)U-C(P)V=\epsilon I_E,\qquad
 (Vx)\times(Uy)=(Vy)\times(Ux) \quad(x,y\in E).               \tag{3}
$$
The second identity follows by differentiating the first in two momentum directions and antisymmetrizing. The R57 rank argument works here even though symmetry of $U$ was lost.

For $Z\ne0$, $C(Z)$ has rank at least three, with equality only for rank-one $Z$. Diagonalize $Z$. The off-diagonal slots have eigenvalues $-z_i/2$ indexed by the omitted axis. The diagonal block has zero diagonal and off-diagonal entries $z_i/2$ indexed the same way, with determinant $z_1z_2z_3/4$ and rank two when singular. Suppose $U$ had intermediate rank. The spaces $V(\ker U)$ and $`\mathrm{im}\,U`$ annihilate one another under $\times$, and their dimensions sum to six by injectivity of $V$ on $\ker U$. Each therefore has dimension three. Each nonzero element must then have rank one. Two independent real symmetric rank-one matrices already have a sum of rank two. This contradiction proves $U$ is zero or invertible.

The zero case cannot hold on an open patch. Otherwise $V=-\epsilon C(P)^{-1}$ there, independent of $u$. Differentiate $\omega_Y[W]=\eta W$ in the $u$ direction $x$ and use the $Y$ derivative of $C(P)V=-\epsilon I_E$ to obtain
$$
 (\partial_u\eta[x])W=2 C(P_Y[W])Vx .
$$
As a function of $x$ the left side has rank at most one. Thus $P_Y=0$. But then the mixed block $`B_u-P_Y^*`$ of $d_{u,Y}\beta$ is invertible, contradicting (2). The invertible case is dense.

### Recovering one shift

Where $U$ is invertible let $T=VU^{-1}$. Then $(Tx)\times y=(Ty)\times x$. Setting $y=I$ gives $T=L C(TI)$. Diagonalize $TI$. The three off-diagonal slots are eigenvectors of $T$ with the omitted eigenvalues of $TI$. Products of distinct off-diagonal slots are nonzero, so these eigenvalues agree. Thus $V=\sigma U$. In the local coordinates $P$ at fixed other arguments, $`d_u B=\sigma\,d_u P`$ forces $\partial_u\sigma=0$ by commuting derivatives in distinct directions. Hence
$$
 B=\sigma P+Z,\qquad C(Z)U=\epsilon I_E,\qquad P=Uu+M,
$$
with $Z,U,M$ independent of $u$. In particular $U$ is now self-adjoint and $Z$ is nonsingular.

Let $z$ be a direction in $Y$ or $r$. Differentiating $C(Z)U=\epsilon I_E$ yields
$$
 \omega_z=C(Z)M_z-C(Z_z)(2P-M)-\sigma_z P\times P .
$$
For fixed $z$ this belongs to the line through the chosen $Y$ direction, or vanishes for $r$. Since $P$ ranges over an open set, each polynomial degree must lie in that line. The cofactor $P\times P$ spans $E$ as $P$ varies, by its invertible derivative $2C(I)$ at $I$. This kills $\sigma_z$. The linear term has rank at least three unless $Z_z=0$. Thus $U,Z,\sigma$ depend at most on $\phi,k$, and $M_r=0$. The equation $C(Z)M_Y=\eta I_E$ gives $M_Y=\tau U$, $\tau=\eta/\epsilon=s/t$. Mixed $Y$ derivatives in the six independent coordinates show that $\tau$ is independent of $Y$ too. Now the mixed block of (2) is $(\sigma-\tau)U$. Its rank forces
$$
 \sigma=s/t,\qquad X=u+\sigma Y,\qquad P=UX+M_0(\phi,k).
$$
The identity $V=(s/t)U$ extends by continuity throughout $t\ne0$. At a zero of $U$ it would also give $V=0$, contradicting (3). Hence the computation applies at every point of this chart.

## 5. Excluding gradient-dependent shifts

If one starts with $J=0$, independent symmetric field Hessians already give $\Omega_{k^a}=0$. Indeed the coefficient tensor is symmetric in the matrix indices and skew in the contracted matrix index and the gradient index. Repeating the interchanges gives its own negative. The ensuing argument works with only the weaker conditions (1).

Take $z$ to be variation of $k^a$ in direction $n$. Direct differentiation gives

```math
 \omega_z=C(Z)(M_0)_z-C(Z_z)(2P-M_0)
                 +\epsilon\sigma_z Y-\sigma_z P\times P .
```

Here $P$ and $Y$ vary independently. In $K^T\omega_z n=0$ the free $Y$ forces $\sigma_z=0$ wherever $K\ne0$. The coefficients linear in $P$ from the two equations (1) give
$$
 C(nn^T)Z_z=0,\qquad C(K\odot n)Z_z=0,\qquad
 x\odot y=(xy^T+yx^T)/2.
$$
The first says $Z_z=n\odot w$ for some $w$, by restriction to $n^\perp$. The second gives $(K\times n)\odot(n\times w)=0$ up to a nonzero factor, now with vector cross products. For $n$ not parallel to $K$ this forces $Z_z$ into the line through $nn^T$. By continuity it holds for all $n$. A **linear** function of $n$ in that line for all $n$ is zero, by taking sums of independent directions. Thus $Z_k=0$.

It remains to remove $k$ from $T=C(Z)M_0$. Fix a label $a$ and put $D_a[n]=\partial_{k^a}T[n]$. Equations (1) say $D_a[n]n$ is perpendicular to both $n$ and $K$. On the patch $K\ne0$ this implies
$$
 D_a[n]=w_a(n\times K)^T+(n\times K)w_a^T .                 \tag{4}
$$
To verify it, align $K$ with the third axis. The first two components of the quadratic $D_a[n]n$ solve $n_1 p_1+n_2 p_2=0$ and the third vanishes. Hence the vector is $(w_a\cdot n)(n\times K)$ with a linear factor. The displayed symmetric matrix has exactly this contraction. Its uniqueness follows from the symmetric and skew interchange argument above. The coefficients $w_a$ are smooth locally by solving this constant-rank linear system.

For the clock label $a=0$ write $w=w_0$ and differentiate in $K=k^0$ with other gradients fixed. Commuting derivatives of (4) gives
$$
 w_n\odot(m\times K)-w_m\odot(n\times K)+2w\odot(m\times n)=0,
 \qquad w_n=\partial_K w[n].
$$
Take $K=\ell e_3$, $n=e_1$, $m=e_2$ in an oriented orthonormal frame at the point. Pairing twice with $K$ first gives $K\cdot w=0$ identically. Hence $K\cdot w_n=-n\cdot w$. Applying the displayed matrix to $2K$ gives $-3\ell w=0$. Thus $T$ is independent of $K$. For any other label, $D_a[n]n$ is then independent of $K$ and perpendicular to every nearby $K$. It vanishes, so $D_a=0$. Continuity covers the zero-gradient locus.

With only $\phi$ left, spatial covariance makes $Z=c(\phi)I$, $M_0=d(\phi)I$. This also holds on local patches by infinitesimal rotations, since these coefficients have no remaining spatial arguments. We have proved
$$
 P=\frac{\epsilon}{c}LX+dI,\qquad B=\sigma P+cI,\qquad
 \sigma=\sigma(\phi),\quad c\ne0 .
$$

## 6. Back to a defining function

The partial gradient of

```math
 \mathcal B=-\frac{\epsilon}{c}Q(X)+d\,\mathrm{tr}X+c\,\mathrm{tr}Y
```

in $u,Y$ is exactly $(P,B)$. It never vanishes, since $B-\sigma P=cI$. By (2), $H$ is constant along the local levels of $\mathcal B$ at fixed other variables. In a submersion chart write

```math
 H=H_0(\mathcal B,\phi,r,k;h),\qquad (H_0)_{\mathcal B}=\lambda>0 .
```

Invert the constraint $q_0+H_0=0$ in $\mathcal B$ to get the equivalent representative $`F_*=\mathcal B+m(\phi,q,k;h)`$. It has $m_{q_0}=1/\lambda$ on the surface. The two-rate conditions on its current are $`K\cdot J_*=0`$, $`\mathrm{div}(J_*/m_{q_0}^2)=0`$.

For this representative the gravitational coefficients in $u,Y$ are $\epsilon I_E,\epsilon\sigma I_E$. The $\phi^a$ coefficient is
$$
 W_a=\epsilon \sigma_{,a}Y
       -2\epsilon\frac{c_{,a}}{c}X
       +(c d_{,a}-d c_{,a})I-\sigma_{,a}P\times P .
$$
Consequently

```math
 J_*=\sum_a W_a k^a+\frac{\epsilon}{2}\sum_a q_a k^a+
                        \sum_a m_{q_a}m_{k^a}.
```

At fixed $\phi,q,k,X$ the scalar equation fixes only $\mathrm{tr}Y$. Vary its traceless part. Since $K^T Vw=0$ for every traceless symmetric $V$ and nonzero $K$ implies $w=0$, the projection $`K\cdot J_*=0`$ forces $\sum_a\sigma_{,a}k^a=0$. Independent gradients force $d_\phi\sigma=0$. Next vary $X$ arbitrarily, adjusting $\mathrm{tr}Y$. This forces $d_\phi c=0$ by the same argument. The full residual is now

```math
 J_*=\sum_a m_{q_a}m_{k^a}+\sum_a(c d_{,a}+\epsilon q_a/2)k^a .       \tag{5}
```

For $s\ne0$ we can run §§4–5 with $Y,u$ interchanged. This exchanges the two partial gradients and negates $\Omega$. The resulting ratio $t/s$ is constant wherever nonzero by the transport calculation just given. At its zeros its differential also vanishes by continuity from the nonzero set or on the interior of the zero set. Hence on a connected $s\ne0$ patch containing a zero of $t$ we have $t=0$ throughout. The swapped calculation gives $\epsilon=-\mathrm{sign}(s)$, $X=Y$, $\sigma=0$ and $`F_*=-\epsilon Q(Y)/c+d\,\mathrm{tr}Y+c\,\mathrm{tr}u+m`$. Undoing the exchange negates only the gravitational part of the current. The derivative term proportional to $\mathrm{div}Y$ is zero. Vary $Y$ freely, compensating with $\mathrm{tr}u$. The $K$ projection forces $c$ constant, leaving

```math
 J_*=\sum_a m_{q_a}m_{k^a}-c\sum_a d_{,a}k^a .                     \tag{6}
```

## 7. The projection and the circulation

When the input was $J=0$, (5) or (6) already vanishes. We finish the two-rate argument explicitly, adapting R175, Curl §§1–2. Use field columns $v=m_q$, $l_i=m_{k_i}$ and $`k_i=(k_i^a)_a`$, with $\nu=v^0\ne0$. For constants $\gamma$ and field columns $\zeta(\phi)$ both cases have the form

```math
 (J_*)_i=v\cdot l_i+(\zeta-\gamma q)\cdot k_i,\qquad
 C=J_*/\nu^2,\qquad \mathrm{div}C=0,\quad K\cdot C=0 .
```

Here $C$ denotes a vector and the only products $\times$ in this section are vector products. In (5) $\gamma=-\epsilon/2$, in (6) $\gamma=0$.

Independent variations of all $\nabla q$ are now available at fixed field Hessians and conversely. For clarity, vary $\nabla u$ and $\nabla Y$ by transverse terms $n\otimes V$, $Vn=0$, to control $\nabla q_0$ in the solved chart. At least one of $G_u,G_Y$ is nonzero. Its pairing with some transverse $V$ is nonzero for an open set of directions $n$, since rank-one matrices span $E$ and each has a perpendicular direction. These changes therefore span all three components of $\nabla q_0$. They can compensate changes induced by varying $\nabla r$ or field Hessians.

The divergence condition gives $C_q=0$ and $\partial C^i/\partial k_j^a=-\partial C^j/\partial k_i^a$. Commuting higher derivatives shows alternation between the output index and each differentiated spatial index. Third derivatives in the gradients vanish in three dimensions. The polynomial thus obtained locally has no constant or linear term by proper rotation covariance, since there is no invariant vector or skew matrix. Its quadratic part is
$$
 C=\tfrac12\sum_{a,b}\Theta_{ab}(\phi)k^a\times k^b,\qquad
 \Theta_{ab}=-\Theta_{ba} .
$$
The additional identity $K\cdot C=0$ removes every coefficient with both labels different from zero by independence of the triple products. Thus $C=K\times L_0$ with $L_0=\sum_{b\ne0}\Theta_{0b}k^b$.

At fixed $\phi$ set $X_i=l_i\cdot\partial_q+v\cdot\partial_{k_i}$ and $U_j=\Theta(v,k_j)$. Mixed partials give

```math
 X_i v=\partial_q(J_*)_i+\gamma k_i,\qquad
 X_i l_j=\partial_{k_j}(J_*)_i-(\zeta-\gamma q)\delta_{ij}.
```

Substitute these into the derivative of $`(J_*)_j`$. One obtains

```math
 X_i(J_*)_j-X_j(J_*)_i=\gamma(k_i\cdot l_j-k_j\cdot l_i)=0
```

by infinitesimal rotations of $m$. Since $X_i C=e_i\times U$ and $`J_*=\nu^2 C`$, the antisymmetric identity gives $(X\nu)\times C=\nu U$ where $`(X\nu)_i=X_i\nu`$. The first derivative identity and $C_q=0$ now give
$$
 \nu U=\gamma K\times C .                                      \tag{7}
$$
When $\gamma=0$, this gives $U=0$. But $U=\nu L_0-(\sum_{b\ne0}\Theta_{0b}v^b)K$, so $C=0$.

For $\gamma\ne0$, suppose $C\ne0$ at a point. Take a fixed nonzero direction $d$ perpendicular to $K$ and $C$ there and set $X_d=\sum_i d_i X_i$. At that point
$$
 X_d\nu=0,\qquad X_d C=d\times U=0,\qquad
 X_d K=\nu d,\qquad X_d U=\gamma C\times d .
$$
The last identity uses $X_d v=\gamma\sum_i d_i k_i$ and $\Theta(v,v)=0$. Differentiate (7) along $X_d$ to get $\nu\gamma C\times d=\nu\gamma d\times C$. This is impossible. Hence in both branches the two rates imply the entire current vanishes.

## 8. Shifts, converse and genuine alternatives

For (5) set $a=c d/\epsilon$. The shifts in §1 are canonical. The functional

```math
 -\sigma\int\rho R+2\int\rho\,a(\phi)
```

has metric and field gradients $\rho(\sigma Y+aI)$ and $`2\rho\,d_\phi a`$ for compact variations, with indices raised on $Y$. Adding this differential to the momenta preserves the symplectic form. The divergence constraint transforms as required by $\mathrm{div}Y=0$. Completing the square gives

```math
 \widetilde m(\phi,q',k)=m(\phi,q'-2\,d_\phi a,k)-
                         \frac{3\epsilon a^2}{2c}.
```

Equation (5) with $`J_*=0`$ becomes exactly the transport flux in §1. Conversely that flux cancels $`\epsilon\,\mathrm{div}\,u'`$ in the shifted variables. Equation (6) with $`J_*=0`$ likewise suffices on the curvature branch. Thus the forms listed pass every lapse test on their regular charts.

The alternative $`F=q_0+c\,\mathrm{tr}u+\alpha Q(Y)`$ with $c\alpha\ne0$ makes the point sharply. Its metric current is $`c\alpha\,\mathrm{div}Y=0`$, and the scalar contribution vanishes. The clock runs. The scalar constraint is preserved, even for arbitrary lapse. Its coefficient $t$ is zero, so it gives no ordinary momentum transport. Preservation alone does not select the Einstein branch.

On an open patch with $t=s=0$, the example $F=q_0+Q(u+\sigma Y)$ with constant $\sigma$ has $D=\sigma A$ and zero current. It is reducible to a law without spatial derivatives by a canonical shift. The full class at $t=s=0$ is left open.

## 9. A pointwise rank test, including branch boundaries

Write $f=(A,D)$, and let $R_u$ be the dimension of the span in $E\oplus E$ of $f$ and the six directional derivatives $f_u[e_i]$ for any basis of $E$. Define $R_Y$ similarly. Everything is evaluated **on the solved surface**. Rescaling $f$ by a nonzero function leaves these spans unchanged. In either test of §1 the following hold at every point,
$$
 R_u=7\quad\Longleftrightarrow\quad t\ne0,\qquad
 R_Y=7\quad\Longleftrightarrow\quad s\ne0 .
$$
On the transport branch, use the rescaled pair $(P,\sigma P+cI)$. Its $u$ derivatives span the six-dimensional graph $(V,\sigma V)$, since $P_u$ is invertible. The pair itself lies outside that graph. Its $Y$ derivatives are $\sigma$ times the $u$ derivatives. Thus $R_u=7$ and $R_Y$ is seven or one according as $\sigma=s/t$ is nonzero or zero. On the curvature branch exchange the factors and obtain $R_Y=7$, $R_u=1$.

We need care at an isolated or boundary zero of both coefficients. At any such point $dt=ds=0$. For if $dt\ne0$, the implicit function theorem gives an adjacent connected open half-neighborhood with $t\ne0$. There $\sigma=s/t$ and $c$ from §5 are constant, locally by §6 and therefore on the half-neighborhood. Throughout it
$$
 t=\epsilon\left(\frac{\mathrm{tr}(D-\sigma A)}{3c}\right)^2 .
$$
The right-hand side extends smoothly and vanishes at the boundary point. Its derivative must vanish there, contradicting $dt\ne0$ by continuity. If $ds\ne0$, use the analogous half-neighborhood with $s\ne0$. The ratio $t/s$ is constant there by §6, and the same square formula holds with the roles exchanged and sign adjusted. When both coefficients are nonzero on that half-neighborhood one can instead apply the displayed formula and $s=\sigma t$ with constant nonzero $\sigma$. This also contradicts $ds\ne0$.

At fixed $\phi,k$ the one-form $\Omega$ and its exterior derivative now vanish in the $u,Y,r$ directions at every doubly zero point. Thus any two elements of the span of $f$ and **all** its $u,Y,r$ derivatives obey $D_1\times A_2=D_2\times A_1$. Project that span onto the first factor. The image and the second components in the kernel annihilate each other under $\times$. If both are nonzero, each has dimension at most three by §4. If either vanishes, the total dimension is again at most six. This proves the rank test without excluding boundary zeros by assumption.

## 10. A smooth boundary where the clock keeps running

One might expect that if $t$ is nonzero on some preparations, smoothness and a running clock would keep it nonzero throughout the connected chart. There is an exact obstruction. Take one scalar, $w=|k|^2$, $B=Q(u)+\mathrm{tr}Y$, and define
$$
 B=z+wz^3,\qquad H(B,w)=z^2\sqrt{1+2wz^2},\qquad G=q_0+H(B,w).
$$
The cubic has a unique real root for every $w\ge0$ with $\partial B/\partial z=1+3wz^2>0$. The clock chart is smooth throughout and $G_{q_0}=1$. Put $D_0=\sqrt{1+2wz^2}$. Direct implicit differentiation gives
$$
 H_B=2z/D_0,\qquad H_w=-z^4/D_0,\qquad
 t=-H_B^2,\qquad s=0 .
$$
Indeed $B$ has metric current $`-\mathrm{div}\,u`$, and composing with $H$ multiplies it by $H_B^2$ even when that factor vanishes. On the constraint the complete current is
$$
 J=(-H_B^2 q_0/2+2H_w)k=(H_B^2H/2+2H_w)k=0 .
$$
One way to find the example is to set $g=H^2$. The last cancellation asks for $g_w=-g_B^2/8$. Starting at $g(B,0)=B^4$ gives the cubic above by characteristics.

For $B\ne0$ the positive transport branch is selected. At $B=0$ both metric gradients vanish, the scalar clock continues to advance and the full lapse test still passes. Hence neither connectedness nor arbitrary lapse preservation allows a regular transport theorem to be extended through every preparation. This illustrates a boundary in the space of initial data. It makes no claim about reaching it in dynamical evolution.

**Scope.** The calculation concerns local first-order preservation on an open class of initial data. It extends the allowed spatial curvature dependence to the full Ricci tensor at the cost of a second rate prescription on the weaker test route. It supplies no derivation of the canonical field content, the dimension, the spatial transport constraint, a choice of matter, global evolution or empirical selection of the sign and branch. The companion [single-clock argument](Control.md) tests a different set of hypotheses. The exact checks below audit finite algebra used in the proof. They do not certify the smooth classification in a proof assistant.

[Exact checks](surface.py) · [Output](surface.txt)
