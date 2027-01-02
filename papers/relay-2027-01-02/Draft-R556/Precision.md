# How hard is the first energy contrast to see?

Let $P,Q$ be the energy laws of independent preparations of the two adjacent states at $`L<M`$, both supported in a certified common interval $[b-W,b+W]$, $W>0$. Assume the moment result with $k=L-2\ge1,\ a=2h>0$. The differences $`\int E^j\,d(P-Q)`$ vanish for $`j<k`$ and equal $a^k$ at $j=k$. For the capped calculation take the same cap $C\ge M+\lfloor k/2\rfloor$ and zero size price.

## Best bounded polynomial

Set $x=(E-b)/W$. Among real polynomials of degree at most $k$ bounded in absolute value by one **throughout the interval**, the largest signed contrast is

$$
\Delta=2^{k-1}(a/W)^k=\tfrac12(2a/W)^k,\qquad
Y(E)=T_k(x),\quad T_k(\cos\theta)=\cos(k\theta).
$$

Indeed a polynomial in $x$ gives its degree-$`k`$ coefficient times $(a/W)^k$. At the decreasing nodes $x_j=\cos(j\pi/k)$, $0\le j\le k$, interpolation gives that coefficient as
$\sum_j p(x_j)/\prod_{i\ne j}(x_j-x_i)$.
The denominators alternate in sign, so the maximum requires $p(x_j)=(-1)^j$. This uniquely gives $T_k$, whose recurrence $T_{n+1}=2xT_n-T_{n-1}$, $T_0=1,\ T_1=x$, gives the stated leading coefficient.

The gain over the centered power $x^k$ is $2^{k-1}$. Evaluate the recurrence on each energy reading to avoid subtracting large, noisy moment estimates. For a score restricted to $[0,1]$ use $(1+Y)/2$, giving contrast $\Delta/2$. Optimizing a verified discrete spectrum, a higher degree, or the full likelihood can change the comparison. The polynomial optimum concerns mean contrast only.

## A fixed test with independent records

Predeclare the settings, interval and sample size. Record one energy per fresh preparation, with $N$ independent preparations **per state** and no selective losses. Compare the difference of sample means $\widehat D=\overline Y_P-\overline Y_Q$ to $\Delta/2$. For testing $D=\mathbb E\widehat D\le0$ against $D\ge\Delta$, either error probability is at most $\alpha$ if

$$
N\ \ge\ \left\lceil16\log(1/\alpha)/\Delta^2\right\rceil .
$$

Each of the $2N$ independent signed summands has range length $2/N$. [Hoeffding's inequality, Eq. 2.7](https://doi.org/10.1080/01621459.1963.10500830) bounds either one-sided deviation of size $u$ by $\exp(-Nu^2/4)$. This is a sufficient count for detecting a positive contrast. It does not validate all the moment identities.

For example, take $h=1,\ m=1/2,\ U=0,\ C=60,\ M=L+1$. A conservative enclosure is $b=0,W=5$. Each gap pair has at most four directed hops and two size moves. For directed counts $n_{ij}$, the inequality $2\sqrt{n_{ij}n_{ji}}|v_iv_j|\le n_{ij}|v_i|^2+n_{ji}|v_j|^2$ bounds the symmetric motion norm by $4h+2m$. With $\alpha=0.05$ per error, rounding counts up gives

| $L$ | $k$ | Centered power contrast | $\Delta$ | Sufficient $N$ per state |
|---:|---:|---:|---:|---:|
| 8 | 6 | 0.004096 | 0.131072 | 2,790 |
| 18 | 16 | $4.295\times10^{-7}$ | 0.014074 | 241,994 |
| 35 | 33 | $7.379\times10^{-14}$ | 0.000316913 | 477,247,686 |

An exact rational check reproduced all three contrasts by the recurrence on the capped graph. For reproduction use the directed move counts before symmetrization. With $s_i=1$ for equal gaps and $2$ otherwise, $s_i n_{ij}=s_j n_{ji}$. Diagonal similarity therefore leaves the diagonal of every polynomial unchanged. Iterate on each start vector and subtract the two return entries.

Even with amplification, for fixed $W>2a$ the guarantee costs order $(W/(2a))^{2k}$ at fixed confidence. A loose spectral enclosure can be expensive.

**Energy errors.** For arbitrary errors bounded by $\eta$, clip readings to the certified interval. Since $|T_k'|\le k^2$ there in scaled coordinates, the change in $\widehat D$ is at most $2k^2\eta/W$. Keep the same threshold and replace $\Delta$ in the sample count by $\Delta-4k^2\eta/W$ if positive. In the last row the cutoff $W\Delta/(4k^2)$ is about $3.64\times10^{-7}$.

If additive errors are independent of energy and one another with the same law in both arms, supported in $[-\eta,\eta]$, the binomial expansion preserves the first unequal moment exactly. An equal-law null remains equal. For those hypotheses use the full noisy interval of half-width $W+\eta$ without clipping and recompute the contrast there.

## What the moments alone can guarantee

There is a matching order lower bound for **arbitrary laws satisfying these moment constraints**. At the energies $b+Wx_j$, take weights $w_j$ proportional to $1/|\prod_{i\ne j}(x_j-x_i)|$, normalized to sum to one. Put $\epsilon=\Delta/2\le1$. The laws
$$
P_j=w_j[1+\epsilon(-1)^j],\qquad Q_j=w_j[1-\epsilon(-1)^j]
$$
have exactly the required moments by the interpolation formula above, applied first to constants and then to powers. Their total variation distance is $\Delta/2$, attaining the lower bound from $Y$.

Compare these alternatives with the null having law $w$ in both arms. Each single-record affinity with $w$ is $s=(\sqrt{1+\epsilon}+\sqrt{1-\epsilon})/2$, since each parity has weight $1/2$. The full affinity is $s^{2N}$. Cauchy–Schwarz on the difference of square roots times their sum bounds total variation by $\sqrt{1-s^{4N}}$. Two errors at most $\alpha<1/2$ require total variation at least $1-2\alpha$, hence
$$
N\ge\frac{\log(1/[4\alpha(1-\alpha)])}{-4\log s}.
$$
For small $\Delta$ the denominator is asymptotic to $\Delta^2/8$. These constructed laws need not be ring spectra. No graph-specific impossibility or limitation on higher-degree probes follows.
