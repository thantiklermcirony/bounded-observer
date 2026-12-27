[Reading edition](../README.md) · [R298 overview](../R298.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R298/Modes.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html)

# What can a fixed contact hide?

Daniel John Murray · Bounded Observer · R298 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R298/modes.py) · [Results](../../../papers/relay-2026-12-28/Inside-R298/modes.txt)

One fixed finite device can pass **every** split comparison while reporting the wrong ratio of state counts. Even requiring exchange in every connected component leaves this ambiguity. With active two-contact exchange in a symmetric channel, passing all lengths forces the decaying part of the observed memory to disappear after a single contact. Only a conserved part and an alternating part can remain.

## 1. Which memory is tested?

Keep the three separate calibrations of R297, with dimension ratios $q,r,s=qr$ and $`0<q,r<1`$. On one edge let $P+Q=I$ have ranks $n,m$, $a=m/n$, $\alpha=m/(n+m)$. Start in $P/n$. Apply a fixed completely positive, trace-preserving unital channel $\Phi$ repeatedly, then test for $Q$ once. Assume $\Phi$ is self-adjoint in the Hilbert–Schmidt inner product. There is no imposed mixing within either sector between contacts. Iterating a channel assumes its implementation works afresh each time. A finite unobserved bath reused without reset need not give these powers.

Put $B=Q-\alpha I$. The Schwarz inequality for a unital completely positive map and trace preservation give $`\|\Phi(H)\|_2\le\|H\|_2`$ in Hilbert–Schmidt norm. The spectral measure $\mu_a$ of $`B/\|B\|_2`$ therefore has finite support in $[-1,1]$. Expanding $P=(1-\alpha)I-B$ gives the emission probability and odds

```math
M_a(k)=\frac{\langle B,\Phi^k B\rangle}{\|B\|_2^2}
=\int\lambda^k\,d\mu_a,\qquad
E_a(k)=\alpha(1-M_a(k)),\qquad O_a(k)=a f_a(M_a(k)),\quad
f_a(x)=\frac{1-x}{1+ax}.
```

Only the projections of $B$ onto eigenspaces matter. Their squared lengths relative to $`\|B\|_2^2=nm/(n+m)`$ give the weights. A large subspace can be entirely invisible. Even infinite data at this port need not recover the dimension ratio.

## 2. An exact limit on passing

Write $D_k=O_s(k)-O_q(k)O_r(k)$. Require positive two-contact exchange on both split edges. Let $X,Y,Z$ be independent squared spectral draws on edges $q,r,s$ respectively. Independence expresses multiplication of separate population means. Let $l$ count distinct squared values **strictly inside** $(0,1)$ on the two split edges together. A crude upper bound sums $N^2-1$ over the two shell sizes $N$ by restricting to traceless operators.

**Even test.** If $D_{2j}=0$ for $j=1,\ldots,2l+2$, all three measures are supported on $`\{-1,0,1\}`$. If neither split measure charges either endpoint $\pm1$, the first $2l+1$ even tests suffice and all three measures concentrate at zero. Thus in this latter case $\Phi(B)=0$ on each edge. Every initial state then gives the same one-contact sector probability. This says nothing about other observables.

**Proof.** As in R297, clearing the three denominators makes each passed test an identity for $p(t)=t^j$,

```math
\begin{aligned}
(1+q)\mathbb E p(X)+(1+r)\mathbb E p(Y)
&=(1-s)\mathbb E p(XY)+(1+s)\mathbb E p(Z)\\
&\quad+q(1-r)\mathbb E p(XZ)+r(1-q)\mathbb E p(YZ)
+2s\mathbb E p(XYZ).
\end{aligned}
```

Let $S$ denote the interior values. By linearity take $p(t)=t(1-t)\prod_{b\in S}(t-b)^2$, dropping $1-t$ if neither split edge has endpoint weight. The left side vanishes, forcing every term on the right to vanish by positivity. If $S$ is nonempty, an interior value of $Z$ would multiply the smallest member of $S$ to a smaller positive number, contradicting the $XZ$ or $YZ$ term. If $S$ is empty the $Z$ term already excludes interior values. Hence the direct even odds are constant. The split even odds are positive and nondecreasing in $j$, strictly increasing for any edge seeing an interior value. Equality at $j=1,2$ therefore excludes all such values. When $l=0$ and the split edges have no endpoints, the first equality alone forces $Z=0$.

**All lengths.** With this support, put $h_a=\mu_a(1)+\mu_a(-1)$ and $b_a=\mu_a(1)-\mu_a(-1)$, writing point masses. The moments at positive even and odd lengths are respectively $h_a,b_a$. Thus one odd test completes the even certificate. Equivalently the complete conditions are the support restriction and $D_2=D_1=0$.

There is a useful strengthening. If both split edges have zero weight at $+1$, passing all lengths forces all three measures to concentrate at zero, even if alternation is allowed. Indeed the direct moment required by split moments $x,y$ is

$$
F(x,y)=\frac{(1+q)x+(1+r)y-(1-s)xy}
{1+s+q(1-r)x+r(1-q)y+2sxy}.
$$

For $x=h_q,y=h_r$ the required direct moments are $F(x,y)$ and $F(-x,-y)$. Their sum is strictly negative unless $x=y=0$. Both denominators are positive by expansion as $(1+qx)(1+ry)+s(1-x)(1-y)$ with the corresponding signs. The negative numerator has at least the positive one's magnitude and the smaller denominator. But the sum must equal $2\mu_s(1)\ge0$.

The exchange proviso matters. If one split edge has $E(2)=0$, its squared draw is identically one. Even passage then just requires $Z=1$. Its odd odds are constant, as are the direct ones. If the former are positive, the other split odds must also be constant at odd lengths with the matching product. This permits equal masses at each interior pair $\pm\lambda$ because they cancel at odd lengths. They are necessary for constancy by linear independence of distinct positive exponential sequences. If the former vanish, only zero odd direct odds are required.

## 3. Two finite devices

Each symmetric stochastic matrix below acts on diagonal populations after basis dephasing. This defines a self-adjoint unital quantum channel.

**No inaccessible packet component.** Take dimensions $20,10,5$. On each edge mix uniformly within each of two disjoint components. Their $(P,Q)$ ranks and the resulting odds are

| Edge | First | Second | True ratio | Odds at every positive length |
|---|---|---|---|---|
| $q$ | $(15,5)$ | $(5,5)$ | $1/2$ | $5/11$ |
| $r$ | $(7,2)$ | $(3,3)$ | $1/2$ | $11/25$ |
| $s$ | $(14,1)$ | $(6,4)$ | $1/4$ | $1/5$ |

The map is idempotent and each component contributes $n_i m_i/[n(n_i+m_i)]$ to emission. Both directions are active in every component. The observer gets exactly the same forward data as from complete mixing with dimensions $55,25,11$. Even two independent repeats with the same apparatus have zero covariance. The obstacle here is a hidden conserved component within a single fixed channel.

**An alternating pass.** Use dimensions $180,90,45$. Subdivide each edge into blocks with its own unchanged ratio. In the first kind swap every $Q$ label with a separate $P$ label. In the second do nothing. In the third mix completely. Use fractions $(4,2,9)/15$ on $q$, only mixing on $r$, and $(16,4,25)/45$ on $s$. All ranks are integral. On odd contacts the odds are $(1/2,1/2,1/4)$ and on even contacts $(1/4,1/2,1/8)$. The rule passes at every length.

## 4. Why the finite cutoffs are sharp

Take $q=r=1/2$ and direct spectral draw $z\in(0,1)$. R297 constructs a distribution of $X=z^{2K}$ of infinite support with $\mathbb E X^j=f_q(\sqrt{f_s(z^{2j})})$. Identical split laws therefore pass every even test. Write $\nu$ for this distribution. Replace it by a quadrature with $l$ interior nodes and prescribed endpoints. Use $w(t)=t$ for endpoint zero alone, or $w(t)=t(1-t)$ for both endpoints.

Take the roots of the monic degree $l$ orthogonal polynomial $H$ for $`w\,d\nu`$, along with the prescribed endpoints. The roots are simple and inside $(0,z^2)$ by the usual sign argument. Otherwise the product of the interior sign-change factors has smaller degree and nonzero integral against $`H w\,d\nu`$. Integrate the interpolation basis for weights. Division by $wH$ proves exactness through degree $2l+\deg w-1$. Each interior weight is positive by testing $w(t)[H(t)/(t-b)]^2$ at its node $b$. For each endpoint test $H^2$ times the factor vanishing at the other endpoint if present. The next degree fails by $wH^2$, whose integral is positive and whose node values all vanish. Since $f_q$ is strictly decreasing, the next even comparison fails.

**Realizing the law with fixed devices.** Choose dimensions in ratio $4:2:1$ large enough that each split shell of size $N$ has $N-1\ge l+1$. Choose $z<1/N$ for both shells. For the law excluding any mass at one, renormalized, use

```math
T=J/N+\sum_{i=1}^l \sqrt{t_i}\,v_i v_i^\top ,
```

where $J$ is all ones and $t_i$ are the interior nodes. Rotate an orthonormal frame perpendicular to the constants so the squared projections of the normalized diagonal contrast $B$ onto $v_i$ equal the interior weights. The remaining projection gives the zero weight. The perturbation has operator norm at most $z$, so every entry is positive. The direct shell uses $zI+(1-z)J/N$ with its own size.

With both endpoints, the weight at one is continuous in $z>0$ by the nonsingular moment equations, simple roots and interpolation. It is strictly positive and tends to zero since it is bounded by $\mathbb E X\le z^2$. Choose a sufficiently small $z$ making this weight rational. Scale all dimensions by a common integer and use this fraction of identical-size split blocks with the identity channel, the rest with $T$. Block ratios are identical, so the resulting spectral law is the desired mixture. This proves sharpness over finite devices of unrestricted size. The [calculation](../../../papers/relay-2026-12-28/Inside-R298/modes.py) checks both cases at $l=1$.

## 5. What to keep from three lengths

**Keep the individual rates.** With positive two-contact exchange, all lengths pass if and only if $D_1=D_2=D_4=0$ and both split rates are unchanged between two and four. Indeed

```math
E_a(4)-E_a(2)=\alpha\int\lambda^2(1-\lambda^2)\,d\mu_a .
```

Zero excludes every interior nonzero mode. The two even comparisons transfer the plateau to the direct rate, and the first-contact comparison handles all odd lengths. Necessity follows from Section 2. Thus the longer cutoffs in Section 4 concern only the sequence of product equalities. With error bars, the weight where $\delta\le\lambda^2\le 1-\delta$ is at most the rate increase divided by $\alpha\delta(1-\delta)$ for $0<\delta\le1/2$. This leaves weakly decaying modes near the endpoints unresolved.

**Add a reverse start for counts.** Prepare $Q/m$ and measure the reverse population $A_a(k)$ in $P$ after the same number of contacts. Unitality gives $nE_a(k)=mA_a(k)$, so a single active paired reading recovers $a$. At two contacts there is an additional exact diagnostic,

```math
1-E_a(2)-A_a(2)=\frac{\|\Phi(B)\|_2^2}{\|B\|_2^2}.
```

Zero certifies loss of the sector signal for every input after one contact. A measured upper bound $\epsilon$ on this deficit bounds the normalized residual norm by $\sqrt\epsilon$. If both split deficits vanish and $D_2=0$, the direct deficit vanishes too. This addresses only the calibrated sector contrast. Arbitrary additional dynamics orthogonal to its spectral projections can remain unseen.
