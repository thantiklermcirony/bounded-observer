# Which clocks can an observer reconstruct from records?

**Daniel John Murray · Bounded Observer · R478 · 31 December 2026 · Research draft**

[Interactive comparison](Together.html) · [Guide and checks](README.md) · [Clock theorem](Clock.md) · [Reliable reading](Read.md) · [Reconstruction](Inverse.md)

## Abstract

Consider a finite system with a static binary input and two display signs. A single reading can become entirely uninformative when the time is hidden. We show that several devices can recover the input using relations among their elapsed times. The clock arrangements that permit a distinction in the long-window limit admit an exact arithmetic classification. With repeated preparations, fixed delays and a known test input, the observable invariant is the full set of integer relations among the clock rates. Different hidden clocks with the same relations give the same limiting display statistics.

There is also a finite construction. A total of 3,072 devices in 384 labelled groups suffice to infer the unknown input with probability above 99.9% for either sign, for **every** common starting age. It requires specified relative delays, a prepared spin–display state and a common static source. All displays are read once. A second construction uses initially separate signs and 21,504 devices. The figures are upper bounds on the resources sufficient for the task. The results concern this finite dynamics and have no experimental validation.

## 1. What the reader has

Use [the fixed step in R477](../Draft-R477/Main.md). A carrier moves between two vertices along two bonds. Crossing a bond flips its sign. The first vertex carries the reference $+$ and the other an unknown static $\sigma=\pm1$. The carrier starts at zero. With position flip $X_z$, bond flips $X_a,X_b$ and local phase $\cos\mu=2/3$ the transports are
$$
 T_1=X_zX_a,\qquad T_2=X_zX_b,\qquad T_3=I,\qquad
 T_4=\mathrm{diag}(e^{i\mu},e^{i\mu\sigma}).
$$
Take $\chi=X,\alpha_4=Z$ on the active spin sector and let $D=\mathrm{diag}(1,\sigma)$. The carrier launches in route $v=(2,1,1,1,1)^t/\sqrt8$. With $V$ inserting $v$, the step is
$$
 S=\mathrm{diag}(\chi,-\chi T_1,-\chi T_2,-\chi,(-2\chi+\sqrt5\alpha_4D)/3),
 \quad R=2VV^\dagger-I,\qquad W=(I-iR)(I+iS)/2 .
$$
A second identical spin sector can be included as in [the original construction](../Draft-R477/Direct.md). Each device comes with its own carrier, routes and signs. All copies couple to the same basis label as a stationary control. Conditional on that label their evolutions factor. This assumption supplies a way for many readers to encounter one source without changing it. It would require justification for a dynamical source.

At the end discard all carriers and the source. Read displays only. No intervention occurs during a device's run. When a result permits passive auxiliary systems or entangled launches this is stated explicitly. A known final tick can make one device reliable. For a uniform unknown tick in $N$ consecutive choices [R477](../Draft-R477/Time.md) proved that even the best single-device joint display read at equal priors has accuracy at most $1/2+220/N$.

## 2. One hidden time can leave a joint signal

Start the displays at $++$. Choose a fresh independent fair label $r=\pm1$ and spin $(1,ri)^t/\sqrt2$ in each device. Let $Y$ be one if the final signs are both positive, zero otherwise. Retain the score $X=r(2Y-1)$. Its mean at time $t$ is the difference in the two preparations' probabilities of seeing $++$.

The [physical calculation](Direct.md) proves that for opposite vertex labels this difference vanishes at every tick. For equal labels it is a nonconstant function $D_+(t)$ with zero long-run mean. At tick three it is exactly $-7\sqrt5/4608$. Two readers at the **same** hidden tick have conditional product mean $D_+(t)^2$ in the equal case. The distinction survives averaging because the square is taken first. Independent hidden ticks erase the effect.

Guess positive if the scores agree. The [exact lag calculation](Moments.md) gives the limiting equal-prior accuracy

```math
 \frac12+\frac14\frac{61481285}{7623424416}
 =\frac{15308330117}{30493697664}\simeq 50.20162\%.
```

It is a small effect. If one device runs eight ticks longer, the same rule becomes worse than chance. [Optimizing the four ordinary signs](Choice.md) with the same initial displays gives approximately 51.48414% for two separate spins and 51.90224% allowing entanglement between the spins. These figures concern exactly two devices at a common hidden time. They are distinct from the following repeated constructions.

## 3. A criterion for any number of clocks

Let $T$ be a list of independent counts, each uniform on a long consecutive integer window. Device $j$ has age $t_j=r_j\cdot T$ with a nonzero row of nonnegative integers $r_j$. At zero delays, in the limit as all window lengths grow, **some preparation and read distinguish the two inputs exactly when two different subsets of the rows have equal sums**.

The reason is that a probability combines two amplitudes. On the [ten independent phases](../Draft-R477/Angles.md) each observable frequency is the difference of two signed phase labels. Averaging joint readings keeps only combinations whose total frequency is zero for each hidden count. Applying a sign assignment to those phase labels turns any nonzero surviving combination into a relation with coefficients $-1,0,1$. These coefficients select the two subsets. The reverse direction needs an actual nonvanishing readout. [The full proof](Clock.md) supplies one, including the odd-order cases. [Rates.lean](Rates.lean) verifies the subset equivalence, the obstruction for arbitrary finite lists of signed phase labels and selected steps of the converse.

| Ages | What survives in the limiting display channels |
|---|---|
| $T,U$ independent | No distinction |
| $T,T$ | A two-device distinction |
| $T,2T,4T,8T$ | No distinction, despite one common count |
| $T,U,T+U$ | Every pair loses the distinction. Three can recover one. |
| $T,4T,6T,9T$ | Four are needed. The first and last add to the same total as the middle two. |

The positive statements assert a nonzero difference in the accessible statistics. They do not guarantee a reliable answer in one draw. The no-distinction statements cover entangled inputs, a passive reference and an arbitrary joint display measurement. At finite times the predicted effects and errors depend on the window. [The three-sign example](Clock.md) has rigorous bounds for 65,536 choices of each of two counts.

## 4. A finite read with no absolute timestamp

Now give the devices known age offsets $0,\ldots,n-1$ from an arbitrary unknown nonnegative age. Use $m$ independent preparations per offset. The group label is known. A fixed integer calculation on the group sums detects oscillations characteristic of equal labels. For opposite labels the score at each tick is an unbiased sign. No search over the unknown age enters the decision.

| Preparation | Ages × copies | Allowed errors in elapsed ticks | Total devices | Guaranteed accuracy for each input |
|---|---:|---:|---:|---:|
| Separate spin and positive displays | 768 × 28 | 0 | 21,504 | Above 99.9% |
| One spin entangled with one display | 384 × 8 | 0 | 3,072 | Above 99.9% |
| Same entangled preparation | 384 × 20 | Up to 1 | 7,680 | Above 99.9% |
| Same entangled preparation | 384 × 96 | Up to 2 | 36,864 | Above 99.9% |

Errors can differ by device, with nonnegative actual ages. They are fixed before outcomes are seen. The [integer filter and probability bounds](Read.md) count all trials. The simple estimate at three ticks of error is inconclusive. Simultaneous readers with no offsets give a [different convergence result](Population.md) under a uniform hidden time. A worst-case unknown time for identical launches can always be zero.

The timetable is a real resource. One may launch groups one tick apart and read once after the last launch. The apparatus needs synchronization, independent preparations, identifiable groups and a processor to combine them. This construction removes knowledge of the common age. It leaves the physical origin of the relative timing open.

## 5. Recovering the time relations themselves

Change the task. Supply a known positive input for calibration. Allow any finite number of replicas per clock, and known integer delays on individual replicas. The complete limiting display data identify exactly

```math
 {\cal L}=\{d\in\mathbb Z^J:\ \sum_j d_j r_j=0\}.
```

A [finite filter](Inverse.md) isolates one complex phase in expectation from ordinary signs at sixteen relative delays. Products and conjugates test any candidate integer relation. Conversely every frequency term that survives any such experiment is determined by this same set. This proves the equivalence even for different numbers of hidden counters. In a larger but better conditioned test with 128 delays, a synthetic experiment recovered the unknown combination $2T+3U$ among nine possibilities. It used 41,746,432 one-sign readings.

The relation set determines relative rates for one common counter, but multiplying all rates by the same integer is invisible in the limiting data. With several counters, different choices of independent coordinates can also be invisible. The count model supplies the integers and equal local steps. The reconstruction introduces no metric, duration in seconds, absolute rest frame or direction in space.

## 6. Connection to the programme

The [exchange reconstruction](../Draft-R460/README.md) concerns which algebra can represent interference comparisons. Here we have assumed a particular quantum dynamics and asked how an internal reader could perform comparisons. Pairing amplitudes constrains the relations it can detect. A symmetry of the device makes the result accessible as a sign. The [earlier scheduled reader](../Draft-R476/Main.md) and this construction have different timing costs.

Questions about shared references and timing have precedents in [Janzing and Beth](https://arxiv.org/abs/quant-ph/0112138) and [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). Products that retain information under hidden shifts are also familiar in [work on multireference alignment](https://arxiv.org/abs/1705.00641). The claims to check here are the precise channel criterion, its converse for this walk, the finite budgets and the inverse experiment. No priority claim is needed.

One unresolved physical question is whether interactions can generate the required timing relations and preserve them against back-reaction. Nothing here derives the chosen step, selects real particle content or establishes a spacetime metric. A pair of agreeing readers by itself is insufficient evidence for any of those claims.
