# Bounding the shape constant by rational arithmetic

**R220 · Certificate for the half-line unit-mean problem**

[Guide](README.md) · [Endpoint theorem](Endpoint.md) · [Design theorem](Sharp.md) · [Checker](shape.py) · [Coefficients](shape.json) · [Run log](shape.txt)

The certificate gives $477.89\le J_0<477.91$. All comparisons in the checker are on integers or fractions. A floating-point search suggested the coefficients. Neither a solver return code nor a rounded differential-equation trajectory enters the certificate. Run **python -B shape.py** with assertions enabled.

## Lower bound over all admissible laws

Put $S=10^{15}$ and let $Q(t)$ have the integer Chebyshev coefficients in the file under **dual**, evaluated at $2t-1$. Take

$$
 t=\frac{x}{1+x},\quad u=1-t,\quad g(x)=12/x^2+t^2 Q(t)/S,\quad
 b=\text{slope}/S,\quad a=477.89-b .
$$

The checked polynomial inequality is

$$
 u S^2[2g''(x)-g(x)^2-a-bx]>0\qquad(0\le t\le1),
$$

with values by polynomial continuation at the endpoints. Indeed with $V=t^2Q$, differentiating by $d/dx=u^2 d/dt$ leaves the polynomial

$$
 2S u^5 V''-4S u^4 V'-24S u^3 Q-uV^2-S^2(au+bt).
$$

The inverse fourth powers canceled. The polynomial check works on 11 dyadic subintervals. Apply the singular function only to finite-information compact trial densities of mean one supported strictly above zero. The square inequality in [Endpoint section 3](Endpoint.md) gives $I\ge a+b$. By the approximation argument in [Sharp section 3](Sharp.md) this bounds the full minimum.

## Upper bound by a trial density

In a separate calculation take the nonnegative integers $c_k$ in **density**, indexed from $4$ to $m-4$, $m=60$. On $0\le t\le1$ define

$$
 W(t)=\sum_k c_k\binom mk t^k(1-t)^{m-k}=t^4(1-t)^4 Q_1(t),\qquad
 W''(t)=t^2(1-t)^2 R(t).
$$

The common factors are removed as polynomial identities. $Q_1$ is strictly positive up to both endpoints by the extreme coefficients. Let $P$ be the polynomial with integer Chebyshev coefficients **majorant** evaluated at $2t-1$. The second positivity check proves $Q_1 P>S^2$ on six dyadic subintervals together covering the unit interval. Set $Z=\int W$ and $\mu=\int tW/Z$. If $T$ has density $W/Z$ on this interval, $T/\mu$ is a unit-mean trial with information

```math
 \frac{\mu^4}{Z}\int_0^1\frac{R(t)^2}{Q_1(t)}\,dt
 \le \frac{\mu^4}{ZS^2}\int_0^1R(t)^2P(t)\,dt
 <477.901907 .
```

The boundary zeros ensure the extension by zero adds no singular terms to the second derivative. The upper bound uses only integrals of polynomials over the unit interval. This particular trial is a close approximation. The exact minimizing density is positive on the entire open half-line, as shown in [Endpoint](Endpoint.md).

## Why the two polynomial checks are exhaustive

For a polynomial $\sum_{j=0}^n a_j t^j$ the Bernstein coefficients on the unit interval are $b_i=\sum_{j\le i}a_j\binom ij/\binom nj$. This follows by expanding $t^j(t+1-t)^{n-j}$. The basis functions are nonnegative and sum to one. Positive coefficients therefore bound the polynomial strictly above zero everywhere. The code scales by $n!$ to clear denominators. If a coefficient fails this sufficient test, the two half-interval coefficient lists are the side diagonals of repeated pairwise averaging of adjacent coefficients, by binomial expansion. The checker multiplies them by a common positive power of two. Both children must pass before the parent passes. The depth limit causes failure if unresolved.

The last comparisons are fifth powers of positive rational endpoints using (10). They give the tighter interval $`3.00016645<z_*<3.00018141`$. The coarser interval in the main theorem uses only the two rounded bounds on $J_0$.
