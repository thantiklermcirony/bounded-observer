# Two expansion histories fix the clock

**R51 · Strengthening of the continuous-load argument**  
[The constant receiver](README.md) · [Lean](Order.lean) · [Output](Lean-log.txt)

The continuous family used in the first derivation can be reduced to **two distinct nonzero loads**. Neither arbitrarily weak radiation nor an observation of the zero-load limit is necessary. This is an identifiability result in a specified class of dynamical laws. Two histories mean exact functions of time. They are a much stronger input than two scalar measurements.

## Statement

Use [the single-line solution](README.md). Allow any common positive smooth rate function $f(z)$ with $f(1)=1$ and any common continuously differentiable $Q(\chi)$ with $Q(0)=1$. The clock energy is $H_0 n f(z) C^2/2$ and $C=1$. There are two loads $0<\lambda_1<\lambda_2\le1$, common $w=26$, constant impedance $K=1/8$, and expanding solutions on $0\le s\le\pi$ with the same unit launch scale and zero initial clock. Require the specified electric and magnetic profiles to propagate undistorted in each case. Each load has a nonzero electric field. Then on every density and clock reading reached by either solution,
$$
 f(z)=z^{1/3},\qquad \chi=s/w,\qquad Q(\chi)=1-Kw\chi.
$$
Conversely these functions give the desired behavior for both loads and indeed every load in the range by the explicit solution.

## 1. Two ordered traces are enough

Matching the boundary current requires $Q(\chi_j(s))=1-Ks$. Both clocks increase strictly and start together. On their visited intervals $Q$ decreases strictly, so their clock readings agree at every common $s$. Differentiating them gives
$$
 G(b_1(s))=G(b_2(s)),\qquad G(b)=b f(b^{-3}),\quad G(1)=1 .
$$

Suppose first that $`1\le b_1(s)<b_2(s)`$ for all positive $s$ up to some time. Pick any value attained by $G(b_2)$ and take the earliest time attaining it, which exists by continuity and compactness. If that time were positive, $b_2$ must have already passed through the smaller scale $b_1$ of that time. The same value of $G$ would therefore have occurred earlier. This contradiction shows that the only value is one. This is the [formal order lemma](Order.lean), with continuous extensions outside the interval if needed. It forces the two stated laws on the entire ordered segment.

## 2. Why the expanding histories stay ordered

The initial scale derivative is strictly larger at the higher load since the common clock and fluid terms coincide. By continuity there is a first positive segment of strict order. Suppose it ends at a first equality. On the whole open segment the previous argument has already forced $f(z)=z^{1/3}$. Thus one may use the explicit equations there and by continuity at its end. This step avoids assuming the sought clock law globally.

Write $x_j=1/b_j$, $\Delta=\lambda_2-\lambda_1$ and $Q=1-Ks$. We have

```math
 x_j'=-h_j/w,\quad
 h_j^2=(1+x_j^3)^2+x_j^4/12+\lambda_j Q x_j^4+u_j x_j^3,
 \qquad u_j(s)=\lambda_j K\int_0^s x_j(v)\,dv.
```

The already established scale bounds give $`0.7<x_j\le1`$. While $x_1\ge x_2$, the difference of the storage terms satisfies $u_2-u_1\le\Delta K s$. All common contributions to $h^2$ increase with $x$. Therefore
$$
 h_2^2-h_1^2\le\Delta Q+\Delta K s=\Delta,\qquad
 (x_1-x_2)'\le\Delta/(2w),
$$
where $h_j\ge1$. The second inequality also holds when the derivative is negative. It gives $x_1-x_2\le\Delta\pi/52<\Delta/10$.

Now $\lambda_2 x_2-\lambda_1 x_1=\Delta x_2-\lambda_1(x_1-x_2)>0$. In particular $u_2>u_1$ at every positive time in that segment. At a first equality of scales the higher load would have both larger radiation and larger storage. It would have $h_2>h_1$ and $(x_1-x_2)'>0$, impossible for the first return of a positive differentiable difference to zero. This proves the order and closes the argument. [Lean](Order.lean) checks the earliest-time argument, algebra for the rate and slope, and inequalities in the comparison. The reduction from the action, the continuation and integration are written arguments.

## 3. What imperfect measurements can and cannot do

Let two known, increasing traces satisfy $b_1(s)-1\le r(b_2(s)-1)$ with $r<1$. Suppose $|G(b_2(s))-G(b_1(s))|\le\epsilon$ throughout their common interval and that an independent regularity argument gives Lipschitz constant $L$ for $G$. For any visited $b$ of the second trace, iterate the map $b\mapsto b_1(b_2^{-1}(b))$. Each step changes $G$ by at most $\epsilon$ and shrinks the distance to launch by at least the factor $r$. Thus for each integer $m\ge0$,
$$
 |G(b)-1|\le m\epsilon+L(b-1)r^m .
$$
For the exact two-load solutions some $r<1$ exists. The ratio extends continuously to the ratio of initial derivatives, itself below one. Very close loads can give a poor bound. The discrepancy in $G$ concerns **rates**, so a bound on clock readings alone does not justify plugging in that same error.

The regularity qualification matters. For the test map $b\mapsto1+r(b-1)$, $`0<r<1`$, the smooth function $1+c\log(1+(b-1)/a)$ differs by at most $c\log(1/r)$ between paired points for any $a>0$. Sending $a$ to zero gives arbitrarily large variation away from launch. This is a counterexample to a uniform stability claim about the comparison lemma, without asserting that those functions generate these cosmologies.
