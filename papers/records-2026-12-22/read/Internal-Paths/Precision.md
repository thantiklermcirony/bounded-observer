[All studies](../../ORDER.md) · [Original source](../../collection/Internal-Paths/Precision.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a finite error buys

[Exact replay](Capacity.md) · [Recalculate](../../collection/Internal-Paths/precision.py) · [Results](../../collection/Internal-Paths/precision.txt)

A reader has to reproduce the amplitude between **every** two positions in a programmed sequence. How much coherent workspace remains necessary if it may make a small error?

For repetitions of any fixed finite square nonunitary contraction, the least workspace dimension through $L$ steps grows **linearly** at zero error and **logarithmically** at fixed absolute error $0<\epsilon<1$. For a fading scalar signal, fixed *relative* error restores a linear lower bound. The distinction is visible even for the amplitude of one repeated fair-coin outcome.

[Lean verifies the exact dimension](../../collection/Internal-Paths/Capacity.lean#L76) and [eventual failure at fixed tolerance](../../collection/Internal-Paths/Precision.lean) for a direction with exponentially decreasing overlap. The quantitative packing and compression bounds are paper proofs. The examples are finite calculations.

## 1. Upper bound for any prescribed sequence

Let $K_1,\ldots,K_L$ be contractions on $\mathbb C^q$ and $N=L+1$. We require isometries $F_i$ into $\mathbb C^m$ with

```math
\|F_j^\dagger F_i-K_j\cdots K_{i+1}\|_{\rm op}\le\epsilon\quad(0\le i<j\le L).
```

Completing the isometries to unitaries as in [Capacity](Capacity.md) implements these segment amplitudes with no intermediate reset. Put $\delta=\epsilon/3$. A sufficient dimension is

$$
m=\left\lceil\frac{16}{\delta^2}
\left(4q\log9+2\log N+\log4\right)\right\rceil.
$$

One can always use the exact construction when smaller. The constants below are conservative.

**Proof.** Start with exact isometries $E_i$ in the larger workspace. Apply one random matrix $G$ with $m$ rows whose entries have independent real and imaginary parts distributed as zero-mean Gaussians of variance $1/(2m)$. For a fixed unit vector $v$, $`m\|Gv\|^2`$ is a sum of $m$ independent exponential variables of mean one. Applying the exponential moment bound with generating function $(1-s)^{-m}$ gives upper and lower tail exponents $m[t-\log(1+t)]$ and $m[-t-\log(1-t)]$, respectively. Both are at least $mt^2/4$ for $`0<t<1`$ by integrating the derivatives. Thus the probability of a deviation in squared norm above $t$ is at most $2e^{-mt^2/4}$.

Each sum of two column spaces has real dimension at most $4q$. Its unit sphere has a $1/4$-net of size at most $9^{4q}$ by packing disjoint balls of radius $1/8$ around a maximal separated set inside a ball of radius $9/8$. Use $t=\delta/2$ and take a union bound over these nets on at most $N^2$ spaces, including diagonal pairs. The stated $m$ makes failure probability at most $1/2$. On each subspace the compression $B$ of $G^\dagger G-I$ has norm at most $\delta$. Indeed the quadratic form at an extremal unit vector differs from its nearest net value by at most $`\|B\|/2`$. This is the usual finite union of subspaces method. See [Dirksen on dimension reduction](https://arxiv.org/abs/1402.3973).

Put $X_i=GE_i$ and take the polar isometry $F_i=X_i(X_i^\dagger X_i)^{-1/2}$. Every singular value of $X_i$ lies between $\sqrt{1-\delta}$ and $\sqrt{1+\delta}$. Hence $`\|F_i-X_i\|\le 1-\sqrt{1-\delta}`$, while $`\|X_j^\dagger X_i-E_j^\dagger E_i\|\le\delta`$ by the pair bound. The total error is at most

$$
\delta+(1+\sqrt{1+\delta})(1-\sqrt{1-\delta})\le3\delta=\epsilon,
$$

where the inequality uses $\delta\le1/3$. This holds simultaneously on all segments and all input vectors.

The construction can use distinct gates at different positions. The workspace count excludes the classical program, the resources to engineer those gates, the position clock and the precision of the controls. The Euclidean norm here is a norm on the finite complex representation, with no spatial metric postulated.

## 2. No fixed workspace lasts forever

Repeat a nonunitary square contraction $K$. Some eigenvalue $\lambda$ has modulus less than one. Otherwise the determinant has modulus one, forcing every singular value to equal one. Take a unit eigenvector $v$ and a positive integer $s$ with $|\lambda|^s\le(1-\epsilon)/2$. At positions spaced $s$ apart, the unit vectors $F_i v$ have pairwise absolute inner product at most $(1+\epsilon)/2$. Their distances are therefore at least $d=\sqrt{1-\epsilon}$. Disjoint real $2m$-dimensional balls of radius $d/2$ fit inside radius $1+d/2$, giving

$$
m\ge\frac{\log(1+\lfloor L/s\rfloor)}{2\log(1+2/d)}.
$$

Together the bounds give $\Theta_{K,\epsilon}(\log L)$ for repeated $K$. For a unitary, $q$ dimensions already suffice exactly. Consequently a complete instrument in positive dimension that supports indefinite all-interval replay of every listed repeated outcome in bounded space at any fixed absolute tolerance below one must still have just one outcome. This uses the same single-matrix and closed-workspace assumptions as the [exact obstruction](Capacity.md). It does not restrict ordinary sampling with discarded environments.

## 3. Relative accuracy changes the answer

Let $K=a$ with $`0<a<1`$ and require error at most $\epsilon a^{j-i}$ on every segment. The $N$ unit vectors now have Gram matrix $C$ of rank at most $m$, trace $N$ and

$$
\mathrm{tr}(C^2)\le N+2(1+\epsilon)^2\sum_{k=1}^{N-1}(N-k)a^{2k}
\le N\left(1+\frac{2(1+\epsilon)^2a^2}{1-a^2}\right).
$$

Cauchy–Schwarz on its nonzero eigenvalues gives

$$
m\ge \frac{N}{1+2(1+\epsilon)^2a^2/(1-a^2)}.
$$

The exact $N$-dimensional design gives the matching order. Allowing a uniform background error is materially different from resolving rare events proportionally to their amplitude.

## 4. A clock that eventually gives itself away

The scalar example can use a **single fixed unitary**. On the circle the density

$$
\frac{1-a^2}{2\pi(1-2a\cos\theta+a^2)}
=\frac{1}{2\pi}\sum_{r\in\mathbb Z} a^{|r|}e^{ir\theta}
$$

has moments $a^k$ for $k\ge0$ by geometric summation. Draw $m$ independent phases and use their exponentials on the diagonal of a unitary with a uniform live vector. The amplitude after $k$ steps is the sample mean of $e^{ik\theta}$. Applying the bounded-variable Hoeffding inequality separately to real and imaginary parts in $[-1,1]$, then taking a union bound, limits the probability of absolute error above $\epsilon$ at any length through $L$ to $4L e^{-m\epsilon^2/4}$. A time-independent design thus also achieves logarithmic dimension for this scalar task.

For a reproducible demonstration, [the calculation](../../collection/Internal-Paths/precision.py) samples the density on $M=524288$ equally spaced angles with weights proportional to its grid values. Summing the Fourier series over these angles gives expected moments $(a^k+a^{M-k})/(1+a^M)$ for $0\le k\le M$. With $a=1/\sqrt2$ and $L=M-32$, the grid bias through $L$ is at most $2^{-16}$. The actual errors below were evaluated directly against $a^k$ with a Fourier transform and spot-checked by direct sums. The high-probability bound above is only a sufficient condition.

| Task for $L=524256$ | Coherent dimension |
|---|---:|
| Exact minimum | 524,257 |
| At most 10% relative error, lower bound | 153,292 |
| Fixed absolute tolerance 0.1, demonstrated design | 2,048 |

The maximum absolute error was **0.07467489** at length 57,023. Since each segment depends only on its length, the check covers all 137,422,438,896 nonempty intervals. The 2,048 sampled modes contain 2,036 distinct phases. The quoted dimension is an upper bound. At length 20 the target magnitude is 0.00097656 and the replay gives 0.01530292. The first absolute error above 0.1 occurs at length 524,282. At length $M$ every phase returns exactly to one while the target is $2^{-262144}$. A reader that appears accurate through half a million steps can fail completely just 32 steps beyond its tested horizon.

[The transcript](../../collection/Internal-Paths/precision.txt) also checks a varying two-dimensional sequence through 240 steps. Its 28,920 interval errors in operator norm peak at 0.28064336 in 192 dimensions, versus 482 required exactly. The numerical comparisons use floating point. These are simulations of a chosen interface. They do not establish a physical limit on the universe.
