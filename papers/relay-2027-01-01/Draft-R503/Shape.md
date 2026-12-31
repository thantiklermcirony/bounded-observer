# The best finite clock for a rotating sign

[R503 guide](README.md) · [Central theorem](Shared.md)

**R503 · Mathematical draft and synthetic checks**

How closely can a finite list of possible arrival times imitate the continuous clock in the R502 order test? For one rotating sign the minimum has an exact scalar convex formulation at any fixed bin probabilities. A single spin attains it. No higher-dimensional trajectory improves the score. Equal probabilities get the first two asymptotic terms right but can lose at finite size.

## What is being minimized

Let the ordered mark distribution have $N$ atoms with positive masses $w_j$ summing to one. Equal arrival times allow consecutive reads with no extra evolution. Sample marks independently with replacement. In the Hilbert space of the R502 correlation proof let $x_0$ be the initial sign vector, $x_j$ its vector at the $`j`$th possible time, and $k y_j$ the vector of the proposed derivative there. Assume $k>0$, $`\|x_0\|=1`$, and each pair $x_j,y_j$ orthonormal. No cross-time geometry is prescribed.

For a sign $A$ with proposed derivative $`D=i[H_*,A]`$, $`\{A,D\}=0`$ gives the orthogonality. The fixed norm follows whenever $D^2=k^2 I$, as for a Pauli rotation. It also follows with a stationary reset by taking $k^2=\rho(D^2)$. The argument allows any change of direction between samples. The score concerns the chosen proposal at fixed speed. Allowing an observer to replace a moving proposal by zero would change the optimization.

Put $d_j=k w_j$, $z_0=x_0$, $z_j=z_{j-1}+d_j y_j$. The integrated square of the R502 history error is

```math
S=\frac1k\sum_j d_j\left(\left\|x_j-\frac{z_{j-1}+z_j}2\right\|^2+\frac{d_j^2}{12}\right).
```

Indeed a single quantile bin contributes the integral of $`\|x_j-z_{j-1}-u d_j y_j\|^2`$ for $`0<u<1`$ times its probability. This identity also follows by representing tied times by ordered uniforms in the same bin. An atom is a possible arrival time, not merely one label attached to a continuously varying time.

## Exact solution at fixed masses

Write $`s_j=\|z_j\|^2`$, $s_0=1$. For each adjacent pair define
$$
m_j=\frac{s_{j-1}+s_j}2,\qquad v_j=\frac{s_j-s_{j-1}}{2d_j},\qquad
h_j=m_j-\frac{d_j^2}{4}-v_j^2 .
$$
Then the **sharp minimum** over all frames is

```math
S_*(w,k)=\frac1k\min_{s_1,\ldots,s_N:\ h_j\ge0}\;
\sum_j d_j\left(1+m_j-\frac{d_j^2}6-2\sqrt{h_j}\right).
```

To prove it decompose $z_{j-1}=p_j x_j+(v_j-d_j/2)y_j+e_j$ with $e_j$ perpendicular to the pair. Then $`h_j=p_j^2+\|e_j\|^2`$. The squared midpoint error is $`(1-p_j)^2+v_j^2+\|e_j\|^2`$. Thus at any fixed radii the lower bound is realized by $e_j=0,\ p_j=\sqrt{h_j}$. To realize every step in one plane, identify that plane with the complex numbers, take $z_0=1$ and use
$$
x_j=\frac{z_{j-1}}{p_j+i(v_j-d_j/2)},\qquad y_j=i x_j,\qquad z_j=z_{j-1}+i d_j x_j.
$$
The denominator has modulus $\sqrt{s_{j-1}}$. If it is zero any unit $x_j$ works. The optimum below never encounters that exception. A single Pauli pair $X,Y$ rotating about $Z$ at unit speed realizes these phases. Use successive strictly increasing physical times lifting $\arg x_j$ modulo $2\pi$. This constructs a forward, time-homogeneous spin orbit with the prescribed mark probabilities. Additional whole turns can be needed. It does not construct a clock producing the marks, enforce a deadline or assume the mark generator is free.

**Existence and uniqueness.** The feasible set is convex by concavity of $h_j$. It is compact because $h_j\ge0$ implies $s_{j-1},s_j\ge0$ and $\sqrt{s_j}\le\sqrt{s_{j-1}}+d_j$. A strictly feasible path is $s_j=1+\sum_{\ell\le j} d_\ell^2$, giving $h_j=s_{j-1}$. Any boundary point with some $h_j=0$ can be improved by moving a small fraction toward this path. The square root gain there is of order at least the square root of the fraction, while losses on positive bins are at most linear. At interior points the objective is strictly convex. Indeed for an edge and a variation of the two radii squared, the second variation of that edge's contribution before division by $k$ is
$$
\frac{d_j}{2h_j^{3/2}}(\delta m_j-2v_j\delta v_j)^2
+\frac{2d_j}{\sqrt{h_j}}(\delta v_j)^2,
$$
positive for every nonzero variation. This proves uniqueness of the minimizing radii.

**A direct certificate.** Write $P_j=\sqrt{h_j}>0,V_j=v_j$ on the optimal path. Define
$$
a_j=\frac{(d_j/2)(P_j-1)-V_j}{P_j},\qquad
b_j=\frac{(d_j/2)(P_j-1)+V_j}{P_j}.
$$
These are the derivatives of the unnormalized edge cost with respect to the left and right squared radii. Therefore $b_j+a_{j+1}=0$ and $b_N=0$. Conversely these equations suffice. For any other frames, using their actual decomposition $p_j,v_j,e_j$ as above, the exact gap is

```math
S-S_*=\frac1k\sum_j\frac{d_j}{P_j}
 \left((p_j-P_j)^2+(v_j-V_j)^2+\|e_j\|^2\right).
```

Expand the squares edge by edge. The remaining linear terms in the changes of squared radii have coefficients $a_j,b_j$ and telescope by stationarity. Thus equality forces the optimal coefficients and no component of the accumulated vector outside each current pair. Without a common rotation structure, this does not force the whole trajectory to lie in one fixed plane.

**Strict excess.** The simpler bound $\sum_j d_j^3/(12k)$ is always strict. The first midpoint residual is at least $\sqrt{1+d_1^2/4}-1$ in norm by comparing $x_1-(d_1/2)y_1$ with $x_0$. A zero score is impossible at fixed nonzero speed and finite support.

## Optimizing the mark probabilities

A finite recursion gives the exact variable-mass answer as well. Let $V_n(s,b)$ be the least unnormalized cost with at most $n$ bins, initial squared radius $s$ and remaining total angle $b$. Set $V_n(s,0)=0$ and $V_0(s,b)=+\infty$ for $b>0$. For $b>0$ take the infimum over $`0<d\le b`$ and $r$ between $(\sqrt s-d)^2$ and $(\sqrt s+d)^2$ of
$$
d\left(1+\frac{s+r}2-\frac{d^2}{6}
-2\sqrt{\frac{s+r}2-\frac{d^2}{4}-\frac{(r-s)^2}{4d^2}}\right)+V_{n-1}(r,b-d).
$$
The answer is $V_N(1,k)/k$. This follows by splitting off the first edge. Existence follows independently from minimizing the original planar cost over the closed probability simplex and a product of unit circles, discarding zero bins. No joint convexity in probabilities is required.

Using an extra bin **strictly improves** the optimum. Split the first bin into two positive lengths $d,d'$ and initially repeat the same pair. The score has not changed. The two $p$ values are equal to the original $p\in(0,1]$, and the second $v$ exceeds the first by $(d+d')/2$. The derivative at the new internal radius is $b_1+a_2=(d+d')(1/2-1/p)<0$. Both new edges are interior, so varying that radius improves the score. Consequently all $N$ bins must be used.

**Equal masses can lose.** Take $N=2,k=2,d_1=d_2=1$. Put $s_1=1+y$, $p=\sqrt{3/4+y/2-y^2/4}$, $r=\sqrt{1+y}$, $c=\sqrt{5/4}$. At fixed $s_1$ the final edge has least cost $1/12+(c-r)^2$ by radial alignment. Hence the optimum solves
$$
3/2-(1-y)/(2p)-c/r=0 .
$$
This expression is strictly increasing by strict convexity and has opposite signs at $0.160,0.161$ by direct substitution. At fixed optimal $s_1$, varying $d_1$ upward and $d_2$ downward by the same amount gives derivative of the total unnormalized cost
$$
3/2+y/2-2p+(1-y^2)/(2p)-
\left(1/4+(c-r)^2+(c-r)/(2c)\right).
$$
It exceeds $0.02$ throughout that bracket, using $`0.907<p<0.908`$, $`1.077<r<1.078`$, $`1.118<c<1.119`$. Reducing the first width a little therefore improves the score. Numerically, $w_1\approx0.489193$ gives $0.0914782$ compared with $0.0916496$ at equal masses.

## Sharp two-term memory cost

For fixed $k>0$, both the optimum with equal masses and the optimum with freely chosen masses have the same expansion as $N\to\infty$,
$$
\boxed{\displaystyle
S_{\min}=\frac{k^2}{12N^2}+\frac{k^3\tanh k}{64N^4}+o(N^{-4}).}
$$
The positive second term is the cost of requiring each measured sign to remain a unit vector. It cannot be eliminated by changing the probabilities.

**Proof.** Write $\delta=k/N$. For a planar optimized path let $W$ linearly interpolate $(s_j-1)/\delta^2$ at the nodes $t_j=\sum_{\ell\le j} d_\ell$ in the bookkeeping interval $[0,k]$. Then $W'=2v_j/\delta^2$ on each edge. Define
$$
J(W)=\int_0^k\left(W'(t)^2+(W(t)-1/4)^2\right)dt,\qquad W(0)=0.
$$
Its minimum is $\tanh(k)/16$, attained at $`W_*(t)=(1-\cosh(k-t)/\cosh k)/4`$. Indeed $`W_*''=W_*-1/4`$ and $`W_*'(k)=0`$, so the first variation vanishes by integration by parts. The remaining quadratic form in the difference is nonnegative. Integrating the derivative of $`(W_*-1/4)W_*'`$ gives the stated minimum.

For an upper bound use $d_j=\delta$ and sample $`s_j=1+\delta^2 W_*(j\delta)`$. Then $h_j=1+O(\delta^2)>0$, $`v_j/\delta^2=W_*'/2+o(1)`$ and $`(p_j-1)/\delta^2=(W_*-1/4)/2+o(1)`$ uniformly on the edges by the formula for $h_j$. The planar realization gives

```math
kS=k\delta^2/12+(\delta^4/4)J(W_*)+o(\delta^4).
```

Here even additional full periods are unnecessary for large $N$. In the planar recursion the half-edge angles are $\arctan((d_j/2\pm v_j)/p_j)=\delta/2\pm v_j+O(\delta^3)$. They are positive and the total angle through the last midpoint is $k-\delta/2+O(\delta^2)$.

For the lower bound consider minimizing paths with fixed equal or freely chosen masses. The upper bound and the identity
$$
\sum_j d_j^3-k\delta^2=\sum_j (d_j-\delta)^2(d_j+2\delta)
$$
imply both $\sum_j(d_j-\delta)^2(d_j+2\delta)=O(\delta^4)$ and $\sum_j d_j((p_j-1)^2+v_j^2)=O(\delta^4)$. Hence $d_j/\delta=1+O(\sqrt\delta)$ uniformly and $(p_j-1)^2+v_j^2=O(\delta^3)$ on every edge. The integral of $W'^2$ stays bounded. Since $W(0)=0$, Cauchy–Schwarz bounds $W$ uniformly and its variation on any edge by $O(\sqrt\delta)$. On that edge use
$$
\frac{2(p_j-1)}{\delta^2}
=\frac{W(t_{j-1})+W(t_j)}{2}
-\frac{d_j^2}{4\delta^2}
-\frac{v_j^2+(p_j-1)^2}{\delta^2}
=W(t)-\frac14+O(\sqrt\delta).
$$
Thus the residual beyond the cubic sum is $\delta^4(J(W)+o(1))/4$, at least $`\delta^4(J(W_*)+o(1))/4`$. Dividing by $k$ proves the expansion. For varying optimal widths the nonnegative excess in the cubic sum must itself be $o(\delta^4)$.

## More signs and a skew proposal

For a list of signs with a real skew proposal matrix on their span, assume their equal-time Hilbert vectors remain orthonormal. A stationary tracial experiment on trace-orthonormal signs is sufficient. Apply a real orthogonal basis change bringing the proposal into rotation planes of rates $k_\ell>0$ and fixed directions. This preserves the sum of squared residuals. The total score is at least $`2\sum_\ell S_*(w,k_\ell)`$ with common weights. Each plane can realize both component minima simultaneously by rotating a Pauli pair and leaving the fixed directions fixed.

For distinct planes simultaneous attainment with the same physical times needs compatible phases. Without an upper limit on times the bound is a sharp **infimum** over finite unitary models. Choose independent spins with rationally independent real frequencies. The corresponding one-parameter orbit is dense on the product of circles. To see this, every nonconstant Fourier character has vanishing long-time average by direct integration. Uniform approximation by trigonometric polynomials extends this to continuous functions, hence every open phase box is visited at arbitrarily late times. Successively approximate the optimal phases in each bin and use continuity of the score. For arbitrary orthogonally mixed sign coordinates take anticommuting Clifford generators instead of commuting spins, so that every unit real combination is still a sign. Explicitly take strings of $Z$ on earlier spins followed by $X$ or $Y$ at the current spin and identities on later spins. Local $Z$ rotations implement independent planar turns. A fixed extra generator can use a string of $Z$ on all spins, or extra inactive spins for multiple fixed directions. A particular given apparatus may not attain this infimum. The same two-term expansion for the infimum follows by using the single-plane lower bounds and the equal-mass upper construction simultaneously.

These statements concern finite support of measurement times. The number of possible times alone does not give a lower bound on the Hilbert dimension of an arbitrary physical timer. For a counter storing one of $N$ distinguishable classical labels it is meaningful to compare the cost with the $\lceil\log_2 N\rceil$ bits needed for that storage. A finite apparatus with a continuous arrival law lies outside the finite-bin assumption.

[Reproducible checks](shape.py) and [transcript](shape.txt) cover synthetic arbitrary frames, positive-time Pauli realizations, the exact gap, strict improvement on splitting the first bin and the corrected large-$`N`$ coefficient. The mathematical proofs are written arguments.
