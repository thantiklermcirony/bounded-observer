[Reading edition](../README.md) · [R307 overview](../R307.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R307/Finite.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html)

# A finite guarantee for the 12-qubit test

Daniel John Murray · R307 · 27 December 2026 UTC · [Guide](README.md) · [Theorem](Typical.md)

Fix the new qubit. For a pure complex Haar state on 12 qubits, the probability of **any exception** to the seven-of-eleven threshold is below **0.037**. This is a conservative upper bound. The [eight specified inputs](Witness.md) play no part in computing it. No independence among subsets is assumed.

## 1 · The mean lower bound for seven

Use $h,e,N,L,P,A$ as in [Typical](Typical.md). Generate the Haar vector by normalizing an $N\times h$ matrix $G$ of independent complex standard Gaussians with mean squared modulus one. Put $r=\min(N,h)$ and $a=|N-h|$. Let $W$ be the smaller of the two Gram matrices. The trace of $W$ has mean $L$ and is independent of the direction. With $`Z=\mathrm{Tr}\,\sqrt W`$ and $M=\mathbb E Z$ we have

$$
 \mathbb E A=\frac{\mathbb E Z^2}{NL},\qquad M^2\le\mathbb E Z^2\le M^2+r/2 .
$$

Indeed $Z$ is the nuclear norm, $\sqrt r$-Lipschitz for Frobenius distance. The Gaussian variance bound follows by expanding the Gaussian entropy inequality of [Typical §3](Typical.md) at the constant function and using real-coordinate variance $1/2$.

The complex Wishart eigenvalue density is proportional to $`\prod x_i^a e^{-x_i}\prod_{i<j}(x_i-x_j)^2`$. See [Nechita](https://arxiv.org/abs/quant-ph/0702154) and the Laguerre calculation in [Datta](https://arxiv.org/abs/1004.1317). Replace the Vandermonde by the determinant of orthogonal Laguerre polynomials $L_i^a$ of degrees $0,\ldots,r-1$, changing only the constant. Their norm squares are $\Gamma(a+i+1)/i!$ in the weight $x^a e^{-x}$. Expanding both determinants, integration in all but one variable forces equal degrees in each integrated position and hence the final position too. Dividing by the normalizer and summing over eigenvalues gives

```math
 M=\sum_{i<r}\frac{i!}{\Gamma(a+i+1)}
 \int_0^\infty (L_i^a(x))^2 x^{a+1/2} e^{-x}\,dx .
```

The generating function $(1-z)^{-1-a}\exp(-xz/(1-z))$ gives
$`L_i^a=\sum_{k+j=i}(-1/2)_j L_k^{a+1/2}/j!`$.
Orthogonality in the new weight now expresses $M/\sqrt\pi$ as the sum of $T_{kj}$ for $`k+j<r`$. For $\ell=a+k+1$,

$$
 T_{k0}=\frac{\ell}{4^\ell}\binom{2\ell}{\ell},\qquad
 T_{kj}=T_{k,j-1}\frac{k+j}{a+k+j}\frac{(2j-3)^2}{4j^2}\quad (j\ge1).
$$

The [integer calculation](../../../papers/relay-2026-12-28/Inside-R307/haar.py) rounds each step down to a grid of $10^{-20}$. Each multiplier is at most one, so row $k$ loses at most $(r-k)(r-k+1)/2$ grid units, even if later zero terms are skipped. Machin's identity and alternating series bound $\pi$.

Use the conditional mean formula of [Typical §2](Typical.md) and subtract $1/(2L-2)$ to bound $\cos^2(\mathbb E\theta)$ below. At seven held, this exceeds 0.9521479. The slope of cosine squared between there and 0.9 is at most 0.6. The one-sided tail therefore gives single-set failure below $3.72\cdot10^{-14}$. On the opposite side the slope bound between $y$ and 0.9 is $2\sqrt{y(1-y)}$ for $1/2\le y\le0.9$, and one for smaller $y$. See the [table](../../../papers/relay-2026-12-28/Inside-R307/haar.txt). A displayed failure bound of one means that estimate is inconclusive.

## 2 · A tighter upper bound for six

Write $\omega=\rho_{HD}$ and $\Gamma$ for partial transpose on the new qubit. A Bell projector under that transpose becomes the swap divided by $d$. Applying the decoder commutes with this transpose and contracts the trace norm of Hermitian matrices. Therefore $`F_*\le\|\omega^\Gamma\|_1/d`$. Put $`Y=hd\,\omega^\Gamma`$. With $\gamma$ the forward $k$-cycle and $`\#\pi`$ the number of cycles, for $k\ge1$,

```math
 \mathbb E\frac{\mathrm{Tr}\, Y^k}{hd}
 =\frac{(hd)^{k-1}}{L(L+1)\cdots(L+k-1)}
 \sum_{\pi\in S_k}e^{\#\pi}h^{\#(\gamma\pi)}d^{\#(\gamma^{-1}\pi)}.
```

To derive this, pair each Gaussian amplitude with a conjugate using the permutation $\pi$. The rest indices in each density matrix coincide, leaving one free label per cycle of $\pi$. The trace joins held indices in forward order and the transposed ones in reverse order. Their free labels give the other two factors. Divide out the $`k`$th moment of the independent radial squared length, a gamma variable of shape $L$.

The [rational degree-eight polynomial](../../../papers/relay-2026-12-28/Inside-R307/ppt.py) $q$ satisfies $q(x)\ge6|x|$ on the entire real line. The script applies the signed Euclidean remainder sequence to $q(x)\pm6x$ and its derivative. Both sign variation counts at the two infinities agree and both constant terms are positive. Thus by Sturm's theorem neither polynomial changes sign or vanishes. Coefficient selection can be heuristic because the verified inequalities and expectation alone are used.

For $h=64,e=32,d=2$, summing the exact moments gives

```math
 \mathbb E F_*\le\mathbb E\frac{\mathrm{Tr}\, q(Y/6)}{d\,hd}<0.87325110 .
```

The elementary deviation estimate gives a weak union bound here. We improve it using the geometry of the event.

## 3 · A spherical cap for all 462 sixes

Let $t=\arccos\sqrt{0.9}$, $a=8190$ and $u=0.04195$. Let $Z$ now denote signed latitude on the uniform real unit sphere in 8192 coordinates. Its density is $C\cos^a z$ on $[-\pi/2,\pi/2]$, with
$`C=\Gamma((a+2)/2)/(\sqrt\pi\,\Gamma((a+1)/2))\le\sqrt{(a+1)/(2\pi)}<37`$ by log convexity of gamma. Symmetry gives mean zero. Latitude is 1-Lipschitz so $\mathbb E Z^2\le1/a$ by [Typical §3](Typical.md).

Suppose $\Pr(\theta\le t)\ge\Pr(Z\le-u)$. By the [spherical isoperimetric theorem of Lévy, stated in these notes](https://www.cs.cmu.edu/~15850/handouts/matousek-vondrak-prob-ln.pdf#page=62), enlarging a set by geodesic distance $s$ gives at least the measure of an equally enlarged cap of the same initial measure. The enlargement of the success set lies inside $`\{\theta\le t+s\}`$ by the Lipschitz property. Therefore $\theta$ is stochastically bounded above by $`t+(Z+u)_+`$.

Let $g$ be cosine squared on $[0,\pi/2]$, continued constantly on each side. Its slope has magnitude at most one and is 2-Lipschitz. Taylor expansion around $t+u$, then around $t$ where $g'(t)=-0.6$ and $g''\ge-1.6$ along the positive step, gives

```math
 \mathbb E F_*\ge g(t+u)-1/a-\mathbb E(-Z-u)_+
 \ge 0.9-0.6u-0.8u^2-1/a-\frac{37\exp(-au^2/2)}{(au)^2}.
```

For the last term integrate the density bound $37\exp(-au^2/2-au(z-u))$ for $z\ge u$, from $\log\cos z\le-z^2/2$. The lower bound exceeds 0.8732998, contradicting §2. Hence the probability of a successful six is below the cap probability, at most $37\exp(-au^2/2)/(au)<0.000079922$.

Sum over the 462 sixes and 330 sevens. The combined upper bound is below 0.036924. The [replay](../../../papers/relay-2026-12-28/Inside-R307/ppt.txt) uses $(1+x/65536)^{-65536}$ as a rational upper bound on $\exp(-x)$ with upward rounding after each square. The last displayed decimals are rounded for reading. The strict 0.037 comparison is also available directly from the fractions.

## 4 · Scope

No geometry of physical space enters the sphere argument. The sphere is the unit sphere of normalized complex amplitudes with a chosen probability measure. A physical law that conserves occupation, preserves locality or fails to mix all states can yield different thresholds. See the [test with a port](Light.md). This is a paper proof with integer and rational computations, including external mathematical results. Only selected algebra is [formalized](../../../papers/relay-2026-12-28/Inside-R307/Record.lean).
