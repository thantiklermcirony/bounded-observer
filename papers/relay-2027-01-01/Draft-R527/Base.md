# The optimum chained Bell score of a two-qubit state

**R527 reading copy of R526 with local navigation updated.** See [the priority audit](Prior.md) for the published six-edge formula and its geometric precedents.

**Daniel John Murray · Bounded Observer R526 · 31 December 2026 · Research draft for review**  
[Fixed endpoint theorem](Angles.md) · [Numerical check](free.py) · [Results](free.txt) · [Proof status](Kernels.md)

## 1. Statement

Fix any two-qubit density operator $\rho$. Form the real correlation matrix $`T_{ij}=\mathrm{Tr}(\rho\,\sigma_i\otimes\sigma_j)`$ for the three Pauli matrices. Write $s_1\ge s_2\ge s_3\ge0$ for its singular values. Take even $L\ge4$ vertices, alternating the two parties. Each vertex has a binary observable with outputs $\pm1$. Add the correlations of successive pairs with a minus sign on the closing edge. Equivalently take the endpoint observable to be the negative of the first. Use local measurements on the given state, no postselection, communication or extra shared quantum resource. Classical random mixtures of strategies cannot improve the maximum.

Let $`S_L(V)=L-2C_L^*(V)`$ from the [fixed endpoint theorem](Angles.md), including $S_L(0)=L-2$. For spin measurements (nonconstant projective observables) the maximum is

$$
s_1 S_L(s_2/s_1).
$$

Interpret the product as zero when $s_1=0$. For arbitrary binary positive operator valued measurements the maximum is

```math
\boxed{\max\{L-2,\ s_1 S_L(s_2/s_1)\}} .
```

Thus the third singular value and the two local Bloch vectors do not affect the optimum. This is a theorem proposed here with a mathematical argument. It still needs independent review. The general proof is on paper.

**Consequences.** At four edges the spin result is $2\sqrt{s_1^2+s_2^2}$. Equal leading singular values give $s_1 L\cos(\pi/L)$. The two-label records of [the environment theorem](Extra.md) have singular values $1,V,V$ after phase alignment. In that family requiring the first reading to be the actual record costs nothing in the optimum. This links a question about a retained record to the unrestricted measurement problem.

## 2. From arbitrary measurements to an axial problem

As in the fixed endpoint proof, an optimum exists with all observables projective. If any is constant, cut the cycle there, switching signs of the wrapped observables so that the negative edge is at the end. One must go from a constant to its opposite. Total mismatch is at least one by the triangle inequality for the marginals. Thus the score is at most $L-2$. Returning a constant everywhere achieves it.

For spin observables the correlations are $u^\top T v$ with unit real vectors. Independent orthogonal changes of coordinates are allowed since the directions range over the whole sphere. Diagonalize by singular value decomposition. For $s_1>0$ divide through by it and write the matrix as $\mathrm{diag}(1,V,W)$ where $0\le W\le V\le1$. For fixed $V$ the optimum is convex in $W$, as the maximum of affine functions, and even by reflecting the third component of every Bob direction. Its value is thus bounded by the value at $W=V$. If the latter can be attained in the first two coordinates this bound is exact for every $W$.

At $V=0$ the axial problem reduces to scalar products of numbers in $[-1,1]$ on a signed cycle. Multi-affinity gives a sign optimum and the odd negative parity costs at least one edge, giving $L-2$. For $V=1$ rotational invariance puts the first direction at the pole. Aligning all transverse directions maximizes the remaining correlations for fixed polar angles. The last edge has no transverse term. This gives the fixed endpoint problem. It remains to treat $`0<V<1`$.

## 3. Why a maximizing configuration is planar

The normalized problem is an algebraic optimization. Its matrix need not be a realizable state. Let $A$ be the symmetric cycle adjacency with edge weights $\eta_i$, positive ones except the closing minus one. Write the coordinate columns of the maximizing unit vectors as $z,x,y$, with $z$ the strong coordinate. The score is $(z^\top Az+Vx^\top Ax+Vy^\top Ay)/2$. The pinned construction gives a value strictly above $L-2$. Each direction must align with its field from the two neighbours. A zero field makes the incident terms sum to zero, leaving at most $L-2$. Thus a diagonal matrix $\Lambda$ of strictly positive field lengths satisfies

$$
Az=\Lambda z,\qquad VAx=\Lambda x,\qquad VAy=\Lambda y .
$$

The column $z$ cannot vanish. If it did, some transverse column would contribute positive signed correlation. Exchanging it with the strong column would increase the score.

We show $\Lambda-A$ is nonnegative on a codimension-one subspace. First suppose all $z_i$ are nonzero. Optimize their signs while holding their magnitudes and the other coordinates fixed. Exactly one product $\eta_i z_i z_{i+1}$ is negative. Indeed the signs have odd parity and any odd pattern can be realized, so removing two negative signs would strictly improve the score. From $Az=\Lambda z$,

$$
u^\top(\Lambda-A)u=\sum_i\eta_i z_i z_{i+1}
\left(\frac{u_i}{z_i}-\frac{u_{i+1}}{z_{i+1}}\right)^2 .
$$

Impose the single linear condition killing the negative term.

Two adjacent zeros propagate by the equation for $Az$, which is impossible. If there were two or more isolated zeros, reverse the sign of an entire intervening run of nonzero entries. This preserves the objective and all vector lengths. At one bordering zero exactly one nonzero neighbour term changes sign, contradicting stationarity of this other maximum. Thus there can be only one zero. Deleting it leaves a path whose signed products must all be positive by sign optimization. The same identity applies to the principal submatrix since the omitted neighbour value is zero. The form is again nonnegative on a codimension-one subspace.

On the span of $x,y$ this form equals $(1-1/V)u^\top\Lambda u$, strictly negative for nonzero $u$. Hence $x,y$ are proportional. Rotating the transverse plane puts the solution in the first two coordinates. This establishes the reduction from $W$ to $V$.

## 4. Why fixing the first direction is free

Extend the planar sequence by $n_{i+L}=-n_i$, using angles $a_i$ with $n_i=(\cos a_i,\sin a_i)$. This absorbs the negative sign at the seam. Use $f,K,H_t,F_t$ from [the finite calculation](Angles.md). Stationarity at each angle $a$ with neighbours $b,c$ still gives $f_a(b)=-f_a(c)$ and equality of the squares of adjacent $K$ values. Now the field equations give

$$
K(a,b)+K(a,c)=\lambda_i\big(\sin^2a/V+V\cos^2a\big)>0
$$

even at poles. Hence every edge has the same positive $K=k$. Since the transverse sine reverses sign after $L$ steps, it vanishes or changes sign somewhere. On that edge $k\le V$. Equality would force two consecutive poles, propagating a zero transverse column by stationarity. This would leave only signs with score at most $L-2$. Thus $`0<k<V`$.

Put $t=\arccos(k/V)$. For **every real** $a$, $K(a,a)>k>K(a,a+\pi)$. As a function of its second argument $K$ is a first harmonic. It has exactly one crossing of level $k$ in each of the forward and backward half-turns. The neighbours are on opposite branches by the stationarity equation and the nonzero derivative magnitude $H_t(a)$. Orient the cycle and lift the angles successively to use the forward branch. At its crossing the two partial derivatives of $K$ are respectively $H_t(b),-H_t(a)$, by their magnitudes and the direction of crossing. As before $F_t(b)-F_t(a)=F_t(t)$, extending the integral to the real line.

Antipodal closure requires $L F_t(t)=m F_t(\pi)$ for some positive odd integer $m$ because the integrand has period $\pi$. Replace the entire configuration by

$$
a_j(s)=F_t^{-1}\big(F_t(s)+jF_t(t)\big).
$$

This family includes the optimizer, preserves antipodal closure and has constant $K$ and opposite branches at every vertex. Each configuration is therefore stationary for the angular objective. The derivative of its score along this differentiable family is zero. Set $s=0$. The same maximum is now attained with the first direction pinned to the strong axis. No assumption on the winding number is needed. The fixed endpoint theorem bounds this score even for a path leaving the upper semicircle, since the transverse components can be aligned. Conversely a pinned strategy is admissible in the free problem. This finishes the proof.

## 5. Context and status

[Wehner](https://arxiv.org/abs/quant-ph/0510076) treats the unrestricted quantum bound. [Xiao and colleagues, theorem 1](https://arxiv.org/pdf/2305.14084) give a bound in terms of the leading singular value for spin measurements and discuss saturation. Here the second singular value enters through the exact finite angle problem. For $s_1>0$ and $`s_2<s_1`$ the spin value lies strictly below $s_1 L\cos(\pi/L)$, since raising $V$ to one improves the pinned optimum with positive interior sines (the zero case follows directly). Constant measurements must be included separately when comparing with a spin bound. No priority claim is made.

This is a mathematical optimization within quantum theory. It neither derives that theory from boundedness nor distinguishes it experimentally from itself. The [tests](free.txt) are numerical consistency checks, with no physical observations. [Finite.lean](Finite.lean) checks part of the angular algebra. The matrix reduction, stationarity, integral arguments and complete theorem await formalization and external review.
