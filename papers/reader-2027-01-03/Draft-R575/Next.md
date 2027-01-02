# Next test for the full five-tick word distance

**Research edition · research pointer · The optimization remains open.** Use the six-bin notation and comparison class in [ThreeGap](ThreeGap.md). Write $p$ for the ideal histogram at perfect coherence, $q$ for a candidate, and $s_j=\sum_{i\ge j}p_i$, $u_j=\sum_{i\ge j}q_i$. Let $C$ be TV on the 32 words. The proved interval is $`\delta<C_{\min}\le5\delta/4`$. The question here is whether the upper endpoint is sharp.

## Two more equations from the same machine

Refine only the immediate-click bin. Write $h_\ell$ for the candidate probability of an immediate click followed by $\ell$ misses before the next click, censored at four. Thus $h_4$ is the probability of the word $10000$, and $\sum_{\ell=0}^4h_\ell=q_0$. Put $r_j=\sum_{\ell\ge j}h_\ell=\alpha B A^j\mathbf1$ for $0\le j\le4$. These tails are unnormalized. The ideal values are $p_0s_j$ by reset, with $p_0=1/4$.

For the same coefficients $X^3-tX^2+bX+c$ used in ThreeGap, any machine with at most three states must satisfy

$$
 u_{j+3}-tu_{j+2}+bu_{j+1}+cu_j=0\quad (0\le j\le2),
$$

$$
 L_3=r_3-tr_2+br_1+cr_0=0,\qquad
 L_4=r_4-tr_3+br_2+cr_1=0.
$$

These last equations follow from Cayley–Hamilton with initial row $\alpha B$. They hold even for a machine whose click retains memory. They use the same $A$ and hence the same cubic. When $D\ne0$, substitute $t=E/D$, $b=F/D$, $c=-[123]/D$ from the first histogram. When $D=0$, retain all five equations as constraints without dividing.

## A two-parameter linear test after fixing the cubic

For arbitrary real $a,d$, form the five scores $w_\ell$ by taking partial sums, starting with the first entry, of the coefficient list

$$
 (ac,\ ab+dc,\ -at+db,\ a-dt,\ d).
$$

Then $\sum_\ell w_\ell h_\ell=aL_3+dL_4=0$. Whenever all five scores after adding $k$ lie in $[0,1]$, a necessary inequality is

```math
 \boxed{\displaystyle
 C\ge\sum_{i=1}^5(q_i-p_i)_+ + k(q_0-p_0)
 -p_0\left[
 a(s_3-ts_2+bs_1+c)+d(s_4-ts_3+bs_2+cs_1)
 \right].}
```

Indeed, on the five bins outside immediate clicks give score one to positive differences and zero to the others. On the immediate-click bin use $w_\ell+k$. The candidate minus ideal expectation of this bounded observable is the right side, hence at most $C$. This is a deterministic inequality on distributions. Optimizing its coefficients against an observed histogram would require a separate sampling analysis.

At the six-bin optimum $q=p+\delta(e_4-e_3)$ the first bracketed residual is zero and the second is $-\delta$. With $a=0,d=1,k=t-b-c$, the scores on the last two refined bins are zero and one. The other scores lie between them by the cycle parameter bounds in ThreeGap. The lower expression gives $5\delta/4$ **at this one histogram**, matching the reset example there. A candidate with different six bins could trade a worse first histogram for a better conditional law.

## A precise remaining feasibility problem

One route is to optimize directly over ten bin masses. Let $`h_\ell^*=p_0(s_\ell-s_{\ell+1})`$ for $\ell<4$ and $`h_4^*=p_0s_4`$. Seek nonnegative $q,h$ with $\sum q_i=1$, $\sum h_\ell=q_0$, the five cubic equations above, $0\le t\le3$, $3b\le t^2$, $|b|\le3$, $|c|\le1$, and

```math
 \frac12\left[\sum_{i=1}^5 |q_i-p_i|
    +\sum_{\ell=0}^4 |h_\ell-h_\ell^*|\right]<5\delta/4.
```

The coefficient bounds follow from the trace inequality and the unit spectral disk for a substochastic matrix. For fixed $q,t,b,c$ the remaining minimization over $h$ is a linear program using absolute-value slacks. The boxed inequalities give inexpensive lower bounds for this minimization. As first tests try $d=1$ and $a=0$ or $1/6$, with $k=-\min_\ell w_\ell$ when the range fits in one. Otherwise divide the score and its shift by the range.

Infeasibility would prove sharpness on 32 words because grouping words can only reduce TV. Feasibility would leave the nonnegative matrix realization and the other word probabilities to check. No global optimization result is claimed here.
