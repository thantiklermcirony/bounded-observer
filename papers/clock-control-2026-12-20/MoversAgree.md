# When different movers recover the same curvature

[Illustrated guide](What-the-Pulses-Measure.pdf) · [Conserved circuit](Diamond.md) · [Checks](MoversAgree.py) · [Output](MoversAgree.txt) · [Algebra in Lean](Diamond.lean)

If we put a metric into every edge, it is unsurprising that an observer recovers curvature. Can we instead say what two observers have to agree about for a single curvature to exist?

**[P] A criterion without an input inner product.** Start with additive paths in an affine space, a specified locally conserved exchange of carriers and a smooth homogeneous edge response. Allow that response to depend on the direction of travel. Measure the response of a very short, narrow circuit. Two directions enter, one for the motion of the apparatus and the other for the separation of the alternatives. If exchanging their roles preserves the answer, the readings are those of a single linearized curvature field. Conversely that representation requires agreement under exchange. The field is obtained by differentiating the edge response at **any one** reference motion.

This gives a test for a common description. It does not establish that every mover passes the test. A second counterexample passes every narrow test yet fails a finite-opening experiment.

## 1. A more general family of carriers

Fix an open affine region with translation space $V$ of dimension four and a nonempty open convex cone $C$ of allowed forward increments. For each $q\in C$ a leg advances along $q$ and has a conserved additive label $q$ in the same coordinates. Fractions of the carrier multiply its contribution to both the counts and the reading. This links transport to charge and makes continuously many velocities and splittings available. It is a **physical premise**. A web of arbitrary finite trips need not have it.

Use a local phase rate $L(x,q)$ per unit affine parameter. Require $L(x,a q)=a^2L(x,q)$ for $a>0$. This scaling holds when increasing the label by $a$ both multiplies the amount carried by $a$ and traverses the path $a$ times as fast per parameter. We assume the calibration. No bilinear expression in $q$, null speed, orthogonality, direction average or distance is required. Take two continuous derivatives in position and four in the carrier variable, including the mixed derivatives used below.

For a base motion $u\in C$ choose a separation increment $w$ with $u\pm w\in C$. In [the three-step pattern](Diamond.md) replace the wait by a full carrier along $u$ and the two flights by half carriers along $u+w,u-w$. The label balance at a local meeting is exact. The generalized flights can be massive. Requiring only null flights would generally forbid the small variations used here.

Use $D_u$ for the position derivative, $\partial_u$ for the carrier derivative and $I_u$ for integration along $u$ over parameter length $d$. Write $L_q=L(x,q)$. Factoring the shifts as in Diamond gives an exact early-minus-late signal $I_u I_{u+w}I_{u-w}K$ with

```math
 K(u,w)=
 - (D_u^2-D_w^2)L_u+
 \tfrac12D_u[(D_u-D_w)L_{u+w}+(D_u+D_w)L_{u-w}] . \tag{1}
```

The three integrations act on position. At a given event take first the short-leg limit after dividing the signal by $d^3$, then put $w=s v$, divide by $s^2$ and take $s$ to zero. A Taylor expansion gives

```math
 A(u,v)=D_v^2 L_u-D_uD_v\partial_v L_u
                   +\tfrac12 D_u^2\partial_v^2 L_u . \tag{2}
```

Here $\partial_v L_u$ means differentiating $L(x,q)$ at $q=u$, in direction $v$. The short-leg limit uses continuity of the integrand. An arbitrary $v\in V$ is possible since the cone is open. An actual estimate from finitely many observations requires an independent bound on size errors and sufficiently fine phase resolution.

Equation (2) is quadratic in the separation $v$. Homogeneity and Euler differentiation give $\partial_u L_u=2L_u$, $\partial_u\partial_v L_u=\partial_v L_u$. Hence $A(u,v+t u)=A(u,v)$ and $A(u,u)=0$. It is degree two homogeneous in $u$, which by itself does not imply a quadratic polynomial in $u$.

## 2. The exchange test

At each position ask for

$$
 A(u,v)=A(v,u)\qquad (u,v\in C). \tag{3}
$$

A direction used to set the motion in one run is used to separate the paths in the other. All settings use the same additive normalization. The test does not ask for any curvature value.

**Ten reference motions suffice against an arbitrary motion.** Choose four independent $e_i$ in the cone and the six averages $(e_i+e_j)/2$. Call these ten vectors $a_i$ collectively. Their evaluations determine a homogeneous quadratic form on $V$ by polarization. Write $p_i(v)$ for the cardinal quadratics. In coordinates $v=\sum_j x_j e_j$, with $S=\sum x_j$, use $x_j(2x_j-S)$ at each vertex and $4x_jx_k$ for a midpoint. They evaluate to one at their own node and zero at the others.

If (3) holds for arbitrary $u$ against each reference, then

$$
 A(u,v)=\sum_i p_i(v) A(u,a_i)=\sum_i p_i(v) A(a_i,u).
$$

This gives a biquadratic polynomial extending the readings to all $V$. Its symmetry follows from (3) on the reference pairs by interpolation in both variables. The extension vanishes on the diagonal by the polynomial identity principle. This test uses ten families of comparisons. Checking the ten by ten grid alone cannot constrain every other velocity.

## 3. Recover a field, including spatial compatibility

Fix any constant $q\in C$ and form the symmetric field $h_{ij}(x)=\partial_i\partial_j L(x,q)$ using carrier derivatives. We show that, everywhere on the region,

$$
 \boxed{ A(u,v)=
 \tfrac12\big[D_v^2 h(u,u)-2D_uD_v h(u,v)+D_u^2 h(v,v)\big].} \tag{4}
$$

The right hand side is minus the linearized covariant curvature component in the conventions of Diamond. It uses no inverse metric. Defining $h$ by a Hessian does not prove (4), because (2) uses the velocity of the **actual** mover.

For the proof, let $A(q;u,v)$ denote polarization in the second slot with factor $1/2$. In the next expressions only the first slot $q$ is differentiated. Write $B$ for the bracket in (4), and put

$$
 X=D_qD_u\partial_u\partial_v^2 L_q,\qquad
 Y=D_qD_v\partial_v\partial_u^2 L_q,\qquad
 Z=D_q^2\partial_u^2\partial_v^2 L_q .
$$

Twice differentiating (2), including the occurrences of $q$ in the position derivatives, yields

```math
 \begin{aligned}
 \partial_u^2 A(q,v)&=B+2X-Y+Z/2,\\
 \partial_v^2 A(q,u)&=B+2Y-X+Z/2,\\
 \partial_u\partial_v A(q;u,v)&=-B/2+(X+Y)/2+Z/2 .
 \end{aligned} \tag{5}
```

The first two left sides are $2A(u,v)$ by biquadratic symmetry. The third is $-A(u,v)$. Indeed if $S$ denotes the full paired polarization, the coefficient of $t^2$ in $A(u+t v,u+t v)=0$ gives $2A(u,v)+4S(u,v;u,v)=0$. Add the first two equations of (5) and subtract twice the third. All third and fourth carrier derivatives cancel, leaving $6A=3B$. This proves (4) for any fixed reference $q$. The converse follows by exchanging $u,v$ in (4).

This is stronger than fitting a tensor separately at each point. The same differentiable field $h(x)$ works throughout the region, so the corresponding curvature has the linear differential Bianchi identity, distributionally by commutation of derivatives. Different constant reference choices have the same curvature. No claim about topology or uniqueness of the potential is needed. A position-dependent choice of reference would add chain-rule terms. No nondegeneracy, Lorentz signature, field equation or universality across different carrier species follows. For related but different questions of reconstructing geometry from motion see [Bucataru and Muzsnay](https://arxiv.org/abs/1212.1248) on sprays and Finsler metrizability. Here the conclusions concern a linear circuit response.

## 4. Stable inference and its price

Restrict both directions to the simplex $x_i\ge0,\sum x_i=1$. Suppose each of the ten true exchange discrepancies is bounded by $\epsilon$ **uniformly** over the other motion. The cardinal polynomials sum to one. Each vertex polynomial is at least $-1/8$, and midpoint polynomials are nonnegative. Thus $\sum |p_i|\le2$.

Use $B_0(u,v)=\sum_i p_i(v)A(a_i,u)$. The deviation from $A(u,v)$ is at most $2\epsilon$. Interpolation on both sets of nodes gives $|B_0(u,v)-B_0(v,u)|\le4\epsilon$. Its symmetric part $S_0$ therefore differs from the observations by at most $4\epsilon$. On the diagonal $|S_0(u,u)|\le2\epsilon$.

Let $P$ be the fully symmetric polarization of the quartic $S_0(u,u)$. Its value $P(u,u,v,v)$ is a signed subset sum of the quartic on the four arguments $u,u,v,v$, divided by $4!$. A sum of $m$ arguments is $m$ times a point in the simplex. Consequently

$$
 |P(u,u,v,v)|\le \frac{2\epsilon}{24}\sum_{m=1}^4 {4\choose m}m^4
 =\frac{1360}{24}\epsilon .
$$

Subtract this term from $S_0(u,v)$. The resulting symmetric biquadratic $Q$ has zero diagonal and approximates the readings within $61\epsilon$. Such a form represents algebraic curvature. Explicitly, writing $Q$ also for its paired polarization, use

$$
 R(a,b,c,d)=-\tfrac23[Q(a,c;b,d)-Q(a,d;b,c)] .
$$

Pair symmetry gives both antisymmetries, pair exchange and cyclic cancellation. The diagonal polarization relation gives $-R(u,v,u,v)=Q(u,v)$. **This noisy statement is pointwise.** Uniformly small errors need not have small derivatives, so section 3 cannot be applied to noisy data without extra regularity control. A known Lipschitz bound on each discrepancy and a covering mesh would extend a finite test with the corresponding mesh allowance.

## 5. What exchange fails to exclude

Take $q_0>0$ with unrestricted remaining coordinates and let $t=q_1/q_0$. The two examples depend on the first two coordinates alone. These subscripts are coordinate labels, with no index lowering.

**First failure.** With $L=(x_0^2/2) q_0^2 t^4$, equation (2) gives $A(u,v)=6(u_1/u_0)^2 (u_0 v_1-u_1 v_0)^2$. The two forward directions $(1,1)$ and $(1,0)$ give six and zero on exchange. The same balances and homogeneity allow incompatible readings.

**More surprising failure.** Put

$$
 L=-\frac{x_0^2}{4} q_0^2 t^4+x_0x_1 q_0^2 t^3 . \tag{6}
$$

Every $A(u,v)$ vanishes. By the shear property it suffices to take $u=(a,at)$ and $v=(0,b)$. The three terms of (2) total $0-3a^2t^2b^2+(-3+6)a^2t^2b^2=0$. All other coordinates are spectators. Yet with $u=(1,0)$ and $w=(0,s)$, equation (1) gives $K=-3s^4/2$. The full phase is $-3d^3s^4/2$. This is visible even with perfect agreement in every infinitesimally narrow comparison.

**An exact additional test within this path family.** Require opening independence after dividing the short-leg coefficient by $s^2$ for every allowed opening on each ray, so $K(u,s v)=s^2A(u,v)$. Any quadratic edge law $L=h(q,q)/2$ has this property by (1). Together with exchange it suffices for the entire family of finite circuits to agree with the single field in (4), since the integrands agree pointwise before the three translations are averaged. If all the finite circuits agree with a common smooth quadratic law, taking short-leg limits recovers both tests. This asserts equivalence of the circuit readings. Additions to $L$ invisible to every such comparison remain undetermined.

[MoversAgree.py](MoversAgree.py) checks (5) with rational polynomials, both failures, interpolation and the stability constants. [Diamond.lean](Diamond.lean) checks the algebraic cancellation and selected bounds. Differentiation, the passage to limits and the identification with transported physical charges remain written arguments. The cone, affine dimension, local exchange, regularity and accessible controls are inputs. No experiment establishing the exchange or opening condition is reported.
