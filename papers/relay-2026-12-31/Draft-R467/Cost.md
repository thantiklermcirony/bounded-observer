# The cost of reading a curvature from edge clicks

**R467 · [Model](First.md) · [The two experimental designs](Settings.md)**

Fix one axis, one normalized input and an integer charge limit $R\ge1$. Allow one binary edge reading after each fresh one-step launch, with the phase chosen adaptively. The goal is to estimate $q=\langle\psi,Q(e_j)\psi\rangle$ with absolute error at most $\epsilon$ and probability at least $2/3$. In the regime $0<\epsilon\le R^2/16$ the worst-case number of launches is
$$
 \Theta(R^4/\epsilon^2).
$$
This prices only this measurement interface. Coherent multistep queries or amplitude access could change the conclusion.

## Upper bound using dyadic turns

Let $M$ be the least power of two at least $2R$. The edge probability $P(k)$ has Fourier degree at most $2R$ and $P(0)=0$. At $x_j=\pi j/M$ for $0\le j<2M$ one has
$$
 q=\tfrac12 P''(0)=\sum_{j=1}^{2M-1}w_j P(x_j),\qquad
 w_j=\frac{(-1)^{j+1}}{4\sin^2(x_j/2)} .
$$
To verify this, use the periodic cardinal function
$$
 K(x)=\frac{1+2\sum_{s=1}^{M-1}\cos(sx)+\cos(Mx)}{2M}
     =\frac{\sin(Mx)\cot(x/2)}{2M}.
$$
The identity follows by summing a geometric series. This function is one at zero and zero at all other grid points. The interpolant $\sum_j P(x_j)K(x-x_j)$ can differ from $P$ only by a multiple of $\sin(Mx)$, since a Laurent polynomial of degree at most $M$ vanishing at all $2M$ points is that multiple. Its second derivative at zero is unaffected. Differentiating the cardinal function twice at a nonzero grid point gives $2w_j$. The term at zero drops out by darkness.

Let $W=\sum |w_j|$. The sine chord bound on $[0,\pi/2]$ gives $|w_j|\le M^2/(4\min(j,2M-j)^2)$, so $W\le M^2$ by $\sum_{j\ge1} j^{-2}\le2$. Draw a nonzero index with probability $|w_j|/W$. Return its signed hit times $W$. The mean is $q$, the variance is at most $W^2$, so $3W^2/\epsilon^2$ trials rounded up suffice by Chebyshev. If finite classical randomness is required, approximate the probabilities in total absolute error at most $\epsilon/(4W)$ by dyadic weights, approximate $W$ within $\epsilon/4$, and reserve the remaining half tolerance for sampling. The asymptotic order is unchanged.

## Matching obstruction

A single charge layer with Hermitian involution

```math
 J_\lambda=\begin{pmatrix}\sqrt{1-\lambda}&\sqrt\lambda\\
                 \sqrt\lambda&-\sqrt{1-\lambda}\end{pmatrix}
```

and unitary $\exp(i R k J_\lambda)$ gives hit probability $\lambda\sin^2(Rk)$ and $q=\lambda R^2$. Compare $\lambda=1/2$ and $\lambda'=1/2+4\epsilon/R^2\le3/4$. Their target values differ by $4\epsilon$.

At any fixed phase let $p=\lambda z$, $p'=\lambda' z$ with $z=\sin^2(Rk)$. The sum of squared differences between the two pairs of square roots of the binary probabilities is at most
$$
 \frac{(p-p')^2}{p'(1-p')}\le8(\lambda-\lambda')^2
$$
by rationalizing the differences, with zero discrepancy when $z=0$. Thus their affinity, the sum of products of the corresponding square roots, is at least $1-4(\lambda-\lambda')^2$. At a shared history the same phase-selection rule is applied under both hypotheses. Multiplying conditional affinities down the tree gives a joint affinity at least $(1-4(\lambda-\lambda')^2)^n$ after $n$ launches. This follows by summing over the last outcome at each history and iterating. Private random seeds can be included with their same initial distribution.

By Cauchy–Schwarz applied to the differences and sums of square roots, total variation is at most $\sqrt{8n}|\lambda-\lambda'|$. An estimator succeeding with probability at least $2/3$ in both worlds would separate their disjoint success intervals and give total variation at least $1/3$. Thus $n\ge R^4/(1152\epsilon^2)$. The bound does not require the phases to be confined to a coarse grid.

This scalar theorem extends in order to the entire law at fixed input dimension with a common cap $R$ on each axis. Use axes and pair sums with charge at most $2R$, and internal basis and pair superpositions to recover the entries. Include relative phase $i$ for complex off-diagonals. Errors amplify by only a fixed factor. The single-axis examples already give the lower order for this class, which allows degenerate directions and can also be tensored with the identity on the polarizations.

[Grid checks](rule.txt) · [Script](rule.py)
