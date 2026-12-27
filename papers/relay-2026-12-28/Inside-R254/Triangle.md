# When do returning signals force a Lorentz cone?

**Daniel John Murray · The Bounded Observer · R254 · 27 December 2026 UTC · Analytical draft for review**

[Guide](README.md) · [Two small motions](Pair.md) · [Different carriers](Shared.md) · [Finite observations](Finite.md) · [Checks](Checks.md)

## 1 · An observation with one clock

Place three relays at fixed positions relative to one another in an inertial laboratory. Send two signals around the triangle simultaneously in opposite senses. An immediate relay uses the earliest allowed arrival. Does one return before the other?

For one laboratory the answer can be a tie for **every** triangle, even if the fastest travel time is the sum of the absolute changes in three coordinates. That law has an octahedron of allowed velocities. It gives no priority to a route over the reverse route.

Here is a stronger test. Repeat the comparison in two other laboratories moving along independent directions relative to the first. Neither needs to move fast. No numerical travel time in one laboratory has to equal a travel time in another. Only the tie in each experiment matters.

**Theorem.** Let there be $n\ge3$ spatial translation coordinates and one time coordinate. Assume a common, closed, convex, pointed, full-dimensional cone of reachable spacetime displacements. Use an interior reference clock and a time coordinate strictly positive on the nonzero cone. Assume parallel inertial worldlines and additive, stationary, earliest-arrival times as detailed below. Suppose

1. every triangle ties in the reference laboratory,
2. every triangle ties in each of $n-1$ further laboratories whose velocity vectors are independent in the reference space, and
3. at least two of those receding clocks give reference echo ratios strictly above 1 and at most $11/9$.

Then the cone is linearly equivalent to a future Lorentz cone. In the reference coordinates after synchronisation by echoes there is a positive definite symmetric form $G$ with

```math
 C=\{(t,x):t\geq0,\ t^2\geq G(x,x)\}.
```

Conversely, this cone gives a tie in every parallel inertial laboratory. The number of independent motion directions is sharp for this class. The numerical bound on echo ratio is a convenient sufficient bound. We do not claim it is sharp.

The **number of laboratories** is finite. Each all-triangles condition concerns a continuum of tests. A [finite protocol](Finite.md) has a different conclusion. The theorem is about the boundary of reachability for a specified task. It imposes no such boundary on each carrier separately.

## 2 · Inputs and calibration

Let $X$ be the real vector space of spatial translations. An event is $(t,x)$, and a reference clock follows $(t,0)$. These labels already provide a flat affine spacetime and a translation law. There is no given spatial metric, angle, boost, dispersion law or invariant time scale. The time-positive section at $t=1$ is a compact convex body containing zero in its interior. Its gauge $F$ is the reference least arrival time, so $`C=\{t\ge F(x)\}`$. It is finite, continuous, subadditive, positively homogeneous and positive away from zero.

The cone describes an ideal or a scaling-limit experiment. A relay can use the received information on the next leg. Its own delay must be absent, subtracted, the same in both directions in total, or negligible under the stated scaling limit. The same cone applies after changing laboratories. Direction-dependent apparatus delays, path-dependent routing, rotation, forbidden turns and non-repeatable preparations could violate these assumptions. The experiment uses one clock at the point of departure and return. An unknown common positive clock factor in a laboratory leaves a tie unchanged.

Write $A(x)=(F(x)-F(-x))/2$. For oriented edges $x,y,-x-y$ the difference of the two durations is exactly

$$
 2\big[A(x)+A(y)-A(x+y)\big].
$$

Thus all ties give a continuous additive, hence linear, $A$. Change the time label to $t-A(x)$. This leaves every closed comparison unchanged. Now the least time is the norm $N(x)=(F(x)+F(-x))/2$, half the return time. The reference spatial reversal $S_0(t,x)=(t,-x)$ preserves the cone. This derivation explains exactly what is learned at rest. A norm alone need not have a quadratic square.

Use this time convention henceforth. A receding laboratory through the origin moves as $x=vt$ with $N(v)=\beta<1$. If a pulse departs the origin at time $t_1>0$, reflects at that laboratory and returns at $t_2$, the reflection time $`t_*`$ obeys $`t_*-t_1=t_2-t_*=\beta t_*`$. Therefore

$$
 \frac{t_2}{t_1}=\frac{1+\beta}{1-\beta}.
$$

The times are elapsed since coincidence. The threshold $11/9$ means $\beta\le 1/10$. It compares two readings of the same stationary clock. It does not require a ruler aboard the moving laboratory.

## 3 · How each tie supplies a symmetry

Use $r=x-tv$ as a label for a line in the moving laboratory. To reach the line displaced by $r$, the least time $T_v(r)$ solves

$$
 T_v(r)=N(r+T_v(r)v).
$$

The right side is a contraction in time with factor $\beta$. The solution is unique and the possible times form the half-line above it. Every moving triangle is represented since any spatial slice labelling the parallel lines gives the same set of triples. Write $L_v(r)=(T_v(r)-T_v(-r))/2$. The triangle test gives linearity of $L_v$ by the same argument as before.

The map $S_v$ in these coordinates sends $(t,r)$ to $(t-2L_v(r),-r)$. It preserves the cone, since it carries the boundary at $T_v(r)$ to the boundary at $T_v(-r)$ and preserves subsequent waiting. It is its own inverse. No physical operation reflecting the whole world is postulated.

Put $u=v/\beta$ and $p=(1-\beta^2)L_v/\beta$. Then $N(u)=p(u)=1$ since $T_v(u)=1/(1-\beta)$ and $T_v(-u)=1/(1+\beta)$. Multiplying the two reflections in the original labels gives

$$
 B_u=S_v S_0,\qquad
 B_u(t,x)=(c t+s p(x),\ x+[(c-1)p(x)+s t]u),
$$

$$
 c=\frac{1+\beta^2}{1-\beta^2},\qquad
 s=\frac{2\beta}{1-\beta^2}.
$$

The hyperbolic coefficients have appeared before the spatial norm is known to be quadratic. Equivalently $B_u=\exp(r_u K_u)$ with $K_u(t,x)=(p(x),tu)$ and $r_u=\log((1+\beta)/(1-\beta))$. Indeed $K_u^3=K_u$, so the exponential has just three matrix terms. The positive and negative eigenlines of $K_u$ are spanned by $(1,u)$ and $(1,-u)$.

For any $x$ with $N(x)\le1$, applying all integer powers to $(1,x)$ gives time coordinates $\cosh(k r_u)+p(x)\sinh(k r_u)\ge0$. Sending $k$ to both ends shows $|p(x)|\le1$. If $p(x)=1$, the negative powers have time tending to zero and spatial part tending to $x-u$. Since only the origin in the cone has time zero, $x=u$. The corresponding statement at $-1$ follows by reversal. This strict exposure was derived without smoothness or strict convexity of the starting body.

## 4 · Two motions suffice to start

A discrete symmetry need not contain its fractional powers. The [two-motion lemma](Pair.md) supplies this missing step. For any two independent directions satisfying the echo bound, their two symmetries generate arbitrarily small nonidentity commutators. On their three-dimensional time and space block, an infinitesimal rotation follows. This yields **all** real powers of both boosts. Pairing either continuous family with any further tested direction gives continuous boosts in that direction too. The proof uses matrix limits and needs neither smoothness of the boundary nor a general relativity postulate.

## 5 · The ruler follows

Take one direction $u$ with functional $p$. Write $x=a u+y$, $a=p(x)$, $p(y)=0$. On the boundary at time $t=N(x)$, we have $t>|a|$ unless $y=0$, by strict exposure. In the first case apply the continuous boost whose hyperbolic tangent is $-a/t$. Its spatial output is $y$ and its time is $\sqrt{t^2-a^2}$. The boundary must map to itself. Thus, including $y=0$ by homogeneity,

$$
 N(x)^2=p(x)^2+N(x-p(x)u)^2,\qquad
 N(x+s u)^2=N(x)^2+2s p(x)+s^2 .
$$

Computing the square after two such additions in reverse orders gives $p_i(u_j)=p_j(u_i)$. On the span $U$ of the $n-1$ tested directions the matrix $G_{ij}=p_i(u_j)$ is symmetric and positive definite, since the displayed formula gives the actual squared norm there. Therefore $X=U\oplus\bigcap_i\ker p_i$. For $z$ in that intersection,

$$
 N\left(z+\sum_i a_i u_i\right)^2=N(z)^2+\sum_{ij}G_{ij}a_i a_j.
$$

The intersection has dimension one. On a line the square of every norm is quadratic. This proves the theorem. The full spatial form is recoverable by polarisation of measured half-return times. Choosing another time unit rescales the form. The Euclidean inner product describes the reference slice in these units.

**Converse.** If $N(x)^2=G(x,x)$, the positive root of the moving arrival equation has odd part $L_v(x)=G(v,x)/(1-G(v,v))$. It is linear, so every moving triangle ties.

**Sharp failure.** With only $k\le n-2$ independent directions, take

```math
 N(a,z)^2=\sum_{i=1}^k a_i^2+\|z\|_4^2 .
```

The residual dimension is at least two. This is a norm by the triangle inequalities in each factor and for the two-component square sum. Motion confined to the first factor gives a linear odd part by the same quadratic equation, at every allowed speed. Yet two distinct unit coordinate vectors $e,f$ of the residual factor have $N(e+f)^2+N(e-f)^2=2\sqrt2$ in place of 4. The centrally symmetric velocity body cannot be an ellipsoid. That rules out a Lorentz cone even up to a general linear change of spacetime coordinates, because every compact hyperplane section of such a cone through its interior is an ellipsoid. In three spatial coordinates one can test every triangle for an entire line of motions and still miss the failure.

## 6 · Where the result sits

The use of triangle reversal to test the consistency of clock synchronisation has precedents. [Minguzzi and Macdonald](https://arxiv.org/abs/gr-qc/0211091) discuss reversal, synchronisation and the stronger law of constant speed over closed paths. Here no path length is given. We use reversal alone, repeated in different inertial families.

The corresponding symmetries of the velocity body are projective centres. See [Kelly and Straus](https://doi.org/10.4153/CJM-1960-050-7) on planar centres. A close higher-dimensional precedent is [Kurusa, Theorem 4.5](https://arxiv.org/pdf/1812.09312#page=11), using two centres on each of a pencil of directions with irrational distance ratios in a projective-metric setting. Our argument works directly on a cone using a single moving centre on each tested direction, with a smallness condition on two motions. We claim no priority for the group method or the characterisation. The argument and its relation to previous results need expert review.

[Earlier R225](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-26/Inside-R225) required a universal sign test on a response and its spectrum. The present hypothesis is independent of that proof strategy. It does not require the Fourier support of a finite detector to be Lorentz invariant. It also does not prove symmetry of the spectrum. A convex propagation cone and reversal under motion are substantial physical inputs. The question left for the observer theory is why a world permitting observers should satisfy this particular reversal test.
