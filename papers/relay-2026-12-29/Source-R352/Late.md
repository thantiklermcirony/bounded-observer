# A transfer prediction that survives a changing source

**R352 companion · Choose where to read after the source is committed**

[Proof of the frame model](../Inside-R352/Share.md) · [Earlier source assumption](../Inside-R352/Source.md) · [Preparation budget](Blank.md) · [Exact arithmetic](late.py) · [Results](late.txt)

The earlier experiment asked both observers to use the same preparation. In a changing world it can be hard to produce identical states on demand. Choosing where to look after each state is committed removes that requirement.

**Example.** Both observers have already passed the exact four-direction frame tests. Commit each incoming system before selecting one of eight possible private readouts independently and uniformly. Count successful detections on 2,400 attempts. At 530 or more, reject the hypothesis that a later transfer on word 11 would succeed with probability at most 36%. The false rejection probability is below 0.006211 under the model. Even a source that changes in response to every earlier trial obeys this bound. These are proposed numbers, with no observed counts.

This tests fixed calibrated readouts with unknown overlap. It requires neither a total dimension bound nor independent source states. It does require a fresh choice that cannot change, or be anticipated by, the state presented for this reading. The 2,400 attempts exclude the cost of the initial exact calibration. They do not replace the [110-question imperfect private protocol](../Inside-R352/Margin.md), which uses a different interface.

## 1. Make the next choice late

Each frame has $n$ calibrated orthogonal read rays. Label the corresponding rank-one tests $P_1,\dots,P_n$ and $Q_1,\dots,Q_n$. The frame projections $P=\sum P_j$ and $Q=\sum Q_j$ obey $PQP=c^2P$, $QPQ=c^2Q$ with $0\le c\le1$. The physical transfer probability for a reference probability $p$ is $c^2p$.

Condition on the entire transcript before the next choice. The incoming system has some density matrix $\rho_t$, possibly a reduction of an entangled system including future inputs. Select one test uniformly from the $2n$ tests. The conditional probability of a hit is

```math
q_t=\mathrm{Tr}\left(\rho_t\,\frac{P+Q}{2n}\right)
\le\frac{1+c}{2n}.
```

The largest eigenvalue follows from the sum and difference directions of [Blank](Blank.md). If a signal can reach the incoming system or the implementation changes with the selector in an unmodelled way, the bound can fail.

For a null hypothesis $c\le c_0$, put $q_0=(1+c_0)/(2n)$. The total number of hits in a fixed $N$ is dominated by a binomial variable with parameters $N,q_0$. Simulate the next hit by a fresh uniform variable below the conditional $q_t$, sampling the rest of the transcript conditionally on that hit or miss. The same uniforms compared to $q_0$ produce independent Bernoulli variables dominating the hits on every path. Hence

```math
\Pr\{\mathrm{hits}\ge h\}\le\sum_{j=h}^N {N\choose j} q_0^j(1-q_0)^{N-j}.
```

The bound is sharp over unrestricted sources. Repeatedly prepare a top eigenstate when $c=c_0$. For the four-direction example $c_0=3/5$ gives $q_0=1/5$. The exact upper tail is approximately 0.00621045. For $c=1$ and a source always in the common frame the pass probability is about 0.999618. Failure can indicate a poor source even when the two frames agree.

## 2. The physical cost of the selector

If the source learns just which observer will read, it can send a state entirely in that observer's frame. Its hit rate is then $1/n$ even for orthogonal frames. Revealing the specific axis lets the source arrange a hit every time. A timestamp alone cannot establish independence.

A sufficient physical input is a separate, uncorrelated $2n$-state register in the uniform mixture, one per trial. Use it to select the read operation after delivery. This needs no purity in the selector if the question itself is not retained, but it needs independence and controlled routing. Where stored, each choice takes $\log_2(2n)$ bits at the ideal uniform rate. A reused register can become correlated with a later state. The common interaction cannot simply be left out of the physical accounting.

More generally, if the conditional joint state of the classical choice and incoming system is within trace distance $\xi$ of a uniform independent choice times some incoming state for every history, increase $q_0$ by $\xi$ up to one. This follows immediately from the event probability definition of trace distance. Dependence is a cost that the test exposes. It does not establish causal independence from the outcomes alone.

## 3. Imperfect private calibration

Take the $n=4$ tests and tolerances of [Margin](../Inside-R352/Margin.md). Let $P,Q$ project onto the two actual prepared spans, which can now have unequal principal angles. Set $`C=\|PQ\|`$. The four read rays at a port differ in projector norm by at most $\eta=\sqrt\epsilon$ each from the corresponding prepared rays. The sum of prepared projectors there is bounded by $(1+3\delta)P$ or $(1+3\delta)Q$ with $\delta=2\eta$. The identity $`\|P+Q\|=1+C`$ follows by concatenating orthonormal bases of the spans and examining their block Gram. Thus the conditional hit probability is bounded by

$$
q_t\le(1+3\delta)(1+C)/8+\eta .
$$

The same 530-hit test rejects the hypothesis that the right hand side is at most $1/5$. For example at $\epsilon=10^{-6}$ it tests against $C\le0.58250497$ up to rounding. Inserting the exact threshold $C_0=8(1/5-\eta)/(1+3\delta)-1$ into the [subspace estimate](../Inside-R352/Source.md) with $q=\sqrt{1-C_0^2}$ gives a transfer floor greater than 0.2229. Equivalently, with these true private tolerances, a transfer probability at most 0.2229 implies pass probability below 0.006211. At $\epsilon=10^{-5}$ the same conservative bound is vacuous. The exact rational binomial tests and numerical error propagation are in [the output](late.txt).

If the private conditions themselves are established statistically, account also for false acceptance of that stage. Both the future transfer and private calibration must refer to the same physical gates. Predeclare the threshold, use every attempt, count absences as misses and do not stop early on a favourable sequence.

## 4. Exact chance of passing with a finite preparation budget

Consider the stricter case where the source must prepare all $N$ systems together in advance from the uniform state with one pure $K$-level register as in [Batch](Batch.md). The read choices on the delivered systems are independent and uniform. There are no further actions on later systems. The source may know the two frames. The hit effect at each site is $E=(P+Q)/(2n)$ and the miss effect is $I-E$.

For an eigenvalue string $r_1,\ldots,r_N$ of $E$, where each letter is $(1+c)/(2n)$, $(1-c)/(2n)$ or zero with multiplicities $n,n,d-2n$ for $d\ge2n$, evaluate

```math
L(r)=\sum_{j=h}^N [z^j]\,\prod_{a=1}^N(1-r_a+r_a z).
```

These are the eigenvalues of the joint pass effect because the measurements act on separate sites. Repeat each eigenvalue $K$ times and average the largest $d^N$ of the resulting list. This is the exact maximum pass probability. The same projection argument as in Blank applies, now to a probability of a whole transcript event rather than to a mean. A unitary taking the uniform input subspace onto the selected eigenvectors attains it.

For $n=2,d=4,c=3/5,N=8$ and a threshold of three hits the maximum goes from about 0.32146 with one level to 0.52433 with six and 0.68461 with 256. This small example isolates the preparation cost. It does not use the four-direction schedule.

## 5. What changed

Reliable inference need not require a stationary source, a trusted supply of independent probes or a count of the entire apparatus. In this protocol it requires a stable measurement interface and a choice that the current signal cannot anticipate. Predicting which physical systems can supply those conditions is still open. All numerical examples are model calculations.
