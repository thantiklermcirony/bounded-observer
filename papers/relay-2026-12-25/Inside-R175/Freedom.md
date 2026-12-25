# A single running lapse on a neighborhood can fix the gravity law

**R175 · Local canonical gravity** · [Guide](README.md) · [Exact checks](freedom.py) · [Results](freedom.txt)

A clock might compensate an inconsistency at one point by changing how rapidly it runs nearby. Can it do this everywhere in a small room? There is a test at preparations where the inconsistency starts at high order in distance. The first nonzero term has to pass a divergence test on its own. That test removes most of the apparent freedom to adjust the clock.

**Result.** In the analytic scalar-curvature class of R174, a single continuously differentiable lapse, nonzero at the center and preserving the constraints to first order throughout some neighborhood for each of the preparations below, suffices to recover the full zero-current identity. This holds under spatial reflection symmetry, or with at most two scalar fields, or under a weak rank condition on the matter response. There is no common bound on lapse derivatives, no minimum neighborhood size and no requirement that two lapses work for the same data.

Two exceptions locate the cost. Choosing a lapse separately at each point is insufficient even for one ordinary scalar with positive small-signal stiffness. With spatial orientation allowed, a degenerate matter sector can support a circulating current that passes the stronger neighborhood test. In that example one scalar can advance at unit coordinate rate while two others stay fixed.

This is a written theorem about local analytic initial data. A lapse sets the rate of normal advance of a spatial slice. The comparison does not assume a physical laboratory can realize all the specified data or implement a lapse without further matter.

## 1. Setting and claim

Use a three-dimensional dynamical positive spatial metric $h$, its volume density $s$, the symmetric canonical momentum per volume $u=\pi/s$, and $l$ real scalar fields $\phi^A$ with canonical momenta per volume $q_A=p_A/s$ and gradients $k^A=d\phi^A$. Use the usual canonical brackets and spatial transport generator. Raise indices with $h$ and work in orthonormal frames for the displayed algebra.

As in R174 take a spatially covariant analytic scalar constraint regular in scalar curvature, solved locally as

```math
 C=s[R+f(u,\phi,q,k;h)]=0,\qquad
 2\,\mathrm{div}\,u=\sum_A q_A k^A .
```

Allow all mixing of these arguments and optionally spatial orientation. Exclude background tensors, derivatives beyond those displayed, other fields and dependence on the independent traceless Ricci tensor. Multiplication of the constraint by a nonzero regular factor just rescales the allowed lapse on the constraint surface.

Use the trace pairing on symmetric tensors. Define

```math
 A=f_u-I\,\mathrm{tr}(f_u),\qquad
 J^j=\nabla_i A^{ij}+\sum_A f_{q_A} f_{k_j^A}.
```

For smeared constraints the bracket is the volume integral of $`(N\,dM-M\,dN)(J)`$. The metric variation of the curvature term gives the derivative terms $s(\nabla^i\nabla^jN-h^{ij}\Delta N)$. Pair with $M f_u$ and antisymmetrize, then integrate once. The matter variation gives $-\partial_i(sN f_{k_i^A})$ paired with $M f_{q_A}$. Algebraic terms cancel. Testing against arbitrary compactly supported $M$ gives the first-order preservation equation

```math
 2\,dN(J)+N\,\mathrm{div}\,J=0
 \quad\Longleftrightarrow\quad
 \mathrm{div}(N^2 J)=0 \quad (N\ne0).                         \tag{1}
```

The shift acts by spatial transport. Its contribution vanishes on the constraints.

Assume an open chart including $u=\alpha I$, $k=0$ and open variations in $\phi,q,\alpha$. Require the neighborhood test for the special local solutions constructed in §2. Use any one of these three conditions.

* The scalar function $f$ respects spatial reflections.
* $l\le2$.
* At **one** isotropic preparation with $k=0$, the space spanned by $v=f_q$ and the image of the matrix $f_{qq}$ has codimension at most one in the space of field velocities. An invertible momentum Hessian suffices, including at a stationary state.

The rank condition then persists on an open neighborhood. We prove $J=0$ identically on the constraint data of that chart. The identity extends on the connected analytic branch in the free jet variables. The endpoint is the separated gravitational term and material flux law in §7. The sign still requires a physical test.

## 2. Test data and the leading term

A key fact about (1) requires only a $C^1$ lapse. If the analytic current has no terms below homogeneous spatial degree $d\ge1$ about a point, then its degree-$`d`$ part $J_d$ satisfies

$$
 \partial_j J_d^j=0.                                             \tag{2}
$$

Indeed $N(0)\ne0$. The derivatives of the lapse and the connection contribute only at order $d$ or higher in (1). The coefficient of order $d-1$ must vanish. Equation (2) is a polynomial identity on the tangent space, so it can be evaluated in any direction.

In a conformal coordinate chart let $h=e^{2w}\delta$, with $w=dw=0$ at the origin. This just selects a family of data for testing the law. Take

$$
 u=\alpha h^{-1}+T,\quad
 T(x)=P(x)+O(|x|^4),\quad
 \phi^A(x)=\phi^A_0+\psi^A(x),\quad k^A=d\psi^A.
$$

Here $P$ is any homogeneous cubic symmetric matrix polynomial with $\partial_iP^{ij}=0$, and the $\psi^A$ are any homogeneous quartics. Use $q$ constant initially. One test will also use an arbitrary linear variation of $q$. All amplitudes can be restricted to open small ranges, since the resulting identities are polynomial in the amplitudes.

**Existence on the constraint surface.** Prescribe the tangential block of $T$ to be that of $P$ and prescribe $T^{1j}=P^{1j}$ on $x^1=0$. Solve the momentum equations for $\partial_1 T^{1j}$. Solve the curvature equation for $\partial_1^2w$ using $R=e^{-2w}(-4\Delta w-2|dw|^2)$, with vanishing initial $w,\partial_1 w$ on the plane. Introducing the first derivatives of $w$ as variables gives a first-order analytic system in normal form. The tangential derivatives of $w$ evolve by commuting them with $\partial_1$. The [Cauchy–Kowalevski theorem](https://math.jhu.edu/~dodson/Math632_HyperbolicPDE-LectureNotes.pdf#page=11) gives local solutions. The difference $T-P$ has zero initial data for its free normal components and zero tangential block. Its divergence source contains $q k/2$ of order at least three and connection terms linear in $T$, with connection vanishing at the origin. Comparing coefficients through cubic order gives $T-P=O(|x|^4)$. The same equations admit $T=0$, constant $\phi$ and freely specified $q$ when $k=0$.

**What these polynomials let us vary.** Evaluate the homogeneous identities at a unit vector $y$. Values of $P(y)$ and $d\psi^A(y)$ are arbitrary. For $P$ use $(\Delta g) I-\partial^2g$ with a homogeneous quintic $g$. Its Hessian at $y$ is arbitrary and trace reversal is invertible. In coordinates with $y=e_3$, multiply each transverse monomial of degree at most two by the power of $x^3$ needed to reach degree five. The same construction gives arbitrary gradients of quartics.

For any $n$ perpendicular to $y$ we can also vary the following derivatives while keeping lower derivatives fixed.

* Vary the first or second derivative of $P$ by $n^{\otimes j}U$ for $j=1,2$ and symmetric $U$ with $Un=0$. Take the double curl $P^{ab}=\epsilon^{aic}\epsilon^{bld}\partial_i\partial_l F_{cd}$ with $F=M(n\cdot x)^{j+2}(y\cdot x)^{3-j}/(j+2)!$. The two alternating contractions on $M$ give any such $U$, since crossing with nonzero $n$ is invertible in its transverse plane.
* Vary the Hessian or third derivative of $\psi^A$ by $n^{\otimes j}$ for $j=2,3$ using $(n\cdot x)^j(y\cdot x)^{4-j}/j!$.

The direction $y$ can be chosen after prescribing one or two transverse directions. In three dimensions a unit vector perpendicular to both always exists. The homogeneous tests use the metric at the marked point, without requiring flat physical geometry.

## 3. How to separate two orders of the current

At $T=k=0$ covariance gives $A=b(\alpha,\phi,q)I$ and $f_k=0$. In the constant-field test with $T=0$, take the first derivatives of $q$ zero and the Hessians arbitrary. Here $J=\nabla b$ and $J(0)=0$. Equation (1) gives $\Delta b=0$ there for every Hessian, hence $b_q=0$ for each nearby $\alpha,\phi,q$.

Hold $\alpha$ fixed as expansion center. Expand analytic functions in **total degree in $T,k$** with coefficients depending on $\phi,q$. Write $A_r$ for the term of degree $r$. We will prove $A_1=aT$ with $a=\partial_\alpha b$ and every higher term zero. In particular $a_q=0$. Define

```math
 \begin{aligned}
 D &= A-bI-aT,\\
 G &= \sum_A \left[
      \frac a2 q_A k^A + a_{,\phi^A}\,T k^A
        + b_{,\phi^A} k^A + f_{q_A} f_{k^A}\right].
 \end{aligned}
```

Then exactly $`J=\mathrm{div}\,D+G`$ on the momentum constraint. The tensor $D$ and vector $G$ have no constant terms. We prove by induction on $r\ge1$ that $D_r=G_r=0$ as functions of the coefficient variables. The argument for each step is local in those variables.

1. Suppose all smaller terms vanish. On the cubic data with constant $q$, the current starts no earlier than spatial degree $3r-1$. Its part of that degree is the ordinary divergence of $D_r(P,d\psi)$ with frozen coefficients. By (2) we have
$$
 \partial_i\partial_j D_r^{ij}(P,d\psi)=0.                        \tag{3}
$$
Section 4 proves this forces $D_r=0$.
2. The next unknown differentiated tensor starts no earlier than degree $3(r+1)-1=3r+2$. Thus the order $3r$ of $J$ comes only from $G_r$. Equation (2) now gives
$$
 \partial_j G_r^j(P,d\psi)=0.                                      \tag{4}
$$
Sections 5 and 6 prove $G_r=0$.

The order gap is important. Variations of the metric from its point value start in degree two, those of $\phi$ start in degree four, and the correction to $P$ starts in degree four. None contributes to the first coefficient in either step. The spare degree $3r+1$ is used in §6. We vary only cubic and quartic leading data even as the Taylor degree $r$ of the candidate law rises.

## 4. The double divergence test

At fixed values of $T,k$, write $`L=(D_r)_T`$. Varying the second derivatives of $P$ in (3) gives

$$
 n^T L[U]n=0 \quad\text{whenever } Un=0.                          \tag{5}
$$

The subtracted term $aT$ also has zero contraction here. Use the adjoint with the trace pairing. The symmetric matrix $`S(n)=L^*(nn^T)`$ has zero transverse block, so $S(n)=nz^T+zn^T$ for some $z$ depending on $n$. Each diagonal entry $S_{ii}(n)$ is a quadratic polynomial vanishing at $n_i=0$. It is divisible by $n_i$. Hence on the dense set where all $n_i$ are nonzero, the entries $z_i=S_{ii}/(2n_i)$ are linear forms. Polynomial continuation gives

$$
 L[U]=B U+U B^T
$$

for a single matrix $B$. For instance if $z=B^T n$, contraction with $nn^T$ gives this formula directly.

The inverse trace reversal $`P_0(X)=X-\tfrac12 I\,\mathrm{tr}X`$ makes $P_0 L$ self-adjoint. Indeed the Taylor term of $f_u$ is obtained by differentiating the degree $r+1$ term of a scalar with respect to $T$, and the subtracted linear term has the same symmetry. Write $B=S+\Omega$ with symmetric $S$ and skew $\Omega$. Comparing the two pairings with $I$ and arbitrary traceless $U$ gives $2\langle S,U\rangle=-\langle S,U\rangle$, so $S$ is scalar. On traceless symmetric matrices the commutator with $\Omega$ is skew-adjoint and now must also be self-adjoint. Thus $\Omega$ commutes with every traceless symmetric matrix and is zero. Consequently $L$ is a scalar multiple of the identity operator.

In the six independent coordinates of $T$, equality of mixed partials forces this scalar to be independent of $T$. To see it, differentiate any diagonal derivative with respect to a different coordinate, and commute the derivatives. Thus $D_r=\sigma(k)T+B_r(k)$. Varying the third derivatives of any $\psi^A$ gives $n^T(\partial_{k^A}D_r[n])n=0$. The part depending on the arbitrary value of $T$ forces $\partial_{k^A}\sigma=0$. Homogeneity eliminates $\sigma$ for $r>1$. For $r=1$ take $T=\delta\alpha I,k=0$. The subtraction $a=\partial_\alpha b$ removes this coefficient exactly.

**Eliminating $B_r(k)$.** Polarize this degree-$`r`$ polynomial into a symmetric multilinear map on $r$ gradient slots. Insert a field-label vector times a spatial vector $p_i$ in each slot. Denote the resulting symmetric matrix by $W$. These inputs span by multilinearity.

* Vary the third derivative in any one slot along $p_i$ while fixing the values in the others. Equation (3) gives $p_i^T W p_i=0$.
* For distinct slots vary the two Hessians by $p_i p_i^T$ and $p_j p_j^T$. Take the mixed difference of (3). The two orders of differentiation give $2p_i^T W p_j=0$. Both variations can use the same $y$ by §2. Polarization allows independent copies even if field labels agree.

For $r\ge3$, tuples spanning three dimensions are dense, so $W=0$. For $r=2$ use spatial covariance. For fixed label inputs the bilinear symmetric-matrix output on $p,q$ is a combination of $(p\cdot q)I$ and $pq^T+qp^T$. To verify this even with orientation allowed, consider the four-index coefficient in an orthonormal frame. Half turns require an even number of each index. Signed axis permutations leave only pair patterns, and a rotation taking the first basis vector to $(e_1+e_2)/\sqrt2$ equates the all-equal entry to the sum of the three pair entries. Output symmetry equates the two crossed coefficients. Testing $p\perp q$ kills the crossed term by the mixed contraction. Testing $p=q$ kills the scalar term. For $r=1$ the only invariant three-index tensor under oriented rotations is alternating, by half turns and signed permutations. Its symmetric matrix output vanishes. This proves (3) forces $D_r=0$.

## 5. The first divergence test

Let $`L=(G_r)_T`$ at arbitrary values. Varying first derivatives in (4) gives $n\cdot L[U]=0$ whenever $Un=0$. As above $`L^* n=nz^T+zn^T`$, now linear in $n$. Dividing the diagonal entries by $2n_i$ gives constants, hence $L[U]=U v_1$ for some vector $v_1$ independent of $U$.

Mixed derivatives give $`U\,d_T v_1[V]=V\,d_T v_1[U]`$. Setting $U=I$ gives $d_T v_1[V]=V w$ for a vector $w$. Thus every commutator of symmetric matrices annihilates $w$. Taking a diagonal projector and a symmetric off-diagonal pair gives each elementary rotation generator, so $w=0$. We have $G_r=T v_1(k)+g_r(k)$. Vary a scalar Hessian along $n$ and isolate the term linear in $T$. This gives $`n\cdot T\,d_{k^A}v_1[n]=0`$ for every symmetric $T$. Since $T n$ can be any vector, $v_1$ is independent of $k$. There is no invariant constant spatial vector. Hence $G_r=g_r(k)$.

Polarization and variation of one Hessian at a time give $p_i\cdot g_r(p_1,\ldots,p_r)=0$ in every slot, with field labels suppressed. Spanning tuples kill all $r\ge3$. For $r=1$ a rotation-invariant linear map is scalar and the same contraction kills it. At $r=2$ the alternating spatial tensor survives. Write the resulting term as

```math
 G_2=\tfrac12\sum_{A,B} c_{AB}(\phi,q)\, k^A\times k^B,\qquad c_{AB}=-c_{BA}.          \tag{6}
```

Two independent gradients can carry this current without local divergence in flat frozen coefficients. This is where a scalar contraction argument on its own would stop.

## 6. How the Hamiltonian and matter response remove the curl

Evaluate (6) at $T=0$ in the definition of $G$. The scalar $f$ has no linear term in $k$ at an isotropic metric momentum. Its cubic term is necessarily a sum of determinants

```math
 \tfrac16 D_{ABC}\, k^A\cdot(k^B\times k^C)
```

with $D$ alternating in the field labels. This follows from the three-index rotation argument in §4. Only the constant part $v=f_q$ at $k=0$ times the derivative of the cubic term can contribute to degree two in $f_q f_k$. Hence $c_{AB}=\sum_C v_C D_{CAB}$. In particular

$$
 c(v,s_1)=0\quad\text{for every field-label vector }s_1 .
$$

Reflections or fewer than three fields already force $D=0$. In the remaining case use the following extra test.

Fix $q_0$ and put $v_0=v(\phi_0,q_0)$. Keep this vector fixed in the profiles. Choose

```math
 q=q_0+\eta\,\ell(x),\qquad
 \phi=\phi_0+v_0\,P_1(x)+s_1\,P_2(x),
```

where $\ell$ is any linear form and $P_1,P_2$ homogeneous quartics. The momentum constraint still permits the data of §2. At this stage $D_1=D_2=G_1=0$ throughout an open set of coefficients. The differentiated tensor can enter only from degree eight. In degree six the current is zero because $c(v_0,s_1)=0$. Its degree-seven term is exactly

```math
 \ell(x)\,(d_q c[\eta])(v_0,s_1)\,\nabla P_1\times\nabla P_2 .
```

The cross product of two gradients has zero divergence. Applying (2), with arbitrary $d\ell$ and arbitrary gradient values at $y$, gives $(d_q c[\eta])(v_0,s_1)=0$. Differentiating the identity $c(v,s_1)=0$ in the coefficient variable $q$ now gives $c(f_{qq}\eta,s_1)=0$. Thus the kernel of the alternating form $c$ contains the span of $v$ and the image of $f_{qq}$. An alternating form supported on a quotient of dimension at most one vanishes. This proves $G_2=0$ on the required open set and completes the induction.

This argument does not need a stationary clock. If $v_0=0$, the original contraction with the cubic term already gives $c=0$ at that point. The calculation of the response directions also remains valid.

## 7. Recovering the gravitational term

Analyticity now gives $A=a(\phi)u+\beta(\phi)I$, with $\beta=b-\alpha a$ in the fixed expansion chart, and $G=0$. Integrate the inverse trace reversal to obtain

```math
 f=\tfrac a2 Q(u)-\tfrac{\beta}2\,\mathrm{tr}(u)+m(\phi,q,k;h),
 \qquad Q(u)=\mathrm{tr}(u^2)-\tfrac12(\mathrm{tr}u)^2 .
```

In $G$ the only remaining dependence on $u$ is $u\sum_A a_{,\phi^A}k^A$. Independent gradients and metric momenta force $a$ constant. With $\gamma=-a/2$, the remaining equation is

```math
 \sum_A m_{q_A}m_{k^A}=\sum_A(\gamma q_A-\beta_{,\phi^A})\,k^A.     \tag{7}
```

This proves $J=0$ for **every** local constraint datum on the branch. The earlier assumptions about the lapse have disappeared from the result. Analytic continuation uses the ordinary identity principle in the free variables. A smooth function with all Taylor coefficients zero need not vanish on a neighborhood, so this argument alone gives no smooth analogue. No stability under measurement error is implied.

For $a\ne0$ use the canonical shift $u'=u+(\beta/a)I$, $q'=q+2d\beta/a$ generated by adding the functional derivative of $\int 2s\beta/a$ to the momenta. It preserves the spatial constraint. Complete the square and write $\widetilde m=m(\phi,q'-2d\beta/a,k;h)+3\beta^2/(4a)$. On the $\gamma>0$ branch, set $\kappa=\sqrt{\gamma}$ and $H=-\widetilde m/\kappa$. Multiplying the scalar constraint by $-1/\kappa$ gives

```math
 \boxed{\frac{C_{\mathrm{norm}}}{s}=\kappa Q(u')-\frac R\kappa + H,\qquad
        \sum_A H_{q'_A}H_{k^A}=\sum_A q'_A k^A.}
```

This is the canonical Einstein gravitational term and the material flux identity of R174. Conversely (7) makes the current vanish on the constraints, so every regular lapse passes the first-order test. A positive measured coefficient of $k^A$ in the $q_A$ derivative of (7) selects the indicated sign. The zero and negative cases otherwise remain. This theorem leaves the coupling strength and the material Hamiltonian open.

## 8. Two boundaries of the result

### A pointwise choice can hide an ordinary scalar error

Take one scalar, $\gamma,\lambda>0$ and

$$
 f=-\gamma Q(u)+q^2/2+\gamma |k|^2/2+\lambda q^4 |k|^4 .
$$

Its matter Hessian is positive near the origin. On the constraints

$$
 J=qk\left[(1+4\lambda q^2|k|^4)(\gamma+4\lambda q^4|k|^2)-\gamma\right].
$$

The current is nonzero whenever $q,k$ are both nonzero. At every zero the first derivatives of $J$ also vanish. Thus each point in isolation admits a nonzero lapse value and some first derivative solving (1). Away from zeros one may set $d\log |N|=-(\mathrm{div}J)J^\flat/(2|J|^2)$ at that point. This formula specifies a derivative at one point only. For regular data with $q=x^1$ and $k=dx^1$ at a normal origin, the current starts as $4\lambda\gamma(x^1)^3 e_1$. The leading divergence is nonzero, violating (2). Such data follow from the same local equations as §2, this time prescribing a linear field. No smooth nonzero lapse on a neighborhood works for them.

### An oriented current can survive a whole patch

Here the codimension allowance is sharp. Use three fields labeled $0,1,2$ on an oriented slice, $\gamma>0$ and $\lambda\ne0$. Let

```math
 \begin{aligned}
 w&=\sqrt{1+\gamma |k^0|^2},\qquad v_0=w,\qquad
 v_a=\gamma(k^0\cdot k^a)/w\quad(a=1,2),\\
 D&=k^0\cdot(k^1\times k^2),\\
 f&=-\gamma Q(u)+\sum_{A=0}^2 q_A v_A+\lambda D/w .
 \end{aligned}
```

The matter dependence on $q$ is linear. At zero gradients the span in §1 has dimension one and codimension two. Define the three-component derivative $\mathcal D=\sum_A v_A\partial_{k^A}$. Direct differentiation gives

$$
 \mathcal D v_C=\gamma k^C,\qquad
 \mathcal D(D/w)=\frac{k^1\times k^2}{w^2}.
$$

For the second identity use
$|k^0|^2(k^1\times k^2)+(k^0\cdot k^1)(k^2\times k^0)+(k^0\cdot k^2)(k^0\times k^1)=D k^0$.
The terms proportional to $q_A k^A$ cancel against the metric divergence. Thus

```math
 J=\lambda\,\frac{k^1\times k^2}{w^2},\qquad N=w.
```

Then $N^2J$ is divergence-free on every such slice. The metric volume tensor is covariantly constant and the Hessians of the two fields are symmetric. The current itself is generically nonzero, so the unrestricted lapse identity fails. One can even use the shift $-\gamma (k^0)^\sharp$ in the convention $\dot\phi^A=N v_A+\mathrm{shift}\cdot k^A$. The first label advances at unit coordinate rate, the other two stay fixed. A regular field with the usual term $(q_3^2+\gamma |k^3|^2)/2$ can be added. It cancels its own contribution to $J$ and keeps the codimension two.

The example violates reflection symmetry for ordinary scalar labels and lacks a positive quadratic momentum cost for its three special fields. The unit coordinate reading uses a compensating shift. With zero shift, unit advance of the first field would instead require $N=1/w$. The [clock analysis](Curl.md) distinguishes those conditions and exhibits a regular oriented exception on a domain excluding zero gradients. The present example disproves an unrestricted inference from the lapse test. It gives no evidence for such matter in nature.

## 9. Scope of the replay

The [script](freedom.py) checks finite linear restrictions, polynomial test data, the matter response obstruction and both exceptions in exact rational examples. For the two gradient slots the matrix test has rank 51 of 54 **before** spatial covariance. The three surviving directions are $b(p\times q)^T+(p\times q)b^T$ for arbitrary fixed $b$. Each obeys the contractions and their dependence on $b$ is injective, as $p\times q$ ranges over all vectors. Proper rotation covariance, with no extra prescribed vector, removes them. In contrast the vector test leaves the genuine rotation-covariant cross product of §5.

The script does not prove analytic existence, continuation, the induction over all degrees or physical availability. The operational question has become more precise. Does the same model admit these families of prepared local solutions and regular evolution throughout a neighborhood, including the stress of the devices used to prepare them?
