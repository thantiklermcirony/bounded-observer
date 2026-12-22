[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Power.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How many Ramsey trials would separate the preparations?

[Guide](README.md) · [Ramsey bit](Ramsey.md) · [Candidate record](Record.md) · [Calibration](Calibration.md) · [Exact sums](../../collection/Local-Gravity/power.py) · [Bounds](../../collection/Local-Gravity/power.txt)

**Illustrative fixed plan.** Use 400 independent trials with 200 per preparation group. Here an arm means a group of trials, each using the complete Ramsey sequence. Count positive bits $X$ from level one and $Y$ from a fair mixture of levels zero and two. Reject $H_0:p_1\le p_c$ if $X-Y\ge24$. The largest false rejection probability is **0.9331%** after rounding. Power under the ideal model is **95.50%**.

Both preparations have mean record one. For $R=Q^2-1/2$, the Ramsey event has probability
$$
 p=\tfrac12[1+\mathrm{Re}(e^{-i\phi}\mathbb E e^{2iR})],
 \qquad \phi=\tfrac52\arctan(2)-1 .
$$
Writing $z=1-2i$, the two characteristic functions have common factor $e^{-i}z^{-5/2}$ multiplying $z$ and $(3-2z+3z^2)/4$, respectively, by Gaussian integration. The phase cancels the argument of that factor. Thus with $a=5^{-5/4}$,
$$
 p_1=1/2+a/2\simeq0.566874,\qquad p_c=1/2-a\simeq0.366252 .
$$
This bit differs from thresholding $R$ at zero.

## Allow for imperfections

Choose one plan before collecting data. If each arm can suffer a fixed bias of up to 0.01 even under the scientific null of no underlying advantage, use the second plan. It tests the wider observed null $p_1-p_c\le0.02$. Each column changes the ideal alternative separately.

| Trials per arm, cutoff | Maximum null rejection | Ideal power | 0.01 adverse shift per arm | 90% visibility | 0.02 adverse shift per arm |
|---|---:|---:|---:|---:|---:|
| 200, 24 | 0.9331% | 95.50% | 90.06% | 90.02% | 80.96% |
| 256, 32 | 0.9768% | 96.33% | 90.75% | 90.72% | 80.62% |

An adverse shift subtracts the stated amount from $p_1$ and adds it to $p_c$. Visibility $v$ replaces each $p$ by $1/2+v(p-1/2)$. The assumed bias bounds would need independent calibration.

## Why the test controls size

For $n$ trials per arm and cutoff $k$, sum $\Pr(X=i)\Pr(Y\le i-k)$ from $i=k$ to $n$ using independent binomials. The calculator brackets $a$ between adjacent multiples of $10^{-16}$ and uses integer weights. Redraw the mixture coin independently on every trial. Fixing exactly half of each component changes the sampling law.

For a null gap $d$, monotonicity puts the worst case on $p_1-p_c=d$. A paired difference takes values $+1,0,-1$ with probabilities $s+d,1-2s-d,s$ where $s=p_c(1-p_c-d)$. The derivative of the rejection probability in $s$ is $n[\Pr(D=k-1)-\Pr(D=k)]$, where $D$ sums the other $n-1$ differences. It is nonnegative since $k-1>(n-1)d$.

For that last step, add $n-1$ to $D$ to obtain a sum of independent Bernoulli variables. Its masses $a_j$ are log-concave with no internal gaps, by induction expanding the convolution with each two-point law. If $a_{j+1}>a_j$, the masses $b_{i,j}$ with trial $i$ omitted satisfy $b_{i,j}\ge b_{i,j-1}$, since a decrease would persist at the next index. Conditioning on each trial of probability $r_i$ gives
$$
 (j-\textstyle\sum_i r_i)a_j
 =\sum_i r_i(1-r_i)(b_{i,j-1}-b_{i,j})\le0 .
$$
Thus masses cannot increase above the mean. The maximum occurs at $p_1=1-p_c=(1+d)/2$, where $X-Y+n$ is exactly binomial with $2n$ trials.

**Scope.** Randomize arm order, mask preparation labels from readout, and fix the phase, exclusions and stopping rule in advance. Drift, correlated trials, differential losses or a preparation signal reaching the detector separately can invalidate the interpretation. These are model probabilities. Observing a contrast alone would not identify its gravitational origin.
