# Small error in which quantity?

[Clock filters](README.md) · [Two settings](../Witness/README.md) · [Replay](robust.py) · [Results](robust.txt)

A clock with sixteen stages can assign a tiny probability to a perfectly valid photograph. An error of one in a thousand in a whole histogram can swamp such an event. What survives if the curve of clock readings is only approximately binomial?

## Relative precision still forces a count-only response

Keep the fixed single-copy detector and endpoint hypotheses in the [main theorem](README.md). Let $Q_j(s)$ be its conditional probabilities on success. Allow an unknown positive odds function $g(s)$ tending to zero at the left endpoint and to infinity at the right. Suppose for fixed $0\le\epsilon<1$,

$$
(1-\epsilon) B_j(g)\le Q_j(s)\le(1+\epsilon) B_j(g),\qquad
B_j(g)=\binom hj g^j/(1+g)^h.
$$

In fact this bound is needed only along sequences of positive $s$ approaching each end to obtain the next conclusion. Recall the unnormalized polynomials $Y_j$. The ratio $Y_1/Y_0=Q_1/Q_0$ tends to zero and lies within positive constant factors of $g$. Being a ratio of two everywhere nonnegative real polynomials, it vanishes at zero to order at least two. Consequently along the left sequence $g=O(s^2)$ and $Y_j/Y_0=O(s^{2j})$. Since $Y_0$ is bounded there, the polynomial $Y_j$ has order at least $2j$. Applying the argument to $s^{2h}Y_{h-j}(1/s)$ gives $\deg Y_j\le2j$. These bounds are forced even along a sequence because a nonzero polynomial has a single leading order at each end.

Therefore **all outcome effects on the clock span are diagonal layer selectors**, just as in the exact theorem. There are constants $`0<d_j\le1`$ giving the acceptance chance at layer $j$. For any location where the relative bounds hold, put $K=(1+\epsilon)/(1-\epsilon)$ and $\lambda=(d_h/d_0)^{1/h}$. Comparing outputs $h$ and zero gives

$$
K^{-1/h}\le \frac{g(s)}{\lambda s^2}\le K^{1/h}.
$$

Even an unknown reparameterization stays near a single hyperbolic shift. The absolute error in the corresponding rapidity is at most $\log(K)/(2h)$. This describes a family of functions allowed by the error tolerance. It does not determine the post-measurement state.

For a **specified** target gain $\lambda_0$, the output-to-target probability ratio is

$$
\frac{Q_j(s)}{B_j(\lambda_0s^2)}
=\frac{d_j}{\lambda_0^j}
\frac{(1+\lambda_0s^2)^h}
{\sum_k\binom hk d_k s^{2k}} .
$$

If $\lambda_0\ge1$, the limit at infinity forces $d_j\le(1+\epsilon)d_h\lambda_0^{j-h}$. For $\lambda_0\le1$ the zero limit gives $d_j\le(1+\epsilon)d_0\lambda_0^j$. Hence throughout the curve acceptance cannot exceed $1+\epsilon$ times the sharp exact envelope. For $h=16$, $\lambda_0=4$ and $\epsilon=0.001$, the halfway ceiling is about 0.05426 percent.

## Total variation allows genuine interference

Let $h\ge3$ and start with the optimal coherent diagonal filter for a specified gain. On its successes, measure normally with probability $1-\eta$. With probability $\eta$, mix layers 1 and 2 by a balanced rotation and then measure. First cancel the fixed phases $(-i)^j$ so the outward amplitudes are real. Take the mixed second amplitude to be $(u_1+u_2)/\sqrt2$ in these coordinates. This is one fixed measurement and changes neither the success rate nor the two endpoints.

The conditional total variation error is at most $\eta$ at **every time**, by convexity. The new second-layer probability is

$$
(1-\eta)u_2^2+\frac{\eta}{2}(u_1+u_2)^2.
$$

As $s\to0$, $u_1$ is of order $s$ and $u_2$ of order $s^2$. For any $\eta>0$ the ratio of the new probability to the target probability is unbounded. There is also a nonzero cross term proportional to $s^3$ in the unnormalized output. A device fed only the counted layer could produce only even powers of $s$ after removing the common input normalization. Even restricting to positive times, equality of the polynomials on an interval is impossible.

This refutes exact count-only rigidity under arbitrarily small uniform total variation error. It leaves open the best achievable **acceptance** in that metric. The example has the original success rate. It does not show any gain in that objective. The [two-setting result](../Witness/README.md) solves a different problem with a strictly smaller calibration set. The relative-error theorem concerns endpoint asymptotics, which finite frequency measurements cannot establish by themselves.
