[All studies](../../ORDER.md) · [Original source](../../collection/Locality/Rates.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much order can a clock manufacture?

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Research in progress**  
[Chapter guide](README.md) · [Interactive comparison](../../collection/Locality/index.html) · [Derivation of the old functions](../Collective/Negentropy.md) · [Reproduction](Checks.md)

## A question about the word "time"

An observer carries a register and a clock. The clock advances when a comparison succeeds. A second counter counts all opportunities to make that comparison, including failures. Both are pieces of physics inside the same world. Do they report the same degree of order?

**No.** The first can report the 2025 programme's ordered population law exactly while the second sees independent fair signs in a snapshot. The discrepancy has a quantitative cost. At 450 signs and coupling 1.05, even the most efficient selection of ticks from a fair baseline can retain at most about $1.26\times10^{-29}$ of the opportunities if its count histogram must agree within one percentage point in total variation. Requiring exact agreement makes the ceiling much smaller. If instead the clock ticks once per ten opportunities on average with the exact target distribution, at least **3.2268 bits** of order must already be present in the ordinary count distribution, rounded to four decimals.

These are bounds for a defined selection problem, without a model of biological time. The second counter defines the opportunities. The proof does not assume an absolute time or access to every microscopic state.

## 1. Recover the old law from identical local comparisons

Let $s=(s_1,\ldots,s_N)$ be a register of signs, with $x=N^{-1}\sum_i s_i$. The October 2025 paper specified a restoring term $\tanh(Ax)-x$ and a fluctuation factor $1-\tanh^2(Ax)$. In [Chapter 50](../Collective/Negentropy.md) these arise as conditional moments of a simultaneous independent redraw. Here is a physical interpretation of **one possible round**, using simple comparisons. Fix a positive, dimensionless total strength $A$.

* Prepare one fair candidate sign $t$. Pass it along a row of $N$ stored signs.
* Every agreement passes. At each disagreement, independently pass with probability $\exp(-2A/N)$.
* Register success if every comparison passed.

A pass factor depending only on positive exposure $a$, unchanged by splitting a contact, satisfies $g(a+b)=g(a)g(b)$. If $`0<g\le1`$, it is nonincreasing. Its negative logarithm is additive and monotone, hence linear by rational approximation. This supplies an exponential, with a free scale. We chose the strength per contact $A/N$ and the factor two as the half-log-odds convention. The division by $N$ is an input for comparing different sizes. Neither the alignment preference nor its magnitude follows from finite memory.

The number of disagreements is $N(1-tx)/2$. The conditional pass probability and the probability averaged over the proposal are

$$
P(\text{pass}\mid t,s)=e^{-A+Atx},\qquad
p(x)=e^{-A}\cosh(Ax).
$$

Therefore $P(t\mid\text{pass},s)=e^{Atx}/[2\cosh(Ax)]$. The mean of the passing sign is $\tanh(Ax)$. This is the same addition of half log odds as in the [reader problem](../Collective/Negentropy.md#1-read-the-old-equation-backwards). Each local contact adds $A s_i/N$ to the log evidence in that convention.

Prepare $N$ such candidates independently at fixed $s$. If every candidate passes, write the whole new register $t$ and increment the event counter, even when $t=s$. Otherwise keep $s$ and record a failed opportunity. The two counters thus have distinct roles. With $y=N^{-1}\sum_j t_j$, the joint probability of a tick and that particular proposed register is

$$
Q(s,t)=2^{-N}e^{-AN+ANxy}=Q(t,s).
$$

The ordinary step kernel is $`Q(s,t)+(1-a(x)){\bf1}_{s=t}`$, where $a(x)=p(x)^N$. It is symmetric and strictly positive. **Its unique stationary law is uniform on all $2^N$ registers.** A uniform initial ensemble has that snapshot law from the start. Success marks are part of the record and can occur on a self-transition.

The chain read at successes instead has transition probability $P(s,t)=Q(s,t)/a(x)$. Fresh independent attempts at fixed $s$ until success give the same conditional law. Thus

```math
E[y-x\mid s,\text{tick}]=\tanh(Ax)-x,\qquad
N\,\mathrm{Var}(y\mid s,\text{tick})=1-\tanh^2(Ax).
```

**The old drift and noise are exact in the success count.** In an ordinary step the mean increment is multiplied by $a(x)$. The scaled variance becomes $a(x)(1-f^2)+Na(x)(1-a(x))(f-x)^2$ with $f=\tanh(Ax)$. The two measures of time cannot be converted by one constant.

All comparisons in a proposal involve just a moving sign and one stored sign. Communicating a success to the whole register, keeping old data to reverse an attempted write, and preparing fresh proposals cost resources. A sequential apparatus can scan a line, store each fail flag, compute the conjunction by a chain of reversible Boolean operations and carry that result back to control the swap. This takes at least the traversal time and uses $N^2$ comparisons in this implementation. A full unitary update with infinitely many fresh trials has not been assumed possible in a finite closed world. See [the finite local reader](Walk.md) for the detailed construction of a separate finite intervention, and [the reach test](Thermal.md) for the cost of an unconditional redraw.

### A choice that changes the conclusion

Allow each candidate its own retries while preserving the same frozen source until all $N$ outputs are ready. The completed register has the **same** conditional law. Each output needs $1/p(x)\le e^A$ proposals on average. For a serial implementation the total expected comparisons are at most $N^2e^A$ per completed register. The source now spends an average of $N/p(x)$ proposal intervals per completed step. In a stationary stream the law seen at a random proposal interval is proportional to the success law times $1/p(x)$. This follows by counting the mean intervals donated by each starting state. The time bias is bounded by $\cosh A$ across states. This faster protocol spends most of its time with a genuinely ordered source above the transition. It cannot keep the earlier fair baseline. The rare-event cost concerns hiding the order in the clock.

## 2. The clock-independent constraint on any explanation of this kind

Group states by their plus count $k$, $x_k=2k/N-1$. Let $b_k=2^{-N}\binom Nk$ be the baseline. The reversible success law is

$$
\pi_k=b_k\frac{\cosh(Ax_k)^N}{Z_N},\qquad
Z_N=\sum_j b_j\cosh(Ax_j)^N .
$$

One can check this by multiplying $P$ by its row normalization before summing over microstates. Let $\mu$ be the population law at an ordinary opportunity, $r>0$ the fraction marked and $\alpha_k$ the conditional probability of a mark. A tick can select at most one current record at an opportunity. Counting joint frequencies gives

$$
\boxed{r\pi_k=\mu_k\alpha_k\ \le\ \mu_k .}
$$

This identity needs no Markov hypothesis. It also holds for pooled frequencies on a finite observation window if the laws are defined by sampling a uniform opportunity, conditioning on its mark. A tick must record the state at that opportunity. Inventing a new state on the output tape or emitting many copies breaks the premise.

Conversely, whenever $\mu_k\ge r\pi_k$ and $\mu_k>0$, set $\alpha_k=r\pi_k/\mu_k$. Make the original success transition $P$ on a mark and otherwise hold the state. The flux $\mu_i\alpha_i P_{ij}=r\pi_iP_{ij}$ obeys detailed balance. This constructs the entire stationary event kernel and the prescribed ordinary distribution. Its implementation can require collective access. The proof establishes sharpness among all such clocks.

This is the marked-event version of the sampling bias studied for [jump Markov chains by Rosenthal and colleagues](https://arxiv.org/abs/1910.13316). Their jump chain deletes consecutive repetitions. Here some repetitions are genuine ticks. The count law also belongs to the class of [reversible parallel updates](https://doi.org/10.1103/PhysRevLett.55.2527). The question we add is the least order needed at a given tick fraction for this particular reconstruction.

### Exact and approximate ceilings

With $\mu=b$ the largest rate is

$$
r_{\max}=\min_k b_k/\pi_k=Z_N/\cosh(A)^N.
$$

The comparison scheme realizes $e^{-AN} Z_N$, below this optimum. The exact ceiling can be dominated by fantastically unlikely endpoint states. To quantify the effect of finite accuracy let the recorded law $\nu$ have total variation distance at most $\epsilon$ from $\pi$, with total variation equal to half the sum of absolute differences. The sharp criterion for any specified $r\le1$ is

```math
\boxed{\sum_k(\pi_k-\mu_k/r)_+\le\epsilon .}
```

Every coordinate above its allowed capacity must lose at least that excess. Clip each such coordinate at capacity, then redistribute the removed mass among coordinates with room. There is enough space since the capacities sum to $1/r$. The moved mass is the total variation. This solves the **histogram** question exactly. It gives a necessary condition for stronger tests of whole trajectories. At nonzero tolerance it does not preserve the exact transition table.

| $N=450$ | $A=1.05$ | $A=1.1025$ |
|---|---:|---:|
| Most likely absolute mean at a tick | 0.37333 | 0.51111 |
| Mean absolute value at a tick | 0.31934 | 0.49232 |
| Maximum rate, exact fair baseline and exact event law | $`1.2522\,10^{-91}`$ | $`7.1419\,10^{-98}`$ |
| Maximum rate, event histogram within 0.01 | $`1.2576\,10^{-29}`$ | $`6.8588\,10^{-43}`$ |
| Maximum rate, event histogram within 0.10 | $`1.6934\,10^{-21}`$ | $`3.6899\,10^{-35}`$ |
| Rate of the all-pass comparison scheme | $`1.6235\,10^{-204}`$ | $`6.7571\,10^{-213}`$ |

At either setting the ordinary fair population has mean absolute value 0.03759. The [independent rational enclosures](../../collection/Locality/certify.txt) cover the exact and 0.01 ceilings. The [full sweep](../../collection/Locality/rates.txt) includes looser tolerances. The ratios compare two defined counts. They have no units of seconds. In one million stationary opportunities the chance of seeing even one marked event is at most a million times the rate by the first-moment bound. Observing a full sample from this fair stationary regime is correspondingly implausible. The mathematical event distribution describes an ensemble or a sufficiently long event history.

## 3. How much order must already be present?

Use the relative entropy $D(\mu\Vert b)=\sum_k\mu_k\log(\mu_k/b_k)$, in nats. This measures departure from the specified fair count baseline. It is a lower bound on the relative entropy of the full register from uniform because grouping by count discards information. Equality holds for a uniform distribution within each count. We do not infer a heat flow, a temperature or a work cost from this number.

For $`0<r<1`$, the exact least cost at the required event law is

```math
C_N(r)=D(v\Vert b),\qquad
v_k=\max\{r\pi_k,c b_k\},\qquad \sum_k v_k=1 .
```

The sum increases continuously from $r$ at $c=0$ to at least one at $c=1$. The normalizing $c$ is unique once the sum rises above $r$. To prove optimality, use the tangent inequality for $u\log(u/b_k)$ at $v_k$. Where $v_k=c b_k$ the derivative is $1+\log c$. Elsewhere it is larger, and every feasible $\mu_k$ is at least $v_k$. Subtract the common derivative times $\sum_k(\mu_k-v_k)=0$. Each remaining term is nonnegative. Strict convexity proves uniqueness. At $r=1$ only $\pi$ is feasible, while at zero the limiting minimum is zero. See the [formal finite proof](../../collection/Locality/Ticks.lean).

| Tick fraction | Minimum bits at 1.05 | Minimum bits at 1.1025 |
|---:|---:|---:|
| 1% | 0.29386 | 0.74209 |
| 10% | **3.22678** | **7.75832** |
| 50% | 17.30110 | 40.13142 |
| 100% | 36.20516 | 82.24452 |

Exactly one bit of allowed ordinary count order gives an upper rate of 3.2435% or 1.3399%, respectively. These are bounds on distributions. The number of bits in the observer's hardware can be much larger.

## 4. A limit connecting the two manuscripts

There is an elementary squeeze valid for any finite baseline and event law. Decompose the ordinary distribution as $\mu=r\pi+(1-r)\nu$ and retain the binary tick flag. Expanding the log ratios gives

$$
D(\mu\Vert b)=rD(\pi\Vert b)+(1-r)D(\nu\Vert b)-I(\text{state};\text{tick}).
$$

Mutual information is at most the entropy $h(r)$ of the flag. The feasible choice $\nu=b$ gives the upper bound. Hence

$$
rD(\pi\Vert b)-h(r)\le C_N(r)\le rD(\pi\Vert b).
$$

Now use the [binary entropy deficit](../Collective/Negentropy.md) $J(x)=\tfrac12[(1+x)\log(1+x)+(1-x)\log(1-x)]$. Let $m_A=0$ for $`0<A\le1`$ and otherwise the unique positive solution of $m_A=\tanh(A m_A)$. Then

```math
\boxed{\lim_{N\to\infty}\frac{C_N(r)}{N}=r\,J(m_A).}
```

For completeness the binomial bound $e^{-NJ(x_k)}/(N+1)\le b_k\le e^{-NJ(x_k)}$ follows by evaluating the probability of the mode $k$ of a binomial with parameter $k/N$. Thus $\log Z_N/N$ tends to the maximum of $\log\cosh(Ax)-J(x)$, and $\pi$ concentrates on its maximizers. Its interior derivative is $`A\tanh(Ax)-\mathrm{atanh}\,x`$. A zero is a fixed point of $f\circ f$ with $f(x)=\tanh(Ax)$. Since $f$ increases strictly, a fixed point of its square must be a fixed point of $f$. Strict concavity on the positive half gives the stated maximizers. At $A=1$ the only one is zero. Finally $D(\pi\Vert b)/N=E_\pi\log\cosh(Ax)-\log Z_N/N\to J(m_A)$. Apply the squeeze.

At any fixed positive tick fraction, an ordered event law above the transition therefore requires an extensive departure from the fair baseline. The coefficient is the very same $J$ that measures the knowledge of a calibrated observer about one fair sign. Here it measures the rarity of a population imbalance. Their common binary counting origin explains the match. It gives no identity between a physical spin and a conscious belief.

## 5. What would make this fail in an experiment?

Keep a reference counter with a specified rate even when the observer reports nothing. Store the register count before each opportunity and flag successes separately. Check for disguised repeated copies, missing opportunities and time-dependent preparation. Compare the two histograms and the transition table, including ticks that leave the state unchanged.

A coarse test avoids the extreme tails. At 450 sites the fair baseline puts probability $1.4353\times10^{-10}$ on $|x|\ge0.30$. The 1.05 event law puts 0.61319 there. If the event histogram is within 0.01 in total variation, counting that region alone requires $r\le2.38\times10^{-10}$ under the fair baseline. A much higher observed rate with reliable sampling would defeat this fair-clock explanation even without resolving the full histogram. Estimate sampling uncertainty under the actual dependence structure before drawing that conclusion.

If the two histograms and tick rates come from the same complete log, their joint counting identity always holds. The falsifiable ingredients are the **predicted** baseline, event law and clock rate. An experiment cannot falsify arithmetic. A counter that speeds up selectively with the same state can hide the discrepancy. Establishing independence or calibrating that reference remains a physical requirement. [The local reader](Walk.md) addresses a short controlled check. It supplies no external absolute clock and no universal law of negentropy.
