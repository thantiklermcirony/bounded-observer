# Exact scheduling and the logarithmic correction

[The many-turn theorem](Turns.md) · [Solver](schedule.py) · [Computed examples](schedule.txt) · [Scalar checks](Growth.lean)

Use $a=5/4$ and $L=\sqrt{3/5}$ from the [reader model](Turns.md). The gain in an individual round is expressed as contrast, twice the success probability minus one. We first optimize the sum and then impose a required final reserve.

## The best next step

For continuation value $v\ge0$ choose $0\le x\le2/5$, with retained fraction $\lambda=\sqrt{1-x}$. The objective is
$$
 \sqrt{x(1-ax)}+v\sqrt{1-x}.
$$
It is strictly concave, with a positive infinite slope at zero. Its maximizing $x$ is $2/5$ for $v=0$, otherwise the unique interior solution
$$
 v=(1-2ax)\frac{\sqrt{1-x}}{\sqrt{x(1-ax)}}.
$$
This follows by setting the derivative equal to zero. The right side decreases continuously from infinity to zero since the numerator decreases and the denominator increases. Squaring is safe on this interval. Denote the maximum by $T(v)$.

For the unconstrained horizon compute $V_n=T^n(0)$. Use the maximizing fractions in **reverse** order of computation so the longest horizon is used first. At the last trial $\lambda=L$. It is suboptimal to use that most informative setting on every trial.

## Why an additional logarithm appears

At the chosen $x$ the stationarity identity gives

```math
 \begin{aligned}
 v^2 x &= (1-x)(1-2ax)^2/(1-ax),\\
 T(v)^2-v^2 &= 1-\frac{a x(1-a x^2)}{1-ax}.
 \end{aligned}
```

The second line follows by expanding the square and substituting the first-order identity for the cross term. The subtracted function increases from zero to $4/5$ on the interval. Its derivative is $a(1-3ax^2+2a^2x^3)/(1-ax)^2>0$ there. Thus $n/5\le V_n^2\le n$ by induction.

As $v$ grows, the optimum has $x\to0$. The first identity yields $x=v^{-2}+O(v^{-4})$ since $v^2 x=1+O(x)$. Put $s_n=V_n^2$. Then
$$
 s_{n+1}=s_n+1-a/s_n+O(s_n^{-2}).
$$
The linear lower bound makes the last errors summable and first gives $s_n=n+O(\log n)$. Substituting this back gives $1/s_n=1/n+O((\log n)/n^2)$. Both remaining errors are absolutely summable. Hence $s_n-n+a\log n$ even has a finite limit. In particular
$$
 V_n^2=n-\frac54\log n+O(1).
$$
The coefficient comes from the two-pair single-turn accuracy curve. It is not fitted to numerical data.

## Require final coherence at least R

For $N\ge1$ introduce a terminal value $v_0=b\ge0$. The same recursion $v_{j+1}=T(v_j)$ maximizes the sum of contrasts plus $b$ times the final coherence. The product $P(b)$ of its $N$ optimal fractions increases continuously and strictly to one. Indeed each optimizing fraction increases strictly with the continuation value, and $T$ is strictly increasing since the slopes of its affine candidates are at least $L$.

For $R\le P(0)$ keep the unconstrained solution. If $`P(0)<R<1`$, there is a unique positive $b$ with $P(b)=R$. For any feasible schedule its total contrast is at most $v_N-bR$. The chosen schedule attains equality. For $R=1$ every ratio equals one and the total gain is zero. The [solver](schedule.py) uses monotone bisection, and sums actual scores to avoid subtracting large nearly equal numbers.

For fixed $`0<R<1`$ the best feasible contrast is
$$
 \sqrt{N(1-R^2)}+O_R(N^{-1/2}).
$$
To prove the upper bound put $W_0=1$, $W_j=\lambda_j W_{j-1}$. Each squared gain is at most $W_{j-1}^2-W_j^2$. Sum and use Cauchy–Schwarz. For a lower construction put $W_j^2=1-j(1-R^2)/N$. Now $x_j=(1-R^2)/(NW_{j-1}^2)\le(1-R^2)/(NR^2)$, below $2/5$ for sufficiently large $N$. Each gain is $\sqrt{(1-R^2)/N}\sqrt{1-ax_j}$. Using $\sqrt{1-u}\ge1-u$ on $[0,1]$ gives the stated error. This estimate is not uniform as $R$ tends to zero.

## Three different promises

* With no final condition, many weak readings deliver about $\sqrt N/2$ additional correct guesses over random guessing.
* With a fixed positive final reserve below one, the leading gain shrinks by $\sqrt{1-R^2}$.
* With perfect final restoration, invariant classical feedback never beats guessing, even if intermediate disturbances are unrestricted.

All three conclusions assume the only quantum memory crossing a turn is the same qubit, the signal law stays fixed, and the reader never learns the true labels.
