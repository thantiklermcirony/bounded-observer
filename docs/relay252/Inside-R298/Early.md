[Reading edition](../README.md) · [R298 overview](../R298.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R298/Early.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html)

# Two early looks at the split rule

Daniel John Murray · Bounded Observer · R298 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R298/early.py) · [Results](../../../papers/relay-2026-12-28/Inside-R298/early.txt)

Can the odds of emitting a single packet equal the product of the two separate odds for its pieces, both at time $t$ and at time $2t$?

**There is a sharp dividing angle.** If all three generators have spectral width times $t/\hbar$ at most $\pi/2$ and the direct emission probability at $t$ is positive, the answer is no. Every larger allowance permits an example passing both tests. With the first direct odds specified, the boundary can be higher.

## A coherent contact

Use three separate closed two-sector calibrations as in R297. Here a trial evolves continuously until one final observation. There is no intermediate measurement, reset, dephasing or fresh packet. Both sectors have the same conserved bare total energy, so the interaction can mix them. The width priced below is that of the generator of this motion.

For one comparison let $P,Q=I-P$ have dimensions $n,m$ with $`0<m<n`$ and ratio $a=m/n$. Start in $P/n$. Let $K=Ht/\hbar$, $U=e^{-iK}$. Write $p,p'$ for the emission probabilities at $t,2t$ respectively. For $0\le B\le\pi$ assume the spectrum of $K$ lies in an interval of length $B$.

**Exact early region.** For $p\le a/2$ the attainable pairs are precisely

```math
0\le p\le a\sin^2(B/2),\qquad
4\cos^2(B/2)\,p\le p'\le 4p(1-p/a).
```

This covers all possibilities when $B\le\pi/2$. For larger widths and $p>a/2$ we use $p'\le a$ and a separate reflection bound below. We make no claim of optimality for either outside the early region.

**Lower edge.** For spectral projections $\Pi_i$ and eigenvalues $\lambda_i$ of $K$,

```math
p=\frac1n\sum_{i,j}\|\Pi_i P\Pi_j\|_{\mathrm{HS}}^2
       [1-\cos(\lambda_i-\lambda_j)] .
```

This is one minus the mean return to $P$, expanded in the energy basis. At twice the delay each nonnegative summand is multiplied by $4\cos^2((\lambda_i-\lambda_j)/2)$. This proves the lower edge for every $p$. Also $QUP$ has rank at most $m$ and operator norm at most $\sin(B/2)$. For the latter, center the spectrum by an overall phase. Then $U$ differs from $\cos(B/2)I$ by at most $\sin(B/2)$ in operator norm, by inspecting the spectral arc. This proves the bound on $`p=\|QUP\|_{\mathrm{HS}}^2/n`$.

**Upper edge.** Put $Q_j=U^jQ U^{-j}$. Unitarity gives

$$
\mathrm{Tr}(Q_0 Q_1)=\mathrm{Tr}(Q_1 Q_2)=m-np,\qquad
\mathrm{Tr}(Q_0 Q_2)=m-np'.
$$

Write $`Q_0=VV^*`$ and $`Q_2=WW^*`$ with isometries $V,W$ from an $m$-dimensional space. The nonzero spectrum of $Q_0+Q_2$ is the nonzero spectrum of the Gram matrix of the columns of $[V\ W]$. Its diagonal blocks are identities and its off-diagonal blocks are $`V^*W`$ and its adjoint. Hence its eigenvalues are $1\pm \sigma_i$ for singular values $\sigma_i$ of $`V^*W`$. The trace against a rank $m$ projector is bounded above by the sum of the largest $m$ eigenvalues. Therefore

```math
2(m-np)=\mathrm{Tr}\,Q_1(Q_0+Q_2)
 \le m+\sum_i \sigma_i \le m+\sqrt{m(m-np')}.
```

Only when $p\le a/2$ can we square $1-2p/a\le\sqrt{1-p'/a}$ to give the stated quadratic upper bound. The distinction is real. For $n=2,m=1$, let the single $Q$ vector have spectral weights $(1/4,1/2,1/4)$ at $(-\pi/2,0,\pi/2)$. Its return amplitudes are $1/2,0$ at the two times, giving $p=3a/4$ and $p'=a$.

**Attainment.** For $p>0$ in the early region set $h=p'/p$ and

$$
\theta=2\arccos(\sqrt h/2),\qquad
\lambda=\frac{p}{a\sin^2(\theta/2)}.
$$

The bounds ensure $0<\theta\le B$ and $0<\lambda\le1$. Pair every $Q$ direction with a distinct $P$ direction. On each pair take

```math
K=\frac\theta2
\begin{pmatrix}
\sqrt{1-\lambda} & \sqrt\lambda\\
\sqrt\lambda & -\sqrt{1-\lambda}
\end{pmatrix}.
```

Leave the remaining directions idle. Exponentiation gives $p=a\lambda\sin^2(\theta/2)$ and $p'=a\lambda\sin^2\theta$. Zero initial emission forces $p'=0$ and is attained by the identity.

The same bounds hold for averaged probabilities if the settings have a common width cap and fixed dimensions and are drawn independently of the chosen delay. Average before forming odds. The upper bound made of the quadratic through $a/2$ followed by the constant $a$ is concave. Thus even when individual settings escape the early region, a pooled $p\le a/2$ obeys the quadratic bound.

## Testing three contacts

Take dimensions $d_0>d_1>d_2>0$ and ratios $q=d_1/d_0$, $r=d_2/d_1$, $s=qr$. Let $x,y,z$ denote the respective odds $p/(1-p)$ at $t$ and put primes on them at $2t$. Test $D_1=z-xy$ and $D_2=z'-x'y'$. This compares separate calibrations. It does not describe the probability of a joint emission history.

For positive first odds $u$ on one edge, put $g=4\cos^2(B/2)$ and $\kappa=1/a-1$. Converting probabilities to odds gives

$$
L_g(u)=\frac{g}{1-(g-1)u}\le\frac{u'}{u}
\le U_a(u)=\frac{4(1-\kappa u)}{(1-u)^2+4\kappa u^2}.
$$

The lower bound always applies since $gp\le p'\le a<1$. The upper bound here requires $p\le a/2$. If all three initial probabilities are in their early regions, satisfy their width caps and have $z=xy>0$, **both tests can pass exactly if and only if** the following two intervals intersect,

$$
[L_g(z),U_s(z)],\qquad
[L_g(x)L_g(y), U_q(x)U_r(y)] .
$$

Each edge can be tuned independently by the paired construction, so no additional test is hidden in this criterion.

## A dimension-independent obstruction

For all $p>0$ we have $p'<4p(1-p)$. To see this, take the reflections $J_j=I-2Q_j$ as unit vectors in the real inner product $\mathrm{Tr}(AB)/(n+m)$ on Hermitian matrices. Adjacent vectors have inner product $c=1-4p/(1+a)$. Projecting $J_0+J_2$ onto $J_1$ gives

$$
 1-4p'/(1+a)=\langle J_0,J_2\rangle\ge 2c^2-1,\qquad
 p'\le4p(1-2p/(1+a))<4p(1-p).
$$

The first weak bound on $p'$ is concave and also holds for pooled settings. In odds this gives $u'<4u/(1-u)^2$ whenever $u>0$ and $u\ne1$.

If $B\le\pi/2$, then $g\ge2$ and $x,y,z<1$. For $z=xy>0$, use $x'\ge2x/(1-x)$ and the same inequality for $y$. Since $x+y\ge 2\sqrt z$,

$$
-D_2 > \frac{4z}{(1-\sqrt z)^2}-\frac{4z}{(1-z)^2}
 = \frac{4z(2\sqrt z+z)}{(1-z)^2}\ge8z^{3/2}.
$$

This strict lower bound before the last inequality is the infimum for each fixed $`0<z<1`$ across the allowed dimensions and widths. Take $B=\pi/2$, $x=y=\sqrt z$ and $q=r=(k-1)/k$ with dimensions $k^2,k(k-1),(k-1)^2$. For large $k$ the first probabilities are feasible. Choose the lower endpoints on the two pieces and the upper endpoint for the direct packet. Then let $k$ tend to infinity.

For $|D_1|\le\delta$ and $`0<l\le z\le h<1`$, put $v=\max(0,l-\delta)$. The same argument gives

$$
-D_2 > \frac{4v}{(1-\sqrt v)^2}-\frac{4h}{(1-h)^2}.
$$

For example $l=0.24,h=0.26,\delta=0.01$ still force $-D_2>1.4977$ in odds units.

## Exact threshold at fixed direct odds

Fix any finite $z>0$ and write $w=\sqrt z$. Define

```math
g_*=\begin{cases}
2(1+w)/(|1-w^2|+2w) & 0<w\le\sqrt3,\\
4/(1+w^2) & w\ge\sqrt3,
\end{cases}
\qquad
B_*(z)=2\arccos(\sqrt{g_*}/2).
```

**Across all strictly decreasing dimensions**, a common width allowance permits both tests to pass at this $z$ precisely when $`B>B_*(z)`$.

For necessity, $`B\le B_*(z)`$ gives $`g\ge g_*`$. The direct cap $z/(1+z)\le s(1-g/4)$ requires $g<4/(1+z)$. This rules out $w=1$ and $w\ge\sqrt3$. Otherwise $`g_*>1`$. If $xy=z$, the positive denominators of the two lower gains give

$$
\frac{x'y'}{z}\ge
 \frac{g^2}{[1-(g-1)x][1-(g-1)y]}
 \ge \frac{g^2}{[1-(g-1)w]^2}
 \ge\frac4{(1-z)^2}>\frac{z'}z .
$$

The middle step uses $x+y\ge 2w$. The next is exactly $`g\ge g_*`$. The last uses the reflection bound.

For sufficiency choose a width $B_0\le B$ with $`B_*(z)<B_0<\pi`$, so $`0<g=4\cos^2(B_0/2)<g_*`$. Set $x=y=w$ and take $q=r=(k-1)/k$ as above. The definition gives

```math
 g_*\le\frac4{1+\max(w,w^2)},\qquad
 g_*\le\frac{2(1+w)}{|1-w^2|+2w}.
```

For $w\ge1$ the two candidate bounds exchange order according to the sign of $(w-1)(w^2-3)$. The first bound ensures that all three first probabilities satisfy their width caps for sufficiently large $k$. Even above half the dimension ratio, the pair construction still **realizes** every gain from $L_g(u)$ to $U_a(u)$. It suffices to vary $\theta$ between $2\arcsin\sqrt{p/a}$ and $B_0$, adjusting $\lambda$ to maintain $p$. We do not need optimality there.

Set the direct gain to $U_s(z)$ and both piece gains to $\sqrt{U_s(z)}$. For $w\ne1$ these choices are feasible for large finite $k$ since

$$
 L_g(w)<\frac2{|1-z|}=\lim_{k\to\infty}\sqrt{U_s(z)}
 <\frac4{(1-w)^2}=\lim_{k\to\infty}U_q(w).
$$

The first strict inequality follows from the second bound on $`g_*`$ and $`g<g_*`$. For $w=1$, $U_q(1)=k-2$ and $U_s(1)=(k-1)^2/(2k-1)-1$. Their linear growth again places $\sqrt{U_s(1)}$ between the fixed $L_g(1)$ and $U_q(1)$. The two tests pass by construction.

At $z=1$ the boundary itself is $\pi/2$. As $z$ decreases to zero, $`B_*(z)`$ also approaches $\pi/2$ from above. This proves the universal threshold, including its sharpness for arbitrarily weak direct emissions.

## An explicit comparison and a sampling test

Take dimensions $25,20,16$. On both pieces choose $\theta=\arccos(-1/4)$ and $\lambda=2/3$. For the direct edge choose $\theta=\arccos(1/4)$ and $\lambda=5/6$. The probabilities are

```math
(p_q,p_r,p_s)=(1/3,1/3,1/5),\qquad
(p'_q,p'_r,p'_s)=(1/2,1/2,1/2).
```

Both comparisons pass. The first probabilities alone are compatible with the smaller cap $\pi/2$ too. They become informative when the second comparison is claimed.

For a prospective test, use $36000$ independent fresh starts per edge at $t$ with ideal binary readout. Reject the conjunction of $B\le\pi/2$ and $|D_2|\le0.47$ if the observed proportions on both pieces are at least $0.32$ and the direct proportion is at most $0.21$. Indeed, if the true first probabilities on the pieces are at least $0.31$ and the direct probability at most $0.22$, the smaller cap implies

$$
 -D_2 \ge (0.62/0.38)^2
 -\frac{4(0.22)(0.78)}{1-4(0.22)(0.78)}>0.4732.
$$

Under the conjunction, some specified true rate therefore misses the decision region by at least $0.01$. The one-sided bounded-sum inequality gives false rejection probability at most $\exp(-7.2)<0.001$. In the explicit alternative, a union bound gives rejection probability at least $1-3\exp(-7.2)>0.997$. Observations at $t$ alone cannot tell which part of the conjunction fails. These are design calculations with no experimental data.

For fixed generators, the short-time expansion is $`p(t)=t^2\|QHP\|_{\mathrm{HS}}^2/(n\hbar^2)+O(t^4)`$ by the spectral sum. A zero coefficient makes the two sectors invariant. Otherwise the direct odds start quadratically while the product starts at fourth order or later. This explains the short-time mismatch. The two-delay result supplies a uniform finite scale even when the direct coupling can be arbitrarily weak. The scale requires the stated sector preparation and spectral control. No gravitational dynamics or law for the dimensions follows from it.
