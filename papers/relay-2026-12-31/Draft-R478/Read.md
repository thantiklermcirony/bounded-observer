# A finite reader for every starting time

**R478 · [Main paper](Main.md) · [Signals](Moments.md) · [Integer certificate](reader.py) · [Report](reader.txt)**

## 1. Decision rule and cost

Use $n$ groups of $m$ devices each. The nominal ages are $t,t+1,\ldots,t+n-1$. The unknown common age $t$ can be any nonnegative integer. Group labels are known. Each device contributes a sign $X_{jl}$ as in [the signal derivation](Moments.md). Conditional on the source and actual ages, all trials are independent. In the separate launch the spin signs are chosen independently and fairly and the label is included in the score. In the correlated launch only the first display sign is read. No entanglement between different devices is required.

Write $Y_j=\sum_{l=1}^m X_{jl}$, $y=Y/\sqrt m$. Project $y$ onto a fixed real subspace of dimension $d$ specified below. Answer positive if $`\|P y\|^2\ge H`$. The source prior is irrelevant. The following bounds hold **separately** for each source.

| Launch | $n$ | $m$ | $d$ | $H$ | Tick error per device | Error probability |
|---|---:|---:|---:|---:|---:|---:|
| Separate | 768 | 28 | 16 | 48 | 0 | Below 0.001 |
| Correlated | 384 | 8 | 4 | 26 | 0 | Below 0.001 |
| Correlated | 384 | 20 | 4 | 26 | Up to 1 | Below 0.001 |
| Correlated | 384 | 96 | 4 | 26 | Up to 2 | Below 0.001 |

The actual ages must be nonnegative. Errors can differ among devices and can be chosen adversely before the random preparations and outcomes. Correlated environmental noise in the signs, an unknown change to the step and errors in group identity are not covered.

## 2. Why no common age can defeat the test

Express the positive-source mean as $f(t)=\sum_k b_k z_k^t$, $|z_k|=1$, $z_k=\exp(i k\cdot\theta)$. The negative-source mean is zero. The two expansions in [band.py](band.py) use the following rules.

* For the separate launch the nonzero coefficients have $k=\epsilon e_i+\eta e_j$ with $`i<j`$, $w_i\ne w_j$ and $\epsilon,\eta=\pm1$. Then $b_k=-iH_{ij}(\eta a_j-\epsilon a_i)/4$ in the [notation of the signal paper](Moments.md). There are 48 terms.
* For the correlated launch use $k=\epsilon e_0+\eta e_j$ with $b_k=c_j(1-\epsilon\eta\rho_j)/4$. There are 16 terms. The zero index is the negative eigenvalue in the zero-hop sector.

For any real sum $g$ of the same type, convolve its coefficients to obtain those of $g^2$, denoted $u_q$. The mean of $g^2$ over $n$ successive ages is bounded above and below by

```math
 u_0\ \pm\sum_{q\ne0}|u_q|A_n(z_q),\qquad
 A_n(z)=\left|\frac{1-z^n}{n(1-z)}\right|
 =\sqrt{\frac{1-\mathrm{Re}\,z^n}{n^2(1-\mathrm{Re}\,z)}} .
```

The bound is uniform in $t$ since translating multiplies each coefficient by a unit phase. The phases with nonzero combined index here differ from one by [R477](../Draft-R477/Angles.md). The interval calculation also checks the denominator directly. When computing the square of a real difference signal the script equivalently multiplies by its conjugate.

Keep the $d$ largest coefficients in absolute value, including their conjugates. The [interval comparison](band.txt) verifies a strict gap to the rest. Let $L$ be a lower bound on the full mean square and $B$ an upper bound on the mean square of the discarded terms. For each kept pair use the columns $`\mathrm{Re}\,z_k^j,\mathrm{Im}\,z_k^j`$ for $`0\le j<n`$. The unknown factors $z_k^t$ only change the linear combination of these columns.

Round each column entry to the nearest multiple of $1/Q$, with $Q=128$ for separate and 64 for correlated launches. Let $P$ be the orthogonal projection onto the rounded columns. The rounded complex exponential differs by at most $1/Q$ in modulus. Thus in root mean square the discarded part plus rounding cost at most
$$
 E=\sqrt B+Q^{-1}\sum_{\rm kept}|b_k|.
$$
Orthogonal projection gives the best fit in that subspace. Pythagoras therefore gives $`\|P f\|^2/n\ge L-E^2`$. The [Lean projection lemma](Window.lean) checks this last deterministic implication.

**Timing errors.** For offset $r>0$ apply the same upper estimate to $g(t)=f(t+r)-f(t)$ and call the result $B_r$. A shift by $-r$ has the same uniform upper bound by translation. For an error of at most $J$ at each device, let $\tilde f_j$ be the average of the actual means at the $`j`$th group. The square of the mean change at any group is at most the sum of squared changes over all allowed offsets. Consequently

```math
 \frac{\|P\tilde f\|^2}{n}\ \ge\
 \left[\sqrt{L-E^2}-\sqrt{2\sum_{r=1}^J B_r}\right]_+^2 .
```

This uses contraction of projection and the reverse triangle inequality. Only cases with $L>E^2$ are used. At $J=3$ the current bound becomes zero. That failure of the estimate is retained.

The [integer checks](reader.txt) give lower bounds $\gamma$ on this last quantity, in table order, of $0.005349290$, $0.027440410$, $0.011224472$, and $0.002230983$. They use [R477 integer intervals](../Draft-R477/short.py) with $2^{-512}$ grid spacing. The logarithmic cosine recurrence bounds the geometric averages. All column roundings are verified by comparing both endpoints. No time grid search or sample average certifies $\gamma$.

## 3. Turning the energy into an error bound

For a unit vector $u$, the centred projection $\langle u,y-\mathbb E y\rangle$ has moment generating function at most $\exp(s^2/2)$ at argument $s$. Each raw sign has range two. Under exponential tilting its variance is still at most one, so the log moment generating function of the centred sign starts at zero with slope zero and second derivative at most one. Add the bounds for the independent summands with weights $u_j/\sqrt m$. The same reasoning gives $`\exp(\|u\|^2/2)`$ for argument one and an arbitrary $u$.

Under the negative source use an independent standard Gaussian $G$ on the $d$-dimensional range of $P$. For $`0<s<1/2`$,

```math
 \mathbb E e^{s\|Py\|^2}
 =\mathbb E_{G,y}\exp(\sqrt{2s}\langle G,y\rangle)
 \le\mathbb E_G e^{s\|G\|^2}=(1-2s)^{-d/2}.
```

Markov's inequality at $2s=1-d/H$ gives
$$
 P_-(\text{error})\le e^{-(H-d)/2}(H/d)^{d/2}.
$$
This Gaussian integral method is related to [Hsu, Kakade and Zhang](https://arxiv.org/abs/1110.2842). The Gaussian is a proof device only.

Under the positive source, take the unit direction of $P\mathbb E y$. Its mean along the observation is at least $\sqrt{nm\gamma}$. A miss requires a downward deviation of at least $\sqrt{nm\gamma}-\sqrt H>0$. The centred bound gives
$$
 P_+(\text{error})\le\exp\left[-(\sqrt{nm\gamma}-\sqrt H)^2/2\right].
$$
For the four settings the negative-source bounds are below 0.000739. Every positive-source exponent exceeds seven. The script proves the required exponential comparisons by partial sums with positive terms. [Window.lean](Window.lean) checks the scalar margins and counts. The spectral and probability arguments are written proofs.

## 4. Exact decisions from the counts

Use the integer columns after multiplying by $Q$ to form $A$. The test compares $Y^\mathsf T A(A^\mathsf T A)^{-1}A^\mathsf T Y$ with $mH$. The function **decide** in [reader.py](reader.py) takes the $n$ signed group sums, their common group size and the launch flag. It checks ranks by the positive pivots of the Gram matrix and compares the Schur complement using rational elimination. Neither the time nor the source is an argument. Both signs of the decision are exercised. [Independent numerical checks](physical.txt) compare the motion matrices, translated phase vectors and a floating-point orthogonal projection.

The counts are sufficient resources under the stated model. They are not proposed as optimal or as device-independent thresholds. Timing labels, controlled preparation, one common static source and a final classical calculation remain physical costs.
