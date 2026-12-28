# How long must an observer wait when the tick is unknown?

**Daniel John Murray · Bounded Observer · R351 · Research draft**

[Guide](README.md) · [Earlier experiment](../Inside-R350/Echo.md) · [Exact check](blind.py) · [Output](blind.txt)

On the unit four-site complete graph of R350, launch on one marked bond $e$ and measure only its final return. The other two marks $f,g$ admit instantaneous sign reversals. The unknown physical time per tick $t$ is stable across fresh preparations. Set $q=\sin^2 t$.

**Result.** Three return probabilities determine the tree sum for every $`0<q<1`$. No vertex reference, adjustable phase or timing calibration is required. The shortest possible worst duration is three ticks if both signs may be applied at one boundary, four if only one sign may be applied there. At $q=0,1$ the task is impossible with these controls. These are claims about probabilities collected across runs. A single run need not yield a certain answer.

## What to measure

At the end of just one free tick the return probability is $(1-q)^2$. Its nonnegative square root gives $1-q$. Then measure $X^2$ and either $Y^2$ or $Z^2$. Each row begins with a fresh launch and ends with a return test. The entries describe what to reverse **after** each tick.

| Amplitude | After 1 | After 2 | After 3 | Read at |
|---|---|---|---|---|
| $X$ | $f$ | $g$ | – | 3 |
| $Y$ | $f,g$ | $f,g$ | – | 3 |
| $Z$ | $f$ | neither | $g$ | 4 |

Write $s_j=\sin^2(jt)$, so $s_2=4q(1-q)$, $s_3=q(3-4q)^2$, $s_4=4s_2(1-s_2)$. Let $a,b,d$ be incidence row products for $ef,eg,fg$ respectively. Only $k=a^2+b^2$ and $c=-abd$ matter.

| Marking | $k$ | $c$ | Tree sum after doubling |
|---|---:|---:|---:|
| Star | 2 | −1 | 50 |
| Triangle | 2 | 1 | 49 |
| Path with $e$ in the middle | 2 | 0 | 51 |
| Path with $e$ at an end | 1 | 0 | 51 |

Compute $E=q^2(1-q)$, $D=q^3/2$ and $\alpha=1-s_3$. Compare the measured pair of probabilities with the squares from each row.

$$
X=\alpha-2kE+cD,\qquad
Y=\alpha-3kE+2cD,\qquad
Z=1-s_4-\frac{kq s_3}{2}+\frac{c q^2s_2}{2}.
$$

Indeed the bond block after $j$ ticks is $I-s_j BB^\top/2$ for the oriented incidence matrix $B$. Expand each sign as identity minus twice the coordinate projector. In $X$ a single insertion contributes $-q s_2/2$ per adjacent mark. A pair of distinct insertions contributes $cD$. In $Y$ each single insertion occurs twice, the distinct pair occurs twice and same-mark pairs restore $kE$. The middle wait in $Z$ lasts two ticks, giving the last formula. For comparison, one reversal of $f$ between two ticks gives amplitude $(1-2q)^2-a^2q^2/2$. This test alone loses adjacency at $q=2/5,2/3$ as well as zero.

## Why the answer is unique

For each pair of markings with different tree sums, take the two polynomial differences of **probabilities**, using $(X^2,Y^2)$ or $(X^2,Z^2)$. For either choice the exact greatest common divisors over the rationals, up to constant factors, are

| Pair | Common divisor |
|---|---|
| Star and triangle | $q^3(1-q)$ |
| Star or triangle and middle path | $q^3$ |
| Star or triangle and end path | $q^2$ |

No pair can coincide in the open interval. The [check](blind.py) performs rational polynomial division and independently propagates all 120 ordered triples at nine rational values of $q$.

With fewer than three ticks only one interior boundary exists, so every correction depends on squared pairwise products and cannot distinguish star from triangle. With at most one flip per boundary, the only three-tick words touching both signs are $X$ and its time reverse. Their star and triangle probabilities agree when $\alpha-4E=(1-q)(1-2q)(1-6q)=0$, in particular at $1/6$ and $1/2$. This proves the two duration bounds for terminal return tests.

At $q=0$ propagation is identity. At $q=1$ the marked block at even waits is identity. At odd waits it has zero diagonal and off-diagonals of magnitude $1/2$ for star and triangle. The products of the three off-diagonals have opposite signs. Hence one block is the negative of the other up to diagonal sign changes of the three coordinates. Match the two entries touching $e$ first, then the product forces the third. In every expanded return word the coordinate signs cancel and the overall sign changes by $(-1)^n$ for duration $n$. Squaring loses it.

## How the distinction fades and how to recover it

For fixed $q$, let $\Delta$ be the smallest maximum-coordinate distance between answer pairs for different tree sums. For both schedules

$$
\Delta(q)\ge q^3(1-q)/32.
$$

The same script proves this inequality on the whole interval. Divide the two differences by their common factor from the table. On each dyadic subinterval, one of the four signed differences exceeds or equals the correspondingly divided bound. The certificate checks nonnegative Bernstein coefficients of that difference minus the bound. This suffices because the basis functions $\binom nj x^j(1-x)^{n-j}$ are nonnegative and sum to one on the unit interval. Midpoint subdivision needs at most ten levels. It also certifies a derivative bound of 32 for each controlled probability.

The powers at both ends are necessary for **every fixed finite schedule**. In the expansion of a star or triangle return, dependence on the triangle sign requires a closed walk that crosses all three distinct pairs an odd number of times. Each crossing supplies $s_j$, a polynomial divisible by $q$ since $s_0=0$, $s_1=q$ and $s_{j+1}=2q+2(1-2q)s_j-s_{j-1}$. Thus the probability difference has a factor $q^3$. The blind endpoint at one gives the other factor.

**Trade time for contrast.** Use bare waits $m=1,2,4,\ldots$ until $s_m\in[1/4,3/4]$, then replace each tick in the two controlled programmes by $m$ free ticks. Doubling replaces $x=s_m$ by $4x(1-x)$. Above $3/4$ the next value lies below $3/4$. Below $1/4$ it at least triples while staying below $3/4$. The first accepted scale gives $\Delta\ge3/8192$.

Let $\theta$ be distance from $t$ to the nearest multiple of $\pi/2$. The first dyadic $m$ with $m\theta\ge\pi/6$ has $m\theta\le\pi/3$ and works, since $s_m$ is either $\sin^2(m\theta)$ or its complement. Thus the longest wait sequence costs at most $4\pi/(3\theta)$ ticks. Conversely, changing $t$ to the nearest blind value changes each tick by at most $2\theta$ in operator norm because the generator has norm two. Telescoping gives at most $2n\theta$ in amplitude and $4n\theta$ in probability per marking. The blind probabilities agree. Any $n$-tick word has star–triangle probability difference at most $8n\theta$. Thus order $1/\theta$ in duration is necessary and sufficient for a fixed positive separation in individual return probabilities. This bound does not count repetitions.

**Finite precision.** Suppose all probability estimates, clipped to $[0,1]$, are within $\varepsilon=2^{-21}$ of truth. Stop when the estimate $\hat x$ from a bare wait lies in $[3/16,13/16]$. The square root error is at most $\sqrt\varepsilon<1/16$, so the exact target interval guarantees stopping and the selected true $x$ lies in $[1/8,7/8]$. The square root difference formula now gives $|\hat x-x|\le16\varepsilon/5$. The observed controlled pair is within $(1+32\cdot16/5)\varepsilon$ of its predicted row at $\hat x$. Twice this radius is below $(3/16)^3(13/16)/32$, so the nearest row in maximum-coordinate distance gives the correct tree sum. This is a conservative conditional tolerance. It supplies no fixed sample count, clock stability or evidence for the wave model in nature.
