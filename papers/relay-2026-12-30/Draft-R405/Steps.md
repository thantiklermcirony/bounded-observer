# What a finite clock can and cannot certify

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Working calculation**

[Root theorem](Root.md) · [Stability](Control.md) · [Exact arithmetic](steps.py) · [Output](steps.txt)

The root inference uses derivatives at zero. A clock reading only integer multiples of a fixed interval cannot establish the premise even with perfect statistics, a stationary launch and an independent value of $\mu$. With an additional bound on the generator, finite data can instead give an interval for the deficit. The precision can be demanding.

## 1. The same entire observation grid and the same leading scale

Let $Z$ be the root coupling of [Root](Root.md) at $g=1$, with eigenvalues $0,\pm1$. Put $v=\pi/(4\tau)$, where the smallest tick is $\tau$. Include a hidden independent two-valued register prepared with probabilities $11/14,3/14$. Compare
$$
 H_0=7v Z\otimes I,\qquad H_1=v Z\otimes\mathrm{diag}(-1,15).
$$
Here both free hidden terms $K$ vanish. Both generators act on the same space and use the same launch. Their full one-tick unitaries are identical. The changes of strength are integer multiples of $2\pi/\tau$. Consequently **every experiment composed of these ticks and identical interventions between ticks agrees**, even with adaptive choices, hidden memory and a retained reference. In particular the qubit example has the two-pulse rates of [R404](../Draft-R404/Charge.md) at the first tick.

The second moment of the strength in units of $v^2$ is 49 for both devices. Thus $\mu$ also agrees. The fourth moments in units of $v^4$ are $2401$ and $10849$. For either model the product-anisotropy term and the commutator term of Root (3) vanish. The deficit $k\mu^2-\gamma$ is zero for $H_0$ and $`(1+1/m)\,8448\,v^4`$ for $H_1$. At half a tick their first pair agreements are $\cos^2(7\pi/8)$ and $\cos^2(\pi/8)$, which are equal. A half tick alone still hides this particular first-comparison difference. At a quarter tick the first agreements are $\cos^2(7\pi/16)$ and $\cos^2(\pi/16)$, which differ.

This ambiguity is exact. It survives every improvement of precision at fixed integer times. It concerns the generator. It does not invalidate an entanglement witness about the measured two-step evolution.

## 2. Quantitative inference when the generator has a known bound

Assume a known $M>0$ with $`\|H-\lambda I\|\le M`$ for some unobservable scalar shift. Use dimensionless times $z=Mt$. Below, probabilities are evaluated at $t=z/M$. Define two functions with known initial zeros:
$$
 A(z)=1-a(t),\qquad B(z)=\frac{(a(t)+c(t)-1)^2-f(t)}2.
$$
$A(z)/z^2$ extends smoothly to $\mu/M^2$ at zero. By [Root](Root.md), $B(z)/z^4$ extends to $\gamma/M^4$. The square removes the square root while preserving the fourth coefficient.

For derivatives of order $l\ge1$, uniform bounds are
$$
 D_l(A)=2^l,\qquad
 D_l(B)=\frac{4\cdot4^l+8^l+2\cdot6^l+2\cdot2^l}{2}.
$$
One differentiated pulse contributes a commutator whose trace-norm cost is at most two in these units. Products of pulses and fixed trace-preserving operations obey the product rule, and a projection probability costs at most one. Thus $a$ has derivative bounds $2^l$ while $c,f$ have $4^l$. Apply the product rule to the expanded polynomial $B$. For probability estimates clipped to $[0,1]$ with simultaneous error at most $\epsilon$, the respective errors are at most $\epsilon$ and $5\epsilon/2$ since $|a+c-1|\le1$.

### Error bound

For either $F=A,B$ take $k=2,4$ respectively and write $e=\epsilon,5\epsilon/2$ respectively. From measurements at distinct nonzero signed times $z_j$ let $w_j=\prod_{i\ne j}(-z_i)/(z_j-z_i)$ be the interpolation weights at zero. With $n$ nodes the estimate $\sum_j w_j\widehat F(z_j)/z_j^k$ has absolute error at most
$$
 e\sum_j\frac{|w_j|}{|z_j|^k}
 +\frac{D_{n+k}(F)}{(n+k)!}\prod_j |z_j| . \tag{1}
$$
Indeed $F(z)/z^k$ equals the integral of $F^{(k)}(u z)(1-u)^{k-1}/(k-1)!$ from zero to one. The $`n`$th derivative of this integral is bounded by $D_{n+k}(F)n!/(n+k)!$. The ordinary real interpolation remainder at zero proves the second term of (1), and the first accounts for the measured errors.

If only positive times are available take $h,2h,\ldots,Nh$. Using both signs requires physically implementing the inverse pulse, an extra resource. It is not justified by assuming that the probabilities are even. The [script](steps.py) evaluates (1) with rational numbers and checks moment identities exactly. A simultaneous interval for $\mu/M^2$ gives lower and upper nonnegative endpoints $u_-,u_+$. If the corresponding interval for $\gamma/M^4$ is $[v_-,v_+]$, then
$$
 \max(0,(1-1/m)u_-^2-v_+)\le \Delta/M^4
 \le (1-1/m)u_+^2-v_- .
$$
An empty interval signals an incompatibility with the premises or the error event. Neither a narrow interval nor full sampling of this grid can verify hidden stationarity by itself.

### Scale of the cost

At $\epsilon=10^{-6}$ the nine positive nodes $z_j=0.12j$ give a bound near 0.25 on the fourth coefficient in units of $M^4$. With 20 positive and 20 negative nodes spaced by 0.23 the bound is about 0.002. The exact values are in [the log](steps.txt). These are sufficient error budgets under ideal control. They are not minimum costs. For example, achieving simultaneous absolute error $10^{-6}$ by simple independent Bernoulli frequencies and a union bound over 120 probabilities at 95 percent confidence would require over four trillion launches per probability by that bound. This does not include systematic errors. No such measurements were made.

The two-rate [finite witness](../Draft-R404/Hidden.md) remains much more accessible. The derivative experiment asks a stronger question about the physical interaction generating those rates.
