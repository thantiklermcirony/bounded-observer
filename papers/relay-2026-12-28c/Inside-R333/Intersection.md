# A rival that survives every single-site split

**R333 · Mathematical counterexample for review**

[Guide](README.md) · [Calculation](overlap.py) · [Report](overlap.txt)

Suppose every report has three positive inputs and gives a unit total divided among the sites. Require that after adding a fourth site, each old share equals the sum of its two pieces. Even if every pair responds positively and reciprocally, that requirement leaves a continuum of possibilities. They have **identical shares and identical first derivatives at equal readings**. Three unequal reports can tell them apart.

## 1. A family on the full positive domain

Use the familiar intersecting-circle length rule. For a common parameter $`1/2<I\le1`$, put

$$
\ell_{ab}^2=a^2+b^2+2Iab
$$

and likewise for the other pairs. Assign $p_a=\theta_a/\pi$, where $\theta_a$ is the angle at $a$ of the triangle with these side lengths. Equivalently use the cosine formula to define the shares directly from the readings. This construction uses Euclidean geometry as a source of competitors. It tests the necessity of a premise in R332.

Indeed $\ell_{ab}\le a+b<\ell_{ac}+\ell_{bc}$ for every positive triple. The strict triangle inequalities ensure smooth, positive, permutation-equivariant shares. They sum to one and are invariant under common scaling. At $I=1$ this recovers tangent circles and the calibrated R332 rule.

Write $A$ for the area and $J_{ab}^{abc}=\partial_{\log b}p_a$. Differentiating the cosine formula with $D_a=(\ell_{ab}^2+\ell_{ac}^2-\ell_{bc}^2)/2$ gives

```math
\begin{aligned}
2\pi A J_{ab}^{abc}
&=b\left[I(c-a)+D_a\frac{b+Ia}{\ell_{ab}^2}\right]\\
&=\frac{(1+I)ab}{\ell_{ab}^2}
\left[(1-I)ab+Ic(a+b)\right].
\end{aligned}
```

This expression is symmetric in $a,b$ and strictly positive. Each diagonal entry is minus the sum of the other entries in its row by scale invariance. Thus the negative Jacobian is a weighted graph Laplacian. In particular the response is locally conservative in log coordinates. At $a=b=c$ every share is $1/3$ and every off-diagonal entry is $1/(2\pi\sqrt3)$, independent of $I$.

## 2. Refinement preserves the old shares exactly

Make three subreports $(a,b,d),(b,c,d),(c,a,d)$. Denote the sum of their three angles at $d$ by $H(d)$. The diagonal derivative above shows that $H$ decreases strictly. As $d$ tends to infinity it tends to zero. As $d$ tends to zero each central angle tends to $\arccos(-I)$ by the cosine formula. Thus $H(d)=2\pi$ has a unique positive solution exactly when $I>1/2$ within the wider range $0\le I\le1$. At the lower threshold the required angle sum occurs only in the excluded limit $d=0$.

Place the triangles around this solution in cyclic order. Their radial lengths agree. The three angles are each less than $\pi$ and sum to a full turn, so the three rays divide the plane into three convex sectors. Joining the old vertices closes the original triangle by side lengths, with $d$ inside. The pieces at each old vertex therefore sum to its original angle. Conversely preservation requires the central sum to be a full turn by counting all shares. Strict cross monotonicity also gives $d<\min(a,b,c)$. For example $`p_a(a,b,d)<p_a(a,b,c)`$ since the second piece is positive, forcing $`d<c`$.

The identities hold for every triple and can be applied repeatedly. The central derivative is nonzero, so the solution varies smoothly. Differentiating the identities for the old shares while keeping the central sum fixed also preserves the static linear response after eliminating the new site. This latter test still cannot select tangency.

### Closed reading for the fourth site

Let $S=1/a+1/b+1/c$ and $P=1/a^2+1/b^2+1/c^2$. Then

$$
d=\frac{2I-1}{IS+\sqrt{(3I-1)[IS^2-(2I-1)P]}}.
$$

To check this, take the four planar points $X_j$ with readings $r_j$ and reciprocals $t_j=1/r_j$. Choose a nonzero affine dependence $\sum_j\lambda_j=0$ and $\sum_j\lambda_jX_j=0$. Then $C=\sum_i\lambda_i|X_i-X_j|^2$ is independent of $j$. Set $B=\sum_i\lambda_i r_i^2-C$ and $M=\sum_i\lambda_i r_i$. Substituting the lengths for distinct pairs and zero on the diagonal yields

$$
2(1+I)\lambda_j=B t_j^2+2 I M t_j.
$$

Sum this identity and then sum it weighted by $r_j$. The two equations are $B\sum t_j^2=-2IM\sum t_j$ and $B\sum t_j=-2(3I-1)M$. If $M=0$ then $B=0$ and every $\lambda_j=0$, impossible. Elimination gives

$$
(3I-1)\sum_{j=1}^4 t_j^2=I\left(\sum_{j=1}^4 t_j\right)^2.
$$

The required $1/d$ exceeds the largest old reciprocal $m$. At a trial fourth reciprocal $m$ the left side minus right side is negative. Indeed if the remaining two old reciprocals are $v,w\le m$, the difference is

$$
2(I-1)m^2+(2I-1)(v^2+w^2)-4Im(v+w)-2Ivw<0.
$$

The quadratic has positive leading coefficient $2I-1$, so take the larger root. This gives the stated expression. For $I=1$ it specializes to the inner tangent-circle formula.

## 3. The test that fails

Fix an anchor $a$. Compare the response to $b$ and $c$ in one report, to $c$ and $d$ in a second, and to $d$ and $b$ in a third. Here $d$ is a free probe reading. Form the closed ratio

$$
R=\frac{J_{ab}^{abc}}{J_{ac}^{abc}}
  \frac{J_{ac}^{acd}}{J_{ad}^{acd}}
  \frac{J_{ad}^{adb}}{J_{ab}^{adb}} .
$$

R332 requires $\partial_b p_a=s(b)F(a,b,c)/L(a,b)$ with one pair calibration shared by all reports. Each factor then compares two quantities of the form $`b\,s(b)/L(a,b)`$ at a common anchor. The product must equal one. The same cancellation holds after a differentiable input reparametrization with nonzero derivative, since each input derivative occurs once above and once below. In particular no change of power calibration removes a loop discrepancy.

Put $u=1/a,v=1/b,w=1/c,z=1/d$ and $P(x,y)=I(u+x)+(1-I)y$. The derivative formula gives

$$
R=\frac{P(v,w)P(w,z)P(z,v)}{P(w,v)P(z,w)P(v,z)} .
$$

Expanding, the numerator minus denominator is

$$
I(1-I)(1-2I)(v-w)(w-z)(z-v).
$$

It is nonzero for **every** $`1/2<I<1`$ and three distinct neighboring readings. At $I=3/4$ and $(a,b,c,d)=(1,1/9,1,9)$ the exact value is $12617/10569$. Symmetry of the derivatives within a report and transfer of calibration between reports are different requirements. Among these competitors only $I=1$ passes both positive refinement and transfer.

## 4. A finite test without derivatives

Allow an unknown power calibration $x\mapsto x^\sigma$ with $\sigma>0$. Keep two reference inputs at one. At the remaining site use first $x$ and then $1/x$ with $x>1$. Let $p,q$ be that site's shares at the two settings. Define $U=\sin(\pi p/2)$, $V=\sin(\pi q/2)$ and $z=x^\sigma$. The isosceles triangles give

$$
U^2=\frac{1+I}{2(z^2+1+2Iz)},\qquad V=zU,\qquad
1-(U+V)^2=\frac{(1-I)(z-1)^2}{2(z^2+1+2Iz)}.
$$

Consequently **$U+V=1$ selects tangency within this family at any positive power**. The two shares separately recover both parameters,

$$
z=V/U,\qquad \sigma=\log z/\log x,\qquad
I=\frac{2U^2(z^2+1)-1}{1-4U^2z}.
$$

The last denominator equals $(z-1)^2/(z^2+1+2Iz)$. This inversion becomes ill-conditioned close to equal readings. Use different triples or an insertion trial as a holdout after fitting.

For a synthetic example, $x=9,\sigma=1,I=3/4$ gives shares about $0.06103$ and $0.66092$, with $1-U-V$ about $0.04280$. Suppose the shares represent probabilities on independent, stationary trials with calibrated inputs and complete outcomes. At 100,000 draws per setting, Hoeffding's bound and a union bound give probability at most $4e^{-7.2}<0.003$ that either estimated share differs by more than 0.006. Otherwise the error in $1-U-V$ is at most $0.006\pi$, by the derivative bound for the sine. A prespecified rejection threshold of $0.006\pi$ for a positive gap thus controls false rejection of tangency and misses of this particular alternative at that error level. Arbitrarily small departures need not be detectable at that sample size.

These are model predictions. Any application needs an independently justified mapping of physical inputs to readings and a readout of the shares. A passing two-setting test cannot establish the general factorization or any law of nature.
