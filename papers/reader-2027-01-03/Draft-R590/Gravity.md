# What one clock can measure of gravity, and what its own motion can hide

**Bounded Observer R590 · Conditional reconstruction and source selection in four spacetime dimensions**  
[Calculation](gravity.py) · [Replay](gravity.txt) · [Straight journeys](../Draft-R589/Common.md) · [Earlier echo calibration](../Draft-R589/Echo.md)

Imagine seven stations falling freely from the same event. One sends light around the others and compares each return with the reading at departure. Its own clock can speed up or slow down in an unknown smooth way. No other station has to send a time stamp.

**A finite choice of routes determines 19 of the 20 local curvature components in the leading clock units.** The one ambiguity is precisely the curvature of a maximally symmetric spacetime. It survives even an unlimited number of perfect echoes in a family of exact examples. The observer can recover the missing component if its clock responds to a neighbouring volume in a specified, independently justified way.

There is a further reason to care about the 19. Suppose those data alone determine the trace-free part of total material stress by a smooth local law, and conservation can always be completed by adding some unknown pressure proportional to the metric. Then the nonconstant law must have the **trace-free Einstein form**. The proof allows a nonlinear response to all the measured tidal data. A finite integer rank calculation leaves only one direction for its derivative.

These are two different results. Recovering the geometry does not establish the material response hypothesis. We assume a smooth Lorentzian metric, geodesic motion and a universal null cone. The echoes use ideal limiting data at the common event. Section 6 discusses finite precision, alternative explanations and direct tests.

## 1. The first gravitational term in a light exchange

Use signature $(+---)$, units with light speed one, and $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\cdots`$. Put $J_{abcd}=g_{ac}g_{bd}-g_{ad}g_{bc}$, so $\mathrm{Ric}(J)=3g$. All launches are future timelike geodesics through one event in a convex normal neighbourhood. For distinct unit launch vectors $p_i,p_j$ define

$$
 c_{ij}=p_i\cdot p_j=\cosh d_{ij},\qquad m_{ij}=e^{d_{ij}},\qquad
 K_{ij}=\frac{R(p_i,p_j,p_i,p_j)}{1-c_{ij}^2}.
$$

Use the stations' proper times $t,u$ for the calculation only. A null ray sent at $t$ reaches the other at

$$
 L_{ij}(t)=m t-\frac{K_{ij}}{12}m(m^2-1)t^3+O(t^4),\qquad m=m_{ij}.
$$

**Derivation.** In Riemann normal coordinates at the common event the squared signed interval between $t p_i$ and $u p_j$ is

$$
 t^2+u^2-2c_{ij}tu-\frac13 R(p_i,p_j,p_i,p_j)t^2u^2
 +O((|t|+|u|)^5).
$$

Indeed integrate the quadratic metric correction $-R_{acbd}x^cx^d/3$ in the energy of the straight segment. Antisymmetry leaves the same exterior product everywhere along it. The true joining geodesic differs by third order in the common size, since the Christoffel symbols vanish at the origin. The linear correction to flat energy integrates to zero at fixed endpoints, so this displacement cannot change the quartic term. Setting the interval to zero, dividing by $t^2$ and solving for $u/t$ gives the future root $m$ with derivative $2\sinh d_{ij}$ of the leading polynomial there. Substitution gives the displayed cubic. The reversed leg has the same expansion through cubic order, though higher terms can differ. This calculation is local and requires smoothness through the indicated remainders.

The material clock at station 0 displays $x=f(t)$, where $f(0)=0$, $\lambda=f'(0)>0$, with four continuous derivatives. The leading unit $\lambda$ may be unknown. For any locally increasing map $F$ fixing zero, define

$$
 S(F)=\frac{F'''(0)}{F'(0)}-\frac32\left(\frac{F''(0)}{F'(0)}\right)^2,\qquad
 H(F)=\frac{-2S(F)}{F'(0)^2-1}
$$

when the second denominator is nonzero. Differentiation gives the Schwarzian chain rule $S(F\circ G)=S(F)G'(0)^2+S(G)$. A leg has $H(L_{ij})=K_{ij}$.

Consider a closed itinerary $P$ at 0 with instantaneous forwarding. Its proper-time map $L_P$ has multiplier $a_P=\prod_\ell m_\ell$. Let $b_\ell$ be the product of multipliers strictly before leg $\ell$. Its observed return map is $F_P=f\circ L_P\circ f^{-1}$. The chain rule gives

```math
 F_P'(0)=a_P,\qquad
 H(F_P)=\sum_{\ell\in P}
 \frac{b_\ell^2(m_\ell^2-1)}{a_P^2-1}\,
 \frac{K_\ell-2S(f)}{\lambda^2}.
```

Each weight is positive. The weights sum to one by telescoping. **One unknown clock contributes the same additive sectional offset to every route in the recovered units.** Its quadratic distortion is accounted for by the second derivative term in $S$.

## 2. Removing repeatable delays and locating the launch directions

For each of six receivers use the out-and-back path $0,i,0$. For each of the 15 unordered pairs among them use the triangle $0,i,j,0$, with $`i<j`$. Each path supplies a return map near the launch event. This means many launches or a repeated preparation, not one pulse per path.

One can allow unknown relay latencies under a testable structural condition. Suppose a station can apply its delay operation once or twice in succession. On the relevant branch it implements one fixed smooth time map $D$ with $D(0)=0$, $D'(0)>0$. A repeat must give $D\circ D$, including all overhead. Maps need only be locally invertible on their measured ranges. Clock changes and propagation on the adjoining legs are absorbed into the maps below. Products denote composition, rightmost first.

* On a single relay, if $F_1=A D B$ and $F_2=A D^2 B$, then $F_1 F_2^{-1} F_1=A B$.
* On two relays let $F_{pq}=A E^q B D^p C$. The identity
$$
 F_{11} F_{12}^{-1} F_{11} F_{21}^{-1} F_{11}=A B C
$$
follows by cancellation at both ends.

These inverses are calculations on paired records, requiring no physical reverse propagation. Thus **57 delayed maps** suffice in this design, or 21 with instantaneous forwarding. A fixed nonzero dead time at the common origin is outside this argument. So is arbitrary drift across repeats.

From the corrected derivatives read $m_{0i}=\sqrt{a_{0i0}}$ and $m_{ij}=a_{0ij0}/(m_{0i}m_{0j})$. Their half sums with reciprocals give the Lorentz Gram matrix of the seven directions. Its diagonal is one. As in R589, failure of the signature and rank test rejects the launch model. If the directions span four dimensions, a factorization identifies them up to one common Lorentz frame, including possible spatial reflection. All scalar curvature results below are stated in a frame tied to these directions.

The out-and-back measurements give $k_{0i}=(K_{0i}-2S(f))/\lambda^2$ directly. In each triangle there is exactly one unknown $k_{ij}$ with strictly positive coefficient. Hence every edge supplies its own corrected sectional curvature. A reverse triangle has a predicted reading and gives an independent check if added.

## 3. Seven rays suffice and one curvature direction stays hidden

Represent an algebraic curvature tensor by a symmetric $6\times6$ matrix on the ordered pairs $01,02,03,12,13,23$. With matrix indices starting at 0 the one cyclic relation is

$$
 M_{05}-M_{14}+M_{23}=0.
$$

Use the 20 upper triangle coordinates other than $(2,3)$. For each station pair, with any positive multiples $u,v$ of its launch directions, $b=u\wedge v$ has coordinates $u_a v_b-u_b v_a$ in this basis. The sectional reading is the linear functional $b^\top M b/(b^\top J b)$ with $J=\mathrm{diag}(-1,-1,-1,1,1,1)$. Here are seven explicit unnormalized launch directions, each with time component 6.

| Station | Spatial components |
|---|---|
| 0 | $(0,0,0)$ |
| 1 | $(3,0,1)$ |
| 2 | $(3,1,-1)$ |
| 3 | $(0,-3,1)$ |
| 4 | $(-1,0,3)$ |
| 5 | $(-2,2,0)$ |
| 6 | $(0,-2,-2)$ |

The 21 integer numerator rows have rank 20 modulo 1009 by [exact elimination](gravity.py). A 20-row determinant is therefore nonzero over the reals. The denominators are all nonzero. Rank 20 also holds for generic launches since the minors are polynomial before normalization. The excess reading gives a consistency condition. Six rays offer at most 15 pair planes. All routes using only these rays enter through those same sectional values at cubic order. Thus **seven is minimal for recovering the whole 19-dimensional quotient in this class of experiments to this order**. Other interventions and higher-order priors are different questions.

The unique fitted tensor is

$$
 \widehat R=\frac{R-2S(f)J}{\lambda^2}.
$$

Consequently Weyl curvature and trace-free Ricci are recovered in the initial clock units. Write $`X^\circ=X-\tfrac14(\mathrm{tr}_g X)g`$ for a symmetric two-tensor. Then $\mathrm{Ric}(\widehat R)^\circ=\lambda^{-2}\mathrm{Ric}(R)^\circ$. A change $R\mapsto R+kJ$ with $S(f)\mapsto S(f)+k/2$ leaves the observations through cubic order unchanged, including the second derivative if $f'(0),f''(0)$ are kept fixed. Such a change is locally realizable by changing the quadratic metric coefficients in normal coordinates and the cubic clock coefficient. Arbitrary algebraic curvature tensors occur at a point by the same normal-coordinate prescription on a sufficiently small ball.

### Exact counterexample, including arbitrarily long echo words in the local region

For a space form of curvature $K$ in these sign conventions, future radial geodesics from one event have line element

$$
 dt^2-A_K(t)^2 dH_3^2,\qquad
 A_K''=-K A_K,\quad A_K(0)=0,\quad A_K'(0)=1.
$$

Here $dH_3^2$ is the positive hyperbolic metric of unit future directions. This follows from orthogonal geodesic separation with the same scalar Jacobi equation in every transverse direction. Equivalently the radial and tangential curvatures are $-A_K''/A_K$ and $(1-A_K'^2)/A_K^2$, both $K$. The apparent origin singularity is removable by the coordinate below.

Use the hand

```math
 f_K(t)=
 \begin{cases}
 2\tan(\sqrt K t/2)/\sqrt K & K>0,\\
 t & K=0,\\
 2\tanh(\sqrt{-K}t/2)/\sqrt{-K} & K<0 .
 \end{cases}
```

Writing $x=f_K(t)$, one has $dx/x=dt/A_K$ and $A_K/x=(1+Kx^2/4)^{-1}$. The metric is a smooth conformal rescaling of the flat metric in hyperbolic polar coordinates, by the factor $(1+Kx^2/4)^{-2}$. In Cartesian coordinates $x^2$ is the Minkowski square of the displacement from the common event. Every radial station follows the corresponding flat ray and every displayed leg is exactly $x\mapsto m_{ij}x$. A network of ideal relays therefore produces identical records for all $K$ on common ranges. No amount of timing precision within this class can distinguish these examples. An exactly measured straight echo map does not establish flatness when the hand law is unknown.

## 4. A material clock that recovers the missing component

Use the programme's earlier inverse-volume hand as a physical proposal. At station 0 let a neighbouring congruence of freely falling test particles define a positive infinitesimal volume $V$. This local cloud is **additional** to the seven rays. The rays themselves have zero enclosing volume at the origin. Assume the hand integrates a known response

$$
 f'(t)=\lambda[V(t)/V(0)]^{-\mu},\qquad \mu>0 .
$$

At $\mu=1$ this is the integral of the local density of a conserved comoving number, up to a fixed factor. A device that actually integrates this density along proper time is an extra physical input. No external readings of proper time are used in the inversion.

Let $B$ be the relative velocity gradient of the cloud, $`\theta=\dot V/V=\mathrm{tr}\, B`$. Assume $B(0)=(\theta/3)I$, allowing arbitrary initial isotropic expansion or contraction. The geodesic deviation equation for a matrix of three separation fields $A$ implies $\dot\theta=-\mathrm{tr}(B^2)-\mathrm{Ric}(p_0,p_0)$ by differentiating $B=\dot A A^{-1}$. It follows directly that

```math
 S(f)=\mu\,\mathrm{Ric}(p_0,p_0)+(\mu/3-\mu^2/2)\theta^2
```

at the origin. The initial expansion in hand units is itself visible. For any corrected route with multiplier $a>1$, $L_P''(0)=0$ gives

$$
 \Theta=\theta/\lambda=-\frac{F_P''(0)}{\mu a(a-1)} .
$$

Set $v=(\mu/3-\mu^2/2)\Theta^2$ and $C=\mathrm{Ric}(p_0,p_0)/\lambda^2$. Contract the fitted tensor to get

$$
 \mathrm{Ric}(\widehat R)(p_0,p_0)=(1-6\mu)C-6v.
$$

Thus **every positive exponent except $1/6$** determines $C$ and then the entire physical tensor in the same units by $R/\lambda^2=\widehat R+2(\mu C+v)J$. For the inverse-volume hand the coefficient is $-5$. At $1/6$ the change in clock response cancels the change in space-form curvature at this order. The scalar ambiguity then survives the cubic data. No all-orders conclusion at this exceptional exponent is claimed.

Unmeasured initial shear, rotation or acceleration gradients can spoil the inversion. The earlier Winding calculation used a volume hand and independent proper-time comparisons to recover Ricci projections. Here the null flights and the volume response supply complementary information, so the projected Ricci term can be obtained without a second clock. Backreaction and the means of reading an infinitesimal cloud remain physical questions.

## 5. A conditional field equation from precisely the visible part

Even without a volume hand, can the 19 components select a gravitational source law? Write $\mathcal R$ for the 20-dimensional space of algebraic curvature tensors in a local Lorentz frame and $\mathcal Q=\mathcal R/\mathbb R J$. The experiments in section 3 measure the class $[R]$ in local units. In comparing different events now assume a common physical unit or independent conversions for the leading clock rates. Unknown position-dependent changes of units are not covered.

### Assumptions and result

1. On a smooth four-dimensional Lorentzian region the trace-free part of total stress is specified by one twice continuously differentiable rule $T^\circ=\Phi([R])$ in local orthonormal components. It is independent of the choice of frame, using no preferred field, curvature derivatives, extra state or history. Its domain is the whole quotient. The stress includes any gravitationally active instruments.
2. On every trial metric, locally, a scalar $p$ exists such that $\Phi([R])+p g$ is conserved by the Levi-Civita connection. No locality rule for $p$ is required. Equivalently, for $D_b=\nabla^a\Phi_{ab}$ one has $\nabla_c D_b-\nabla_b D_c=0$. The equivalence follows from the local potential theorem for closed one-forms.

**Theorem.** Necessarily $`\Phi([R])=k\,\mathrm{Ric}(R)^\circ`$ for one constant $k$. The zero response remains allowed. If $k\ne0$ and the actual total stress is conserved, on each connected region there is a constant $\Lambda$ with

$$
 G+\Lambda g=k^{-1}T .
$$

The hypotheses are substantive. The first says the ambiguities of the clock cannot change inferred stress contrasts. The second asks about counterfactual metric variations as well as metrics known to be solutions. Neither assumption follows from the mere existence of a bounded observer. This differs from prescribing a natural divergence-free full tensor. Here only its trace-free part is local, and the imposed differential identity is the vanishing curl of a divergence.

### Step 1. Test perturbations which preserve the local echo data

At one point use normal coordinates. Write $L=d\Phi_{[R]}$, an arbitrary $9\times19$ real matrix at this stage. Change the metric by

$$
 h_{ab}=H_{ab}(\xi\cdot x)^4/24
$$

near the point, with a smooth cutoff as needed. Here $\xi$ is a covector and $H$ any symmetric matrix. Use a small amplitude to preserve signature. These changes preserve all derivatives through order three at the origin. In particular they do not change the curvature and its first derivative. They change its second covariant derivative by a term of form

$$
 \delta(\nabla_e\nabla_f R_{abcd})=\xi_e\xi_f B_{abcd},
$$

where, up to a common nonzero factor, the symmetric matrices $B$ are spanned by

$$
 (\xi\wedge u)(\xi\wedge v)^\top+(\xi\wedge v)(\xi\wedge u)^\top
$$

for covectors $u,v$. Indeed the linearized curvature contains the alternating sum of second partial derivatives of $h$ on its two antisymmetric index pairs. Two more derivatives leave four copies of $\xi$ and taking $H=u v^\top+v u^\top$ gives the expression. Products of lower derivatives have zero change. The same applies to terms from differentiating the local orthonormal frame, which can be chosen by a smooth algebraic prescription on the metric in a chart.

Subtract the two curl identities. All terms involving the value of $\Phi$ or its second derivative cancel. What remains is

```math
 \boxed{\ \xi\wedge \big(L([B])\,g^{-1}\xi\big)=0.\ }
```

The formula says that the covector produced by contracting the response with the test direction is parallel to that direction. It applies at every base value $[R]$. Testing the stated perturbations at each base and requiring the difference of the curls to vanish is already sufficient for this step.

### Step 2. An exact finite rank certificate

Here are all the instructions specifying the finite linear test, supplied also as executable [integer arithmetic](gravity.py).

* Use the upper triangle coordinates of section 3. For a curvature input $B$, subtract $B_{55}J$ using matrix indices, and drop its now zero last entry. This gives the 19-column vector $q$. The erased coordinate refers to the $23,23$ entry since $J_{55}=1$.
* For the nine outputs take the independent upper triangle entries of a symmetric covariant tensor other than $00$. Set $00$ equal to the sum of the three spatial diagonal entries. Write $Y_r$ for the resulting basis matrices.
* Use all 40 nonzero covectors in $`\{-1,0,1\}^4`$ up to overall sign. Use all ten unordered pairs of coordinate covectors including equal pairs for $u,v$ in Step 1. Form the $6\times9$ matrix $W$ with columns $\xi\wedge(Y_r g^{-1}\xi)$. Stack the six rows of $W\otimes q^\top$ for each choice, with the unknowns of $L$ flattened row by row.

The resulting integer matrix has **2,400 rows and 171 columns**. Gaussian elimination modulo the prime 1009 gives 170 pivots. This lower bound over the reals is exact because each nonzero minor modulo the prime comes from a nonzero integer minor. The script also checks that the nonzero matrix $`[B]\mapsto4\,\mathrm{Ric}(B)^\circ`$ lies in the integer kernel and has rank nine. That direction is expected from the contracted Bianchi identity, $\nabla^a\mathrm{Ric}^\circ_{ab}=\nabla_b\mathrm{Scal}/4$. Thus the real null space is one-dimensional. There is no floating tolerance in these two rank arguments. They are computer-assisted proofs with inspection of an ordinary Python program, not formal proof-assistant certificates.

### Step 3. Integrability fixes the coefficient

The derivative at every base point must have form $d\Phi=k([R])P$ with the fixed rank-nine projection $P([B])=\mathrm{Ric}(B)^\circ$. Its trace vanishes by definition and adding a multiple of $J$ leaves it unchanged. The coefficient is differentiable by reading one nonzero entry of $P$. Equality of mixed derivatives gives
$$
 dk(u)P(v)=dk(v)P(u)
$$
for all variations. If $dk(u)$ were nonzero the range of $P$ would have dimension at most one. Hence $k$ is constant on the connected domain. The remaining additive trace-free tensor is invariant under rotations and boosts, so vanishes. Spatial rotations leave only an isotropic spatial block with zero mixed entries, and a boost forces the time component to be the negative of each spatial diagonal. Trace-freeness then forces zero.

Finally $T-k G$ is a multiple of $g$. Conservation and the contracted Bianchi identity make its coefficient constant on each connected region. This proves the field equation. Conversely such a response admits a conserved completion on every metric. Nothing in the rank proof fixes the sign or numerical value of $k$, the additive cosmological term or which sources nature realizes.

This is one answer to the field selection question under explicit restrictions. If only a restricted set of solutions is tested, the fourth derivatives need not be freely variable. Without that freedom many other laws survive. For example a response proportional to $\mathrm{Ric}^\circ$ times an arbitrary smooth function of its squared contraction passes the conservation-completion test on every locally symmetric metric since its covariant derivative vanishes there. Uniform tests across inhomogeneous variations have real content.

### Why rank 170 appears, without a computer

For the unrestricted differential identity there is also a direct proof. Raise both output indices of $L$ and apply it to the class of $(u\wedge v)(u\wedge v)^\top$ for covectors $u,v$. Denote the symmetric output by $S$. Step 1 applied with direction $u$ says $Su$ is proportional to $g^{-1}u$. It works for every direction in the plane by changing the two generators with determinant one. Consequently, with one scalar $\ell$ for that plane and bivector, the matrix $A=S-\ell g^{-1}$ annihilates both $u$ and $v$.

The scalar is quadratic in the coordinates of the simple bivector. Here are details to avoid a divisibility assumption. The vector $F=g S u$ is polynomial of bidegree $(3,2)$ in $u,v$. The identities $u_iF_j=u_jF_i$ show that $u_i$ divides $F_i$ in the polynomial ring, so $\ell$ is polynomial of bidegree $(2,2)$. It is symmetric in $u,v$ and invariant under $v\mapsto v+t u$. Polarize it as $\ell=T(u,u,v,v)$ where $T$ is symmetric in each pair and under swapping pairs. The invariance gives $T(u,u,u,v)=0$. Replacing $u$ there by $u+s v$ and extracting the linear term gives $2T(u,v,u,v)+T(u,u,v,v)=0$. Hence with $b_{ac}=u_a v_c-v_a u_c$ we have $T_{abcd}b_{ac}b_{bd}=3\ell$, with the coefficients here interpreted in the chosen coordinates. This proves the claim.

In four dimensions the volume symbol identifies the simple two-form $b$ with a simple contravariant bivector $X^{ij}=\epsilon^{ijab}b_{ab}/2$. It spans the annihilator of the plane of $u,v$. Conversely every simple $X=w z^\top-z w^\top$ arises this way. The symmetric matrix $A$ is quadratic in $X$ and has image in the span of the two column vectors $w,z$. For independent vectors write it uniquely as

```math
 A=a\,w w^\top+d\,(w z^\top+z w^\top)+c\,z z^\top .
```

All three coefficients are polynomials in $w,z$. Indeed solving on any pair of rows with a nonzero minor of the matrix of columns $(w,z)$ gives rational expressions with denominator the square of that minor. They agree as rational functions. A reduced denominator must divide every such square. The minors on rows 1,2 and 3,4 use disjoint variables and are coprime. Thus no nonconstant denominator survives.

Scaling $w$ and $z$ separately and then exchanging them gives $a=z^\top W z$ and $c=w^\top W w$ for one fixed symmetric $W$, while $d$ is bilinear. Exchanging the columns also makes $d$ symmetric. Invariance under $z\mapsto z+t w$ gives $d=-w^\top W z$ by comparison of the coefficient of $w w^\top$ linear in $t$. Therefore

$$
 S=(X W X^\top)^\circ .
$$

There are ten possible coefficients before using the missing curvature component. But $L([J])=0$. In an orthonormal frame $J$ is a sum of the six coordinate bivector squares with weights $g_{ii}g_{jj}$, and duality sends each coordinate pair to the complementary pair up to sign. Summing $X W X^\top$ with those weights gives

```math
 g^{-1}Wg^{-1}-(\mathrm{tr}_g W)g^{-1}.
```

Its trace-free part must vanish, forcing $W$ proportional to $g$. Finally the simple squares span the whole algebraic curvature space. The six coordinate squares and the twelve mixed terms on pairs sharing an index follow by polarization. Squaring $(e_0+e_2)\wedge(e_1+e_3)$ and $(e_0+e_1)\wedge(e_2+e_3)$ supplies two independent remaining combinations on complementary pairs. Thus the derivative has at most one free coefficient. Trace-free Ricci supplies it.

This argument uses all covectors at the test point. The integer calculation additionally proves that the stated finite menu suffices. The missing curvature direction is essential to this particular argument. It removes nine freedoms **before** asking whether a variable derivative can integrate to a single natural response.

### What if the responses only approximately pass?

Use the exact component conventions of Step 2, fixing units and frame for the following norm bounds. Write $`C_*`$ for the $2400\times171$ constraint matrix and $P$ for the $9\times19$ trace-free Ricci matrix. The code verifies two positive definite matrices using integer arithmetic, where $m$ is the row-wise flattening of $4P$.

```math
 C_*^\top C_*+m m^\top-3I,\qquad
 (4P)(4P)^\top-4I.
```

For each matrix $A$, a floating-point calculation merely proposes an integer matrix $W$ approximating a multiple of its inverse Cholesky factor. The actual certificate checks that $W A W^\top$ is strictly diagonally dominant with positive diagonal, using bounds to exclude integer overflow. This proves positivity since the congruence must then be invertible. Thus on the orthogonal complement of $m$ the first matrix gives a lower bound $\sqrt3$ on the gain of $`C_*`$. The second gives a right inverse of $P$ with norm at most two.

Suppose throughout a region the tested residual vector $`C_*\,\mathrm{vec}(d\Phi)`$ has Euclidean norm at most $\epsilon$ in exactly that normalization. This is an error on the response tests, **not** a direct error on timestamps. The Frobenius distance of the derivative from a scalar multiple of $P$ is at most $\epsilon/\sqrt3$ pointwise. A further argument makes the multiplier common.

Use coordinates $y$ on the input, the first nine given by $P$ and the last ten by an orthonormal projection onto its kernel. The inverse coordinate change has norm at most two by the orthogonality of the two spaces. On the cube $|y_i|\le r$ suppose the uniform residual bound holds. In these coordinates the derivative is within operator norm $\delta=2\epsilon/\sqrt3$ of $k(y)[I_9\ 0]$. Then for one scalar $`k_*`$,

```math
 \max_i |\Phi_i(y)-\Phi_i(0)-k_* y_i|
 \le (8+\sqrt{18})\,\delta r.
```

To see this, set $f_i(s)=\Phi_i(s e_i)-\Phi_i(0)$ for $i\le9$. Varying all coordinates except $i$ costs at most $\sqrt{18}\delta r$ on component $i$. Also $|\partial_i\Phi_i-\partial_j\Phi_j|\le2\delta$. Integrate this difference on the oriented rectangle of sides $s e_i,r e_j$ from zero for distinct $i,j\le9$. Replacing each of the four endpoint functions by its value at zero transverse displacement costs at most $\delta(r^2+s^2)$ in total. It follows that $|r f_i(s)-s f_j(r)|\le4\delta r^2$. Choose $`k_*=f_1(r)/r`$ for $r>0$. For component 1 use $j=2$ then compare $f_2(r)$ to $f_1(r)$. This gives the bound. The frame-independent rule has $\Phi(0)=0$.

Thus approximate compatibility with conservation across a uniformly tested range constrains even a nonlinear law by one approximately common slope. A finite number of trial geometries alone does not control the whole range.

## 6. Finite precision and ways to falsify the interpretation

**A finite experiment.** The 21 or 57 maps are a finite menu of settings. Their exact derivatives are limits. For a concrete error budget fit the coefficients of $x,x^2,x^3$ to a measured map fixing zero at displayed launches $h,2h,3h$. Suppose the return error is at most $\eta$ including any input uncertainty converted through a slope bound, and $|F^{(4)}|\le M$ on the measured interval. The coefficient of $x^j$ has absolute error bounded by

```math
 h^{-j}\sum_{\ell=1}^3 |(V^{-1})_{j\ell}|
 \left(\eta+\frac{M(\ell h)^4}{24}\right),\qquad V_{\ell j}=\ell^j.
```

This is Taylor's theorem and ordinary matrix inversion. The rows of $V^{-1}$ are $(3,-3/2,1/3)$, $(-5/2,2,-1/2)$ and $(1/2,-1/2,1/6)$. In particular the cubic error is at most $7\eta/(6h^3)+11Mh/12$. Better resolution helps only if the unknown remainder is controlled too. With both terms present, choosing $h$ of order $(\eta/M)^{1/4}$ balances them up to constants.

For delay removal the Taylor data of $F=a x+b x^2+c x^3+\cdots$ invert as $(1/a,-b/a^3,2b^2/a^5-c/a^4)$. Those of $F\circ G$, with coefficients $(d,e,l)$ for $G$, are $(ad,ae+bd^2,al+2bde+cd^3)$. Thus one can propagate intervals from measured slopes and coefficients, refusing an inference where an inverse slope or $a_P^2-1$ is insufficiently separated from zero. A numerically stable frame reconstruction must additionally bound Gram and angular errors. For the specified rays held fixed, the pseudoinverse taking route $H$ values to the 20 coordinates of $\widehat R$ has infinity norm about 158.21. This does not include error in the launch directions. Near $\mu=1/6$ the volume inversion is also ill-conditioned.

**A delay impersonating curvature.** With arbitrary path-dependent delays even exact return records can agree for different spacetime tensors. Give two models the same initial directions and initial clock unit. In one route write the observed map $F=A D B$, with one remote operation $D(t)=\ell t$, $\ell>1$, and the remaining operations included in $A,B$. In the other model choose $\widetilde D=\widetilde A^{-1}F\widetilde B^{-1}$. If the other legs have the same leading factors, this operation fixes zero and has slope $\ell>1$, so is a genuine positive delay near launch. If the relay can choose that operation independently on every route, all maps can be imitated. The exact repeat requirement in section 2 excludes that manoeuvre when the same latency must actually be iterated across the test variants.

**What to measure independently.** Check a third delay repeat and predict reverse triangles held out of the fit. Require all routes to give the same second-order clock distortion. Reject inconsistent Gram matrices, curvature fits or volume responses before using any stress reading. With independent stress measurements, compare the nine trace-free components against one common slope multiplying the reconstructed trace-free Ricci, reserving different events for prediction. The slope cannot be fitted from a region where both tensors vanish. A failure can indicate bad clocks, acceleration, a nongravitational medium, unaccounted instrumentation or a false response law. A success on one family cannot establish the universal fourth-derivative hypothesis.

## 7. Independent checks and scope

The [script](gravity.py) separates integer checks from synthetic trials. It inverts cubic coefficients for 120 random algebraic curvature tensors with nonlinear clocks and relay delays. It independently tests 120 volume responses. For the space forms it checks 189 null equations. These tests include algebraic substitution of the same forward formulas used in the inversion.

A separate calculation avoids building the simulated flights from the curvature expansion. On the product of a flat Lorentzian plane and a unit two-sphere with negative spatial sign, the null equation is

```math
 (\Delta T)^2-(\Delta X)^2=\mathrm{dist}_{S^2}(y_1,y_2)^2 .
```

The target is the trace-free Ricci tensor $\mathrm{diag}(1/2,-1/2,1/2,1/2)$ in the launch frame, since the only independent nonzero curvature entry is $R_{2323}=-1$. The program solves the null equation for each arrival by bisection and distorts the central display by $f(t)=t+0.31t^2-0.07t^3$. With the launch directions held fixed it fits five coefficients using five samples per route, extracting the first three. At first launch time 0.0005 the largest component error was below $10^{-5}$ in this run. The numerical convergence test is distinct from the illustrative three-sample bound. [Recorded output](gravity.txt).

The earlier programme selected an Einstein response under assumptions about finite spatial resolution and, separately, under comparison of energies on spatial slices. Here the new input is sufficiency of only the local cubic light records for stress contrasts, together with a test of possible conservation across varied geometries. The source selection, the derivation of geometry from material dynamics, and a measurement in nature remain separate scientific questions.

Related work includes [Puetzfeld, Obukhov and Lämmerzahl on the gravitational clock compass](https://arxiv.org/abs/1805.10673), [Brewin on normal-coordinate expansions](https://arxiv.org/abs/0903.2087) and [Teyssandier and Le Poncin-Lafitte on light transfer](https://arxiv.org/abs/gr-qc/0403094). For the field equation see [Navarro on natural divergence-free tensors](https://arxiv.org/abs/1306.4354) and [Ellis and colleagues on trace-free Einstein equations](https://arxiv.org/abs/1008.1196). No priority claim or physical confirmation is made.
