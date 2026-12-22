[All studies](../../ORDER.md) · [Original source](../../collection/Locality/Kinetics.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One unseen spin can change whether the proposed motion is possible

[Earlier dynamics](../Collective/Negentropy.md) · [Manuscript audit](../Collective/Sources.md) · [Calculation](../../collection/Locality/kinetics.py) · [Output](../../collection/Locality/kinetics.txt)

The October 2025 proposal had a restoring force and a noise amplitude. What microscopic process could produce them? With one binary site changing at a time, drift and equilibrium together can fix the rates completely. They can also contradict each other. Here a correction to the equilibrium weight so small it disappears from the limiting free energy changes the verdict. **One extra binary degree of freedom produces just this correction.**

This is an inverse calculation for a specified family of models. The number of sites, temperature units, collective coupling and continuous clock are inputs. A single-site move need not be spatially local.

## 1. A stationarity test independent of the mechanism

Let $x_k=2k/N-1$ be the mean sign of $N$ sites when $k$ are positive. Write $h=2/N$, $f(x)=\tanh(Ax)$, $b(x)=f(x)-x$ and $D(x)=1-f(x)^2$, with $A>0$. The draft's potential $U_A$ gives $b=-U_A'$. Interpret $b$ as conditional mean velocity and $D/N$ as the proposed conditional variance per unit time.

Suppose the count distribution is stationary with strictly positive weights $\pi_k$. For every cut after $j$ it must satisfy

$$
C_j=\sum_{k=0}^j \pi_k b(x_k)\ge0,\qquad C_N=0.
$$

Indeed, for $g(x)=\min(x,x_j)$,

```math
g(y)-g(x)\le {\bf1}_{x\le x_j}(y-x).
```

Average over a stationary pair of readings. The left side has expectation zero. Divide by the elapsed time and pass to the limit when the conditional velocities exist. The full sum vanishes by stationarity of the mean. The same proof applies to finite-lag mean increments, without the limit. **Memory, nonreversibility and multiple simultaneous flips cannot rescue a negative cut.** This statement uses stationarity of the observed marginals and the specified conditional means. It does not require a Markov model for the observer.

Conversely choose a continuous-time Markov process on counts, permitting only nearest neighbours. Write $u_k,d_k$ for the total rates to move up and down. At equilibrium the net flux across every cut is zero. Thus $\pi_k u_k=\pi_{k+1}d_{k+1}$. Sum the drift $h(u_k-d_k)$ from the left to get the unique answer

$$
u_k=C_k/(h\pi_k),\qquad d_k=C_{k-1}/(h\pi_k),\qquad C_{-1}=0.
$$

These are valid precisely under the displayed cut conditions. Strict positivity on every interior edge gives irreducibility. Choosing the changed site uniformly among spins of the required sign lifts the chain to individual spins. With dimensionless energy $E_k=-\log(\pi_k/\binom Nk)$ the ratio of per-site forward and reverse rates is $e^{E_k-E_{k+1}}$ on positive edges. This gives microscopic detailed balance. Uniqueness of the lift requires exchangeability and single flips.

## 2. The natural equilibrium can fail

Try the quadratic interaction energy $-A(\sum_i s_i)^2/(2N)$ with inverse temperature absorbed into $A$. This is an additional choice, independent of interpreting $U_A$ as a drift potential. The count law is

$$
\pi_k=Z^{-1}\binom Nk e^{ANx_k^2/2}.
$$

Its leading negative log weight per site is $F_A=J(x)-Ax^2/2$ up to a constant, as in the [previous comparison](../Collective/Negentropy.md#how-the-two-potentials-fit). By oddness of $b$ and evenness of $\pi$, the total drift is zero. On the negative half the drift starts positive and can change sign only once, to negative, by convexity of $\tanh(Ax)$ there. The cuts on the other half mirror these. So the final negative-half sum $C=\sum_{x_k<0}\pi_k b(x_k)$ decides feasibility.

| Coupling $A$ | Sites | $C$ rounded | Stationary drift possible |
|---:|---:|---:|---|
| 1.05 | 450 | 0.000900321 | Yes |
| 1.05 | 1502 | 0.000000236 | Yes |
| 1.05 | 1504 | −0.000000058 | No |
| 1.1025 | 276 | 0.000001474 | Yes |
| 1.1025 | 278 | −0.000005681 | No |
| 1.1025 | 450 | −0.000269012 | No |

The [bounds](../../collection/Locality/kinetics.txt) enclose these sums in intervals of width $10^{-12}$ using rational Taylor bounds for $\exp(A/(2N))$ and integer arithmetic rounded outwards. These are selected sizes. No monotonicity in $N$ is assumed. A positive constant change of time units preserves every sign.

## 3. The exact correction and its physical interpretation

Take the single-site redraw from the earlier chapter,

```math
u_k^*=\tfrac N4(1-x_k)(1+f(x_k)),\qquad
d_k^*=\tfrac N4(1+x_k)(1-f(x_k)).
```

This gives $`h(u_k^*-d_k^*)=b(x_k)`$ at every size. The ratio $`u_k^*/d_{k+1}^*`$ is precisely the ratio of adjacent weights in

```math
\pi_k^* \propto \binom Nk e^{ANx_k^2/2}\cosh(Ax_k).
```

Here is a realization. Give the $N$ visible spins one hidden reserve spin $r=\pm1$ in the same interaction, with total dimensionless energy

$$
E(S,r)=-\frac{A}{2N}(S+r)^2,\qquad S=\sum_{i=1}^N s_i .
$$

Summing over $r$ contributes $2e^{A/(2N)}\cosh(Ax_k)$ to the visible weight. Conversely the conditional mean of $r$ given $S$ is $f(x_k)$. At the events of an independent Poisson process of rate $N$ perform three operations.

1. Refresh the reserve from its conditional equilibrium given the visible spins.
2. Swap the reserve with one uniformly chosen visible spin.
3. Refresh the reserve again conditional on the new visible state.

The refresh is reversible by conditional sampling. The swap preserves $S+r$, is its own inverse for a chosen site and therefore preserves energy. In equilibrium the reversed sequence has exactly the same three kernels in the same order. The composite event satisfies detailed balance. The first refresh makes the visible transition independent of the incoming reserve. Multiplying the selection and refresh probabilities by $N$ gives the displayed rates exactly, even from an arbitrary initial reserve state. The construction assumes a conditional bath and composite events. It provides one realization of the marginal correction. It cannot identify a hidden spin uniquely.

The count process has only nearest-neighbour jumps. At fixed $b$ and $`\pi^*`$ the cut theorem makes its rates unique. If the original $\pi$ matters more than the original clock, multiply **both** outgoing rates by $\cosh(Ax_k)$. The corrected chain then has stationary law $\pi$ because every equilibrium edge flux is preserved up to a common normalization. The visited sequence of distinct states has identical transition probabilities. The holding times and the conditional velocities change. A record of visited states without dwell times can miss the difference entirely.

## 4. Why the small correction matters even at large size

For fixed $A>1$ let $m>0$ solve $m=\tanh(Am)$. Then for the uncorrected quadratic weight

$$
\lim_{N\to\infty} N C=-\tfrac12 A m(1-m^2)<0 .
$$

Here is a proof. Let $j$ be the last negative index and $w(x)=1/\cosh(Ax)$. The weights $`\pi^*`$ and $\pi$ both concentrate equally at $\pm m$. Indeed, for $p=k/N$ the binomial mass at $k$ with parameter $p$ lies between $1/(N+1)$ and one because $k$ is a mode. This bounds the binomial coefficient by its exponential entropy approximation within a factor $N+1$. The resulting rate function $F_A$ has exactly the two minima since $`F_A'(x)=\mathrm{atanh}\,x-Ax`$. The extra bounded $\cosh$ factor does not change exponential concentration away from the minima.

Set $`H_k=h\pi_k^*u_k^*=\pi_k^*(1-x_k)(1+f(x_k))/2`$. By the cut formula $`\pi_k^*b(x_k)=H_k-H_{k-1}`$. Since $`\pi=\pi^* w/\mathbb E_{\pi^*}w`$, telescoping gives

```math
C\,\mathbb E_{\pi^*}w=w(x_j)H_j+
\sum_{k<j}H_k[w(x_k)-w(x_{k+1})].
```

The first term is exponentially small. The bracket times $N$ tends uniformly to $-2w'(x_k)$ by smoothness. Half the mass is near $-m$, where $`H_k/\pi_k^*`$ tends to $(1-m^2)/2$ and $`w'(-m)=Am\,w(-m)`$. Dividing by the limiting mean $w(-m)$ gives the claimed limit. For every fixed supercritical coupling the uncorrected equilibrium therefore eventually fails. The proof makes no claim about a joint limit with $A$ approaching one.

## 5. The noise supplies a separate veto

Let $v$ denote $N$ times the infinitesimal conditional variance rate. For single flips $b=h(u-d)$ and $v=Nh^2(u+d)$, so

$$
u=\tfrac N8(v+2b),\qquad d=\tfrac N8(v-2b).
$$

These are valid precisely when $v\ge2|b|$ and outward rates vanish at the endpoints. More generally any change on the grid satisfies $(\Delta x)^2\ge h|\Delta x|$. Averaging and passing to the limit again gives $v\ge2|b|$, since the squared mean increment is second order in time. At $x=1$ the proposed $v=D$ gives

$$
D(1)-2|b(1)|=-(1-\tanh A)^2<0 .
$$

This rules out the exact proposed pair of infinitesimal moments for any process on this grid with finite conditional velocities, even with hidden states. At 450 sites the test fails at twelve grid states for $A=1.05$ and ten for $1.1025$. With the reserve spin the corrected noise is $v=2(1-xf(x))$. It gives two at zero, where the old $D$ gave one. A global change of clock multiplies both drift and variance rate by the same factor.

A genuinely continuous coordinate can use the old pair with an added boundary law. In the reflected Itô model on $[-1,1]$ with interior drift $b$ and variance rate $D/N$, zero probability flux means $b\rho=(D\rho)'/(2N)$. Hence

$$
\rho(x)\propto D(x)^{-1}e^{-N V(x)},\qquad
V'(x)=\frac{2(x-f(x))}{D(x)} .
$$

The finite-coupling coefficients are smooth and $D$ is bounded away from zero on the interval. This density normalizes and satisfies the stationary equation with reflecting boundaries. The stationary exponential involves a noise-weighted integral of the drift. The derivative of $U_A$ alone cannot supply it. A continuous approximation in the interior remains possible even if the exact finite-grid interpretation fails.

## What to measure

Retain the clock readings as well as the signed counts. Estimate equilibrium occupancy, directional drift and short-time variance separately. A negative empirical cut beyond the uncertainty budget would first call stationarity, conditional calibration or the proposed drift into question. The sign is a consistency test with no assumption about the unobserved mechanism. Agreement still leaves multiple microscopic realizations. There are no laboratory observations in this calculation.
