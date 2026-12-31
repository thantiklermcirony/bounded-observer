# The first nonzero comparison fixes the energy-span exponent

**R490 · Written result · [Definitions and sector formula](Main.md) · [Scope of the formal checks](Kernels.md)**

In fixed energy units shift the occupied signal energies to $[0,D]$. Let $d_W$ be the supremum of the attainable contrast over independent finite references of energy span at most $W$. Their level count and spacings are free. Exclude the case $z_i=0$ for all $i$, which allows certainty without a reference.

Let $s$ be the first power with
$$
 M_s=\sum_i z_i E_i^s=u^\dagger H^s v\ne0 .
$$
Orthogonality and Vandermonde invertibility ensure $1\le s\le r-1$ for $r$ occupied levels. The order and magnitude follow from the mixed returns $\mathrm{Tr}(PH^jQH^j)=|M_j|^2$, available under [R489's assumptions](../Draft-R489/Main.md).

**Claim.** As $W$ grows for fixed signal data,
$$
 1-d_W=\Theta(W^{-2s}).
$$
The constants depend on the signal. If the rational rank of the energy differences is $q$, the upper estimate is realized using at most $O(W^{1+s(q-1)})$ levels. This is a sufficient count. It places no bound on the required precision in setting those energies.

## 1. Lower bound, all finite references

Shift the reference energies to $[0,W]$. Convolution with a probability distribution preserves the first nonzero moment and the vanishing of earlier ones, by binomial expansion. Thus $\sum_t c_t t^s=M_s$. [Lean check](Moment.lean)

The Chebyshev polynomial $T_s(2t/(D+W)-1)$ is bounded by one on the combined energy range. Its leading coefficient in $t$ is $2^{2s-1}/(D+W)^s$ by the recurrence $T_{j+1}=2xT_j-T_{j-1}$ starting with $1,x$. The bound follows from $T_j(\cos\theta)=\cos(j\theta)$. Therefore
$$
 \sum_t|c_t|\ \ge\ \frac{2^{2s-1}|M_s|}{(D+W)^s}=:h_W.
$$
Apply the triangle inequality to the pairs $(\sqrt{m_t^2-|c_t|^2},|c_t|)$ of lengths $m_t$. Then $d(b)^2+h_W^2\le1$. Consequently
$$
 1-d_W\ge 1-\sqrt{1-h_W^2}\ge h_W^2/2 .
$$
[Lean checks of the aggregation and deficit inequalities](Loss.lean). The first inequality passes to the supremum. This also strengthens the finite impossibility proof.

## 2. A constructive upper bound with incommensurate levels

Choose rationally independent reals $g_1>0,g_2,\ldots,g_q$ so each $E_i=n_i g_1+k_i\cdot g_\perp$ with $n_i\in\mathbb Z$, $k_i\in\mathbb Z^{q-1}$. A rational basis of the occupied energy differences with denominators cleared suffices since the smallest occupied level was shifted to zero. Let $e=tg_1+k\cdot g_\perp$ for integer $t,k$. This representation is unique. Assign pure reference masses proportional to

```math
 f(e/W)\phi(k/L)^2,\quad
 f(y)=[y(1-y)]^{2s}\mathbf1_{[0,1]}(y),\qquad
 \phi(x)=(1-\|x\|_\infty)_+.
```

For $q=1$ omit the transverse variable and use $\phi=1$. Each fixed $k$ gives a shifted regular ladder of step $g_1$. At most $O(W L^{q-1})$ masses are nonzero for large $W,L$. The normalizer is of this same order. For a lower bound take $`\|k\|_\infty\le L/2`$ and $e/W\in[1/4,3/4]$. Each shifted ladder has at least a constant times $W$ such levels. The number of active total-energy bins also has the stated upper order by translating the support a fixed finite number of times.

## 3. Pointwise estimate including edges

In a total-energy bin indexed by $t,k$ let

```math
 x_i=\sqrt{f((e-E_i)/W)}\,\phi((k-k_i)/L),\qquad
 N(x)^2=\sum_i a_i x_i^2,\qquad R(x)=\frac{|\sum_i z_i x_i^2|}{N(x)}
```

and set $R(0)=0$. The unnormalized contribution to $1-d$ is at most $R(x)^2$, since $m-\sqrt{m^2-|c|^2}=|c|^2/(m+\sqrt{m^2-|c|^2})$ when $m>0$.

The function $R$ is 3-Lipschitz in $N$. Assume $N(x)\ge N(y)>0$. The difference of numerators is bounded by $N(x-y)(N(x)+N(y))$ by $|z_i|\le a_i$ and Cauchy–Schwarz. Divide by $N(x)$ first. Changing the denominator of the second fraction adds at most $N(x-y)$ since its numerator is at most $N(y)^2$. Zero follows directly from $R(x)\le N(x)$. Replacing the transverse factors by the common $\phi(k/L)$ therefore changes $R$ by at most $O(1/L)$, even at the box boundary.

It remains to bound $R$ for $x_i=\sqrt{f(y-E_i/W)}$ with $y=e/W$ since common factors scale $R$ by their absolute value. Put $h=D/W$. The active range is $[0,1+h]$. Within $2h$ of either endpoint of $[0,1]$, all nonzero entries are $O(h^s)$, and $R\le N$ suffices. Otherwise $\rho=\min(y,1-y)>2h$. All shifted arguments are interior with distance from the nearest endpoint comparable to $\rho$. Thus $N(x)\ge c\rho^s$ for a fixed $c>0$. The order-$`s`$ derivative of $f$ on this short interval is $O(\rho^s)$ by the product rule. In the Taylor expansion around $y$, the terms through order $s-1$ cancel exactly by $\sum_i z_i E_i^j=0$. The numerator is $O(h^s\rho^s)$. This yields $R=O(h^s)$ uniformly.

The number of active bins divided by the normalizer is bounded. Thus the normalized total deficit is at most $C(W^{-2s}+L^{-2})$. Taking $L=\lceil W^s\rceil$ proves the claim.

## 4. Why the resource definition matters

The [four-site path](Grid.md) has $s=3,q=2$. An unrestricted reference can achieve deficit of order $W^{-6}$ with $O(W^4)$ levels. A single arithmetic ladder stays bounded away from certainty at every span. The density and exact alignment of the energy levels matter. Here $W$ is an available range, not the mean energy consumed. The proof establishes an exponent and two-sided bounds, not a universal finite-size coefficient.

[The four-site construction](irrational.py) · [Output](irrational.txt) · [Integer cancellation tests](reference.py) · [Output](reference.txt). An early guess that doubling span 256 already gives a factor within 15% of $4^s$ fails at order four in the binomial example. The tests retain that failure. At larger spans the ratios move toward the power-law benchmarks in those examples. A general $\Theta$ estimate alone does not imply convergence of successive ratios.
