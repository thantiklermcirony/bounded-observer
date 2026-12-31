# How close can a longer device come to certain success?

**R468 · [One-shift ceiling](Ceiling.md) · [Circuit calculation](depth.py) · [Results](depth.txt)**

Require the conditional output on the accepted branches to implement the [target](Pair.md) exactly at every angle. Use a fixed finite circuit, with each coordinate's total shift allowance at most $R\ge1$. Arbitrary fixed, uncharged unitary mixing and private states are allowed. Count unsuccessful attempts, including failures of the selector. An unbounded loop that repeats until success is a different device.

**Result.** The least required per-coordinate allowance to make the worst failure probability at most $\delta$ is of order $\log(1/\delta)$ as $\delta\downarrow0$. Every finite allowance leaves a positive failure somewhere. For one shift the optimum worst loss is [exactly 96%](Ceiling.md). The two bounds below do not give the exact optimum at each larger integer.

## A finite lower bound

Restrict to $k=(x,\pi,0)$. The unnormalized target coefficients are $b=-2+\cos x$ and $s=\sin x$ in the first two positions of the maximally entangled output basis. Let $K_0,K_1$ be the vectors of accepted amplitudes in those positions, as in [the eleven-setting proof](Ceiling.md). Exact output purity implies every accepted branch lies on that same ray. Indeed the total squared projection onto its orthogonal complement is a sum of nonnegative terms and vanishes. The other two coefficient vectors are zero. The argument also covers a setting with no accepted output.

There is a common vector $\lambda(x)$ with $K_0=b\lambda$ and $K_1=s\lambda$. Since
$$
 (-2-\cos x)b-s^2=3,
 \qquad \lambda=\big((-2-\cos x)K_0-s K_1\big)/3,
$$
it has finite Laurent support. Both extreme indices in a nonzero component of $\lambda$ extend by one on multiplication by $s$. As $K_1$ has Fourier support in $[-R,R]$, $\lambda$ has support in $[-R+1,R-1]$.

The success probability is $`p(x)=(5-4\cos x)\|\lambda(x)\|^2`$. Take the even part. Writing $u=\cos x$ gives a polynomial
$$
 F(u)=1-(5-4u)P(u),\qquad \deg F\le n=2R-1
$$
for the even part of the failure probability. Each cosine is a polynomial in $u$ by its standard recurrence. On $[-1,1]$, $0\le F\le\delta$ if worst loss is at most $\delta$. Yet $F(5/4)=1$. This already rules out zero loss.

For $\delta>0$, $2F/\delta-1$ lies between minus and plus one on that interval. At $u>1$ its magnitude is at most $T_n(u)$, the Chebyshev polynomial defined by $T_n(\cos x)=\cos(nx)$. Otherwise subtracting a scalar multiple of magnitude strictly less than one of this bounded polynomial from $T_n$ to cancel at $u$ would leave alternating signs at all $n+1$ extrema on $[-1,1]$. That gives at least $n$ roots there and one more outside, impossible. Hence
$$
 \delta\ge\frac{2}{1+T_{2R-1}(5/4)},\qquad
 T_n(5/4)=\tfrac12(2^n+2^{-n}).
$$
This enforces logarithmic growth in the required allowance. The algebra applies to arbitrary fixed finite hidden dimension.

## A construction on the same eight states

Begin with the [selector](Selection.md) and use [Grover's fixed-point phase recursion](https://doi.org/10.1103/PhysRevLett.95.150501). Let $\Pi$ project on the designated two-state selector subspace at both input and output, $r=e^{i\pi/3}$ and $C=I+(r-1)\Pi$. If $W$ is the present step, form

```math
 W'=W C W^* C W .
```

If $\Pi W\Pi$ on that subspace is a scalar times $g$ with squared scalar modulus $p$, then $`\Pi W^*\Pi W\Pi=p\Pi`$. For a launch $\psi$ in the subspace write $y=W\psi$. Direct multiplication gives
$$
 W'\psi=\left[r+(r-1)^2p\right] y+(r-1)\Pi y.
$$
Since $(r-1)^2=-r$, the failing amplitude is multiplied by $r(1-p)$, cubing failure probability. The successful amplitude is still proportional to the desired unitary. The inverse step has the same shift cost as the original one, and the two selective phases are fixed gates.

After $j$ recursions the allowance is at most $3^j$ per coordinate. Worst failure is $(24/25)^{3^j}$. The first adequate power of three is at most three times the required real logarithmic scale once that scale exceeds one. This proves the matching order. With allowance 243, minimum success exceeds **99.995%** while remaining strictly below certainty at the origin. [The calculation](depth.txt) checks both the integer comparisons and the eight-state circuit at 52 settings.

## Why the distinction survives

A very long finite device can yield an almost uninterrupted stream of records with the exact target law on every retained record. A finite successful run gives no upper limit on the size of that device. The proof gives a cost for this way of producing the data under the stated resources. It does not establish that any real system discards records in this way.
