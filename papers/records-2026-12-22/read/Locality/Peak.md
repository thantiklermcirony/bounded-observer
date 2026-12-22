[All studies](../../ORDER.md) · [Original source](../../collection/Locality/Peak.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When does the present tell us the most about the next record?

**The Bounded Observer · Daniel John Murray’s research programme · 22 December 2026**  
[Chapter guide](README.md) · [Explore the model](../../collection/Locality/index.html) · [Two clocks](Rates.md) · [Finite certificate](../../collection/Locality/peak450.py) · [Scaling calculation](../../collection/Locality/peak.py)

The October 2025 calculation on pages 50–51 used $N=450$ binary sites and $A=1.05$. The original switching-time estimate failed [direct substitution](../Collective/Negentropy.md#5-repair-the-old-barrier-before-interpreting-the-times). A different question about the reconstructed update has a precise answer. **Which coupling makes one whole record most informative about the next?**

For the stationary independent-redraw model, the unique optimum at 450 sites is in

```math
\boxed{1.043122862<A_{450}<1.043122864 .}
```

The gain there is 2.423394684 bits per pair. At the old 1.05 it is 2.410142513 bits. A further five per cent increase in the coupling more than doubles the order of the snapshot while cutting predictive information to 1.902881017 bits.

This is a retrospective calculation. The earlier manuscript supplied the numerical example and two moment functions. We supplied independent simultaneous redraws, stationary sampling and mutual information as the objective. None of these choices implies that any physical or biological system operates at the optimum.

## 1. What the observer needs to retain

Take $N$ signs $S$ of mean $X$. Draw each of the next $N$ signs $T$ independently with conditional mean $f(X)=\tanh(AX)$. Let $Y$ be the new mean. The [stationary law at update times](Rates.md) is
$$
\pi(x)=b(x)e^{V(x)}/Z,\quad b(x)=2^{-N}\binom N{N(1+x)/2},\quad V(x)=N\log\cosh(Ax),\quad Z=E_b e^V .
$$
All microstates with the same count have equal probability. This holds at stationarity and for the next state given the preceding one. Thus $I(S;T)=I(X;Y)$ exactly. The entire predictive content fits into the count, even when the underlying configurations are much larger. The update is first-order Markov, so this also equals the information shared by the entire past and future on opposite sides of that step.

There is a converse. At $A>0$ each different count gives a different probability for even the first new sign. A deterministic statistic of the current state that loses no predictive information must distinguish all $N+1$ counts. For if two were combined, the conditional next-sign law would still depend on which count occurred. This is an exact worst-case state count. At $N=450$, nine fixed-width bits suffice and eight cannot achieve lossless prediction for every configuration. The [equilibrium separator](Thermal.md#3-local-equilibrium-with-the-smallest-possible-separator) encounters the same count through matrix rank.

### The exact information budget

Let $D_N=D(\pi\Vert b)$ and $h_N=H(T\mid S)$ in nats. Uniformity within counts gives $H(T)=N\log 2-D_N$. Independence given the source gives $h_N=N[\log 2-E_\pi J(f(X))]$, with the [same binary entropy deficit](../Collective/Negentropy.md) $J$. Hence
$$
\boxed{N\log 2=D_N+I_N+h_N},\qquad I_N=I(S;T).
$$

| $A$, 450 sites | Snapshot order in bits | Information shared with next record | New uncertainty in next record |
|---|---:|---:|---:|
| 1.05 | 36.20516 | 2.41014 | 411.38470 |
| 1.1025 | 82.24452 | 1.90288 | 365.85260 |

In the first row only 5.36294 new bits per step are required on average to describe the *next count* given the present count, as a conditional Shannon entropy. For 100 steps a deterministic classical generator whose initial hidden random seed must supply the entire joint law needs seed entropy at least 41,138.47 bits given the initial signs, or 536.29 bits for the count process alone, rounded. The chain rule proves this by summing conditional entropies. It does not apply to a system receiving fresh randomness. The figures are not a heat cost.

Combining this budget with the [tick-rate theorem](Rates.md#4-a-limit-connecting-the-two-manuscripts) bounds the minimum ordinary order $C_N(r)$ at event fraction $r$. Since $I_N\le\log(N+1)$,

$$
r[N\log 2-h_N-\log(N+1)]-h(r)\ \le C_N(r)\le r[N\log 2-h_N]
$$

where $h(r)$ denotes binary entropy in nats. The observer needs to specify whether its clock is counting the attempts or the recorded events. All the peak results below concern **adjacent recorded redraws**.

## 2. The finite calculation and certification

Write $U=\partial_A V=Nx\tanh(Ax)$, $B=\partial_A U$, $L=\partial_A B$ and $G=2V-AU$. As $J(\tanh v)=v\tanh v-\log\cosh v$, the exact finite sum reduces to

```math
I_N=\log Z-E_\pi G,\qquad I_N'=A E_\pi B-\mathrm{Cov}_\pi(G,U).
```

This computes all $2^{2N}$ ordered microstate probabilities through just $N+1$ numbers. Differentiation of an expectation gives the mean derivative plus covariance with $U$. With $G'=U-AB$ this yields
$$
I_N''=E B+A E L + A\mathrm{Cov}(B,U)-\mathrm{Cov}(G',U)
-\mathrm{Cov}(G,B)-E[(G-EG)(U-EU)^2].
$$

**How to check the global maximum at 450.** [The interval program](../../collection/Locality/peak450.py) uses outward real ball arithmetic at 92-bit working precision, sums the two signs together and makes comparisons only if the balls separate. The decimal endpoints are input as rational numbers. [The log](../../collection/Locality/peak450.txt) reports the checks.

1. On $[1.040,1.046]$ a cover by 32 intervals gives $I_N''<0$. At the two endpoints of the boxed narrow bracket, $I_N'$ is positive and negative respectively. Thus exactly one maximum lies in the larger interval. Evaluating its midpoint approximation and enclosing the change using $I_N'$ on the narrow bracket gives a peak between 2.423394683 and 2.423394685 bits.
2. Both $\log Z$ and $E G$ increase with $A\ge0$. Indeed $G'\ge0$ since $\tanh v-v\mathrm{sech}^2v$ is nonnegative for $v\ge0$ by differentiation. Both $G$ and $U$ increase with $|x|$, so their covariance is nonnegative by averaging the product of their differences on independent copies. Consequently $\log Z(b)-E_a G(a)$ bounds $I_N$ throughout $[a,b]$. A total of 2,253 intervals discard the rest of $[0,5]$ by comparison to the actual midpoint value.
3. For $A\ge5$ the probability of not being at one of the two fully aligned counts is under 3%. This is checked at five and decreases thereafter since $U$ is largest at alignment. Splitting off this event bounds $I_N\le H(X)\le\log2+h(0.03)+0.03\log451<2\log2$.

[Independent evaluation](../../collection/Locality/peak.py) sums the full count-pair table at selected settings, checks numerical derivatives and finds the same neighbourhood in a grid search. The grid is a cross-check. The interval proof covers the continuous parameter.

## 3. How the best setting moves with size

Let $A_N$ maximize $I_N$ over $A\ge0$. For all sufficiently large $N$ this maximizer exists and is unique. Define

```math
Z_\lambda=\int_{\mathbb R} e^{\lambda u^2-u^4/6}\,du,\quad
M(\lambda)=\frac{\int u^2 e^{\lambda u^2-u^4/6}\,du}{Z_\lambda},
\quad V_\lambda=M'(\lambda).
```

Here $V_\lambda$ is a variance, distinct from the finite log weight $V(x)$. There is exactly one positive root $`\lambda_*`$ of $M=\lambda V_\lambda$. Then

```math
\boxed{A_N=1+\lambda_*N^{-1/2}+o(N^{-1/2})},\qquad
\lambda_*\simeq0.8849124045 .
```

$$
\max_A I_N(A)/\log 2=\tfrac14\log_2 N+0.18534436\ldots+o(1).
$$

The constants are numerical quadratures of the expressions below. The coefficient $1/4$ has precedent in [shared information in classical mean-field systems](https://arxiv.org/pdf/1409.5520#page=3). There the partition is spatial. Here adjacent records have the joint law of the two interacting blocks in [the thermal construction](Thermal.md). We derive the shift for this specific update and information measure. We make no priority claim.

| $N$ | Numerical maximum near the transition | $\sqrt N(A-1)$ | Predictive bits |
|---:|---:|---:|---:|
| 20 | 1.238618 | 1.067134 | 1.433864 |
| 100 | 1.095295 | 0.952949 | 1.920237 |
| 450 | 1.043123 | 0.914774 | 2.423395 |
| 1,000 | 1.028604 | 0.904540 | 2.699955 |
| 4,500 | 1.013326 | 0.893966 | 3.230167 |
| 18,000 | 1.006629 | 0.889396 | 3.724713 |

Only the 450 row has a global finite-size interval certificate. The limiting theorem does not assign a size at which its eventual uniqueness conclusion must start.

## 4. Proof of the peak law

### The critical window

Set $A=1+\lambda/\sqrt N$, $u=N^{1/4}x$. Use natural logs. The exponential rate of the unnormalized count weight is
$$
F_A(x)=\log\cosh(Ax)-J(x)
=\tfrac12(A^2-1)x^2-\tfrac1{12}(A^4+1)x^4+O(x^6).
$$
On bounded sets of $\lambda,u$, $NF_A\to\lambda u^2-u^4/6$ and $G\to u^4/6$. Stirling's formula gives
$$
b(x)=\sqrt{\frac{2}{\pi N(1-x^2)}}e^{-NJ(x)}(1+O(N^{-1}))
$$
uniformly on each compact subinterval of $(-1,1)$. The grid spacing in $u$ is $2N^{-3/4}$. Thus $N^{-1/4}Z$ tends to $Z_\lambda/\sqrt{2\pi}$ and
$$
I_N(1+\lambda/\sqrt N)-\tfrac14\log N\longrightarrow
\Phi(\lambda)=\log Z_\lambda-\tfrac12\log(2\pi)-\tfrac16 E_\lambda u^4 .
$$

Here and below the limit on compact $\lambda$ intervals includes two derivatives. To justify the Riemann sums, use $J(x)\ge x^2/2+x^4/12$ from its power series and $\log\cosh v\le v^2/2$. Thus $NF_A\le C u^2-u^4/12$. On $|x|\le1/2$ the Stirling prefactor is uniformly controlled. Outside, the bound $b(x)\le e^{-NJ(x)}$ suffices and the tails are exponentially small. The log weight's first two $\lambda$ derivatives are $\sqrt N x\tanh(Ax)$ and $x^2\mathrm{sech}^2(Ax)$. Both are polynomially bounded in $u$. The function $2\log\cosh v-v\tanh v$ and its first two derivatives vanish to orders four, three and two at zero. This gives polynomial bounds for $G$ and its first two $\lambda$ derivatives on the same domains. Taylor expansion with derivatives on bounded sets followed by the uniform tail estimate proves the asserted convergence. The normalizing limit is positive.

### A unique shifted maximum in that window

Integrate the derivative of $u e^{\lambda u^2-u^4/6}$ over the line. This gives
$$
E_\lambda u^4=\tfrac32+3\lambda M,\qquad
V_\lambda=\tfrac32+3\lambda M-M^2>0,\qquad
2\Phi'=M-\lambda V_\lambda .
$$
Write $g=2\Phi'$. It is positive for $\lambda\le0$. At a zero put $r=M/\lambda=V_\lambda$. Then $r=3/2+\lambda^2 r(3-r)$, forcing $`3/2<r<3`$. Differentiation gives
$$
g'=-\lambda V_\lambda'=-2M(3\lambda-M)<0
$$
at the zero. Every crossing must be downwards.

There must be a crossing. Otherwise $M/\lambda$ decreases strictly for all positive $\lambda$. It must eventually fall below three, because while $M/\lambda\ge3$ we have $M'\le3/2$. Thereafter $M/\lambda\le3-\delta$ for a fixed $\delta>0$, while $`V_\lambda<M/\lambda`$ and $V_\lambda=3/2+\lambda^2(M/\lambda)(3-M/\lambda)$. The latter two facts force $M/\lambda>3/2$ and also force the bounded $V_\lambda$ to diverge. This contradiction proves existence. Hence $\Phi$ has exactly one maximum and its second derivative there is negative.

### Excluding a maximum outside the window

The argument needs uniform estimates because the coupling also varies in the maximization. First take $0\le A\le8$ and $d=|A-1|\ge N^{-1/2}$. Let $m=m_A$ be the nonnegative maximizer in [the clock calculation](Rates.md#4-a-limit-connecting-the-two-manuscripts). We claim
$$
E_\pi (|X|-m)^2\le C/(Nd)
$$
with a size-independent constant in this range. Write $t=x^2$. The function $\log\cosh(A\sqrt t)$ is concave since $\tanh v/v$ decreases for positive $v$. The second derivative of $J(\sqrt t)$ is at least $1/6$ by its power series. For $A>1$ this gives $F_A(m)-F_A(x)\ge(t-m^2)^2/12$. Also $m^2$ is comparable to $d$ throughout the upper interval by $A=\mathrm{atanh}(m)/m$ and compactness, including the limit at one. For $A<1$, the derivative at zero in $t$ is $(A^2-1)/2\le-d/2$. In both cases the drop is at least $c d(|x|-m)^2$.

For the denominator use the grid within $w=1/\sqrt{Nd}$ of $m$. In a fixed compact interior region containing every such maximizer, the second derivative in $t$ is bounded. On that window $N[F_A(m)-F_A(x)]$ is bounded above by a constant times $N(dw^2+w^4)$, which is bounded. This uses the zero derivative at $m^2$ above the transition and the $O(d)$ derivative at zero below it. There are order $Nw$ contributing sites of prefactor comparable to $N^{-1/2}$. For the centered second moment in the numerator the Gaussian upper bound gives at most a constant times $N^{1/2}w^3 e^{N F_A(m)}$ by summing shells of width $w$. Beyond a slightly larger compact interior region the uniform concentration bound absorbs all polynomial factors, including at the endpoints, since $Nd\ge\sqrt N$ and $m_8<1$. Dividing proves the claim.

Record the sign of $X$ with at most one bit. The integer distance of the count from the centre, equivalently $\max(k,N-k)$, has variance at most $CN/d$. Adding independent uniform noise of width one turns its discrete entropy into differential entropy and increases variance by $1/12$. A Gaussian maximizes entropy at fixed variance by nonnegativity of relative entropy. Hence $H(X)\le\tfrac12\log(N/d)+C$. Conditional on the previous mean the count is binomial with probability bounded away from zero and one for $A\le8$. Its largest point probability is at most $C/\sqrt N$ uniformly by Stirling's formula at the mode. Its entropy is at least $\tfrac12\log N-C$. Consequently
$$
I_N-\tfrac14\log N\le C-\tfrac12\log(\sqrt N d).
$$
This goes to negative infinity along any bounded-coupling sequence leaving every critical window.

For $A\ge8$ the conditional binomial bound is no longer uniform. Instead, code the sign of $X$ and compare the next register to a product law at the signed maximum $\pm m$. For any reference distribution conditional on that sign, the mean conditional relative entropy to it exceeds or equals the residual mutual information. This follows by expanding the logarithms. Let $P_x$ denote the product output law at input $x$. We get
$$
I_N\le\log2+ E_\pi D(P_X\Vert P_{\mathrm{sign}(X)m})
$$
with either sign at zero. For $x\ge1/2$, $m>1/2$. The last divergence is bounded by $aN(x-m)^2$ with $a=A^2\mathrm{sech}^2(A/2)/2<1/4$, using Taylor's theorem on $\log\cosh$ between $Ax$ and $Am$. The negative side is the reflection.

To average this bound, compare $\pi$ with the input count law $q_m$ of independent signs of mean $m$. Their density ratio is proportional to

```math
\exp\{N[\log\cosh(Ax)-\log\cosh(Am)-Am(x-m)]\}.
```

The bracket is the difference from a convex function's tangent because $m=\tanh(Am)$. It is nonnegative everywhere, hence the normalizing multiplier is at most one. On $x\ge1/2$ the ratio is bounded by $e^{aN(x-m)^2}$. Under $q_m$, $\Pr(N(X-m)^2>t)\le2e^{-t/2}$. Indeed the log moment generating function of a centred sign has second derivative at most one, then independence and exponential Markov bounds give the inequality. Integrating this tail against the derivative of $t e^{t/4}$ gives a uniform bound on the required expectation. For $|x|<1/2$ compare to the all-plus weight to obtain mass at most $(4e^{-A/2})^N$. Even the crude divergence bound $NA^2/2$ there gives a uniformly bounded contribution. Thus $I_N=O(1)$ throughout $A\ge8$.

For each fixed size the information tends to $\log2$ as $A$ tends to infinity, since both records approach the same fair choice of an aligned sign. The value at one diverges with size, so a finite maximum exists for large $N$. The two outer bounds force all maximizers into a bounded window of $\lambda$. Compact convergence and the unique maximum of $\Phi$ force convergence of every maximizing sequence to $`\lambda_*`$. The two-derivative convergence makes the finite function strictly concave there for all sufficiently large sizes. This completes the proof.

## 5. What is being predicted?

In the weak regime the present changes the next sign only a little. In the very strong regime there are effectively only two typical records and their common sign carries one bit. Between them, several distinguishable degrees of alignment can persist. That is why the peak lies just above one for large populations under this objective.

The calculation predicts an optimum for one-step mutual information *if* the coupling can be varied in a system obeying the specified transition and its stationary sampling law. Nothing in this proof drives the system toward that optimum. A mechanism optimizing information per unit of physical time would have to include waiting times. The [all-pass clock](Rates.md) gives an explicit reason the answers could differ. Other reader objectives, including [distinguishing two histories from three readings](../Collective/Negentropy.md), have different optima. A near match to the historical number motivates a test. It cannot serve as independent confirmation of the historical model.
