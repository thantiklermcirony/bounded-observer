[Reading edition](../README.md) · [R304 overview](../R304.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R304/Drift.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html)

# What if the counter and the light lose phase?

Daniel John Murray · R304 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R304/drift.py) · [Results](../../../papers/relay-2026-12-28/Inside-R304/drift.txt)

Five charge levels suffice in [R303](Inputs.md) when the incoming packets and the stored charge keep the same phase convention. How accurately must the reader keep it?

- For unrestricted four-particle streams of length 768, an unknown phase slip of only **0.000515 radians per gap** can make a perfectly readable sign into a blind guess.
- For the specific eight-site source, the particles usually leave early. A residual slip bounded by $10^{-4}$ radians per gap guarantees average error below **0.00125** for the 768-packet binary policy, for any offered pair. The phase penalty bound stays finite even for an indefinitely long stream.
- With an entirely unknown common slip, the same source has a positive error floor even for a joint reader of arbitrarily many packets from a single launch. A stable slip can instead be calibrated across fresh launches.

## 1. The physical assumption that changes the experiment

Index packets $j=1,\ldots,n$. No metric or absolute time is needed. Between packets $r$ and $r+1$ the counter level $k$ acquires the phase $e^{ik\theta_r}$ relative to the incoming convention. This models a linear level mismatch integrated over each gap. The packets, charge-preserving rows, preparation and port schedule otherwise work exactly as specified. An unknown constant phase per incoming particle cancels within each total-charge sector. An unknown **increment** per gap can survive.

For a basis history $b$ let $N_r=\sum_{j\le r}b_j$, $q=N_n$ and $R_r=q-N_r$. Each leaf of the adaptive counter acquires the factor

$$
 \exp\left(i\sum_{r=1}^{n-1}\theta_r N_r\right)
 =\exp\left(iq\sum_r\theta_r\right)
   \exp\left(-i\sum_r\theta_r R_r\right).
$$

Only equal totals interfere on the allowed states. The first factor cancels, leaving precisely an ideal reader on a diagonally phase-shifted stream. This argument includes feedback because the rows are fixed on every leaf. For a common increment $\theta$, the shift is $e^{-i\theta J}$ with

$$
 J(b)=\sum_r R_r=\sum_j(j-1)b_j .
$$

All lower bounds for **arbitrary readers** below assume this nuisance acts on the delivered stream before any reading, with no independently phased bypass or side information. They then apply in particular to the specified drifting counter. If the fault is only inside a particular memory, a redesigned reader may evade it. We do not assume that every memory must make this error. A known increment can be compensated by a counter phase rotation.

## 2. A sharp test with two possible signals

Take $n\ge2w$, $w\ge1$. Compare the equal-prior signs in $(|A\rangle\pm|B\rangle)/\sqrt2$, where $A$ fills the earliest $w$ slots and $B$ the latest $w$. Their $J$ values differ by $W=w(n-w)$, the largest span at this total. For an unknown fixed $\theta\in[-\delta,\delta]$, the minimum over readers of the worst mean sign error is

```math
 \frac{1-\cos(\min\{W\delta,\pi/2\})}{2}.
```

For the lower bound average equally over offsets $\pm\min(\delta,\pi/(2W))$. Only the off-diagonal sign term differs between the averaged states. It is attenuated by the displayed cosine, their trace distance. For the upper bound read $X$ on every packet and use product parity on the differing slots. This attains the bound through $\pi/2$ and a fair guess handles larger uncertainty. The counter implements exactly this test. For the larger uncertainty even many identically prepared copies of the same unknown sign at the same offset cannot remove the worst-case ambiguity. The sign change is a shift by $\pi/W$ and two allowed offsets can give exactly the same signal.

For independent centered normal increments of standard deviation $\sigma$, averaging the relative phase gives visibility

$$
 v=\exp\left[-\frac{\sigma^2}{2}
 \left(w^2(n-2w+1)+2\sum_{k=1}^{w-1}k^2\right)\right].
$$

The exponent sums the squared differences of the two prefix counts. The same parity measurement is optimal with error $(1-v)/2$. At $w=4,n=768,\sigma=0.01$ the error is $0.228379$. With known test signs, ideal apparatus and independent launches, 27 correct answers in succession have probability below $0.001$ in this noise model and one with no slip. This is a prospective test requiring preparation of the two coherent alternatives. For a control, $1001$ and $0110$ have equal $J$ and unequal prefixes. A static slip cancels exactly while independent Gaussian slips reduce their visibility to $e^{-\sigma^2}$.

## 3. Why the actual source is different

Let $T$ denote the last occupied packet in the hypothetical complete count record of the R303 ring. The count distribution of this unmeasured state suffices to bound the norms below. No measurement is inserted into the decoding experiment. For any basis start the [R303 integer bounds](Inputs.md) on $\Pr(T>t)$ at $48,72,\ldots,192$ apply. They bound residual occupation and the [block contraction](Inputs.md) ensures eventual emptying with probability one.

On each interval $`a\le t<b`$ use the upper bound $p_a$ at its left endpoint, starting with $p_0=1$. Add $(b-a)p_a$ for the first moment and $(b^2-a^2)p_a$ for the second. After 192 use $p_{192k}\le p_{192}(0.12)^{k-1}$ for integers $k\ge1$. Summing gives

$$
 \mathbb E T<59.396,\qquad \mathbb E T^2<5783.064.
$$

For each prefix length, $\sum_r R_r\le4T$ and $\sum_r R_r^2\le16T$ on each count history. For a purification of the light in the phase convention of Section 1, the squared norm change is bounded by the expectation of $(\sum_r\theta_r R_r)^2$, since $|e^{ix}-1|\le |x|$. This is at most $16\delta^2\mathbb E T^2$ for arbitrary fixed increments bounded by $\delta$. For independent zero-mean increments independent of the source with variances at most $\sigma^2$, averaging instead gives at most $16\sigma^2\mathbb E T$.

An error probability is a squared norm after applying the square root of an effect, a contraction. The triangle inequality, also over labels and noise, gives the **uniform-in-length guarantee**

```math
 \sqrt{e_{\rm actual}}\le \sqrt{e_{\rm ideal}}+
 \begin{cases}
 304.2\,\delta & \text{bounded systematic or varying slip},\\
 30.83\,\sigma & \text{independent centered slip}.
 \end{cases}
```

Use the R303 binary bound $e_{\rm ideal}\le0.000024192$ at length 768. This gives the opening guarantee, or error below $0.00128$ with independent standard deviation $0.001$. This controls only the stated phase fault. Row errors, loss and a change in the source dynamics require separate checks.

**Can the reader estimate the slip from this very launch?** Even reveal the initial basis label and give the reader all the light. Two possible slips differing by $0.001$ give trace distance at most $0.3042$ by the same norm argument. A single-launch estimator cannot guarantee absolute error strictly below $0.0005$ on both alternatives with failure probability below $0.3479$, since it would distinguish the two equal-prior states. Waiting for further empty packets cannot yield unbounded timing information from this source.

## 4. A single-launch error floor for the ring

For a uniformly unknown static $\theta$ on a full turn, averaging removes all coherences between different $J$. Equal-$`J`$ histories can still interfere. At total charge four the first two possible moments have **one string each**, followed by empty packets. The [calculation](../../../papers/relay-2026-12-28/Inside-R304/drift.py) gives the following probabilities for the offered pair, rounded.

| Moment | Prefix | $0246$ | $1357$ |
|---:|---|---:|---:|
| 6 | $1111$ | 0.0043107652 | 0.0091079188 |
| 7 | $11101$ | 0.0016443231 | 0.0153047610 |

After the source empties these weights never change. For either isolated string no measurement can beat the larger posterior. Half the sum of the two smaller probabilities gives mean binary error **above 0.002977**. The same two strings give error above $0.0001$ for every offered pair. For the uniform 70-way question sum each row over all starts, subtract its largest entry and divide by 70. The two rows alone force error **above 0.012**. These are average bounds for a uniform unknown slip and hence also worst-case lower bounds. They hold from five packets onwards and therefore also for readers stopping earlier. They allow any joint measurement, including attempts to estimate the offset while decoding.

**Even a narrow continuous uncertainty has a floor.** Consider the specified pair with uniform $\theta\in[-\delta,\delta]$, $0<\delta\le\pi/2$. At any finite horizon of at least four, the charge-four light block for each label is a subnormalized vector because the residual body is the unique vacuum. Write their amplitudes before the slip as $a_b,b_b$ and form

```math
 F(z)=\sum_{\text{four occupied}}\overline{a_b}b_b\,z^{J(b)-6}.
```

On the circle $|F|\le1$ by Cauchy–Schwarz and $|F(0)|>0.006$ by the first row. For any fixed decoder compare the first label at $\theta$ to the second at $-\theta$. The sum of their conditional error probabilities is at least $|F(e^{2i\theta})|^2/2$. Indeed for the error contributions of two subnormalized vectors the binary minimum sum is $(s-\sqrt{s^2-4|F|^2})/2$, where $s\le2$ is the sum of squared norms. Other charge blocks add nonnegative errors.

The full-circle average of $\log|F|$ is at least $\log|F(0)|$, by factoring the polynomial and using the mean $\log\max(1,|z_0|)$ of $\log|e^{ix}-z_0|$. The log is nonpositive, so its average on the arc $[-2\delta,2\delta]$ is at least $\pi\log|F(0)|/(2\delta)$. Exponentiating and averaging the binary bound gives

```math
 \overline e\ge \tfrac14\, (0.006)^{\pi/\delta}.
```

The opposite offsets here only couple two integrals with the **same** uniform prior, independent of the label. This very small bound proves a limit as the horizon grows, not a practical sensitivity estimate.

## 5. Calibration from repeated streams

A stable common offset is identifiable from fresh launches with known label statistics. Count or ignore the first packet. On packets two and three measure the sign products $X\otimes X$ and $X\otimes Y$ in separate trials. These settings can use the same counter. Write $A_{w,k}$ and $B_{w,k}$ for the remaining body vectors after a prefix $k10$ and $k01$ respectively for input $w$ and first bit $k$. The two real means combine as

```math
 \mathbb E(XX)+i\mathbb E(XY)=z\,e^{-i\theta},\qquad
 z=2\,\mathbb E_w\sum_{k=0}^1\langle A_{w,k},B_{w,k}\rangle .
```

The $00,11$ cross term is absent by total charge. The two other alternatives differ in moment by one, removing any multi-turn alias within a single $2\pi$ period. The certified magnitude of $z$ exceeds $0.019$ for both the uniform 70-label ensemble and the equal mixture of the offered pair.

For $m$ independent launches per axis, use the empirical complex argument relative to the calculated $z$. For $0<\delta<\pi/2$, a complex error within $0.0189\sin\delta$ suffices for angular accuracy $\delta$ with slack for numerical calibration at the two tolerances below. By bounding each sign mean within that radius divided by $\sqrt2$, the failure probability is at most

$$
 4\exp[-m(0.0189\sin\delta)^2/4].
$$

For $\delta=0.1$, ten million launches per axis suffice for failure below $0.001$. For $\delta=10^{-4}$ the same simple guarantee costs ten trillion per axis. These are sufficient budgets for this specific estimator. Independent redrawing of the slip between launches defeats this calibration strategy.

**Verification.** The replay uses [R303's integer beat calculation and error proof](Inputs.md) at scale $10^{30}$ for prefixes of at most five. The amplitude map error stays below $10^{-18}$ in operator norm. The probability and pilot-component comparisons allow $10^{-15}$ per reported value before rounding. The analytic moment bounds use rational arithmetic on the earlier certified survival numerators. All measurements and costs here describe finite models, without measurements on a physical source.
