[All studies](../../ORDER.md) · [Original source](../../collection/Adaptation/Merge.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How many rotations does a reliable average require?

[Guide](README.md) · [Original update](Learn.md) · [Finite implementation](Transfer.md) · [Data comparison](Replay.md)

The first [Delft replay](Replay.md) favored the four-example average over the single rotating memory. We kept the loss and worked backwards. Could the same law reproduce the better rule directly in its observable, without an external lookup?

**Answer.** Within an explicit family of readers, exactly $\lceil n/2\rceil$ independent rotation frequencies are necessary and sufficient for exact averaging of $n$ binary examples. With a nonzero error allowance the number needed can instead be bounded independently of $n$. The reader already has room for two rotating blocks, enough for four examples.

## 1. Why an average?

Let $s_j=x_jy_j$ be agreement signs. A scalar $g$ used to predict $y$ by $gx$ has training loss
$$
 \frac1n\sum_j(y_j-gx_j)^2=\frac1n\sum_j(s_j-\bar s)^2+(g-\bar s)^2,
 \qquad \bar s=\frac1n\sum_j s_j .
$$
The same answer follows if an observer requires that merging two equally weighted collections of observations by their sizes preserve the estimate obtained from the full collection, starting with the observed value on singletons. These are reasons to study a particular target. Neither the optimal prediction of unknown future data nor the proper weighting of all records follows from this identity.

The scalar the observer needs is linear in the accumulated sign count. The simplest physical angle records that count linearly too, yet the local comparison reads its sine. The difference is a measurable calibration error.

## 2. A count for the whole family

Let $n\ge1$, $S=\sum s_j=2k-n$ with $0\le k\le n$. Consider a raw readout
$$
 G(S)=b+\sum_{j=1}^m a_j\sin(\theta_j+\delta_j S).
$$
All settings are fixed before the signs arrive. Even allowing arbitrary gains, offsets and phases, exact equality to $S/n$ at all possible counts requires $2m\ge n$.

**Lower bound.** On the grid $S=2k-n$ the first difference of the target is the nonzero constant $2/n$ on $n$ consecutive sites. A term with $\delta_j$ a multiple of $\pi$ has zero difference and may be removed. With $E$ the forward shift, each remaining difference is killed by
$$
 E^2-2\cos(2\delta_j)E+1.
$$
Multiply these annihilators. The resulting degree at most $2m$ operator kills the full difference. Acting on a constant it multiplies by $\prod_j4\sin^2\delta_j>0$, also true for the empty product. If $n\ge2m+1$, one complete application fits on the observed sites. This gives a contradiction.

**Construction.** Extend $2k/n-1$ to a triangular wave of period $2n$ by reflecting the segment about $k=n$. Its centred second difference equals $4/n$ at zero, $-4/n$ at $n$ and zero elsewhere modulo $2n$. Its mean is zero. With the discrete Fourier coefficient normalized by $1/(2n)$, the second difference has coefficient $4/n^2$ at each odd frequency and zero at every even one. Division by the eigenvalue $-4\sin^2(\pi j/(2n))$ and pairing conjugate frequencies gives

```math
 G(S)=\sum_{\substack{1\le j\le n\\j\ {\rm odd}}}w_j\sin(\delta_j S),\quad
 \delta_j=(-1)^{(j-1)/2}\frac{\pi j}{2n},\quad
 w_j=\frac{2-\mathbf 1_{j=n}}{n^2\sin^2(\pi j/(2n))}.
```

Indeed $-\cos(\pi jk/n)=\sin(\delta_j S)$ for odd $j$. When $j=n$ is odd it is its own conjugate. All weights are positive and sum to one by evaluation at $S=n$. This attains the lower bound with a convex average of rotations.

**Finite resolution changes the result.** Keep only the lowest $m$ odd frequencies and renormalize the retained weights. Since $\sin(\pi j/(2n))\ge j/n$, the omitted mass is bounded by
$$
 \sum_{l=m}^\infty \frac{2}{(2l+1)^2}\le\int_m^\infty\frac{du}{2u^2}=\frac1{2m}.
$$
The inequality follows from the midpoint bound for the convex integrand. Removing the tail and renormalizing costs at most twice the omitted mass, so the uniform error is at most $1/m$ **for every history length**, with frequencies chosen for that length. This is a sufficient estimate. It is not a lower bound for approximations.

The restriction to this readout is essential. One resolved angle in a known interval could be fed to a calibrated inverse sine. Discrete states, sequential decoding and nonuniform update rules also fall outside the count. Adding many independent blocks would enlarge the original field. Only the two-block example below is implemented here. Nothing in this argument derives the dimension of spacetime or the number of particles.

## 3. Four examples in the original field

For $n=4$ the formula reduces to
$$
 a=\frac{1+1/\sqrt2}{2},\qquad
 G(S)=a\sin(\pi S/8)+(1-a)\sin(-3\pi S/8).
$$
The five values in order are $-1,-1/2,0,1/2,1$. [Merge.lean](../../collection/Adaptation/Merge.lean) verifies the four-example identity, minimality against a single shifted sinusoid and the squared-loss identity. The general counting proof above is a written argument.

Use $U=\exp(icH_3\log(t/T))\mathrm{diag}(W_1,W_2)$ in [the original law](Geometry.md). The two independent $SU(2)$ blocks have the same current equations. Both source one metric. The Pauli-vector dot product becomes the mean of the two block dot products. No detector is allowed to average its answers afterwards.

Set $\lambda_1=\sqrt{2a}$ and $\lambda_2=\sqrt{2(1-a)}$. Start the two travelling memories with heights $\lambda_i$ in the same $X$ direction. The cues and return cues remain unchanged. The answer angles use $\delta_1=\pi/8$ and $\delta_2=-3\pi/8$ with the original rule $-y\delta_i$. The reference angles are now $\pm\lambda_i\beta$, $\beta=\pi/16$. For each simultaneous pulse use a common duration twice the greater absolute angle. The reference peaks are then $1,\lambda_2/\lambda_1$, proportional to the memory heights.

There is a normalization detail in the finite bound. At these reference peaks the ideal combined reference norm is $1/\lambda_1$. Divide the error in the reference vector by this norm **before** applying the unit-vector comparison. The ideal measured angle is $zG(S)$ because the squared memory heights sum to two. With this normalization the [bounds](../../collection/Adaptation/bounds.txt) remain below 0.005. They cover both preparations in [Transfer](Transfer.md).

The input area-time length per example is $2\pi+4\lambda_1\beta+6\delta_1$. In the incoming-ray construction the rise of $\sigma$ on the input ray per example is
$$
 3\pi/4+3\beta/(2\lambda_1)+5\delta_1/4 .
$$
This follows from the mean of the two integrated squared pulses. The four-example clock-rate ratio is about $6.19\times10^{-29}$. More precise calibration has a physical cost in this particular design.

This revised device was designed after the first data comparison. Its agreement with an arithmetic baseline is an identity, not an additional independent empirical discovery. The second dataset tests how that baseline and the earlier sine rule compare on different records.
