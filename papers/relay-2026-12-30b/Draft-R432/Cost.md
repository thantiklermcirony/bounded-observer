# The price of a signed delay filter

**Daniel John Murray · Bounded Observer R432 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Filter test](Filter.md) · [Two waiting distributions](Average.md)

A nearly repeated pair of frequencies can make a matrix inversion look disastrous. How much amplification does the experiment itself require? For the exact interpolation step in the filter test the answer grows at worst quadratically in the number of distinct frequencies at fixed bandwidth and duration. A bounded star of pair interactions attains that order, with exponentially many visible frequencies in the number of spins. Identical uncoupled spins admit one small filter at every system size.

## 1. What the cost measures

Let $\Omega$ be a finite symmetric set of real angular frequencies including zero. Set $W=\max_{\omega\in\Omega}|\omega|$, $m=|\Omega|$, $N=m+1$ and choose a duration $h>0$. Take real $C^1$ weights with $w(0)=w(h)=0$ and

```math
 \int_0^h w(t)e^{i\omega t}\,dt=1\quad(\omega\in\Omega).
```

Write $u=\int_0^h|w|$, $v=\int_0^h|w'|$ and
$$
 {\cal B}(h,\Omega)=\inf_w hv .
$$
The derivative average has dimensionless absolute weight $hv$. Also $u\le hv/2$ since the variation must reach the maximum absolute height and come back. Thus a bound on $hv$ controls both masses in the sampling range $\Lambda$ of [the filter test](Filter.md). In particular its separated double integral with two derivative weights costs $(hv)^2$ per probe there. Grouping terms, exploiting known correlations of errors or changing the test can change the experimental cost. The lower bounds here apply specifically to exact interpolation with these weights.

For a given probe $A$ one can keep just the proposed differences $E-E'$ where $P_E A P_{E'}\ne0$ for the spectral projectors of $K$, adjoining zero for normalization. Indeed each such block must individually reproduce itself in $S_A=A$ at the proposal. The derivative then agrees by integration by parts. A common filter uses the union. For any nonzero frequency a signed weight is necessary, since a nonnegative density of mass one cannot have cosine average one on a discrete set of maxima.

**Bounds.** For every such set,
$$
 \max(2,hW)\ \le\ {\cal B}(h,\Omega)\
 \le U:=576N^2\max(1,Wh/N).
$$
The lower bounds follow from mass one and $`\int_0^h -w'(t)e^{i\omega t}\,dt=i\omega`$. No minimum gap separation enters the upper bound.

## 2. An exact dual problem

Let $\mathcal F$ be the real span of $1,t$ and $\cos(\omega t),\sin(\omega t)$ for positive $\omega\in\Omega$. Its dimension is $N$. With sup norm on $[0,h]$,

```math
 {\cal B}(h,\Omega)=h\sup_{F\in\mathcal F,\ \|F\|_\infty\le1}|F'(0)|.
```

Indeed $g=-w'$ satisfies $\int g F=F'(0)$ by integration by parts. Conversely this last identity includes $\int g=0$, so a continuous such $g$ gives $w(t)=-\int_0^t g$ with both endpoints zero and the required moments.

To see that the infimum over smooth densities reaches the stated value in the limit, the unit ball of the dual of $\mathcal F$ is the convex hull of the signed point evaluations. This hull is compact in finite dimension, and any separating linear functional would give an $F$ whose sup norm is smaller than its value against a dual unit vector. Hence $F\mapsto F'(0)$ is a finite signed sum of evaluations with total absolute mass at most its norm. Replace the atoms by smooth unit-mass bumps inside the interval converging to them. Moment errors on a basis tend to zero. Interior evaluations span the dual by continuity. Choose $N$ independent ones and fix sufficiently narrow bumps about them so their moment matrix stays invertible. Correct the errors exactly with those bumps and coefficients tending to zero. This proves the formula, including for arbitrarily close distinct frequencies.

## 3. A bound uniform in frequency separation

Take $`\|F\|_\infty\le1`$ and set $L=\min(h,N/W)$ with $L=h$ when $W=0$. Put $\delta=L/(2N)$. We first show that the entire extension satisfies
$$
 |F(z)|\le 2^{11N}\qquad (|z|\le 2L).
$$

Use as nodes $\zeta_j=e^{i\omega_j\delta}$ for each frequency, with one additional copy of $1$ for the linear term. Every node has $|\zeta_j-1|\le1/2$, and only $1$ repeats. For the principal power $u^{z/\delta}$ interpolate at these nodes, including the derivative at the repeated node. The polynomial of degree below $N$ has the two expansions

```math
 p_z(u)=\sum_{k=0}^{N-1} c_k\prod_{j=1}^k(u-\zeta_j)
       =\sum_{\ell=0}^{N-1}p_{z,\ell}u^\ell ,
 \qquad
 c_k=\frac1{2\pi i}\int_{|v-1|=3/4}
 \frac{v^{z/\delta}}{\prod_{j=1}^{k+1}(v-\zeta_j)}\,dv .
```

For a direct verification, in Cauchy's formula expand $1/(v-u)$ as $1/(v-\zeta_1)+(u-\zeta_1)/[(v-u)(v-\zeta_1)]$ and iterate. The remainder contains every node factor with its multiplicity.

It follows that
$$
 F(z)=\sum_{\ell=0}^{N-1}p_{z,\ell}F(\ell\delta).
$$
This holds for each exponential by the principal logarithm of the node and for the linear function since $`\delta p'_z(1)=z`$. On the circle $|\log v|\le\log 4$ by the logarithm series, $|z|/\delta\le4N$ and all denominators have factors of modulus at least $1/4$. Thus $|c_k|\le3\cdot4^k4^{4N}$. Each factor $u-\zeta_j$ has absolute coefficient sum two, so
$$
 \sum_\ell |p_{z,\ell}|\le 3\cdot4^{4N}\sum_{k=0}^{N-1}8^k<2^{11N}.
$$
Every sample is inside $[0,h]$, proving the growth bound.

The Taylor polynomial $P$ at zero of degree $d=12N$ now differs from $F$ on $[0,L]$ by at most $2^{11N}\sum_{k>d}2^{-k}=2^{-N}$ by the Cauchy coefficient estimate. Hence $`\|P\|_{\infty,[0,L]}\le2`$ and $P'(0)=F'(0)$. The endpoint polynomial inequality gives

```math
 |F'(0)|\le\frac{2d^2}L\|P\|_{\infty,[0,L]}\le \frac{576N^2}L.
```

For completeness on $[-1,1]$ interpolate at $x_j=\cos(j\pi/d)$ for $0\le j\le d$. At $+1$ the derivatives of the cardinal polynomials have signs $(-1)^j$ by their product formulas. Their absolute sum is therefore the derivative at $1$ of $T_d(\cos\theta)=\cos(d\theta)$, namely $d^2$. Reflect and rescale to $[0,L]$. Multiplying by $h$ and using duality proves the upper bound.

**Finite construction.** The same bound on any translated or reversed half interval gives $`\|F'\|_\infty\le(2U/h)\|F\|_\infty`$, since each point is an endpoint of such an interval and $\mathcal F$ is invariant under translation and reflection. Use a uniform grid with $\lceil4U\rceil$ subintervals. For each grid point take a smooth probability bump supported in the interior within distance $h/(8U)$ of it. At a maximum of $|F|$ the nearest grid point is within $h/(8U)$, so some bump average has magnitude at least $`\|F\|_\infty/2`$. The same convex hull argument with these averages in place of evaluations gives a signed combination $g$ realizing $F'(0)$ with total absolute coefficient sum at most $2U/h$. One can minimize that sum under the $N$ linear moment equations. This is a finite prescription in exact arithmetic. Near collisions can still demand high arithmetic precision.

## 4. A bounded pair Hamiltonian forcing quadratic cost

On one central spin and $n\ge1$ leaves let $\Delta=2^{-n}$, $M=2^n-1$ and
$$
 K=\frac{\Delta}2 Z_0\sum_{j=1}^n 2^{j-1}P_j,\qquad
 P_j=(I-Z_j)/2.
$$
This uses a central field and pair interactions with $`\|K\|=\Delta M/2<1/2`$. The probe $X_0$ flips the central spin at every leaf value $k=0,\ldots,M$. Its required set alone is $`\Omega=\{k\Delta:-M\le k\le M\}`$. Thus $W<1$ and $m=2M+1$.

Whenever $\Delta h\le\pi/2$ take
$$
 F(t)=T_M\left(1-2\frac{\sin(\Delta t)}{\sin(\Delta h)}\right).
$$
This trigonometric polynomial has frequencies in $\Omega$ and sup norm at most one on the interval by monotonicity of the sine there. Consequently
$$
 {\cal B}\ \ge\ h|F'(0)|=\frac{2M^2h\Delta}{\sin(\Delta h)}\ \ge\ 2M^2 .
$$
At fixed positive $h$ this is $\Theta(4^n)$ together with the upper bound. For $\Delta h>\pi/2$ the general lower bound $hW>(\pi/2)M$ still applies. A choice of duration cannot eliminate exponential cost in this family.

**Trading time for weight.** At $h=2\pi/\Delta$ the linear order in $M$ is attainable. Write $\theta=\Delta t$ and set
$$
 F_q(\theta)=\frac1q\left|\sum_{k=0}^{q-1}e^{ik\theta}\right|^2,\quad
 V=2F_{2M}-F_M,\qquad
 w(t)=\frac{(1-\cos(3M\theta))V(\theta)}h .
$$
The Fourier coefficients of $F_q$ are $`(1-|k|/q)_+`$. Those of $V$ equal one for $|k|\le M$ and vanish at $|k|\ge2M$. The cosine shifts start at $M+1$ in absolute frequency index, preserving every required moment and making both endpoints zero. We have $u\le6$ since each $F_q$ is nonnegative with average one. Cauchy–Schwarz on the exponential sum and its derivative gives $`\int_0^{2\pi}|F'_q|\le4\pi q/\sqrt3`$ using $`\sum_{k<q} k^2\le q^3/3`$ for $k\ge0$. Differentiating the product and integrating over one period yields
$$
 hv\le(40\pi/\sqrt3+18\pi)M .
$$
Thus the best dimensionless order over all durations is $\Theta(2^n)$ here, attained in order with an exponentially long window.

## 5. A simple small filter

For $K=(\omega_0/2)\sum_j Z_j$ with $\omega_0>0$, singleton evolutions use just $0,\pm\omega_0$ at any system size. At $h=2\pi/\omega_0$ put
$$
 w(t)=h^{-1}(1+2\cos\theta-3\cos2\theta),\qquad \theta=\omega_0t .
$$
Fourier coefficients give the moments. The endpoints vanish, $u\le\sqrt{15/2}$ by the mean square, and $hv=74/3$ by the variation of $4+2x-6x^2$ as $x=\cos\theta$ runs from $1$ to $-1$ and back. If only zero is needed, $w(t)=6t(h-t)/h^3$ gives $hv=3$.

These examples separate the number of spins from the frequencies their proposed singleton motions actually visit. The star bound leaves room for other validations such as [two waiting distributions](Average.md), or a different question allowing bias. For example a positive unit pulse of width $\epsilon$ next to zero approximates every moment within $W\epsilon$. That change loses exact reproduction and needs a separate error analysis.
