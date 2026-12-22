[All studies](../../ORDER.md) · [Original source](../../collection/Internal-Paths/Power.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How many copies make a sign readable?

[Equilibrium apparatus](Equilibrium.md) · [Why the relative sign matters](Gauge.md) · [Calculation](../../collection/Internal-Paths/power.py) · [Numerical transcript](../../collection/Internal-Paths/power.txt)

**Seven steps can cost 33 trials or more than $10^{27}$ trials.** The answer depends on temperature even though the exact calibrated mean is identical at both temperatures. This is a cost of one reader. The calculation applies to its three recorded outcomes, with no restriction on how to process them.

## 1. Two possibilities and one decision

Compare a scalar route of sign $+1$ or $-1$ with an identity route. Each sign can occur on one edge with idle padding elsewhere. Viewed in isolation the actions have identical channels, so any decision from those channels alone has equal-prior error $1/2$. Here the relative sign is physically present on two coherent paths. Assume the lamp orientation is known.

Take $M$ independent, identically prepared copies at the chosen program, including every failed or off-terminal reading. Repeated measurements on one copy can remain correlated. Use the unloaded clock with $L$ edges, $N=L+1$ positions and $D=2N$ workspace modes per data dimension. Let $A$ and $B$ be its free and pinned energies and set

```math
a=(e^{-\beta A})_{LL},\qquad b=(e^{-\beta B})_{LL},\qquad
Z=\mathrm{tr}\,e^{-\beta A}+(D-1)\mathrm{tr}\,e^{-\beta B}.
```

In the two live terminal arms the density block is $[bI+(a-b)|\pm\rangle\langle\pm|]/Z$, where $|\pm\rangle$ is the balanced superposition with the given sign. The three probabilities follow directly.

| Input | Lamp $+$ | Lamp $-$ | No sign |
|---|---:|---:|---:|
| $+$ | $p=a/Z$ | $q=b/Z$ | $1-p-q$ |
| $-$ | $q$ | $p$ | $1-p-q$ |

The live probability $s=p+q$ is smaller than the entire terminal probability $[a+(D-1)b]/Z$. The signed contrast is $c=p-q>0$ for finite $\beta>0$.

**The best equal-prior rule is majority among the signs, breaking ties by a fair coin.** The likelihood ratio is $(p/q)^{n_+-n_-}$. Only the direction of $p>q$ is needed. With $K\sim\mathrm{Bin}(M,s)$ and $J\mid K\sim\mathrm{Bin}(K,p/s)$ the exact error is

```math
e_M=\Pr(2J<K)+\tfrac12\Pr(2J=K).
```

It cannot increase with $M$ because the last trial can be ignored. For very large counts the affinity $F=1-s+2\sqrt{pq}=1-(\sqrt p-\sqrt q)^2$ gives

$$
\frac{1-\sqrt{1-F^{2M}}}{2}\ \le\ e_M\ \le\ \frac{F^M}{2}.
$$

Twice the error is the sum of the pointwise minima of the two product laws. Bounding each minimum by the geometric mean gives the upper bound. For the lower bound write the difference of the laws as the product of the sum and difference of their square roots and apply Cauchy–Schwarz to total variation. The affinity multiplies for independent copies.

## 2. Cooling with the clock

Let $M_\delta$ be the least copy count at error at most $\delta\in(0,1/2)$. In the [cooling window](Equilibrium.md) with fixed $x$,

$$
\beta=\frac{(2N+1)^2}{\pi^2}[\log(4N)+x],\qquad
Np\to\kappa=\frac1{1+e^{-x}/2},\qquad Nq\to0.
$$

When $M/N\to t$ the chance of any wrong sign is at most $Mq\to0$, while the chance of no sign is $(1-s)^M\to e^{-\kappa t}$. Consequently $e_M\to e^{-\kappa t}/2$. Bracketing the threshold by two fixed values of $t$ gives

$$
\boxed{\displaystyle\lim_{N\to\infty}\frac{M_\delta}{N}
=(1+e^{-x}/2)\log\frac1{2\delta}.}
$$

At $x=0$ and $\delta=0.05$ the limit is **3.45388 copies per position**. These are finite results for that same schedule, rounded for display.

| Edges | Inverse temperature | Minimum copies | Error one copy earlier | Error at minimum |
|---:|---:|---:|---:|---:|
| 3 | 22.755 | 19 | 5.314% | 4.803% |
| 7 | 101.483 | 33 | 5.027% | 4.719% |
| 15 | 458.886 | 60 | 5.090% | 4.909% |
| 31 | 2077.067 | 115 | 5.062% | 4.965% |

[The check](../../collection/Internal-Paths/power.py) computes the binomial sum from the path spectra. It independently certifies the thresholds in the table by exponentiating the shifted clock matrices and evolving the full sign-sum distribution with 192-bit Arb interval arithmetic. For $L=1,3,7$ it also checks both signs against the full complex Hamiltonian. The longer examples in [the transcript](../../collection/Internal-Paths/power.txt) use floating point.

## 3. Holding temperature fixed

The answer changes dramatically for fixed $\beta>0$. Write $d=2N-1$. Then

$$
a-b=e^{-2\beta}\frac{\beta^d}{d!}\left[1+O_\beta(N^{-1})\right].
$$

**Proof.** Shift the free matrix to $C=2I-A$. It counts walks on a path with one self-loop at each end. The pinned counterpart deletes the loop at the root. Their power difference counts walks returning to the terminal that use the root loop at least once. Exactly one has length $d$, the shortest possible.

Lift these walks to unit steps on the integers starting at zero. Read positions by repeating the list $0,1,\ldots,N-1,N-1,\ldots,1,0$ periodically, with position zero at the terminal. Each step on the path has exactly one lift given its starting lift. A counted walk crosses a root loop, so it reaches $N$ or $-N$. Its final integer is congruent to $0$ or $-1$ modulo $2N$. If the end is $0$ or $-1$, reflect the tail after the first hit of $`\{N,-N\}`$. Its new endpoint has magnitude at least $d$. All other endpoints already do. This map has multiplicity at most two since the first hit identifies the possible reflection.

For each positive endpoint $y\ge d$ the total exponential-series weight on the integer line is

```math
\sum_{j\ge0}\frac{\beta^{y+2j}}{j!(y+j)!}
\le \frac{\beta^y}{y!}\exp\!\left(\frac{\beta^2}{y+1}\right).
```

For lengths above $d$ omit $j=0$ at $y=d$. The remaining sum over $y\ge d$ is $`O_\beta(\beta^d/(d!\,d))`$ by the displayed bound and a geometric tail. The two signs of the endpoint and the reflection multiplicity only contribute constant factors. Restoring the common shift proves the formula.

At fixed $\beta$, $a,b$ stay bounded above and away from zero and $Z=\Theta_\beta(N^2)$ because both spectra lie in $[0,4]$. In particular $c/s\to0$. The affinity bounds already give the order of the cost. More precisely, writing $\Phi$ for the standard normal distribution function,

```math
M_\delta\sim [\Phi^{-1}(1-\delta)]^2\frac{s}{c^2}
=\Theta_{\beta,\delta}\!\left(N^2\left[\frac{(2N-1)!}{\beta^{2N-1}}\right]^2\right).
```

To see the leading factor, take $`M\sim t\,s/c^2`$ for fixed $t>0$. The signed sum has mean $Mc$ under $+$ and variance $M(s-c^2)\to\infty$. The centered summands are bounded by two, so the triangular-array central limit theorem applies. Its standardized decision threshold tends to $-\sqrt t$ and the tie probability vanishes by continuity of the limit. Monotonicity again brackets the least count.

For seven edges at $\beta=1$ the affinity bounds put the 5% threshold between $10^{27.62}$ and $10^{28.07}$ copies. The exact sign survives. At this temperature an observer using these lamps would have little practical chance of reading it. Other clocks, direct access to the Hamiltonian, more general measurements and the cost of preparing each fresh copy are outside this comparison.
