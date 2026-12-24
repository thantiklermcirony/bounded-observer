# How many hidden resonances can fool a finite experiment?

[R85 overview](../README.md) · [Run the checks](../Checks.md)

[Exact arithmetic](check.py) · [Replay output](results.txt)

A finite list of perfect matches can coexist with a large error between **every two adjacent samples**. Within the passive scalar contact model we can count exactly how much hidden structure this takes. With 12 energies, a device can reproduce all 12 rapidity exchange probabilities using five resonances. Matching the positive signed contact at every point takes eleven. A measurement sensitive to phase can therefore double the required number of resonances.

## Setup and exact cost

Use $x=E=k^2>0$ and a real contact

$$
\beta(x)=B-dx+\sum_{j=1}^m c_j\frac{x}{x-t_j},
\qquad B,d\ge0,\quad c_j,t_j>0.
$$

Count distinct positive poles with nonzero weight. The allowed static term $B$ and linear term $d$ are free in this count. The exchange rate is $p(x)=\beta(x)^2/(x+\beta(x)^2)$, extended to one at each pole. The sign of the real contact is invisible to this rate.

Take $n$ ordered, distinct positive energies $x_i$. Suppose the required magnitudes $b_i$ are positive and strictly increasing while $b_i/x_i$ strictly decreases. The rapidity law has exactly this property. Up to positive constants $b=k/\mathrm{arsinh}(a k)$ with $a>0$. Its derivative has the sign of $\mathrm{arsinh}(v)-v/\sqrt{1+v^2}$ at $v=a k$. That expression starts at zero and has derivative $v^2/(1+v^2)^{3/2}>0$. Also $b/x$ is proportional to $1/[k\mathrm{arsinh}(a k)]$.

| Required data | Minimum number of positive poles | What an attaining device does between samples |
|---|---:|---|
| $\beta(x_i)=b_i$ | $n-1$ | A zero then a pole in every gap |
| $|\beta(x_i)|=b_i$ | $\lfloor(n-1)/2\rfloor$ | One zero in every odd gap and one pole in every even gap |

The second row permits different signs at different energies. Such a device need not pass coherent three-body tests. The first row matches the full signed two-body rule at the specified points when the other sector is held fixed. This statement concerns finite point samples. Finite-width incident packets average a response over an interval.

**Why these are lower bounds.** Off the poles,

$$
\beta'=-d-\sum_j\frac{c_j t_j}{(x-t_j)^2}\le0,\qquad
(\beta/x)'=-B/x^2-\sum_j\frac{c_j}{(x-t_j)^2}\le0 .
$$

A pole-free gap cannot take two positive target signs by the first inequality. Two negative signs are impossible by the second. A negative followed by a positive fails the first. Only a positive followed by a negative can be pole-free, and then the rate reaches zero inside. Two consecutive gaps cannot both have that sign pattern. Every gap with a pole reaches unit rate. This proves both lower bounds.

## Two samples worked out

Use $x_1=1$, $x_2=25/4$, $b_1=2/3$ and $b_2=5/6$. Both contacts below return exchange rates $4/13$ and $1/10$.

* The signed solution $\beta=5/7+x/[14(x-5/2)]$ has a zero at $25/11$ and a pole at $5/2$. The rate visits zero and then one between the samples.
* The probability-only solution $\beta=20/21-2x/7$ has no poles. It changes sign at $10/3$, where the rate is zero.

The following two constructions prove attainability for all finite grids satisfying the inequalities.

## Construction 1 · Signed data with arbitrarily placed poles

Put one $t_j$ anywhere in each gap $(x_j,x_{j+1})$. Let

$$
A(z)=\prod_i(z-x_i),\quad Q(z)=\prod_j(z-t_j),\quad
w_i=Q(x_i)/A'(x_i),\quad
P(z)=A(z)\sum_i\frac{w_i b_i}{z-x_i}.
$$

Interlacing gives $w_i>0$. Partial fractions give $Q/A=\sum_i w_i/(z-x_i)$ and $\sum_i w_i=1$. Then $\beta=P/Q$ takes the required values and $B=\beta(0)$ is a weighted average of the $b_i$ with weights $w_i/x_i$. At each pole the residue is

$$
c_j t_j=\frac{A(t_j)}{Q'(t_j)}
           \sum_i\frac{w_i(b_i-b_j)}{t_j-x_i}>0.
$$

The subtraction uses $Q(t_j)=0$. The prefactor is negative by interlacing. The sum is negative because all its terms are nonpositive and those to the right are strictly negative. The numerator degree is at most $n-1$, so $d=0$. Positive residues and the positive value at zero give precisely the required passive form. The contact decreases from the positive left sample to negative infinity at each pole's left side. It has exactly one zero there.

### How narrow can the missed features be?

Choose $t_j=x_{j+1}-\delta$ with positive $\delta$ smaller than the smallest gap. Let $C=\sum_j c_j$ and $\beta_\infty=\sum_i w_i b_i=B+C$. Then

$$
0\le C\le (b_n-b_1)(1-w_1)
\le (b_n-b_1)\delta\sum_{i=2}^n\frac{1}{x_i-x_1},
\qquad w_1=\prod_{i=2}^n\left(1-\frac{\delta}{x_i-x_1}\right).
$$

For $0\le x\le x_n$ at distance at least $\rho>0$ from all poles, $|\beta(x)-B|\le x_n C/\rho$. Hence both the pole and the preceding zero can lie arbitrarily close to the right sample in **every** gap. For example, fix a width smaller than half the minimum gap. With small enough $\delta$, the contact is positive at that width to the left of each right sample, and its pole is closer. The entire zero-to-pole excursion is inside that width. Away from the right samples the contact tends to $b_1$. The limiting response need not track the desired curve elsewhere.

There is a price. For $n>1$, Cauchy–Schwarz applied to $\beta(x_i)-\beta_\infty=\sum_j c_jt_j/(x_i-t_j)$ gives

$$
|\beta'(x_i)|\ \ge\ \frac{(b_i-\beta_\infty)^2}{x_n C}.
$$

Every sample after the first therefore has diverging absolute slope as $\delta\to0$. The exact point fit does not imply robustness to energy resolution. Neither a pole count nor a coupling-weight bound alone controls the widths in this construction.

## Construction 2 · Probability data with the fewest poles

Set $r=\lfloor(n-1)/2\rfloor$, $s=(-1)^{n-1}$ and now use weights $v_i=b_i/|A'(x_i)|$. Take the monic degree-$`r`$ polynomial $Q$ orthogonal to polynomials of degree less than $r$ under $\langle f,g\rangle=\sum_i v_i f(x_i)g(x_i)$. Its coefficients solve a positive definite linear system. Define

$$
P(z)=s A(z)\sum_i\frac{v_i Q(x_i)}{z-x_i},\qquad \beta=P/Q .
$$

We will prove that the roots $y_j$ of $Q$ are simple and satisfy

```math
x_{2j}<y_j<x_{2j+1}\qquad(1\le j\le r).
```

Given that location, evaluating $P$ at the nodes gives $\beta(x_i)=(-1)^{i-1} b_i$. Orthogonality against the polynomial $(Q(z)-Q(x))/(z-x)$ in $x$ gives the useful identity

$$
\beta(z)=\frac{s A(z)}{Q(z)^2}\sum_i\frac{v_i Q(x_i)^2}{z-x_i}.
$$

At zero the sign is positive. At infinity the leading term is $s \langle Q,Q\rangle z^{n-2r-1}$, a positive constant for odd $n$ and a negative linear term for even $n$. At $y_j$ the sum vanishes and has strictly negative derivative. Since $s A(y_j)<0$, each simple pole has strictly positive residue. This establishes the passive form. The $r$ poles occupy all even gaps, and the odd gaps each contain a zero by sign change. The zeros exhaust the numerator degree. The formulas also cover $n=1,2$ with $Q=1$.

### Why the roots are in the even gaps

Here are details of the location argument. Let $r>0$. For positive weights $v$ consider the Rayleigh quotient on polynomials $g$ of degree less than $r$,

$$
R_v(g)=\frac{\sum_i v_i x_i g(x_i)^2}{\sum_i v_i g(x_i)^2}.
$$

The ordered eigenvalues of multiplication by $x$ compressed to this polynomial space are the roots of $Q$. Indeed the eigenvector equation says $(x-y)g$ is orthogonal to that whole space, so it must be a nonzero multiple of $Q$. Each eigenspace has dimension one. The operator is symmetric for this inner product. The $`j`$th eigenvalue in increasing order equals the minimum over $j$-dimensional subspaces of the maximum of $R_v$ there. This follows by using the first $j$ eigenvectors for the upper bound and intersecting any such subspace with the span of eigenvectors $j$ through $r$ for the lower bound.

Two comparisons suffice.

1. Multiplying weights by a strictly increasing function of the nodes strictly raises all these eigenvalues. For each $g$, the change of quotient has the sign of the covariance of $x$ with the multiplier under weights proportional to $v_i g(x_i)^2$. The covariance is a sum over pairs of products of ordered differences with positive weights. At least two nodes remain. The strict difference has a positive minimum on the unit sphere by compactness. The same comparison works if the multiplier vanishes at the lowest node, or is strictly decreasing and vanishes at the highest node, with the latter lowering the eigenvalues.
2. On any $2r+1$ ordered nodes $z_i$ with weights $u_i=1/|D'(z_i)|$, $D(z)=\prod_i(z-z_i)$, the ordered eigenvalues are exactly $z_2,z_4,\ldots,z_{2r}$. To see this, $\prod_{j=1}^r(z-z_{2j})$ is orthogonal to degree less than $r$. Its product with any such polynomial vanishes on the even nodes, and on the odd nodes $u_i=1/D'(z_i)$. The identity $\sum_i h(z_i)/D'(z_i)=0$ for $\deg h\le 2r-1$ follows by comparing leading coefficients in the interpolation formula.

For the **lower bound** when $n=2r+1$, compare with weights $1/|A'(x_i)|$. The increasing multiplier $b_i$ raises the eigenvalues above $x_{2j}$. When $n=2r+2$, multiply $v_i$ by the strictly decreasing $(x_n-x_i)/b_i$. This removes the last node and reduces the remaining weights to the previous $2r+1$ case, proving the same strict lower bound.

For the **upper bound**, multiply $v_i$ by $(x_i-x_1)/b_i$. This strictly increases because both $x_i/b_i$ and $-x_1/b_i$ increase. It removes the first node and leaves reciprocal absolute derivative weights for the remaining nodes. If $n=2r+2$, comparison 2 gives exactly $x_{2j+1}$ on this reduced grid. If $n=2r+1$, there are $2r$ remaining nodes $z_1,\ldots,z_{2r}$. With $D,u_i$ defined on those nodes, interpolation now yields

$$
\sum_{\rm even} u_i g(z_i)^2=\sum_{\rm odd} u_i g(z_i)^2,\qquad
\sum_{\rm even} u_i z_i g(z_i)^2-\sum_{\rm odd} u_i z_i g(z_i)^2
=\bigl([z^{r-1}]g(z)\bigr)^2\ \ge 0,
$$

where the last expression means the square of the coefficient of degree $r-1$. Thus the quotient on all remaining nodes is bounded above by that on just their even nodes. Evaluation at those $r$ nodes is invertible on the polynomial space, so the latter eigenvalues are $z_{2j}=x_{2j+1}$. The initial increase was strict. This proves the upper bound and completes the construction.

### If the linear term is unavailable

If $d=0$, the sharp probability-only cost is $\lceil(n-1)/2\rceil$ total poles. Every gap requires a zero or a pole. With $m$ poles the numerator and denominator degrees are each at most $m$, so $2m\ge n-1$. For odd $n$ the construction already attains the bound. For even $n$ append $x_{n+1}=4x_n$, $b_{n+1}=2b_n$ and apply the odd construction. The extra pole lies above the original band. The signed minimum stays at $n-1$ since Construction 1 uses $d=0$.

## Reproduction and scope

Run `python -B check.py` from this folder. It uses only the Python standard library. It checks the doubling example, all first $n$ multiples of the rapidity $\log 4$ for $1\le n\le12$, 108 further rational grids, and three shrinking resonance widths. Sign brackets exhaust the polynomial degrees, so the root counts in these examples use exact arithmetic. The general proof above is a written argument. The finite checks do not certify it in Lean. These are mathematical counterexamples within a scalar model. No scattering data were used.
