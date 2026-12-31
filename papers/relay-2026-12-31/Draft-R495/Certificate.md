# Checking the limiting accuracy without assuming a smooth optimum

[Decision equation](Labels.md) · [Integer data](potential.json) · [Exact replay](certify.py) · [Output](certify.txt)

Take the symmetric linear interpolant $h$ on the mesh $s_i=(i/2000)^4/2$ and its reflection. Each data row gives the height and two trial contrasts for $p,q$, all in units of $10^{-16}$. [The search](fit.py) used floating point. The proof only consumes integers. It checks decreasing slopes, $h(1/2)=0$, and $`-.434<h(0)`$. The trial contrasts need no optimality property.

## What needs proving

For the operator in [Labels](Labels.md), prove $l\le\mathcal B h-h\le r$ everywhere with $l=.3776416$ and $r=.3776432$. Order and translation by constants applied to $h\le0\le h+.434$ give
$$
h+Nl\le U_N\le h+Nr+.434.
$$
The [Lean induction](Bellman.lean) covers this implication under the hypotheses. At the midpoint one can also ignore the answers, or bound every contrast by $c$. This gives the [finite comparison](hidden.txt). Dividing by $N$ and taking the limit gives the accuracy bounds. The exact check has strict slack at both ends.

## At a knot

Square roots of rational $z\ge0$ are enclosed by adjacent multiples of $10^{-29}$ using integer square root on $\lfloor10^{58}z\rfloor$. This encloses $c$, $A_P$ and the cap $D=cw(s)$. For a lower bound, clamp a trial $d$ to $[0,D_{\rm low}]$. Intersect the interval for $A_P$ with $A_P\le1-d$, valid since $2bf\le b^2+f^2$. For fixed $d$ the objective is concave in $A_P$. Its smaller endpoint value suffices.

For an upper bound, the extension of any linear piece of the concave interpolant dominates the entire interpolant. Pick two such lines $mx+u,nx+v$ for the two successors. The resulting affine bound is
$$
(m+n)A_P/2+(u+v)/2+[1+(u-v)/2]d.
$$
Use the endpoint of the enclosure maximizing its first term. Three pairs of lines are chosen by probing the trial and offsets $\pm10^{-10}$. Even if a probe is outside the domain, the end segment is a valid global support. The smallest of these bounds is still an upper bound. Its maximum over $[0,D_{\rm high}]$ occurs at an endpoint or a pairwise crossing. Average the lower and upper results separately over the two pairs.

## Between knots

The perspective $t h(A/t)$ is jointly concave for $0\le A\le t$ by Jensen with weights proportional to $t$. The two perspectives in the objective use $t=1\pm d>0$ and affine $A_P(s)$. The constraint $0\le d\le c w(s)$ defines a convex set. Mixing any two feasible maximizers proves concavity of $\mathcal B h$ in $s$. Symmetry exchanges the pairs. On each interval $h$ is linear, so the lower residual bound follows from the two endpoints.

Extrapolate the previous secant of $\mathcal B h$ forward and the next one backward. Both dominate the curve on the intervening interval. Use upper values at the adjacent endpoints and lower values at the more distant knots, since the latter have negative coefficients. Subtract the current segment of $h$ and maximize the smaller line as above. At the outer edge use just the available secant. This covers all points, including the region arbitrarily near a pure energy state. A sampled residual plot alone could miss that region.

## A single strategy for arbitrarily many uses

For $0<\alpha<1$ the map $f\mapsto\mathcal B(\alpha f)$ contracts the uniform norm by $\alpha$. Iterate from zero to its continuous symmetric concave fixed point $v_\alpha$. Put $h_\alpha=v_\alpha-v_\alpha(1/2)$ and $\lambda_\alpha=(1-\alpha)v_\alpha(1/2)$. The span argument in [Labels](Labels.md) gives $-c/(1-c)\le h_\alpha\le0$ and $0\le\lambda_\alpha\le c$. Concavity and these bounds give uniform Lipschitz constants on compact interior intervals. As $s\to0$ all successors remain in a fixed compact interior interval and differ from $1-P$ by $O(\sqrt s)$ uniformly in the decision. The equation $h_\alpha+\lambda_\alpha=\mathcal B(\alpha h_\alpha)$ gives $|h_\alpha(s)-h_\alpha(0)|=O(\sqrt s)$ uniformly. Reflection covers the other end. Arzelà–Ascoli gives a uniformly convergent subsequence as $\alpha\uparrow1$. Its limit satisfies $\mathcal B H=H+\lambda$ and the same residual argument gives $\lambda=\gamma$. Choose a maximizing decision at each state, for example the least maximizer, which is Borel measurable by continuity and compactness. The expected total contrast telescopes to $N\gamma+H(s_0)-\mathbb E H(s_N)$. Hence one stationary rule attains the limiting rate. This is an existence result. The saved trial decisions serve to bound the optimum.
