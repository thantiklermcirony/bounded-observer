# The shortest informative window and the cheapest parity test

**R480 · [Guide](README.md) · [Source rotation](Turn.md) · [Recovery cutoff](Cut.md) · [Code](short.py) · [Output](short.txt)**

A three-setting measurement first determines all three source coordinates at **five possible ages**. Perfect recovery of an unknown single copy with a success flag becomes impossible at **fourteen**. The cheapest test of the two signed $Y$ inputs using the specified preparations and a single parity bit per trial occurs at **twenty-three**. Each question has its own boundary.

Use the turn $`\begin{pmatrix}3&-4\\4&3\end{pmatrix}/5`$ after each R477 step. The carrier starts at vertex zero in route $v$. Use the right Bell display $(|++\rangle+|--\rangle)/\sqrt2$. Its two equal-flip components are conjugate under $Z_z$ and the launch has $Z_z=+1$. Display parity therefore reads the same distribution as $Z_z$ in the single 40-component right branch with both flips positive. A fixed single flip branch by itself would leave no such display interference.

In the physical convention $\chi=X,\alpha_4=Z$ put $u=(1,1)^t/\sqrt2$, $w=(1,-1)^t/\sqrt2$. The spins in order are

```math
 u,\quad w,\quad (u-i\sqrt5\,w)/\sqrt6 .
```

Every statistical trial uses a fresh, independently prepared copy of the same source state and a fresh uniform hidden age from $0,\ldots,N-1$. A trial gives one parity bit. The independent age draw matters. If all trials share a **single** hidden age, either signed $Y$ input gives identical parity laws at each of the first four ticks for all three spins. Even with infinitely many copies the worst-source error is then at least $\min(N,4)/(2N)$.

## 1. Two rank calculations

For each spin write the launched two-column isometry at age $t$ as $V_t=[a_t,b_t]$. The expected parity for source Bloch vector $r$ is $\alpha+M r$, with one row per spin. For that row set

```math
 E_N=N^{-1}\sum_{t<N}V_t^\dagger Z_z V_t,\qquad
 (\alpha,M_x,M_y,M_z)=\tfrac12\mathrm{tr}[E_N(I,X,Y,Z)] .
```

The script propagates all 40 coordinates as integers in the basis $1,i,\sqrt5,i\sqrt5$. The step denominator is 120. The initial squared norm before normalization is 16, 16 or 96. At every age through tick 63 it checks the norm, orthogonality and the vanishing irrational part of each parity matrix element. The following claims about rank use rational arithmetic.

| Width | Rank of $M$ | Consequence |
| --- | ---: | --- |
| 1 to 3 | 0 | No source coordinate appears |
| 4 | 1 | A single direction in the $XZ$ plane |
| 5 through 64 | 3 | All coordinates identifiable from the three means |

The [proof for every width](Turn.md) extends the final row to all $N\ge5$. At width five $\det M=-27476969/208735410585600000$. At width fourteen it is approximately $-2.28994\times10^{-6}$. Rank alone says little about noise amplification.

For an independent check of [single-copy recovery](Cut.md), form the launch history $`[V_t]_t`$ and the columns of constraints

```math
 \left[\begin{pmatrix}b_t&0&a_t\\0&a_t&-b_t\end{pmatrix}\right]_t .
```

For each spin their ranks $r,h$ are $(20,39)$ at width 13 and $(20,40)$ at width 14. These are **lower bounds** by direct reduction of the unnormalized 40-component integer amplitudes modulo 101 with $i\mapsto10,\sqrt5\mapsto45$. Both defining squares hold. A nonzero minor after reduction was nonzero before reduction.

They are also upper bounds. The span of the eight route-launch columns, their eight images under $S$ and the four last-route coordinates at vertex one is invariant. The route reflection adds only launch columns, $S$ exchanges the first two sets and preserves the last. The source turn preserves the first and last and its commutator with $S$ lands in the last. Thus $r\le20$ and $h\le\min(3N,40)$. The space of useful scalar lists for heralded recovery has dimension $2r-h$ by the [rank criterion](Dimension.md), giving one at 13 and zero at 14. Adding constraints cannot restore feasibility. The [physical matrix check](motion.py) independently agrees on amplitudes and numerical ranks. The stronger [all-spin result](Spin.md) is separate.

## 2. How many trials to distinguish $+Y$ from $-Y$?

Require error below $1/50000$ for **each** of the two pure alternatives $(1,\pm i)^t/\sqrt2$. For a fixed trial budget allow selection among the three spins using previous outcomes, and classical randomization. At each width below the optimal prescription can use spin one throughout.

| Width | Minimum trials | Higher positive-parity rate | Threshold $k$ | Probability of choosing higher at equality | Sufficient deterministic alternative |
| ---: | ---: | --- | ---: | ---: | --- |
| 11 | 41,955 | $-Y$ | 20,872 | .973 | 41,959 trials, count $\ge20,874$ |
| 13 | 74,879 | $-Y$ | 34,420 | .833 | 74,883 trials, count $\ge34,422$ |
| 14 | 93,769 | $-Y$ | 42,042 | .991 | 93,789 trials, count $>42,050$ |
| 23 | **3,832** | $+Y$ | 1,996 | .946 | 3,845 trials, count $>2,002$ |

Choose the input with higher positive-parity rate for counts above $k$, the other below $k$. The deterministic column gives sufficient budgets only. **The width-23 minimum also holds if the experimenter may choose any positive integer width afresh on each trial.** This comparison keeps the start at zero, these three spins and parity alone. It makes no claim for other spin directions, arbitrary offsets, measurements on the full device, or unequal physical costs per tick.

**Deterministic implementation with the ordered record.** At equality, let $B=\binom{n}{k}$ and let $\theta$ be the tie probability in the table. Choose the higher-rate hypothesis on the first $\lfloor\theta B\rfloor$ bit strings of that count in lexicographic order. Conditional on the count, order is uniform for either source when the same setting is used throughout. Either error therefore increases by at most $1/B\le6/[n(n-1)(n-2)]$, since $3\le k\le n-3$. This is smaller than each certified margin below $1/50000$ in [the transcript](short.txt). Thus the minima also hold without external randomness when order is available. The last column offers a simpler rule using counts alone.

### Lower and upper bounds

For a particular setting the two positive-parity probabilities are $(1+\alpha\pm M_y)/2$. Suppose one setting gives rates $P>Q$ in a fixed ordering of the hypotheses. Rates $a,b$ for another setting can be simulated by reporting positive with probabilities
$$
 t_0=\frac{Pb-Qa}{P-Q},\qquad
 t_1=\frac{(1-Q)a-(1-P)b}{P-Q}
$$
after a negative or positive result respectively, provided both numbers belong to $[0,1]$. The code checks this condition for spin one against the other spins at each tabulated width. For width 23 it also checks all widths as detailed below. Simulation can be done sequentially after any earlier outcomes. Thus even adaptive choices supply no advantage over the corresponding independent spin-one bits.

Write $`p<q`$ for the smaller and larger rates of those bits. For a positive count $K$ and an integer $k$ let

```math
 T=\Pr_p(K>k),\quad U=\Pr_q(K<k),\quad
 A=\Pr_p(K=k),\quad B=\Pr_q(K=k).
```

At the displayed sample sizes and tie probabilities $\theta$ the code bounds $T+\theta A$ and $U+(1-\theta)B$ from above. For one fewer trial it uses a separately chosen count $k$ and priors $B/(A+B),A/(A+B)$ on $p,q$. The likelihood ratio increases with $K$, and these priors give a tie at $k$. The minimum prior-weighted error is therefore
$$
 \frac{BT+AU+AB}{A+B}.
$$
A lower bound on this quantity lower-bounds worst-case error for every decision, including randomized ones. Fewer samples can always be simulated by discarding trials. At width 14 the lower bound at 93,768 trials is above $0.000020000028$, while at 93,769 the proposed test is below $0.000019996351$.

All binomial bounds are outward rational intervals. Start with weight $2^{128}$ at a binomial mode. Propagate toward both tails by exact adjacent mass ratios, rounding down and up in integer units. The ratios never exceed one. When an upper weight falls below $2^{40}$, at most the trial count times that weight can be missing from any bin. Divide lower sums by an upper total and upper sums by a lower total.

### Certifying all widths

For width 23 and spin one, $P\simeq0.55381553$, $Q\simeq0.48758026$ in the order $+Y,-Y$. The comparison uses the exact rates. It covers every choice of the three spins by the following checks.

* **Through 64.** Test the two inequalities for $t_0,t_1$ directly on exact rates.
* **65 through 20,000.** Use the spin coordinates $(u,\sqrt5 w)$ with metric $\mathrm{diag}(1,5)$ and integer step numerator verified to preserve the metric up to $120^2$. Propagate each of the six spin and source combinations on a grid of scale $L=2^{28}$, flooring each real and imaginary entry after division by 120. In unnormalized coordinates each step adds at most $\sqrt{240}/L$ of norm error. The launch norm is at least four. Unitarity therefore bounds normalized error by $e=4\cdot20000/L$ and probability error by $e(2+e)<0.001$. Both comparison numerators are checked with a safety margin of $0.002$. The raw norm stays below $10L$, so weighted square sums are below $100L^2<2^{63}$. Step entries are bounded by 300 and each row has 80 real entries. Cumulative sums use Python integers.
* **Above 20,000.** The [turn calculation](turn.py) certifies the limiting parity coefficients and a minimum phase chord greater than $0.019$ on 20 active modes. In the eigenbasis each off-diagonal observable entry is attenuated in magnitude to at most $2/(0.019N)$ times its original magnitude. The compressed parity observable has Frobenius norm at most $\sqrt{20}$, so each mean differs from its limit by less than $471/N$. Check $t_0,t_1$ allowing either probability to differ by $471/40000$ from its limit.

## 3. Full estimation is more expensive

For arbitrary source states subtract the known offsets from the three sample means and apply $M^{-1}$. Using $n$ independent copies per setting, the probability of any coordinate error above $0.1$ is at most $6\exp[-n/(200h)]$ by Hoeffding's inequality, where $h$ is the largest squared row norm of the inverse. The script checks the inverse by rational multiplication and bounds the exponential by a finite Taylor sum.

| Settings | Upper bound on $h$ | Sufficient trials per setting for failure below $1/50000$ |
| --- | ---: | ---: |
| Width 13, spins 1, 2, 3 | 28,338 | 72,000,000 |
| Width 14, spins 1, 2, 3 | 18,404 | 47,000,000 |
| Widths 36, 42, 46 with spins 1, 3, 1 respectively | 1,763 | 4,500,000 |

The last design changes the window between settings. These are conservative sufficient budgets. They illustrate the gap between identifying two known states and estimating all three coordinates.

Run **python -B short.py** with NumPy, SciPy and the companion files in this directory.
