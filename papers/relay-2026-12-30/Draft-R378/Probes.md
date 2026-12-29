# When can one history test the need for a fresh start?

**R378 · Written proof for review · 29 December 2026**

[Exact calculations](probes.py) · [Output](probes.txt)

A single record can test a claim about **every possible preparation** when the responses of the complete apparatus have a certified dimension bound. A diagnostic table measured on that record can show that the responses already fill the allowed space. It can never certify the upper bound by its observed rank alone.

For the noisy four-site ring there is a test using only a predetermined sequence of two kinds of sign reading. It requires neither a reset nor a random choice of instrument. In exchange, it needs a trusted bound of four on a specified response dimension and a long record. For a reversible null satisfying that bound, the false rejection probability is below **3.648%**. The probability of missing this particular noisy ring is also below **3.648%**. The comparison uses 9,940,000 counted events. These are mathematical error bounds. No physical run is reported.

## 1. The apparatus and its observable interface

Each event has two potential binary marks, $A$ and $B$. They are even under physical reversal, so reversal preserves the pair on each event and reverses the order of events. Both marks are defined whether or not read. The observer can follow a prescribed schedule to keep one per event or ignore both. Nothing done during scheduling, storage or scoring affects the marks or their timing. Keep repetitions and count every event. No assumption is made that a sign of the state after a jump automatically meets this physical reversal rule.

**Null.** The device has a stationary typical-event preparation whose joint potential mark law is invariant under reversal. Hidden states may be even or odd. The actual record may start from a different state. Both the reference and the actual device must share the response space described below. The stationary reference is an ensemble at an event boundary, with its next event still to come. It need not have been prepared during the observed run.

**Alternative.** Sites $0,1,2,3$ lie in cyclic order. At each event move clockwise with probability $9/10$ or anticlockwise with probability $1/10$. The ideal $A$ signs at the new site are $(+,+,-,-)$ and the ideal $B$ signs are $(-,+,+,-)$. Each reported sign is independently flipped with probability $1/10$. The steps and errors use fresh randomness, independent of the past. The starting site is arbitrary. This is the noisy ring in the five-block experiment. Neither test here uses elapsed time.

## 2. An operational dimension bound

At a specified boundary consider a fixed future measurement plan. It produces a diagnostic $J$ with $D$ exhaustive outcomes and a target score $V\in[0,1]$. They may be obtained together or, in Section 7, on randomly chosen branches. For any normalized preparation $x$ at that boundary put
$$
 r_j(x)=\Pr_x(J=j),\qquad p(x)=\mathbb E_x V .
$$
The response dimension assumption is

```math
 \dim_{\mathbb R}\mathrm{span}
    \{(r_1(x),\ldots,r_D(x),p(x)):x\in\mathcal S\}\le D. \tag{1}
```

The set $\mathcal S$ must include the stationary reference and every conditional preparation that can arise at the boundary under study, including the effects of hidden memory and any earlier choices. This condition amounts to a real linear relation among the $D+1$ responses. Since $\sum_j r_j=1$, centering $p$ by any constant leaves the rank unchanged.

For a stable classical Markov realization with at most $D$ states, the vectors are mixtures of at most $D$ rows. A fixed quantum device on $d$ levels gives dimension at most $d^2$ because the responses are linear on Hermitian matrices, provided *all* persistent memory affecting these responses is accounted for. An uncontrolled environment or a readable clock phase can invalidate either count. A nonlinear observation interface need only satisfy (1) for the specified plan. The claim below does not need a bound on all possible observables or a spatial model.

## 3. How conditional records give a common table

Run $N$ rounds with a fixed length and rule. Within round $t$ there is a prefix result $I_t$ with $D$ possible values. After the prefix, run the future plan at the boundary of Section 2. The plan is identical in every round for the calibration being claimed. Keep every round. Use the entrywise estimates

```math
 \widehat H_{ij}=\frac1N\sum_t 1_{\{I_t=i,J_t=j\}},\qquad
 \widehat b_i=\frac1N\sum_t1_{\{I_t=i\}}(V_t-c),
```

where $c\in[0,1]$ is fixed in advance. There is **no division by the number of occurrences of a prefix**.

Let $\mathcal F_{t-1}$ denote the past before round $t$ begins. Write $H,b$ for the averages of the conditional expectations of these summands given $\mathcal F_{t-1}$. They can be random. For each $i$ the row $(H_{i,\cdot},b_i)$ is in the span of $(r(x),p(x)-c)$, by taking the conditional law of the state at the end of the prefix multiplied by $`1_{\{I_t=i\}}`$ and then averaging over rounds. Continuous mixtures also lie in this finite-dimensional space. In particular the row sum of $H$ is the averaged prefix probability, not necessarily one. The same state mixture must be used in both parts of the row.

Each indicator has width one. The second summand lies in $[-c,1-c]$ including zero, also width one. For a summand $U_t$, conditional Hoeffding's lemma gives a conditional exponential moment at most $e^{\lambda^2/8}$ for $\lambda(U_t-\mathbb E[U_t\mid\mathcal F_{t-1}])$. Iteration, Markov's inequality at $\lambda=4\epsilon$ and the two tails give $2e^{-2N\epsilon^2}$ per entry. Thus with failure probability at most
$$
 2(D^2+D)e^{-2N\epsilon^2}, \tag{2}
$$
every entry of $\widehat H,\widehat b$ differs from its counterpart in $H,b$ by at most $\epsilon$. This argument allows full dependence between rounds and between entries. The horizon is fixed. Repeated inspection needs an error allocation.

## 4. From the table to a uniform bound on memory

If $H$ is invertible then its $D$ augmented rows span the whole space in (1), after centering. Matching the diagnostic coordinates forces the last coordinate too. Hence for *every* $x\in\mathcal S$,
$$
 p(x)-c=r(x) H^{-1}b . \tag{3}
$$
The coefficients $r(x)H^{-1}$ can have either sign. The vector $r(x)$ itself is a probability distribution. Therefore $`|p(x)-c|\le\|H^{-1}\|_\infty\|b\|_\infty`$, where the matrix norm is the maximum absolute row sum and the vector norm the maximum absolute entry.

Let $K$ be any invertible comparison matrix, including $\widehat H$ if invertible. Define $a=\max_{ij}|\widehat H_{ij}-K_{ij}|$. On the simultaneous confidence event, $H$ changes any vector of unit maximum norm by at least $`1/\|K^{-1}\|_\infty-D(a+\epsilon)`$ in the sense that its image has norm at least this large. A positive lower bound proves invertibility and gives

```math
 \boxed{\quad
 |p(x)-c|\le R=
 \frac{\|\widehat b\|_\infty+\epsilon}
 {1/\|K^{-1}\|_\infty-D(a+\epsilon)}
 \quad\text{for every }x\in\mathcal S .\quad} \tag{4}
```

Indeed $`\|Hz\|_\infty\ge\|Kz\|_\infty-\|(H-K)z\|_\infty`$. This is a deterministic implication of simultaneous entrywise coverage and does not require independence of $K$ from the estimates. A nonpositive denominator is inconclusive.

Thus the effect of **any** difference in earlier histories on this target mean is at most $2R$. In particular, if the stationary target probability is $1/2$ and the same future binary vote is used after every earlier history, its conditional probability is at most $1/2+2R$. The target must include whatever physical gap, preparation or extra reads the later experiment uses. Other vote rules or other diagnostic plans need their own calibration. The argument constrains the operational effect of memory. Hidden details completely irrelevant to this target can persist forever.

## 5. A fixed schedule requiring no mask coin

For a run of 26 alternating readings, form a vote by summing the 25 products of adjacent signs. Use a plus coefficient on $AB$ pairs and a minus coefficient on $BA$ pairs. Vote one for a positive sum and zero otherwise. Ties are impossible. Reversing the order of the potential reports and their mask reverses the sum and exchanges the two possible starting readers. Under the stationary reversible reference the positive-vote probabilities for the two starting readers therefore add to one.

Each round uses 71 consecutive marks.

1. Count 40 marks without retaining their signs.
2. Read $AA$ as the prefix $I$, ordered $++,+-,-+,--$. The relevant boundary is immediately after this pair.
3. Read $AA$ again as the diagnostic $J$ in the same order.
4. Read 27 signs alternating $ABAB\ldots A$. Compute a vote from the first 26 and a second from the last 26. Use their **average** as $V$.

The two votes share 25 signs. Stationarity of the reference places both windows in the same typical-event law. Their starting readers are opposite, so $p(x_{\rm ref})=1/2$. Each window begins after a deterministic number of passive readings. Conditioning on an earlier vote or a prefix is unnecessary in that reference calculation. The confidence argument uses the average as one bounded score.

For the ring, each signed adjacent product equals the clockwise direction sign times two report-error signs, with $+1$ denoting clockwise and a correct report. This follows from the two site arrays and both starting readers. Thus each vote has the same success probability $c$ even when starting from a known site. The [script](probes.py) propagates the exact law on site, last sign and score for both masks and every initial site. It gives
$$
 c=\frac{236355123776782741121466350046351}
        {238418579101562500000000000000000}
 =0.991345241077\ldots .
$$
Use this rational $c$ throughout. Consequently $b=0$ exactly under the alternative regardless of earlier histories.

### The predicted diagnostic table

Let $P$ be the row transition matrix of the ring and $M_a(x,y)=P_{xy}\Pr(A=a\mid y)$ its sign kernels. With $u$ the uniform row and $i=(a,b),j=(d,e)$, take

```math
 K_{ij}=u M_a M_b M_d M_e\mathbf1,\qquad
 K=10^{-6}
 \begin{pmatrix}
 27684&46116&46116&130084\\
 46116&27684&130084&46116\\
 46116&130084&27684&46116\\
 130084&46116&46116&27684
 \end{pmatrix}.
```

Direct rational inversion gives $`\|K^{-1}\|_\infty=31529/2048`$. This is an alternative prediction. A candidate null need not reach any hidden uniform distribution.

One subtlety matters. The ring flips site parity on every event. Forty steps cannot mix parity. Condition for the power calculation on the initial site and the complete physical past through each round boundary. The two-step chain on a parity class stays put with probability $0.18$, otherwise moving to the opposite site. Its nonconstant eigenvalue is $-0.64$. After 40 steps the distance in total variation from the uniform law on the **same parity class** is $\beta=0.8^{40}/2$. Because 71 is odd, successive round starts have opposite parity. The average of the two parity-uniform laws is the full uniform law. For even $N$ the average conditional four-reading table therefore satisfies $\max_{ij}|H_{ij}-K_{ij}|\le\beta$. This argument only uses the assumed ring dynamics for the power calculation. Under a null process the filtration in Section 3 may use just the observed past.

### The decision and both errors

Fix $N=140000$, $\epsilon=0.005$, $\beta=0.8^{40}/2$. Reject the dimension-bounded reversible null precisely when
$$
 \max_{ij}|\widehat H_{ij}-K_{ij}|\le\epsilon+\beta,
 \qquad \max_i|\widehat b_i|\le\epsilon .
$$
On the confidence event, acceptance of the ring comparison implies
$$
 R\le\frac{2\epsilon}{2048/31529-4(2\epsilon+\beta)}
 <0.405019 .
$$
It follows that $p(x)>0.58632$ **even for the stationary reference**, contradicting its required value $1/2$ under the null. The observed run need not itself have begun in that reference state. Conversely under the specified alternative the confidence event implies that both acceptance conditions hold. Thus each error is bounded by $40e^{-7}<0.036476$. This broad radius suffices for exclusion. It would be much too large to claim approximate independence of five votes.

## 6. A hidden copy defeats the claim without the dimension bound

Take an equal mixture of the forward ring and a copy running its stationary reverse, with physical reversal exchanging the two branches. The reversed sign kernels are transposes of the original ones since the stationary site law is uniform. Reversal preserves the marks on paired edges. The branches never exchange dynamically. The stationary ensemble is reversible although an entire history beginning in the forward branch follows the alternative law.

The four rows $(K_{i,\cdot},0)$ occur as subnormalized mixtures of preparations within the forward branch. In the time-symmetric ensemble the stationary reference row is $(1/4,1/4,1/4,1/4,1/2-c)$ because adjacent $A$ signs are fair and independent in either branch. These five rows are independent. The response space for these five coordinates has dimension five, violating (1) with $D=4$. The extra dimension is absent from the measured table on the forward branch. An observer who presumed that seeing rank four certified a cap of four would wrongly reject this reversible device on at least half the alternative's success probability.

This example explains the trade. With independently prepared blocks one may admit arbitrary hidden dimension in the earlier five-vote comparison. The single-stream test instead needs a justified cap and the assurance that the stationary reference belongs to that space. The observed sign table cannot pay for those premises.

## 7. A second design when the target must be measured without the diagnostic

For a target consisting of a single 26-mark vote starting immediately after the prefix, use a fair independent choice **after** the prefix between reading $J$ and running the target. Randomize the target's starting reader with another fair independent bit. The choice must be protected from the pre-choice state, including the detector, and no branch-specific preview can reach the prefix mechanism. Start each round by independently drawing a skip count $0,1,2,3$ with probabilities $(16,16,25,25)/82$. Ignore those marks, read $AA$ as $I$, then make the branch choice. Begin the next round at the event boundary after the chosen branch. Do not select a round by its physical duration. The branches need no equal durations. The target at the boundary is now the immediate vote with its own independent starting mask.

Use $`2\,1_{\{\rm diagnostic,\ I=i,\ J=j\}}`$ for each matrix summand and $`2\,1_{\{\rm target,\ I=i\}}(V-c)`$ for each centered summand. Their conditional means have the common row form by independent allocation, with width two. The simultaneous failure bound becomes $40e^{-N\epsilon^2/2}$. Under the ring,
$$
 (16I+16P+25P^2+25P^3)/82=\mathbf1 u
$$
by direct multiplication. Thus $H=K$ regardless of the initial state, on conditioning **before** that round's skip draw. The target still has conditional mean $c$. Take $N=540000$ and the same $\epsilon=0.005$, omitting $\beta$ in the decision rule. Equation (4) gives $R<0.400705$ and both errors are below $0.046836$. This is a separate plan. Trying both designs and reporting the better one requires accounting for selection.

## 8. Relation to earlier results and review status

The finite span logic parallels R348, *Returns*, Sections 1–3. That stopping test uses exact coherent comparisons. The present ordinary probabilities need the external rank bound. R359, *Reuse*, distinguishes conditional recovery from a restored average. R360, *Seed*, and R361, *Support*, specify what can be independent of prior coordination. R362, *Access*, Sections 2 and 5, uses a related inversion with a conditioning penalty. R367, *Response*, illustrates the difference between identifiability and sensitivity. R368, *Memory*, Section 3, uses conditional concentration for protected randomized choices. R369, *Stream*, and R370, *Histories*, show why one continuing history can conceal unvisited sectors.

Run `python -B probes.py` with standard Python. The checks use exact fractions for the ring, response table, parity averaging, reversed copy and confidence margins. The exponential tail is bounded using a finite lower Taylor sum for the positive exponential. These are calculations of a specified design, not observations. The proof is written for review. It has no Lean or empirical certification.
