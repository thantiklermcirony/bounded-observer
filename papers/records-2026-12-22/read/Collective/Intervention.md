[All studies](../../ORDER.md) · [Original source](../../collection/Collective/Intervention.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What survives changing the observer's mind?

[Overview](README.md) · [The old potential](Negentropy.md) · [Interactive demonstration](../../collection/Collective/index.html) · [Exact checks](../../collection/Collective/restart.py) · [Results](../../collection/Collective/restart.txt)

A battery, a dial and its memory might all be inside the universe. There is no need to step outside it to compare two explanations. One piece of the apparatus can change the memory of another while a third piece keeps the score. **Which connections survive the intervention is part of the physics.**

## 1. A stronger rival that no passive record can beat

Let $B$ be a fair fixed sign, and let successive readings be conditionally independent with laws $p_+,p_-$. Compare that source with a device initialized at equal odds. It keeps the likelihood ratio of the public history under the fixed-sign model. At each step it draws a new temporary sign from the corresponding posterior, emits a reading through the same channel, forgets that sign and updates its odds using the emitted reading. All private draws are fresh.

Given any supported history $h$, both next-reading laws are exactly

```math
\Pr(dy\mid h)=\sum_{b=\pm1}\Pr_{\rm fixed}(B=b\mid h)\,p_b(dy).
```

The empty records agree. Multiplication by this common conditional law proves equality of every finite record by induction. **No duration or accuracy of passive observation of this stream distinguishes the two.** The [three-reading result](Negentropy.md#4-the-middle-reading-makes-the-difference) becomes possible when feedback forgets everything before the last reading. That is a restriction on the observer.

More generally this construction is the probability chain rule applied to simulation. It explains why agreement across many passive checks can coexist with a genuine ambiguity about what produces the observations.

## 2. What a bounded deterministic predictor has to carry

For a binary symmetric sensor with error $`0<e<1/2`$ take $k$ plus readings among $n$. The posterior odds and the next probability are

$$
O_k=((1-e)/e)^{2k-n},\qquad p_k=e+(1-2e)\frac{O_k}{1+O_k}.
$$

All $n+1$ values are distinct. If a predictor's memory is a deterministic function of the public history and the next probability is determined entirely by that memory and the known time, it needs **at least $n+1$ states at time $n$** to be exact on every history. Two histories assigned to the same state have to give the same prediction. Storing $k$ attains the bound when $n$ is supplied. This is a worst-case state count, requiring $\lceil\log_2(n+1)\rceil$ fixed-width bits at that time. A single real-valued register at unlimited precision could hide that cost.

For a predictor with at most $m\le n$ states, at least two of the $m+1$ consecutive counts closest to the middle must collide. Its worst-case absolute probability error is at least half the smallest adjacent gap $p_{k+1}-p_k$ among those counts. Nothing here bounds typical errors away from zero. A fixed number of bits can be very good when the unlikely histories are discounted.

A generator that keeps one unobserved physical sign needs just two persistent states to generate the whole stream. Its private state is **not** a deterministic function of the readings. The result prices an exact internal representation constructed from readings. This is one precise sense in which representing the world can cost more states than the part of the world being represented.

## 3. A controlled change breaks the equality

The intervention is explicit. In both devices include a physical register storing the public posterior. In one device this register only predicts the reading. In the other it drives the draw that produces the next reading. Change that register alone. A separate recorder preserves the pre-intervention results, with no return signal. Require the overwrite to leave the fixed source, the transistor or other mechanism that implements the reading channel, its error distribution and the scorekeeper unaltered. Use a fresh draw at the next step.

### Erase the register

Set the posterior to equal odds between two blocks. Under feedback the second block becomes independent of the first. Under persistence it has the same hidden sign. Let $z_L,z_R$ be the posterior sign means for the two blocks separately, each calculated from a fresh fair prior. Relative to the product of the two marginal laws the densities become $1+z_Lz_R$ and $1$. Thus the best equal-prior accuracy is

```math
\tfrac12+\tfrac14\,\mathbb E|z_L|\,\mathbb E|z_R|\le\tfrac34 .
```

Even if the blocks each reveal their sign perfectly, an independently regenerated sign matches by chance half the time. For one reading on each side and $e=0.2$, agreement is 68% versus 50% and the best single decision is 59% accurate.

### Write the opposite sign instead

After a public prefix $h$, let $z=\mathbb E[B\mid h]$ under the fixed-sign model. Write a chosen posterior mean $c\in[-1,1]$ into the device. For the next emission, relative to the fresh marginal measure $\mu$, the two densities are $1+z z(y)$ and $1+c z(y)$, in the [notation of §1](Negentropy.md#1-read-the-old-equation-backwards). The two mechanisms have equal posterior odds given any passive prefix. Their optimal one-reading classification probability conditioned on $h$ is

```math
P(c\mid h)=\tfrac12+\tfrac14 |z-c|\,\mathbb E_\mu|z(Y)|.
```

The best allowed overwrite is **certainty in the opposite direction**, $c=-\mathrm{sign}(z)$, with either endpoint on a tie. This maximizes separation among all such single register interventions. Endpoints can be implemented by forcing the next sign in the feedback circuit. An instrument with a limited range should choose its furthest accessible endpoint. For a binary symmetric channel and an odd prefix of length $r$, the ordinary majority accuracy is $V_r=\Pr(\mathrm{Bin}(r,1-e)>r/2)$. Consequently $\mathbb E|z|=2V_r-1$ for the prefix and the best averaged score is

$$
P_{\rm opposite}=\tfrac12+\tfrac12(1-2e)V_r.
$$

For $e=0.2$ and one initial reading this gives **74%**. The intuitive decision is to report persistence when the next reading agrees with the first. Their agreement probabilities are $0.8^2+0.2^2=0.68$ with persistence and $0.2$ with feedback. With five initial readings the score rises to 78.2624%. These are predictions in an engineered experiment. No behavioural or neural interpretation is assumed.

## 4. A small experiment somebody can actually repeat

1. Implement the two devices above. Choose one by a blinded fair coin for an entire batch. Reset both the hidden sign and the predicting register to their starting distributions independently between trials.
2. Verify the noise rate on a separate run with known signs. Include a sham write that preserves the register, with the same timing and physical disturbance. Under a sham both histories predict 68% agreement at the chosen error rate.
3. For each of ten independently prepared active trials, read once, write the opposite certainty into the register and read once more. Keep the intervention schedule and the original readings on the isolated recorder.
4. Call the source persistent for at least five matches. Its probability of being correctly classified is $\Pr(\mathrm{Bin}(10,0.68)\ge5)$. The other device is classified correctly with probability $\Pr(\mathrm{Bin}(10,0.20)<5)$. Their average is **95.1745801%** under the stated prior and calibrated models.

The percentage is the calculated performance of the decision rule. It is not evidence collected from nature. A return path from the writer to the sensor can mimic a positive finding. A hidden copy of the old memory can hide one. A failed sham or a changed sensor law invalidates this interpretation. Intermediate results can also mean neither candidate describes the hardware.

The [calculation](../../collection/Collective/restart.py) checks every binary history of lengths one through ten, verifies the exact conditional laws, counts the predictive states, compares the two overwrite choices and computes the binomial thresholds with rational arithmetic. [Numerical output](../../collection/Collective/restart.txt) lists the full sweep.

## Consequence for the wider proposal

The local distinction is between an input that persists across a specified change and a record that helps generate its own next input. Where we draw the observer boundary determines which change is physically available. The challenge for a substrate theory is to construct that isolation, the overwrite, its energy cost and a durable independent reference from its own laws. The [reversible apparatus](Device.md) implements the change using the [finite reader and clock](Clock.md) in a supplied gate model. The gate interactions, initial preparation and control of side channels remain physical assumptions. The argument earns a testable requirement on a candidate world, leaving the world's microscopic rules open.
