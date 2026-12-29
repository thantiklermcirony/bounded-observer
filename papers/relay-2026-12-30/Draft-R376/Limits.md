# How many clocks must race?

**R376 · Companion to [the two-reading test](Same.md) · Written arguments for review**

The 50-stage example makes a large difference between one and two clocks. A different question concerns the smallest possible difference that survives unlimited precision. Here is a threshold for exact agreement near a reference clock. Its location depends on the number of internal clock states. At a fixed number of racers, adding enough states to the clock can make that experiment blind. For this calculation the response of the observed system is fixed.

## 1. A finite model with a sharp local threshold

The clock is a continuous-time Markov process with at most $K$ transient states and one absorbing event. It starts afresh each time. Its survival function is $S(t)=\alpha e^{Tt}\mathbf1$, where $\alpha$ is a probability row, $T$ the transient generator and all eigenvalues have strictly negative real part. Time is measured in units where the reference survival is $S_0(t)=e^{-t}$. Intervals and copies are independent of each other and of the experiment.

Run $m$ fresh clocks and wait until any one rings. The survival of that wait is $S^m$. Use two possible probes separately.

* A rotating sharp sign has correlation $\cos t$. For a race wait $W_m$, put $H_m=\mathbb E e^{iW_m}$. One race and two successive fresh races, with no intermediate read, give $`\mathrm{Re}\, H_m`$ and $\mathrm{Re}(H_m^2)$. Near the reference these determine $H_m$, since the reference imaginary part is positive.
* A relaxing sign has correlation $e^{-t}$, for example a stationary symmetric two-state chain flipping at rate $1/2$. Here $H_m=\mathbb E e^{-W_m}$ is measured directly.

**Claim.** Near any given $K$-state representation of the reference, exact equality of the indicated pair readings at all race sizes $1,\ldots,M$ implies $S=S_0$ if

| Fixed response | Sufficient sizes near the reference | Smallest state budget allowing local rivals at sizes $1,\ldots,M$ |
|---|---:|---:|
| $\cos t$ | $M\ge\lceil K/2\rceil$ | $2M+1$ |
| $e^{-t}$ | $M\ge K$ | $M+1$ |

The topology here is closeness of the clock parameters to a representation of the reference with stable transient generator. The result is uniform on compact sets of such representations for fixed $K$. Smaller representations can be padded by unused stable states. The lower bounds exhibit nearby alternatives at particular representations. A neighbourhood of one representation need not contain the alternatives of another.

**Physical meaning.** At the indicated rival budgets there are finite clocks with exactly the same observations for every sequence using these sizes, including adaptive sign histories, yet a different answer at size $M+1$. For both probes take the same initial stationary sign law. Each read resets its visible sign and the unobserved waits are independent. Sums of waits give products of the relevant transforms before taking the real part. Agreement of all the individual transforms is therefore sufficient. The theorem does not cover a protocol which measures losing times or keeps a partially run clock.

## 2. Why the upper bound works

Set $\zeta=i$ for the rotation or $\zeta=-1$ for relaxation. By integration of the survival,

```math
 H_m=1+\zeta\int_0^\infty e^{\zeta t}S(t)^m\,dt.
```

For $d=S-S_0$ the linear part of $H_m-H_m^0$ is $\zeta m\widehat d(s_m)$, where $s_m=m-1-\zeta$ and $`\widehat d(s)=\int_0^\infty e^{-st}d(t)\,dt`$. The remainder is bounded by $\binom m2\int_0^\infty |d|^2$ since both survivals are in $[0,1]$ and $|e^{\zeta t}|\le1$. The transform is rational,

$$
 \widehat d(s)=\alpha(sI-T)^{-1}\mathbf1-\frac1{s+1}
             =\frac{P(s)}{(s+1)\det(sI-T)},\qquad \deg P\le K-1 .
$$

The leading term cancels because $d(0)=0$. Use the Euclidean norm of the finite coefficient vector of $P$ for this estimate. Any equivalent norm gives the same conclusion. It is a calculation in parameter space, with no spatial metric postulated.

For clarity, $`\int |d|^2\le C\|P\|^2`$ locally. Extend $d$ by zero to negative times and apply Fourier Plancherel. On a compact stable neighbourhood, the denominator on $s=iy$ is bounded below by $c(1+|y|)^{K+1}$ by compactness on bounded sets and its monic leading term at infinity. The numerator is at most $`C'\|P\|(1+|y|)^{K-1}`$. The square of the ratio is integrable uniformly. This argument also covers repeated poles.

The rotating measurements yield $2M$ distinct interpolation nodes including conjugates, since $P$ is real. The decay measurements yield $M$ distinct real nodes. With at least $K$ nodes the evaluation map on the coefficients is injective by the polynomial root bound. Its inverse on its image is bounded. The denominators at the nodes are uniformly bounded above in the same neighbourhood. Consequently

```math
 \|P\|\le C_1\max_{m\le M}|H_m-H_m^0|+C_2\|P\|^2 .
```

At a reference representation $P=0$. Shrink the neighbourhood so the quadratic term can be absorbed. Exact equality now implies $P=0$, and uniqueness of the Laplace transform gives the reference survival. This is also a local stability estimate. It offers no universal numerical radius or uniform accuracy as clock complexity increases.

## 3. Why one more state can defeat the test

For $K\ge2$, let $N=K-1$. Start by choosing one of the following paths.

* With weight $2^{-k}$, wait $k$ exponential stages of rate two and ring, $1\le k\le N$.
* With weight $2^{-N}$, wait $N$ such stages followed by one exponential tail of rate one and ring.

These probabilities sum to one. The Laplace transform of the wait is $\sum_{k=1}^N (s+2)^{-k}+(s+2)^{-N}/(s+1)=1/(s+1)$. A serial chain with $N$ stages and one tail realizes these choices by conditional stopping at each stage. The weights can vary freely within the positive simplex by changing the stopping probabilities. The tail rate is an additional free positive parameter.

At this interior reference draw $N-1$ directions shifting weight from length $n$ to $n+1$, $`1\le n<N`$, one shifting weight from length $N$ to its tail option, and one changing the tail rate. The corresponding derivatives of the **survival transform** are

$$
 \frac{2^n}{(s+2)^{n+1}},\quad
 \frac{2^N}{(s+2)^N(s+1)},\quad
 -\frac{1}{(s+2)^N(s+1)^2} .
$$

For the last expression the baseline tail weight is included. With common denominator $(s+2)^N(s+1)^2$, the numerators form a basis of polynomials of degree at most $K-1$. The first $N-1$ span multiples of $(s+1)^2$ of the allowed degree. The last two supply the linear and constant terms. Thus the differential of the measured transforms is full row rank when the number of real conditions is $K-1$, by interpolation. These transforms are smooth in the parameters on the stable neighbourhood by exponential decay or finite matrix inversion.

For $K=2M+1$ with rotation, or $K=M+1$ with decay, the implicit function theorem gives a one-dimensional local family preserving **exactly** the first $M$ transforms. A nonzero tangent has numerator with precisely those $K-1$ roots. It cannot also vanish at the next node. The transform at $M+1$ therefore changes along the family. In the rotating case either the real part changes to first order or the real part of its square does, because the reference imaginary part is nonzero. All weights and rates remain positive after sufficiently small moves. Padding gives alternatives for larger budgets.

[threshold.py](threshold.py) checks the exact Jacobian ranks with rational arithmetic for both models through $K=22$ ([output](threshold.txt)). An independent, slightly larger construction holds the tail rate and weight fixed and uses only adjacent shifts. For $N=2M+2$ their columns reduce after row rescaling to powers of $2/(m+1-i)$, with all conjugate nodes distinct. [stages.py](stages.py) checks the tangent and next-size derivative for ten choices up to $M=16$ ([output](stages.txt)). Derivatives can be extremely small. The existence proof supplies no promise that a laboratory can resolve them.

## 4. One global bound and one unrestricted limit

For the decay probe and clocks with **real** poles the $M=K$ upper bound is global. The difference $S-e^{-t}$ is an exponential polynomial of total multiplicity at most $K+1$. Unless zero it has at most $K$ distinct zeros, including zero. To see the bound, divide by the exponential of one exponent and differentiate. This removes one unit of multiplicity and Rolle's theorem gives the induction. Exponential polynomials with repeated real exponents are covered because the coefficient polynomials drop in degree. The sign changes at positive times therefore number at most $K-1$.

For a continuous strictly decreasing survival write $Q=S^{-1}$ on $(0,1)$. A nontrivial finite absorption clock above has these properties by analyticity, monotonicity and eventual absorption. Then $H_m=m\int_0^1u^{m-1} e^{-Q(u)}du$. The difference $e^{-Q(u)}-u$ has at most $K-1$ sign changes by the crossing correspondence. Multiply it by a polynomial with simple roots at exactly those changes. Unless the difference is zero the product has one sign and nonzero integral, contrary to equality of the first $K$ moments.

Without any state bound, **all** race sizes identify a continuously decreasing survival for these fixed responses. For the rotation one can use just the real moments to recover $\cos(Q(u))$ by polynomial density and continuity. Starting at $Q(1)=0$, extend equality of the inverse survivals by strict monotonicity and local right injectivity of cosine at every finite time. This unwraps the repeated values without assigning extra cycles. Decay is strictly monotone already. The preceding lower construction explains why replacing all sizes by a fixed finite cutoff can fail, even if arbitrarily many records from those sizes are available.

## 5. What if both response and clock are unknown?

Suppose two fits have strictly decreasing continuous survivals from 1 to 0 on the half-line and nonconstant real analytic bounded responses $f,g$. Require the same summed-time response to independent consecutive gaps with no intervening reading. All one-race means determine the continuous function $f(S^{-1}(u))$ for $`0<u<1`$ by moment uniqueness. All means from two fresh races of independently chosen sizes $m,n$ likewise determine $f(S^{-1}(u)+S^{-1}(v))$ on the open square by polynomial density. The functions need not extend continuously at $u=0$.

For the other survival $T$ put $h=T^{-1}\circ S$. Equality implies
$$
 f(t)=g(h(t)),\qquad g(h(t+s))=g(h(t)+h(s)).
$$
The first nonzero Taylor term after the constant makes $g$ strictly monotone just to the right of zero. Thus $h$ is locally additive and continuous, giving $h(t)=ct$ there for some $c>0$. Analyticity extends $f(t)=g(ct)$ to the half-line. At any putative finite endpoint of the interval of equality $h(t)=ct$, local right injectivity of $g$ and increasing continuity extend the equality farther. Hence $T(ct)=S(t)$ everywhere. A common rescaling always survives. This is exact identifiability in the limit of unbounded controls, with no finite sample guarantee.

The result concerns a particular set of operations. A different observer with access to counts, ties, losing clocks or other calibrated modes can ask different questions. See [discrete clocks](Ticks.md) for an example.
