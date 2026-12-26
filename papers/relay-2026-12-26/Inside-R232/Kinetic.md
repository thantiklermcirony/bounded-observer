# Can a single smooth gas identify the local metric law?

**Daniel John Murray · The Bounded Observer · R232 · Mathematical draft for review**

[Overview](README.md) · [Exact rational checks](kinetic.py) · [Results](kinetic.txt)

## Result

A cold gas with a tiny spread of velocities has a different mathematical capacity from a perfectly cold stream. Its velocity distribution can carry **every finite derivative of stress allowed by conservation**, even when the gas contributes arbitrarily little energy at the central event. The cost in spatial detail diverges as that spread goes to zero.

Use the R231 gravitating recorder and **one smooth collisionless massive species**. No extra scalar, Maxwell or dust species are required. In four dimensions with signature $+---$, put $G=\mathrm{Ric}-Rg/2$ and define the following open cone of symmetric covariant tensors at fixed metric.

```math
 \mathcal C_g=\{T:\ \exists q\in\mathbb R,\quad
 T-qg\succ0,\quad \mathrm{tr}_g T-2q>0\}.
```

Here $\succ0$ means positive on every nonzero vector. It introduces no background inner product.

**Realization.** A finite metric jet of any order $r\ge2$ occurs at a regular event of this local Einstein system with positive gas on an open momentum set **if and only if** $G\in\mathcal C_g$. A jet specifies derivatives through the stated order at one point. For fixed two-jet the central recorder stress and gas profile can be held fixed as all higher derivatives vary.

**Identification.** Let $E[g]=T^r+S'$ be any competing smooth natural symmetric finite-order pure metric equation in the same units, with the same recorder. Let the hidden stress $S'$ be conserved on solutions and positive semidefinite as a bilinear form. Any nonnegative kinetic distribution meets this sign condition. If the competitor admits every regular local phase history of the Einstein system above, then

$$
 E[g]=G[g]\qquad\text{on every finite jet over }\mathcal C_g.
$$

This uses **one direction of record inclusion**. The alternative may reassign the hidden matter. We need no divergence identity away from the attainable sector. With only weak energy in place of positive semidefiniteness the general conclusion weakens to $E=aG+bg$, $a\ge1$, $b\ge0$. Sections 5 and 6 separate these hypotheses and give sharp limitations.

These are conditional mathematical statements. The metric setting, dimension, recorder dynamics, kinetic matter, conservation, regularity and access to all the specified local preparations are physical inputs. The result identifies a law relative to a reference family. It supplies no empirical evidence that nature provides that family.

## 1 · What the recorder fixes

Write $W=\sum_{i=0}^{13}\Phi_i^2$, $K=\sum_i d\Phi_i\otimes d\Phi_i$, $B=5n^{4/3}/4$. The apparatus has a unit future velocity $U$, number density $n>0$, and the equations

```math
 \begin{aligned}
 (\Box_g+1+n)\Phi_i&=0,\qquad \nabla_a(nU^a)=0,\\
 \rho_f&=n+B+nW/2,\qquad p_f=B/3,\\
 T^f&=(\rho_f+p_f)U^\flat\otimes U^\flat-p_f g,\qquad
 \nabla^a T^f_{ab}=n\sum_i \Phi_i\partial_b\Phi_i,\\
 T^r&=T^f+K+\tfrac12(W-\mathrm{tr}_g K)g .
 \end{aligned}
```

The two exchange terms cancel in the divergence of $T^r$. In material coordinates $(t,y)$ with comoving labels $y$, the counter and thirteen pointers satisfy $U(t)=\Phi_0^2$, $U(\theta_i)=\Phi_i^2$. A record is the history of the pointers in this chart up to common relabelling. Assume all fields nonzero locally. Subtracting the reference wave equation gives, for $r_i=\Phi_i/\Phi_0$,

$$
 r_i^2=\partial_t\theta_i,\qquad
 \partial_a(M^{ab}\partial_b r_i)=0,\qquad
 M=\frac{\sqrt{|\det g|}}{\sqrt{g_{tt}}}g^{-1}.
$$

Require the thirteen rows of symmetric second and first derivatives of the ratios to have rank thirteen. These rows determine the ten entries of $M$ and the four entries of its divergence jointly up to a multiplier. In comparing two solutions, $M$ and its divergence must both scale by the same function $f$. Hence $`M\,df=0`$ and $f$ is constant. With $D=M^{-1}$ one has $g=D_{tt}D/|\det D|$, leaving $\tilde g=s^2g$ with constant $s>0$.

The counter gives $\tilde\Phi_i=\pm s^{-1/2}\Phi_i$, the wave equation gives $1+\tilde n=s^{-2}(1+n)$, and $\tilde U=s^{-1}U$. The two number laws yield $(s^{-2}-1)\nabla_a U^a=0$. Nonzero expansion somewhere on the patch completes regularity and forces $s=1$. Thus matching records fix **both** $g$ and $T^r$ on a patch. The proof needs common mass calibration, ideal local histories and the specified recorder equations.

## 2 · Exact stress cone

For the gas take unit rest mass, future momentum $P$, invariant fibre volume $d\pi$, and smooth nonnegative density $f$ with compact momentum support and a positive open part. Its stress $`S=\int fP^\flat\otimes P^\flat\,d\pi`$ is positive definite because a linear functional vanishing on an open part of the unit mass shell vanishes identically. Also $`\mathrm{tr}_g S=\int f\,d\pi>0`$. For $T=T^r+S$ choose $`q=(W-\mathrm{tr}_gK)/2-p_f`$. Then

```math
 T-qg=K+(\rho_f+p_f)U^\flat\otimes U^\flat+S\succ0,\qquad
 \mathrm{tr}_g T-2q=W(1+n/2)+n+2B/3+\mathrm{tr}_g S>0.
```

Conversely fix $T\in\mathcal C_g$, a witnessing $q$ and an orthonormal frame with $U=e_0$. Choose any fixed smooth positive open profile of the kind below, scaling its central stress $S$ down as needed. Choose $n>0$ small. The second equality determines $W>0$. The first then determines $K\succ0$ by continuity as $n,S\to0$.

To realize these values, choose the fourteen field values as a vector of norm $\sqrt W$ with all components nonzero. In its orthogonal complement choose four gradient columns with Gram matrix $K$. Complete these five columns to a basis of fourteen by the three mixed and six spatial second derivative columns. These are free initial derivatives of the fields and their velocities in Gaussian coordinates. The wave equations determine the remaining second time derivatives. Multiplication of all fields by the reciprocal reference and a common coordinate change act invertibly on full jets including values. Deleting the constant reference row and the value column after division leaves the required rank thirteen. Prescribe the spatial derivative trace of the fluid velocity to ensure nonzero expansion at the central event. This uses only first metric derivatives there. Analytic initial profiles with these data are immediate from polynomials and velocity normalization.

The cone is open and convex by projection of the joint strict inequalities in $(T,q)$. Every member satisfies strict dominant energy. Indeed the decomposition just constructed has a strictly dominant fluid, a future massive gas and canonical scalar stresses with nonnegative potential. For each scalar the flux bound in a timelike rest frame follows from $2|ab|\le a^2+b^2$, and the null case follows by continuity. Strict null positivity ensures a rest frame by minimizing $T(u,u)$ on the future unit hyperboloid, since the value goes to infinity in every asymptotically null direction. With spatial pressures sorted $p_1\le p_2\le p_3$, the exact test in that frame is

```math
 -p_1<q<\min\{\rho,(\rho-p_1-p_2-p_3)/2\}
 \quad\text{for some }q,\quad\text{equivalently}\quad
 \rho>\max\{-p_1,p_2+p_3-p_1\}.
```

All strictly dominant isotropic pressures pass. Some anisotropic ones fail. For example $(\rho,p_1,p_2,p_3)=(1,-0.8,0.5,0.7)$ fails strictly. This is the price in two-jet coverage for removing auxiliary fields from R231.

## 3 · One species, all finite derivatives

Work first on an analytic target metric with the prescribed finite jet, obtained by a local Taylor polynomial. Use its Gaussian chart $g=d\tau^2-h_{ij}dx^i dx^j$, with central $h=I$. Gaussian time $\tau$ is distinct from the counter. Use velocity labels $v$ in a fixed cube $[-w,w]^3$ with $`0<w<1/\sqrt3`$. Let $\omega$ be a smooth probability density supported there, flat at the boundary and positive in the interior. Take affine geodesic velocities and weights

$$
 p(0,x,v)=(1,v),\qquad d(0,x,v)=\delta\omega(v)(1+b(x,v)),\qquad b(0,v)=0,\qquad \delta>0,
$$

```math
 p^a\nabla_a p^b=0,\qquad \nabla_a(dp^a)=0,\qquad
 S^{ab}=\int d\,p^ap^b\,d^3v .
```

Only the initial function $b$ will change. It is analytic in $x$, polynomial in $v$. Positivity holds on a small enough patch. All these labels together encode a single distribution.

**Mass-shell check.** Put $\ell^2=g(p,p)>0$, $P=p/\ell$, $D=d\ell^2$. Since $\ell$ is constant on each trajectory, $P$ is unit geodesic and $\nabla_a(DP^a)=0$. At each event the map from $v$ to the three spatial components $P^i$ is initially invertible with inverse $v^i=P^i/P^0$. It remains injective and nonsingular on a short patch by compactness and smooth dependence. More explicitly the initial map at the origin is $v/\sqrt{1-|v|^2}$ with positive definite derivative bounded below by the identity. The symmetric derivative stays positive on the cube, giving injectivity by integrating along segments. In these coordinates $`d\pi=\sqrt{|\det g|}\,d^3P/P_0`$. Set

```math
 f(\tau,x,P)=\frac{D\,P_0}{\sqrt{|\det g|}\,|\det(\partial P^i/\partial v^j)|}
```

on the image and extend by zero. The flat factor $\omega$ is transported multiplicatively, making the extension smooth. The stress above is exactly the mass-shell moment. For each compactly supported test function on the shell, integrate its derivative along the geodesic flow against $`f\,d\pi\,d\mathrm{vol}_g`$. Changing to $v$ gives zero by the continuity equation for each $DP$. The shell measure is invariant by Hamiltonian volume preservation for $g^{ab}P_aP_b/2$ restricted by a delta function to the future mass shell. Thus this is the weak and hence smooth Vlasov equation. See [Rendall on Einstein–Vlasov evolution](https://arxiv.org/abs/gr-qc/9604001) for the kinetic setting.

**Stress derivatives.** Write $Z^{ab}=G^{ab}-(T^r)^{ab}-S^{ab}$ on the fixed target. Its central value vanishes by section 2. If derivatives below order $m\ge1$ vanish, differentiate $\nabla_a Z^{ab}=0$ a total of $m-1$ times. All lower terms vanish. The order $m$ mismatch belongs to the kernel of

```math
 C_m:\mathrm{Sym}^2 V\otimes\mathrm{Sym}^m V^*
 \longrightarrow V\otimes\mathrm{Sym}^{m-1}V^*,\qquad
 (C_m z)^b_I=\sum_a z^{ab}_{aI}
```

for the tangent space $V$. Changing only the order $m$ spatial derivatives of $b$ leaves all lower orders unchanged. By the continuity equation each time derivative in the change acts as $-v^i\partial_i$ at principal order. Hence the pointwise changes before integration span $p\otimes p\otimes\xi^{\otimes m}$ with $\xi(p)=0$.

Integration loses no directions. For each independent initial derivative slot the entries of its response before weighting are polynomials of degree at most $m+2$ in $v$. If a functional annihilates every integrated change with polynomial modulations of this degree, choose its own response polynomial as the modulation in each slot. The weighted integral of the square vanishes, so that polynomial vanishes on the open velocity set. Thus the functional annihilates the pointwise changes there.

On pure tensors the functional is a polynomial $A(p,\xi)$ of bidegree $(2,m)$. By homogeneity the velocities extend to an open spacetime cone. Substitute $\xi_0=-\sum_i p^i\xi_i/p^0$ and clear denominators. Polynomial vanishing on an open set makes $A$ divisible by $\xi(p)$ after localization at $p^0$. The primitive linear polynomial $\xi(p)$ is irreducible and does not divide $p^0$, so divisibility already holds in the polynomial ring. The quotient has bidegree $(1,m-1)$, exactly the dual contraction multipliers. By annihilators the image is **all** of $\ker C_m$. The dual contraction is injective and therefore its primal is onto.

Match successively through $m=r-2$. The required finite Taylor coefficients define an initial polynomial in $x,v$. No velocity support enlargement is needed, however high the fixed order. Shrinking the spatial patch preserves positivity.

## 4 · Exact local evolution and why the jet survives

**Constraints.** Keep the target Gaussian initial $h,\partial_\tau h$. Its four $G^{0a}$ constraints on the initial slice depend only on these data and spatial derivatives. Let $m(v)=(1,v^1,v^2,v^3)^T$. Add to the initial $b$ the function

```math
 m(v)^T\left(\delta\int \omega\,mm^T\,d^3v\right)^{-1}
 (Z^{00},Z^{01},Z^{02},Z^{03})^T(0,x).
```

The matrix is positive definite by open support. This solves the four constraints pointwise since $p^0=1$ on the slice. The analytic correction vanishes through order $r-2$ at the origin. The gas remains positive in the interior after shrinking.

**Evolution with continuous labels.** Solve the spatial trace-reversed Einstein equations for $\partial_\tau^2 h$ with leading coefficient $1/2$, and the scalar equations for their second time derivatives. Include the first temporal and spatial derivatives of $h,\Phi$ as variables. Cross differentiation propagates the defining spatial relations. Solve number conservation and spatial fluid projections for $\partial_\tau n,\partial_\tau U^i$. At rest their principal time coefficients are one and the positive enthalpy up to index signs. The energy projection follows from $n\partial_n\rho_f=\rho_f+p_f$ at fixed $W$ and $\partial_W\rho_f=n/2$. Solve geodesic evolution for $\partial_\tau p$ before continuity for $\partial_\tau d$, with $p^0$ uniformly positive. The resulting system is first order and quasilinear.

For precision, take the field values in a finite-dimensional space times $C([-w,w]^3,\mathbb C^5)$ for the four velocities and density. Use bounded holomorphic functions of the three spatial variables continuous on closed complex polydisks of radii $R_s=R_0+s\eta$, $0\le s\le1$, with the supremum norm. The initial profiles extend beyond the largest disk by taking it small. Subtract them and scale the new unknown so the unit balls stay in a common analytic neighborhood with the metric, enthalpy, density $n$ and $p^0$ bounded away from degeneracy. Choose the local analytic branches of powers and square roots there. No inverse of $d$ or differentiation in $v$ occurs. Products are bounded, velocity integration is bounded linear, and the coefficients are holomorphic and uniformly Lipschitz on these balls. The right side has the form

```math
 F(u)=B(x,u)+\sum_i A_i(x,u)\partial_i u,\qquad
 \|F(u)-F(z)\|_s\le\frac{C}{\sigma}\|u-z\|_{s+\sigma},
 \quad 0<\sigma\le1-s.
```

The estimate follows by Cauchy's inequality for one spatial derivative and the product bound, including the term $(A_i(u)-A_i(z))\partial_i z$. [Garay, Theorem 7.1](https://amj.math.stonybrook.edu/html-articles/Files-2015-2024/16-50/) gives local analytic evolution on this Banach scale. The same argument works on the fixed target in section 3, adjoining time as a variable for prescribed analytic coefficients. Reality follows by uniqueness. Once the analytic metric is known, the geodesic characteristic ODE and the transported weights have smooth dependence on the compact labels, with spatial characteristic maps locally invertible uniformly for short time. This supplies the smoothness in $v$ used above. Analyticity in momentum is never required.

The spatial equations give $Z_{ij}=h_{ij}Z_{00}$. Conservation and Bianchi imply a homogeneous analytic first-order system $\nabla_a Z^{ab}=0$ for the four $Z^{0b}$ with identity principal time matrix. Zero initial data give zero throughout. We have a coupled local solution.

**Jet comparison.** On the target the spatial equations had residual zero through order $r-2$. At $j=0$ the actual solution and target match in metric derivatives through total order $r$ with at most one time index and first-order matter variables through order $r-2$ with no time index. Given agreement with at most $j+1$ and $j$ time indices respectively, differentiate the spatial equations $j$ times in time and up to $r-2-j$ times in space. This gives the next metric derivatives with $j+2$ time indices. First-order matter evolution gives the next matter derivatives through total order $r-2$ using the already matched data. Iterating up to $j=r-2$ proves the claim. Transforming back restores the prescribed chart. The patch may shrink with the jet, gas energy or velocity spread.

## 5 · Which competing equations survive?

The following argument slightly strengthens the hypotheses used in R231. It derives the relevant divergence identity from **conservation on matched histories**. It also works for any closed cone $\mathcal H_g$ of allowed hidden stresses containing no pair of opposite nonzero tensors. Convexity of this hidden cone is unnecessary.

Let $k\ge2$ bound the differential order of $E$. Every jet through $k+1$ over $\mathcal C_g$ occurs by realization. Matching the record fixes the metric on a patch, and both sources are conserved there. Therefore $\nabla_a E^{ab}=0$ holds identically over this entire open jet sector. Moreover on each fibre above a given two-jet we can keep the event value of $T^r$ fixed. Consequently $E-T^r\in\mathcal H_g$ for all higher derivatives in that fibre.

**Remove orders above two.** For $k>2$ write $z$ for the top derivatives and $D$ for differentiation in $z$. Use twice raised components temporarily. For a symmetric matrix $H$ and covector $p$ set $X=H\otimes p^{\otimes k}$. The coefficient of $H\otimes p^{\otimes(k+1)}$ in the divergence gives $p_a DE^{ab}[X]=0$. Differentiate in $p$ along any $q$, writing $Y=\partial_q X$, to get

$$
 q_a DE^{ab}[X]+p_a DE^{ab}[Y]=0.
$$

Differentiate in $z$ along $X$. The second term vanishes by the original identity differentiated in $z$ along $Y$. Since $q$ is arbitrary, $D^2E[X,X]=0$. Thus $E(z+tX)$ is affine for every real $t$. Subtract the same recorder stress, divide by $|t|$ and let $t$ tend to both infinities. Both slopes would lie in the hidden cone, forcing zero slope. Pure powers span by polarization. Repeat to order two.

**Second order on this sector.** Here is the restricted-domain version of the [Navarro and Navarro classification](https://arxiv.org/abs/1005.2386) used in R231. Differentiate in the second derivatives. For $j=1,2$ take

$$
 A_j(u,v_1,p_1,\ldots,v_j,p_j)
 =u_a u_b D^j E^{ab}[v_1^2\otimes p_1^2,\ldots,v_j^2\otimes p_j^2].
$$

All arguments are covectors and squares are tensor squares. Adding a multiple of any $p_i$ to $u$ preserves this polynomial by the divergence identity and its derivatives. Adding a multiple of $p_i$ to $v_i$ also preserves it. Indeed a cubic coordinate change with identity first and zero second derivatives changes the second metric derivatives in directions $(v\otimes p_i+p_i\otimes v)\otimes p_i^2$ without changing tensor components. Differentiate in those directions and the other slots, including $v=p_i$.

For variables $a,b$ with addition allowed from $b$ to $a$, homogeneity of degree two in each gives $A(a,b+ta)=A(-b/t,b+ta)=A(-b,a+b/t)$ for $t\ne0$. The polynomial on the left is bounded at infinity and hence constant, giving interchange symmetry. The permitted pairs connect all slots, so all additions and permutations follow. Five covectors in dimension four are dependent. One reduces to zero by additions, so $A_2=0$ and polarization gives $D^2E=0$.

The two-jet fibres are convex since $G$ is affine in the second derivatives there. Thus $DE$ is constant throughout each fibre and Lorentz invariant in a normal frame. Orthogonalizing spacelike triples by additions and rescaling shows $A_1$ is proportional to the Gram determinant on that open set, hence everywhere by polynomiality. Individual sign flips have no effect, so ordered orientations cause no extra coefficient. The Einstein tensor realizes a nonzero such coefficient. Subtract its constant multiple. The remainder in normal coordinates is Lorentz invariant of order at most one, hence a constant multiple of the metric. We obtain $E=aG+bg$.

**Normalization.** In section 2 we may keep $T=G$ fixed while the central gas tends to zero. On the matched records

$$
 S'=(a-1)T+b g+S,\qquad (a-1)T+bg\in\mathcal H_g
 \quad\text{in the limit, for every }T\in\mathcal C_g .
$$

With weak energy, null contraction forces $a\ge1$ and taking $T$ to zero forces $b\ge0$. This is sharp if arbitrary conserved weak-energy hidden stresses are allowed. For such coefficients the displayed formula itself supplies an admissible reassignment on each Einstein solution.

For positive semidefinite hidden matter, $bg$ must be positive semidefinite by the same small-$`T`$ limit. Since $g$ is indefinite this forces $b=0$. Take $T=\mathrm{diag}(1,-1/2,0,0)$ with $q=5/8$. Neither sign of this tensor is positive semidefinite, forcing $a=1$. More generally the same proof works whenever the closed pointed hidden cone excludes both metric rays and both signs of some attainable $T$.

**One event type suffices for kinetic normalization.** For a massive kinetic competitor we also have $`\mathrm{tr}_g S'\ge0`$. Keep the last $T$ fixed and use $`S=\delta\,\mathrm{diag}(1,c,c,c)`$, $`0<c<1/3`$. Write $u=a-1$. Null contraction on $e_0+e_1$ gives $u/2+\delta(1+c)\ge0$. The functional $`L(A)=\mathrm{tr}_g A+4A_{11}`$ is nonnegative on kinetic stresses, kills $g$ and gives $L(T)=-1/2$. Therefore

$$
 |a-1|\le 2\delta(1+c),\qquad
 -\frac{3u/2+\delta(1-3c)}4\le b\le -\frac u2+\delta c .
$$

The bounds on $b$ use trace and first spatial pressure. These are finite necessary bounds **after** the affine law has been established. A single observation cannot establish that classification. All preparations here have positive gas. The zero-density limit only concerns inequalities at the central event.

## 6 · Coverage, counterexample and cost

**Invariant coverage.** The exact cone is smaller than strict dominant energy, yet its image in the R231 four invariants is the same. Let $R$ be scalar curvature, $`Q=\mathrm{Ric}_{ab}\mathrm{Ric}^{ab}`$, $P$ the Pontryagin scalar and $\mathcal G$ the Euler scalar. In a rest frame $R=\sum p_i-\rho$ and $Q=\rho^2+\sum p_i^2$. Strict dominance implies $\rho>\max(R/2,-R/4)$. Hence

```math
 Q> \begin{cases} R^2/4 & R<0,\\ R^2 & R\ge0.\end{cases}
```

Indeed $\rho^2+(\rho+R)^2/3$ increases from those endpoints and is attained by isotropic pressures $(\rho+R)/3$, all in the cone for the indicated strict range. An arbitrarily small traceless pressure splitting with a compensating decrease of $\rho$ keeps $R,Q$ fixed and stays inside. At fixed Ricci tensor the two remaining invariants are controlled by the Weyl tensor. Its electric and magnetic parts are arbitrary symmetric trace-free spatial matrices. The Weyl square is eight times the difference of their squared norms and the dual contraction is, up to orientation, sixteen times their inner product. Collinear multiples of one unit such matrix suffice since complex squaring is onto. The Ricci contribution to $\mathcal G$ is fixed at $-2Q+2R^2/3$. All these algebraic curvatures occur by the normal-coordinate quadratic metric term. This establishes coverage in those four invariants, without identifying general laws on omitted two-jets.

**Action corollary.** As in R231 Law §6 this coverage allows the bulk action $\sqrt{|\det g|}F(R,P,\mathcal G,Q)$ to be tested by the pure fourth-time symbol. In the bivector order $(01,02,03,23,31,12)$ write the lowered curvature blocks as $A,B,B^T,C$. Choose symmetric trace-free $B$ and symmetric $A,C$. Let $L=C+A$, $D=C-A$, $`d=\mathrm{tr}\,D=R/2`$. Direct contraction gives

```math
 G_{00}=-\mathrm{tr}\,C,\quad G_{0i}=0,\quad G_{ij}=L_{ij}-\delta_{ij}\mathrm{tr}\,A,\quad
 P=8D:B,\quad Q=|L|^2+d^2,\quad
 \mathcal G=2|D|^2-8|B|^2-2Q+2d^2 .
```

Here the orientation has $\varepsilon^{0123}=1$. Take the anisotropic diagonal representative above, $L=\mathrm{diag}(p_i)-(\rho+d)I$, $B=tE_1$ and $D=dI/3+P E_1/(8t)+vE_2$ for orthonormal off-diagonal symmetric blocks $E_1,E_2$. The formula for $\mathcal G$ determines $v^2=4t^2+O(1)>0$ for large $t$. Holding $B,C$ fixed, the derivative $J$ of the four arguments in $A$ has independent rows $-2I,-8B,-8C,2(L-dI)$ by the two off-diagonal directions and anisotropy. Since $A$ varies invertibly with the six spatial metric accelerations at fixed other jet entries, absence of fourth derivatives from the identified response requires the acceleration Hessian to vanish. Only the twice-time-differentiated acceleration derivative of the Lagrangian supplies this pure fourth-time coefficient. Thus

```math
 J^T F'' J+F_Q D_A^2 Q=0,\qquad
 D_A^2 Q[H,H]=2|H|^2+2(\mathrm{tr}\,H)^2 .
```

A nonzero kernel vector forces $F_Q=0$ and surjectivity forces $F''=0$. On the connected invariant domain above, matching the inverse-metric bulk response with $G$ therefore gives $F=R+cP+e\mathcal G$. The two constant-coefficient characteristic terms have boundary variations by the connection Bianchi identity. This conclusion is restricted to the specified action family and domain.

**An exact blind spot.** Take the excluded example of section 2. The mixed tensor $g^{-1}G$ has four distinct real eigenvalues and a simple timelike eigendirection there. The ordered rest eigenvalues are smooth on a small invariant neighborhood with strict failure of the cone test. Choose a nonzero nonnegative smooth bump $\chi$ supported strictly inside a small box of those eigenvalues on that branch, extended by zero. Then

$$
 E[g]=(1+\chi)G[g]
$$

differs there and has exactly the same regular solutions for the specified recorder plus gas. Every total source is in $\mathcal C_g$, positive scaling preserves membership in either direction, and on that cone $\chi=0$. This competitor is conserved on solutions. It need not have an off-shell divergence identity. If one requires such an identity, a bulk variation of $\sqrt{|\det g|}\chi$ added to the Einstein response stays invisible to **forward** tests and is nonzero on a nonzero constant plateau of $\chi$. Diffeomorphism invariance gives its divergence identity. Reverse inclusion for that variational modification is not claimed. Real analyticity of $E$ on a connected full jet domain would instead extend equality from the open sector by continuation.

**Cost of narrowing the gas.** For an exact smooth example let the three initial velocity components be independent copies of $w X$, with $X=\sum_{j\ge1}2^{-j}U_j$ for independent uniform $U_j$ on $[-1,1]$. The characteristic function is a product of sinc factors and decays faster than any fixed inverse power by bounding sufficiently many initial factors. Fourier inversion gives a smooth compactly supported density. Conditioning on the tail after the first uniform gives positivity on the open interval because the tail has full interval support. Thus the density is flat at the edges. From $2X=U+X'$ in distribution, with $X'$ an independent copy,

```math
 (2^k-1)\mu_k=\sum_{i<k}\binom{k}{i}\mu_i\,\mathbb E[U^{k-i}],
 \qquad \mu_0=1,\quad\mu_2=1/9 .
```

Here $c=w^2/9$ in section 5. Fix an order $m$ and lower jets. For independent spatial derivative slots of $b$, counted once each, measure the order-$`m`$ adjustment by its vector $L^2(\omega)$ norm. In the stress jet keep components $`z^{ab}_I`$, $a\le b$, except $a=0$ with a time index in $I$. The discarded components are recovered by divergence, first for spatial $b$, then for $b=0$. For $m=0$ this is just the unconstrained linear moment map. Let $A(v)$ be the matrix on these slots obtained by replacing each time derivative with $-v^i\partial_i$ and multiplying by $p^a p^b$. The map is $\delta\int\omega A s$ for an adjustment $s(v)$. Its Gram matrix without the amplitude is $M_w=\int\omega A A^T$.

The row degree is the number of time derivatives plus the number of spatial stress indices. Therefore $M_w=D_wM_1D_w$ with diagonal entries of $D_w$ equal to $w$ raised to the row degrees. Width one is only a formal moment calculation. For a unit change in the row $e$ of $`z^{11}_{0\ldots0}`$ with all other retained rows fixed, the minimum norm is

$$
 \frac{C_m}{\delta w^{m+2}},\qquad C_m^2=e^T M_1^{-1}e .
$$

The optimum $s=A^T M_w^{-1}e/\delta$ is orthogonal to the kernel. It is among the polynomial modulations actually allowed. This is a cost for the specified derivative adjustment in the chosen frame, holding all other inputs fixed. It is no bound on every way of preparing a geometry.

| Order $m$ | Exact rank | $C_m$ rounded | Cost factor when width halves |
|---|---:|---:|---:|
| 0 | 10 | 7.954951 | 4 |
| 1 | 36 | 12.727391 | 8 |
| 2 | 84 | 15.570332 | 16 |

[Run the check](kinetic.py) with standard Python 3.10 or later. It verifies positive rational pivots, inverse columns and scaling at widths one and one quarter, and three central decompositions for the normalization test. [Captured output](kinetic.txt) includes the exact squares. The rank at order zero concerns signed linear adjustments around a positive profile. Large changes of the central stress are subject to positivity. The jet theorem uses orders one and above after the exact central construction.

A derivative budget or a common lower bound on preparation size can obstruct the argument. There is no uniform finite-resolution experiment here, no all-orders solution prescribed by an arbitrary infinite jet, and no conclusion about additional gravitational fields or nonlocal dynamics. The substantive reduction is to a fixed matter model with a single smooth gas, with an explicit cost for the freedom on which the identification relies.
