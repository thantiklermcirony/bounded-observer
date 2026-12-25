# What one running clock can force

**R175 · Daniel John Murray · Bounded Observer research programme**  
[Guide](README.md) · [Smooth initial data](Data.md) · [Circulation](Curl.md) · [Alternative with no fixed clock rule](Freedom.md) · [Checks](Checks.md)

The previous gravitational argument compared four different rates of advancing the same spatial slice. It needed enough settings to probe all three spatial directions. Here we require just **one scalar reading** to run at unit normal coordinate rate on an open collection of initial data. There is no second clock with which to adjust the result.

In the smooth canonical model specified below that is enough to recover the Einstein gravitational term on the positive branch, including the exclusion of a hidden circulating current. No nonsingular material kinetic matrix, assumption of spatial reflection symmetry, access to a homogeneous state or analytic continuation is needed on this route. The proof uses a particular dependence of the constraint on spatial curvature and independent variations of **initial data**. A single history or the presence of a tick by itself is insufficient.

## 1. Inputs and conclusion

Use a three-dimensional slice, a dynamical positive spatial metric $h_{ij}$ and symmetric canonical momentum density $\pi^{ij}$. Write $s_h=\sqrt{\det h}$ and $u^{ij}=\pi^{ij}/s_h$. Include finitely many real scalar fields $\phi^A$ with canonical momentum densities $p_A$, $q_A=p_A/s_h$, and positive-gradient convention $k^A=d\phi^A$. Indices are moved with $h$. Capital field labels are independent of spatial indices. No fixed spatial metric, fixed vector or preferred matter basis is supplied. A spatial dimension, metric **variable**, canonical brackets and field types are supplied.

Let the usual spatial transport constraint hold. Assume a smooth scalar constraint in a region where it is solvable for the spatial curvature scalar $R$ with nonzero derivative. In this representative the two equations are

$$
 C=s_h[R+f(u,\phi,q,k;h)]=0,\qquad
 2\nabla_i u^{ij}=\sum_A q_A k^{Aj}.                         \tag{1}
$$

Allow general mixing of all indicated arguments, respecting spatial coordinate covariance, possibly with an orientation. Exclude independent traceless Ricci arguments, higher derivatives, extra fields and external backgrounds. The result concerns this regular chart. Multiplying the constraint by a nonzero function rescales the lapse on its zero set. A physical clock prescription must be translated with that rescaling.

Use compact test functions. In an orthonormal frame with the symmetric trace pairing set

```math
 A=f_u-I\,\mathrm{tr}(f_u),\quad
 J^j=\nabla_i A^{ij}+\sum_A f_{q_A} f_{k^A_j}.
```

Here and below tensor equations are written in such a frame and extended covariantly. Varying $C[N]=\int NC$ and antisymmetrizing gives

```math
 \{C[N],C[M]\}=\int s_h\,(N\,dM-M\,dN)_jJ^j .
```

Indeed the differentiated curvature term in the variation with respect to the lower metric is $s_h(\nabla^i\nabla^j N-h^{ij}\Delta N)$. Pair it with $M f_u$ and integrate once after antisymmetrization. The scalar variation contributes $-\partial_i(s_h N f_{k^A_i})$ paired with $M f_{q_A}$. Undifferentiated lapse terms cancel. For a state-dependent lapse its own variation multiplies the constraint and drops out here. Arbitrary test smearings $M$ now give the equation for first-order preservation at a point,

```math
 2\,dN(J)+N\,\mathrm{div}\,J=0
 \quad\Longleftrightarrow\quad
 \mathrm{div}(N^2 J)=0 \qquad (N\ne0).                         \tag{2}
```

The comparison assumes preservation under one evolution $N$. The test functions $M$ merely localize its error. Spatial transport preserves the zero constraint.

**One rule.** Initially let the lapse be a single smooth nonvanishing local scalar $N(u,\phi,q,k;h)$ for all nearby preparations. Require (2) on the allowed local solutions of (1) with independently variable derivatives. Open sets of the free derivatives suffice since (2) is polynomial in those derivatives at fixed point values. The [existence lemma](Data.md) constructs such solutions. Selecting by an extra equation on the initial derivatives can invalidate this step.

The special rule used for the final implication is unit advance of one fixed reading $T(\phi)$ at zero shift, starting from its actual value at each point. Thus
$$
 1=\partial_t T=N\sum_A T_{,A} f_{q_A}.
$$
Require a nonzero normal response throughout the patch. This is advance along the normal after converting from proper to coordinate time. We impose no spatial synchronization of initial readings. A freely changed shift would add a transport term to this reading and change the test.

**Conclusion.** For the general local rule (2) forces

```math
 f=-\gamma Q(u)-\tfrac12 b(\phi)\,\mathrm{tr}u + m(\phi,q,k;h),
 \qquad Q(u)=\mathrm{tr}(u^2)-\tfrac12(\mathrm{tr}u)^2             \tag{3}
```

with constant $\gamma$. If $\gamma\ne0$, the unit-rate rule forces $J=0$ identically. The resulting scalar constraint then passes the first-order test for **every** lapse on the chart. Section 6 gives the Einstein normalization, sign test and remaining choices. A separate [analytic argument](Freedom.md) can even dispense with specifying the rule when appropriate reference preparations are available.

## 2. The highest derivatives select the gravitational kinetic term

Write $W=N^2J$. At fixed lower derivatives only $N^2\nabla_j\nabla_i A^{ij}$ can supply second derivatives of $u,q$ or third derivatives of $\phi$. Changing the Hessian of any $q_A$ gives $A_q=0$. Changing second derivatives of $u$ by $n\otimes n\otimes U$ with $U$ symmetric and $Un=0$ respects the differentiated divergence constraint. Hence

$$
 n^T A_u[U]n=0\quad\text{for }Un=0.                              \tag{4}
$$

Let $H=f_{uu}$ be the Hessian as a bilinear form on symmetric matrices. Taking $U=xx^T$ gives
$$
 H(xx^T,nn^T-|n|^2 I)=0 \quad (x\cdot n=0).
$$

This already fixes the form. In the six coordinates $(11,22,33,12,13,23)$ a symmetric bilinear form has 21 coefficients. [Transverse.rigid](Transverse.lean) specializes to 20 explicit orthogonal pairs with entries in $`\{-1,0,1\}`$ and proves that the only possibility is

```math
 H(U,V)=a\left[\mathrm{tr}(UV)-\tfrac12\mathrm{tr}U\,\mathrm{tr}V\right].
```

The off-diagonal entries are counted twice in the trace. The Lean parameter is $a/2$. Its converse proves the whole family passes. For a basis-independent proof see [Freedom §4](Freedom.md). These are 20 derivative contractions at each tested state, not 20 observations of the universe.

Undoing the Hessian trace convention gives $`A_u=a\,\mathrm{Id}`$. In the six symmetric coordinates, commuting partial derivatives of $A_r$ shows $\partial_{u_s}a=0$ by choosing $r\ne s$. Thus $A=a(\phi,k)u+B(\phi,k)$. Vary the third derivatives of each scalar along $n^{\otimes3}$. The result
$$
 n^T\left[(\partial_{k^A}a[n])u+\partial_{k^A}B[n]\right]n=0
$$
holds for open $u$. Varying $u$ gives $a=a(\phi)$. For each field suppress its label and put $C_{ij\ell}=\partial B_{ij}/\partial k_\ell$. The condition on $B$ is
$$
 C_{ij\ell}=C_{ji\ell},\qquad
 C_{ij\ell}+C_{j\ell i}+C_{\ell i j}=0.                          \tag{5}
$$
This last condition alone still allows $B=|k|^2 I-kk^T$ for one field. The curvature at the point supplies an additional test.

## 3. Testing changes of curvature at fixed scalar curvature

First, (5) makes $B$ a polynomial in the gradients locally, even for smooth laws. Fix other fields and use $B(x)[p,p]=p^TB(x)p$ for one gradient argument $x$. This expression is constant along a segment from $x$ in direction $p$ by (5). For $x=x_0+t d$ and any vector $y$, compare it with $x_0+y/j$ for $j=1,2,3$ using the direction $p=y-jtd$. Thus
$$
 B(x_0+td)[y-jtd,y-jtd]=B(x_0+y/j)[y-jtd,y-jtd].
$$
Take $y,t$ sufficiently small. The left sides at fixed $t$ are quadratic in $j$ with common constant term $B(x_0+td)[y,y]$. Their combination with weights $3,-3,1$ equals that term. The right sides are quadratic in $t$. Consequently every entry of $B$ is at most quadratic along lines in one gradient variable. Polarization and iteration in the finitely many gradient arguments give a polynomial on a product neighborhood. We may extend identities of these polynomials to zero gradients as algebra. Actual access to zero gradients is unnecessary.

Next keep all point values, $\nabla u,\nabla q$ and scalar Hessians fixed. Alter the metric second derivatives, preserving only $R$ among the curvature data. At a normal origin the sectional curvatures in the coordinate planes can be varied with arbitrary differences and fixed sum. For instance the quadratic metric perturbation $\delta h_{ii}=-d(x^j)^2$ with $j\ne i$ changes just the $ij$ sectional curvature by $d$. Combine two such terms with opposite coefficients. The second derivatives of $u$ can compensate changes to the differentiated momentum constraint by [Data §4](Data.md).

In (2) replace $\mathrm{div}(a u)$ by $`a\,\mathrm{div}\,u+u\,da`$ using (1) before differentiating. No second derivative of $u$ remains. All lower terms in (2), including the derivative of $N$, stay fixed. The only possible change divided by $N^2$ comes from the sum over fields of
$$
 C_{ij\ell}\nabla_j\nabla_i k_\ell
   =\tfrac13 C_{ij\ell}[\nabla_j,\nabla_\ell] k_i .               \tag{6}
$$
To see the factor, interchange $i,\ell$ inside the Hessian of the scalar, then use (5). The second term of the commutator contracts to minus twice the first.

Let $x,y,z$ denote the three rows of gradient values over all field labels. Write $D_x=x\cdot\partial_x$ and similarly for other rows. The coefficient of a unit change in sectional curvature in plane 12 in (6) is
$$
 \tfrac12\left(D_y B_{11}+D_x B_{22}\right).
$$
Indeed the relevant terms are $(C_{112}-C_{211})k_2/3$ and $(C_{221}-C_{122})k_1/3$, with labels summed, and $2C_{211}=-C_{112}$. The three plane coefficients must coincide.

By (5), $B_{11}$ is independent of $x$, $B_{22}$ of $y$, $B_{33}$ of $z$. In the polynomial identity put $x=0$. Equality of the plane coefficients gives
$$
 D_y B_{11}(y,z)=D_z B_{11}(y,z)
  =D_z B_{22}(0,z)+D_y B_{33}(0,y).
$$
Put $y=0$ and then $z=0$. The two terms on the right must vanish separately. Scaling $(y,z)$ from zero now makes $B_{11}$ constant in its arguments. Rotate the frame and polarize to conclude $B$ is independent of every gradient. Covariance leaves $B=b(\phi)I$. The scalar interpolation, contraction and final scaling steps are in [Curvature.lean](Curvature.lean). The [sectional check](planes.py) evaluates the same term by direct Christoffel differentiation, commutation and the two-row formula. For the false correction after (5) and a unit gradient in direction three it gives plane coefficients $0,1,1$. Moving one unit of curvature from plane 12 to 13 at fixed scalar curvature changes the residual divided by the squared lapse by one.

Inverse trace reversal and integration in $u$ now give $f=a(\phi)Q(u)/2-b(\phi)\mathrm{tr}(u)/2 +m(\phi,q,k;h)$.

## 4. Why the coefficient is constant

At fixed point data let $c=\sum_A a_{,A}k^A$. The current has become
$$
 J=u c+F(\phi,q,k),\quad
 F_i=\sum_A\left[m_{q_A}m_{k_i^A}+(a q_A/2+b_{,A})k_i^A\right].
$$
Its weighted version $W=N^2J$ contains no derivatives of $u,q,k$. Vary the first derivatives of $q$ to get $W_q=0$. The terms in $\mathrm{div}W$ with first derivatives of $u$ must factor through their prescribed divergence, since every variation in its kernel is available. Thus there is a spatial vector $l$ such that
$$
 W_u[U]=U l\quad\text{for every symmetric }U.
$$
Indeed a linear functional of three symmetric matrices $(U_i)$ vanishing on the kernel of $\sum_i U_i e_i$ is a functional of this vector. Take one nonzero $U_i$ at a time to get the equation. Since $W_q=0$, $l=W_u[I]$ is independent of $q$. Substituting the divergence from (1), the only remaining explicit term in $\mathrm{div}W$ involving $q$ is $l\cdot\sum_A q_A k^A/2$. Hence $l\cdot k^A=0$ for every field and $l\cdot c=0$.

Write $\lambda=N^2>0$. Differentiation also gives
$$
 U l=\lambda U c+\lambda_u[U] J.
$$
If $l\ne0$, restrict to matrices $U$ annihilating $c$. Their images $U l$ span a space of dimension at least two since $l\perp c$. The right side stays in the line spanned by $J$. Therefore $l=0$. If $c\ne0$, unrestricted $U c$ spans three dimensions and the same equality is impossible. Thus $c=0$ identically. Open gradients imply $da=0$, proving (3) with $\gamma=-a/2$. Moreover $W$ is independent of $u$ even when the original lapse was allowed to depend on it.

## 5. Why the clock matters

Only $W(\phi,k)$ remains. Variation of each scalar Hessian gives $\partial W_i/\partial k^A_j=-\partial W_j/\partial k^A_i$. Differentiating repeatedly alternates output and differentiated spatial slots. The third derivative is zero since it alternates in four slots in dimension three. Spatial covariance and the remaining divergence condition leave precisely
$$
 W=\tfrac12\sum_{A,B}\Omega_{AB}(\phi) k^A\times k^B,\qquad
 \Omega_{AB}=-\Omega_{BA},\quad d\Omega=0 .
$$
This is a possible circulation. The detailed derivation is in [Curl §1](Curl.md). It needs no inverse momentum Hessian. There is no such term for one scalar. For multiple labels, [Curl §§2–3](Curl.md) uses the mixed derivatives of the same Hamiltonian to eliminate it for $\gamma\ne0$ with one fixed reading $T(\phi)$ running at unit rate or with a lapse depending only on field values. [Feedback](Feedback.md) locates the exceptional dependence on clock speed and tilt. [A separate mechanical test](Balance.md) can eliminate it without knowing the local rate rule. These are alternative inputs.

A counterexample with zero gravitational coefficient is $f=q_1+\det(k^1,k^2,k^3)$. The first field runs at unit rate under $N=1$ and $J=k^2\times k^3$ is divergence free. It lacks the quadratic gravitational kinetic term. A different counterexample with a positive coefficient and a gradient-sensitive lapse appears in [Curl](Curl.md). A single nonzero number on a clock display would miss both distinctions.

## 6. Normalization and interpretation

With $J=0$ the matter equation is
$$
 \sum_A m_{q_A}m_{k^A}=\sum_A(\gamma q_A-b_{,A}) k^A.
$$
Vary $q_A$ at fixed gradients. A positive ratio of the derivative on the left to a nonzero component of $k^A$ selects $\gamma>0$. For $\gamma\ne0$ set $a=-2\gamma$ and make the canonical momentum shift

```math
 u'=u+(b/a)I,\qquad q'=q+2\,db/a.
```

This adds the functional derivatives of $\int 2s_h b/a$ to the momenta and preserves the spatial generator. Completing the square gives $f=-\gamma Q(u')+\widetilde m$, where $\widetilde m=m(\phi,q'-2db/a,k;h)+3b^2/(4a)$.

On the positive branch write $\kappa=\sqrt\gamma$. Rescale the constraint by $-1/\kappa$ and put $H=-\widetilde m/\kappa$. Then

```math
 \boxed{
 C_{\rm norm}/s_h=\kappa Q(u')-R/\kappa+H,\qquad
 \sum_A H_{q'_A}H_{k^A}=\sum_A q'_A k^A .}
```

This is the Einstein canonical gravitational term and a material condition. Conversely the current before rescaling is $`-\gamma(2\,\mathrm{div}\,u'-\sum_A q'_A k^A)`$, so after rescaling the scalar bracket gives exactly the spatial generator with shift $`h^{-1}(N\,dM-M\,dN)`$. No assumption about that full bracket away from the constraints entered the test.

The relative sign of gravity and positive matter energy, the coupling strength, an additive vacuum term and many choices of matter remain. Even $H=\sqrt{(1+q'^2)(1+|k|^2)}$ obeys the material equation while supporting scalar fluctuations with squared speed $1/(1+q'^2)$ at zero gradient. Recovering the local constraint does not select the observed particles or guarantee global evolution.

The result concerns smooth solutions of the initial constraints and first-order preservation. It does not prove one material clock can actually be prepared and operated everywhere with the included dynamics. In particular, normalizing the rate by choosing coordinates is legitimate only when evolution with that choice is consistent. Using this as an input to the theorem makes its cost explicit.

## Context

The canonical reconstruction problem goes back at least to [Hojman, Kuchař and Teitelboim](https://doi.org/10.1016/0003-4916(76)90112-3). Other work studies [closure in a nonprojectable theory](https://arxiv.org/abs/1010.5531), [consistent matter couplings](https://arxiv.org/abs/1811.02467) and [modified Hamiltonian constructions](https://arxiv.org/abs/1905.02000). Those papers illustrate why the allowed data, extra constraints and choice of time must be specified. The present hypotheses do not exclude those wider possibilities. No priority claim is made.
