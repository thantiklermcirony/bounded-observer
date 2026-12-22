[All studies](../../ORDER.md) · [Original source](../../collection/Selection-Clock/Coarse.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One bit prefers alignment. Three states bring back the transition.

[Stationary redraw model](../Locality/Peak.md) · [Interval calculation](../../collection/Selection-Clock/coarse.py) · [Results](../../collection/Selection-Clock/coarse.txt)

The 2025 example led to a sharp maximum in the information shared by consecutive records. That calculation allows a reader to retain the whole count. What happens when a physical memory has room for only a few labels?

**With one binary memory cell, the best possible information approaches one bit as coupling grows without bound. With any fixed number of labels from three upwards, the best coupling for large populations lies within a constant times $N^{-1/2}$ of the transition at one.** This result concerns information per recorded step. Neither the sign nor the precise coefficient of the shift from one has been established for the restricted optimum.

## 1. The observer's task

Write $X$ and $Y$ for the current and next mean of $N$ signs. Each new sign is independently redrawn with mean $\tanh(AX)$ conditional on $X$, $A\ge0$. At stationarity the joint count law is proportional to

$$
b(x)b(y)e^{NAxy},\qquad b(x)=2^{-N}\binom{N}{N(1+x)/2}.
$$

Write $\pi$ for its marginal. The displayed symmetry gives the same conditional binomial law looking backwards from $Y$ to $X$. We rely on this property below.

Take a memory $M$ with $K$ possible labels, created from $X$ without changing the transition. The reader can use private randomness independent of the next draw. Its best predictive information is

$$
B_{N,K}(A)=\max_{M\leftarrow X} I(M;Y)
$$

in bits. Even a reader with access to the whole past has just such a conditional assignment given the current count, by the Markov property. Every randomized assignment is a mixture of deterministic ones using a seed independent of the pair. Revealing the seed cannot reduce information. Thus the best deterministic assignment does at least as well as any randomized one. There are finitely many, so this optimum is continuous in $A$.

The capacity is a limit on the retained state. Reading the count, choosing the label and implementing the corresponding forecast can require additional resources. The calculation does not charge for obtaining the input or decoding the memory.

## 2. A certified reversal at 450 signs

| Available labels | Strength 1.05 | Strength 1.1025 |
|---|---:|---:|
| 2, best possible | 0.959846818395 to 0.959848328980 | 0.999467903968 to 0.999467904232 |
| 3, achieved at 1.05 and upper bound at 1.1025 | 1.331505 | at most 1.331 |
| 4, achieved at 1.05 and upper bound at 1.1025 | 1.600331 | at most 1.579 |
| 7, one construction | 1.996196 | |
| 8, one construction | 2.067621 | |
| All 451 counts | 2.410143 | 1.902881 |

The numbers are mutual information in bits. Empty cells indicate unused comparisons. The two-state intervals cover **every assignment**, including disconnected sets of counts. The multi-label examples are lower bounds, with the numerical values rounded. For instance use the eight consecutive bins with inclusive upper counts 133, 156, 184, 225, 265, 293, 316 and 450. These cuts were selected using the model. There is no assertion of global optimality for those cuts.

With one bit, the stronger setting wins. Add just one memory state, going from two labels to three, and the weaker setting wins. It also wins with two bits. This ranking holds for the best unrestricted assignments. With three bits, the weaker setting wins even if the stronger setting gets to see the entire current count. Seven labels already suffice for that last conclusion.

### Why the one-bit interval does not assume a threshold

Write $q_i=\Pr(M=1\mid X=x_i)$, $x_i=2i/N-1$. Put $u(y)=E[q_i\mid Y=y]$, extending the conditional exponential-family formula to continuous $y$ between grid points. We have
$$
I(M;Y)=h_2(Eu)-E h_2(u)
$$
with $h_2$ binary entropy. Let a central count interval have probability at least $2/3$. If $u$ never meets $1/2$ there, relabel so it stays below $1/2$. With $p=Eu$, concavity of entropy gives
$$
I(M;Y)\le h_2(p)-2\max(0,p-1/3)\le h_2(1/3)<0.92.
$$
Indeed $h_2(t)\ge2t$ below half, and $h_2'(1/3)=1$.

Otherwise choose a point $`y_*`$ at which $u=1/2$. At this point construct an upper-tail assignment $`q^*`$ with conditional probability one half, fractionally assigning one boundary count if necessary. For $`y>y_*`$ the likelihood ratio of the conditional count law at $y$ to that at $`y_*`$ increases with $i$. Hence $`E_y q^*`$ is maximal among assignments satisfying the half constraint. To see this, multiply $`q^*-q`$ by the likelihood ratio less its value at the boundary. The product is nonnegative on both sides. Its conditional average at $`y_*`$ equals $`E_y(q^*-q)`$ because the two assignments have equal mass there. The complement of $`q^*`$ is minimal. For $`y<y_*`$ the two extremes reverse. The interval of possible values is symmetric about half. Thus

```math
h_2(u(y))\ge h_2(E_y q^*) .
```

The fractional threshold is a convex combination of two hard thresholds. Concavity bounds its average conditional entropy below by the smaller of their two values. We may therefore bound $I(M;Y)$ above by one minus the minimum conditional entropy over all eligible hard thresholds. This argument bounds the *conditional entropy*. It does not assume that a threshold maximizes mutual information.

[The certificate](../../collection/Selection-Clock/coarse.py) uses 92-bit real ball arithmetic. Central count ranges are $[135,315]$ at 1.05 and $[100,350]$ at 1.1025. The script checks both masses. At each lower endpoint the conditional mass below count $k_0$ is less than half, for $k_0=132$ and 97 respectively. Reflection gives the upper endpoint check. The same likelihood-ratio ordering keeps the boundary between $k_0$ and $N-k_0$ throughout the interval. Testing hard cuts from $k_0-1$ through $N-k_0$ covers both neighbouring thresholds. The lower bound uses one explicit rule, count at most 224 versus count at least 225. No decision in the certificate relies on displayed rounded scores.

### One extra label reverses the ranking

The argument below bounds *all* assignments at $A=1.1025$. With three labels the upper bound is **1.331 bits**. At 1.05 the three bins ending at 173, 276 and 450 yield more than **1.3315 bits**. With four labels the upper bound is **1.579 bits**, whereas the four bins ending at 155, 225, 294 and 450 already yield more than **1.6003 bits** at 1.05.

**A bound for any one label.** Consider its indicator with conditional posterior $u(y)$ and overall probability $p$. Divide the grid of the *next* count into two halves, sharing count 225 equally. Write $\mu_i=\pi_i$ on the lower half $i<225$ and $\mu_{225}=\pi_{225}/2$. Its mass is one half. Define $z=\sum_{i=0}^{225}\mu_i u_i$ with $u_i=u(x_i)$. Set $D=1.024$. We first establish

$$
\sum_{i=0}^{225}\mu_i h_2(u_i)\ \ge\ D\min(z,1/2-z).
$$

Here are the finite inequalities in [the certificate](../../collection/Selection-Clock/coarse.py), using the same likelihood-ratio argument as above.

1. If $u$ reaches $1/2$ anywhere between next counts 104 and 120, the two hard cuts adjacent to the fractional threshold are in the range 104 through 118. For each such cut the weighted entropy on the lower half alone exceeds $D/4$. This proves the bound in this case.
2. Otherwise, complement the indicator if necessary so that $u<1/2$ on that central interval. It suffices to prove $\sum_i\mu_i[h_2(u_i)-D u_i]\ge0$ for this orientation. Split the lower half into two rays, starting at 110 and walking down to zero, or starting at 111 and walking up to 225. On either ray that never exceeds $1/2$, every summand is nonnegative.
3. On a remaining ray, let $j$ be the first grid point with $u_j>1/2$. A continuous crossing occurs between that point and the previous one. Bound the conditional median count there between $l$ and $h$ using the two endpoint distributions. At each point $i$ of this ray set

```math
r_i=\min\{\Pr(X<x_l\mid Y=x_i),\,\Pr(X>x_h\mid Y=x_i)\}.
```

The two extremal fractional assignments at the crossing each have conditional probability at least $r_i$ at $i$. Thus $r_i\le u_i\le 1-r_i$. Before $j$ the upper limit can be reduced to $1/2$. By concavity of $h_2(u)-D u$, a lower bound before $j$ is $\min(h_2(r_i)-D r_i,1-D/2)$. At and beyond $j$ use $h_2(r_i)+D(r_i-1)$. Summing these lower bounds with weights $\mu_i$ gives a positive result for **each of the 209 possible first crossings** on the two rays. Later crossings need no restriction.

These checks use interval arithmetic on explicitly specified binomial sums. The central interval and split between the rays were selected to obtain a certificate. They impose no restriction on the memory. The two halves are reflections. Adding their inequalities yields

```math
H({\bf1}_{M=j}\mid Y)\ge D d(p_j),\qquad
d(p)=\min\{p,|p-1/2|,1-p\},
```

since rounding the two half masses separately to zero or $1/2$ costs at least the distance of their sum from the nearest of $0,1/2,1$.

**Combine the labels.** For any probability vector $v$, $\sum_j h_2(v_j)\le2H(v)$. Indeed $\prod_{j\ne i}(1-v_j)\ge 1-\sum_{j\ne i}v_j=v_i$. Taking negative logarithms, weighting by $v_i$ and summing gives the complementary part of the entropy inequality. Boundary values follow by continuity. Apply this at each next count. Then

$$
I(M;Y)\le\sum_j[-p_j\log_2 p_j-D d(p_j)/2].
$$

Each summand is bounded by $0.248+0.587p_j$. For $p\le1/4$ use $d=p$, and for $1/4\le p\le1/2$ use $d=1/2-p$. In either interval use $\sup_{p>0}[-p\log_2p-bp]=e^{-1}2^{-b}/\ln2$ after subtracting the linear term. For $p\ge1/2$ discard the nonnegative penalty and use monotonicity of $-p\log_2p$. The certificate verifies the constants. Summing gives $K(0.248)+0.587$ bits for a $K$-label memory. This locates the winner between the two supplied settings without claiming an exact optimal assignment at either.

## 3. The optimum over all couplings

At finite $A$, every pair has positive probability. A nonconstant deterministic bit has positive conditional entropy given every $Y$, so $B_{N,2}(A)<1$. At fixed $N$ and $A\to\infty$ the pair concentrates equally on the two aligned corners, by the joint law. Remembering the current sign then gives a bit of information about the next count in the limit. This proves an unattained supremum of one bit, without asserting monotonicity at intermediate couplings.

For any $K\ge2$ the same strong-coupling limit is one bit since the entropy of the next count also tends to one bit. At zero coupling all scores vanish. At 450 sites a three-label reader already exceeds one bit at 1.05. Thus every $K\ge3$ has a finite interior optimum at this size. The remainder of the argument localizes it as size grows.

### A fixed number of labels near the transition

Fix $K\ge3$ independently of $N$. The claim is that for all sufficiently large $N$, every maximizer obeys

$$
|A_{N,K}-1|\le C_K/\sqrt N .
$$

First take $A=1$. The [critical window calculation](../Locality/Peak.md#4-proof-of-the-peak-law) gives convergence of $N^{1/4}X$ to a continuous positive density proportional to $e^{-u^4/6}$ and maximum count mass $O(N^{-3/4})$. The last estimate follows from the Stirling prefactor of order $N^{-1/2}$ divided by the normalizer of order $N^{1/4}$ in the interior and exponentially small tails outside. Use $K$ consecutive bins cut at the nearest stationary quantiles. Their probabilities are $1/K+O_K(N^{-3/4})$, so $H(M)=\log_2 K-O_K(N^{-3/2})$ by Taylor expansion.

Conditioning on $Y=y$, the mean of $X$ is $\tanh y$. For any cut at $t$, the probability of landing on the other side from that mean is at most $e^{-N(\tanh y-t)^2/2}$ by the exponential moment bound for independent signs. Because $h_2(p)\le C\sqrt{\min(p,1-p)}$, the conditional entropy of that cut is bounded by $C e^{-N(\tanh y-t)^2/4}$. The derivative of $\tanh$ is bounded below on $[-1,1]$. The sum of this envelope over the grid is $O(\sqrt N)$ uniformly in the cut, by comparison with a Gaussian integral. Multiplying by the maximum point mass and adding the $K-1$ cut entropies gives

$$
B_{N,K}(1)\ge\log_2 K-O_K(N^{-1/4}).
$$

This eventually beats the strong-coupling limit, proving existence of a finite optimum. At any maximizing choice its labels must approach uniformity, and $H(M\mid Y)=O_K(N^{-1/4})$.

### Why the optimal coupling must stay in the window

An unbounded subsequence of maximizing couplings is impossible. The large-$`A`$ estimate in [the same proof](../Locality/Peak.md#4-proof-of-the-peak-law) gives $I(X;Y)\le1+o(1)$ bits as $N,A\to\infty$. Specifically, in the two outer half-intervals the residual divergence in that argument is at most $a$ times a uniformly bounded expectation, where $a=A^2\mathrm{sech}^2(A/2)/2\to0$. In the middle the bound is $O(NA^2)(4e^{-A/2})^N\to0$. A fixed upper limit $A\le B$ therefore suffices for the maximizing sequence.

Put $d=|A-1|$ and suppose $d\ge N^{-1/2}$. Write $m$ for zero below the transition and the positive solution of $m=\tanh(Am)$ above it. The marginal law puts all but an arbitrarily small fixed fraction of its mass in the union of two intervals of radius $R/\sqrt{Nd}$ about $\pm m$, for sufficiently large fixed $R$. Moreover every grid point in those intervals has probability at least $c_{B,R}\sqrt{d/N}$. Both estimates follow from the [outer-window bounds](../Locality/Peak.md#4-proof-of-the-peak-law), which apply for any fixed upper limit $B$ by the same compactness argument. In detail, the second moment about the nearer peak is $O_B(1/(Nd))$. Across the intervals the drop in the log weight's exponential part is at most $O_{B,R}(1)$ by Taylor expansion in $x^2$. Each point there has prefactor of order $N^{-1/2}$. The Gaussian upper bound on the sum of all the weights is at most a constant times $d^{-1/2}$ times the peak exponential. Together these give the stated lower bound.

For each label $j$ let $u_j(y)$ be its conditional probability. Differentiation of the conditional binomial law gives

```math
|u'_j(y)|=NA\,|\mathrm{Cov}_y({\bf1}_{M=j},X)|\le B\sqrt N/2 .
```

Here the conditional variance of $X$ is at most $1/N$. This inequality holds even for disconnected assignments.

Choose the omitted mass below $1/(8K)$ and let $\delta=1/(8K)$. Somewhere in the two continuous intervals no label can have probability above $1-\delta$. Otherwise each connected interval would have the same dominant label throughout by continuity. At most two labels could then account for all but $2\delta$ of the unconditional mass, contradicting convergence to uniformity on at least three labels.

From that point the derivative bound gives a subinterval of length at least $c_{B,K}/\sqrt N$ on which no label exceeds $1-\delta/2$. Take $R$ large enough that either interval can accommodate this width even if the point is an endpoint. Conditional entropy there is at least $-\log_2(1-\delta/2)$. The subinterval contains order $\sqrt N$ grid points. The point-mass bound therefore gives

```math
H(M\mid Y)\ge c'_{B,R,K}\sqrt d .
```

Comparison with the critical construction forces $d=O_K(N^{-1/2})$. This proves the claim. The constants are asymptotic, with no asserted accuracy at 450 sites.

## 4. Why memory matters

A binary record can be almost perfect when the only remaining question is which way the crowd points. A third label creates an opportunity to distinguish degrees of alignment. For large populations the transition region permits many such distinctions to persist across one redraw while far stronger alignment squeezes the useful distinctions down toward two.

This counterexample is internal to a single law and clock. Any explanation of why a physical system would select the predictive regime needs to explain how many distinctions survive, what predictions matter and what maintaining them costs. A universal preference for one coupling cannot be deduced from the goal of predictive information alone.
