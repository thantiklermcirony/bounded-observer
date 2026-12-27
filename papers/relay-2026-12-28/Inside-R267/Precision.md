# A weak clock hidden by a larger background

**R267 · What it costs to tell two proposed walks apart**

[Guide](README.md) · [Local inverse problem](Counts.md) · [Free parity identity](Cost.md) · [Replay](precision.py) · [Numbers](precision.txt)

## 1 · Three ways to see the same difference

Fix $`0<c<1,\ s=\sqrt{1-c^2}`$ and let $L$ be a large integer. Take $p=1/L,\ q=1-p$ in [the canonical walk](Counts.md). Here $q$ denotes a probability. The independent [free-flight calculation](Cost.md) uses its square root as an amplitude. Consider two fully specified hypotheses.

* Under zero, $\chi=\pi/2$.
* Under one, $\cos\chi=1/\sqrt L$, with $0<\chi<\pi/2$.

Both give identical positions on the first step. Their squared normalized return amplitudes $d^2$ are zero and $s^2/L^2$, respectively, underneath a larger background $p=1/L$. The dimensionless strengths of [Parity](Parity.md) are zero and two.

Here is the required number of **independent launches** at a fixed error target between zero and one half, with uniform initial directions. Constants can depend on that target and on $c$.

| Experiment | Order of trials |
|---|---|
| Individual free-flight parity after two ticks | $L^3$ |
| A two-tick first-meeting event with an appropriate reference carrier | $L^2$ |
| One parity reading per launch after any chosen duration up to $T$, with $2\le T\le L$ | $L^3/T^4+L^2/T^2$ |
| A free flight of $L$ ticks | Bounded as $L$ grows |

The short pair can save an entire power of the separation scale. However, it costs a reference. A longer uninterrupted flight can be still more informative. The estimates say nothing about maintaining coherence for free. Each row has a different resource budget.

## 2 · How the error is counted

For two discrete output distributions use $H=1-\sum_j\sqrt{P_j Q_j}=\tfrac12\sum_j(\sqrt{P_j}-\sqrt{Q_j})^2$. The affinity $1-H$ multiplies over independent repetitions. For equal-prior likelihood comparison the two error probabilities sum to at most $(1-H)^n$, by bounding the smaller weight by the geometric mean. Conversely the total variation distance is at most $\sqrt{1-(1-H)^{2n}}$ by Cauchy–Schwarz applied to the sum and difference of the square roots. Thus fixed-error discrimination needs order $1/H$ trials when $H$ is small. When an experiment is chosen adaptively using earlier classical outcomes, an upper bound $`H_*`$ per trial gives joint affinity at least $`(1-H_*)^n`$ by summing over the last conditional outcome and iterating.

For two rare Bernoulli probabilities $a,b\to0$ with $b/a\to1$ and nonzero difference, $H\sim (b-a)^2/(8a)$. More generally the event contribution to $H$ is exactly $(b-a)^2/[2(\sqrt a+\sqrt b)^2]$. We use both expressions below.

## 3 · Two ticks and a reference

The individual odd probabilities at tick two are $2pq c^2$ and $2pq c^2+4q s^2/L^2$. Hence

$$
H_{\rm solo}\sim\frac{s^4}{c^2 L^3}.
$$

The same order applies if one retains the full final position at tick two. The two extreme probabilities agree, the two odd sites divide their mass equally and the central probability stays bounded away from zero. The latter contributes only $O(L^{-4})$.

Now use the [pair test](Counts.md) with target on the left and a fixed active reference on the right. Denote the reference stay probability and real and imaginary invariants by $p_R,x_R,y_R$. For the target, $x$ changes from $-s^2$ to $-s^2+2s^2/L$ and $y$ from zero to $2s^2\sqrt{1-1/L}/\sqrt L$. With $k=p_R(1-p_R)/4$ and $B=1+2c^2(1+x_R)$, the middle-event probability under zero is $k p q B$. Its change is $-4ks^2 y_R L^{-3/2}+O(L^{-2})$. The test therefore has

$$
H_{\rm pair}\sim \frac{p_R(1-p_R)s^4 y_R^2}{2B L^2}.
$$

**Best fixed reference for this event.** Use $p_R=1/2$ and $c_R=0$ so that $y_R^2=1-x_R^2$ is as large as permitted. If $D=1+2c^2$ and $F=2c^2$, the maximum of $(1-x^2)/(D+Fx)$ on $[-1,1]$ is $2/(D+\sqrt{D^2-F^2})$. Equality holds at $x=-F/(D+\sqrt{D^2-F^2})$, as follows by differentiation or completing the square. Either sign gives the same leading information. This reference is used only in a short test. The interior-speed restriction on the long-flight limit does not apply to it.

Even allowing arbitrary fixed ancillary states and measurement at the end of a trial with two target steps, one cannot improve the **order** $L^2$ using a fixed number of calls per independent trial. The two step unitaries differ in operator norm by $O(1/L)$ because the angles differ by $O(1/\sqrt L)$ and the stay amplitude is $1/\sqrt L$. A fixed number of calls interspersed with common isometries therefore gives purified output vectors separated by $O(1/L)$. Their real overlap is at least $1-O(1/L^2)$. Cauchy–Schwarz on each outcome implies classical affinity at least this overlap. Retaining quantum coherence between successive trials would change this comparison.

## 4 · The change of regime

Use the [paired Fourier formula](Cost.md) at duration $t$. In that formula denote the half difference of the two eigenphases by $D_t(k)$, their mean by $w$, and the squared cross-band overlap by $a$. These spectral quantities depend on $L$ and momentum. The subscript just distinguishes the half difference from the return amplitude. Let $w_0=\arcsin(\sqrt q c\sin k)$. Under hypothesis one the sine arguments have offsets $\pm s/L$. Uniform Taylor expansion at fixed interior $c$ gives

$$
D_t(k)=\frac{s}{L\sqrt{1-qc^2\sin^2 k}}+O_c(L^{-3}),\quad
w-w_0=O_c(L^{-2}),\quad a-a_0=O_c(L^{-2})
$$

with $a_0=p/(1-qc^2\sin^2 k)$. The last estimate follows directly from the exact overlap in the free calculation. Under zero the half difference vanishes. Consequently the two wrong-parity probabilities satisfy, uniformly for $1\le t\le L$,

$$
P_1-P_0=\left\langle(1-a)\sin^2(tD_t)\right\rangle
 + O_c(L^{-2}+pt/L^2).
$$

Indeed the weight error of the other band is $O_c(L^{-2})$ and its squared sine changes by at most $t$ times the mean-phase error. The angle brackets denote normalized momentum average.

The baseline $P_0$ is of order $p$ uniformly in this time range. For each fixed positive integer $t$ the integral divided by $p$ tends to a strictly positive constant since $w_0$ has a nontrivial range. For any diverging sequence of times it tends to $1/(2s)$ by the integration-by-parts argument in [Cost §3](Cost.md). This proves the uniform statement by subsequences. If $t$ diverges with $t=o(L)$, the probability difference is asymptotic to $s t^2/L^2$ because the mean of $s^2/(1-c^2\sin^2 k)$ is $s$. At positive limiting $t/L$ the difference tends to a strictly positive average of a squared sine, since its phase varies continuously through a nontrivial interval.

These estimates give matching upper and lower orders. For the upper bound on information per trial, $|P_1-P_0|\le C_c t^2/L^2$, the baseline is at least a constant times $1/L$, and the event term of the square-root distance is bounded both by a constant times $t^4/L^3$ and by a constant times $t^2/L^2$. The complement term satisfies the same bounds because $1-P_0$ stays away from zero. Thus no choice $t\le T$ gives more than order $\min(T^4/L^3,T^2/L^2)$ information. For growing $T$ choose $t=T$ and use the positive asymptotics above in the event term. For bounded $T\ge2$ choose tick two. The subsequence argument covers all intermediate budgets. The affinity comparison in §2 proves the table.

In particular the crossover is at $T$ of order $\sqrt L$. For $T\to\infty$ with $T/\sqrt L\to0$, the information at $t=T$ is asymptotic to $s^3 T^4/(4L^3)$. For $\sqrt L\ll T\ll L$ it is asymptotic to $sT^2/(2L^2)$. At $T/\sqrt L\to1$, the limit of $LH$ is

$$
\frac12\left(\sqrt{s+1/(2s)}-\sqrt{1/(2s)}\right)^2.
$$

The different-background case $p=\alpha/L^2$ with full bright and dark orientations is handled in [Cost](Cost.md).

## 5 · A numerical example and its cost

The [program](precision.py) uses $c=0.6$, the negative reference orientation $`\chi_R=-\tfrac12\arccos x_*`$ at the maximizing $`x_*`$ in §3, exact single and pair expressions via matrix propagation, and the direct Fourier power for the long flight. It also checks the latter by site propagation at smaller sizes. The orientation is relative to the calibrated target. Choosing the other sign changes the finite budgets. The following integers are **sufficient budgets** for each error to be at most 5% from the affinity bound. They are neither exact optima nor numbers of trials performed.

| Scale | Two ticks alone | Two ticks with reference | One parity bit after $L$ ticks |
|---:|---:|---:|---:|
| 16 | 12,153 | 23,316 | 12 |
| 64 | 712,318 | 369,978 | 9 |
| 256 | 44,528,567 | 6,046,265 | 8 |
| 1,024 | 2,832,807,380 | 98,446,874 | 7 |

At the smallest scale shown the chosen reference costs more than the individual experiment. The [full log](precision.txt) includes convergence checks for the power laws. The whole comparison presumes two known alternatives and ideal coherent operations. It is not a general procedure to estimate an unknown continuum of clocks with seven observations.
