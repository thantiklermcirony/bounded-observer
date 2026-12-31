# One count against a whole class of alternatives

**R471 · [Return protocol](Choice.md) · [Error estimates](Size.md) · [Trial design](trials.py) · [Output](trials.txt)**

Suppose all the Hermitian differences $B_j=P_j-Q_j$ commute with one another. They can then be diagonalized together. This is a specific alternative inside the reciprocal architecture. We do **not** require that $W_j$, $C$ or the positive split commute. We allow arbitrary finite input dimension and arbitrary degeneracies.

**The [stronger design below](#stronger-three-control-test-with-unequal-sampling) takes 29,709 ideal attempts.** We derive a conservative test first, then improve it.

Choose a detector by a fresh fair coin on every trial. Use the entire trial, including any failed returns. For three controls the click probability obeys
$$
 \boxed{\quad (Y+Z)/2\ \ge\ 0.000075\qquad \text{for every such commuting device.}\quad}
$$
The joint optimum in [Choice](Choice.md) predicts zero. A predeclared run of 61,400 independent attempts with no clicks has probability less than 1% under each member of the commuting class. The same inequality holds if devices drift within the class and the conditional click floor still applies given all earlier trials. The device must be the same across both possible detector choices on a given trial. A device learning which cost will be measured before choosing its own wiring can win each separately.

This is an ideal model calculation. No experimental runs are reported. The disjunction after rejecting this null includes noncommuting responses, failure of the assumed wiring, and calibration or preparation errors. The test does not establish the exact optimizer.

## A bound with no guarantee on the second detector

Here $n\ge2$, $c=1/(2n-1)$, $E=(2n-1)Y$. Take the list of matrices

```math
 \left(L,\ (H_j)_j,\ (T_{ij})_{i<j}\right)
```

from Choice. Its direct-sum normalized Hilbert–Schmidt norm is $(n+2)\sqrt Z$. Compare with the auxiliary list having entries

```math
 L_*=2\sum_j(B_j^2-c^2 I),\qquad H_{*j}=B_j^2-c^2 I,\qquad T_{ij}.
```

It need not describe a physical apparatus. Since $`L=2\sum_j(B_j^2-W_j^2)`$,

```math
 \|L_*-L\|_2\le 2(1+c)\sum_j\|W_j-cI\|_2\le(1+c)\sqrt{nE}.
```

As in [Size](Size.md), the difference of the middle entries has list norm at most $h\sqrt E$ with $h=\sqrt{n/(n-1)}+c/2$. Thus the norm of the auxiliary list is bounded above by
$$
 a\sqrt Z+b\sqrt Y,\qquad
 a=n+2,\quad b^2=(2n-1)\big[n(1+c)^2+h^2\big].
$$

Now diagonalize just the $B_j$ simultaneously. On any joint eigenvector set $x_j=(B_j/c)^2$ in scalar notation and $s=\sum_j x_j$. The squared length of these entries divided by $c^4$ is

```math
 J=4(n-s)^2+\sum_j(x_j-1)^2+4\sum_{i<j}x_i x_j
   =4(n-s)^2+n-2s+2s^2-\sum_jx_j^2 .
```

Since $x_j\ge0$, $\sum x_j^2\le s^2$. Completing a square gives
$$
 J\ge n-1+\tfrac45(n-1)^2+5\big(s-(4n+1)/5\big)^2 .
$$
The estimate holds on every joint eigenvector and survives averaging. By Cauchy–Schwarz,
$$
 (Y+Z)/2\ \ge\ \frac{c^4[n-1+4(n-1)^2/5]}{2(a^2+b^2)} .
$$
At $n=3$ the right hand side is approximately $0.000075124499619$. The boxed floor rounds down. This bound is sufficient for testing. Optimality with $Y$ unconstrained remains open.

## Exact best competitor when the weights are known

With $Y=0$, $C=W_j=cI$. The auxiliary list is the actual list and all $0\le x_j\le1$. At fixed sum $s\in[k,k+1]$ the largest $\sum x_j^2$ is $k+(s-k)^2$. Transfer weight between any two fractional entries until one hits a boundary to see this. For three controls the resulting minimum of $J$ is $44/5$, at $s=11/5$. For example $x=(1,1,1/5)$ gives equality and is realized on one input state by $B_j=c\sqrt{x_j}$ and $P_j,Q_j=(c\pm B_j)/2$. The parked weight is $2c$.

It follows that the sharp threshold is $Z\ge44/78125=0.0005632$. This is below the R470 commuting example's $12/15625=0.000768$. Designing the test only for the latter misses a harder competitor.

| Competing hypothesis for three controls | What to read | Conservative click floor | Quiet attempts for a 1% error ceiling |
|---|---|---:|---:|
| Particular commuting example from R470 | $Z$ | 0.000768 | 5,995 |
| Commuting, $Y=0$ separately guaranteed | $Z$ | 0.0005632 | 8,175 |
| Commuting, unknown $Y$ | Fresh fair choice | 0.000075 | 61,400 |

A finite quiet sample at $Y$ does not guarantee $Y=0$. Use the last row unless the premise of the middle row is independently supplied. All rows count **attempts**, and use $\Pr(\text{no click})\le(1-p)^N$. The exposures have different operational costs. The first detector requires the reflection and inverse.

If an independently justified absolute bias bound is $\epsilon$, reduce the click floor by $\epsilon$. Once that removes the entire floor the design cannot reject at all. A spurious click rate $q$ on the ideal device gives probability $(1-q)^N$ of the desired quiet outcome with independent trials. To keep this probability at least 95% in the last row requires $q\le1-0.95^{1/61400}$, about $8.35\times10^{-7}$ per trial. This stringent requirement is part of the proposed test. The following designs allow nonzero counts.

## A decision allowing spurious clicks

Choose a row **before** the experiment. Assume fresh independent trials and a justified bound on the absolute error of the entire mixed click probability. With bound $\epsilon$ the ideal optimum can be observed at up to $\epsilon$, and the commuting family at no less than $0.000075-\epsilon$. Reject the commuting family if at most the specified number of clicks occurs.

| Bias bound per million trials | Attempts | At most this many clicks | Maximum false declaration | Minimum power at ideal optimum |
|---:|---:|---:|---:|---:|
| 5 | 130,000 | 2 | 0.576% | 97.16% |
| 10 | 180,000 | 4 | 0.937% | 96.35% |
| 20 | 490,000 | 15 | 0.906% | 95.78% |
| 30 | 2,650,000 | 94 | 0.973% | 95.06% |

The [calculation](trials.py) sums binomial lower tails at those two adverse endpoints using 65-digit decimal arithmetic. Percentages round outward. These are sufficient designs. The assumed error bounds are proposals, without any hardware calibration. For bias at or above 37.5 per million the two conservative intervals overlap. No test using just that floor and the mixed count has these uniform guarantees then.

## Stronger three-control test with unequal sampling

The preceding fair-coin bound can be improved twice. Keep the shared perturbations in the error estimate, then spend more trials on the contrast detector.

Define $D_j=W_j-cI$, $A_0=C-cI$, $`x=2(\sum_j\|D_j\|_2^2)^{1/2}`$ and $`y=\|A_0\|_2`$. At three controls $c=1/5$ and $E=x^2+3y^2$, by expanding the weighted variance in [Size](Size.md). Also $\sum_jD_j=A_0/2$ and $\sum_j W_j^2\preceq\sum_j W_j\preceq I$.

* For the first entry, $`L_*-L=2\sum_j W_jD_j+cA_0`$. The row of operators $[W_1\ W_2\ W_3]$ is a contraction since its product with its adjoint is $\sum W_j^2$. Apply that row to the stacked $D_j$ to get $`\|L_*-L\|_2\le x+cy`$.
* For the middle entries, $`\sum_j\|A_0W_j\|_2^2=\tau(A_0^2\sum_jW_j^2)\le y^2`$, with the same bound for the reversed products. Hence the discrepancy for their list is at most $y+cx/2$.

The squared norm of the entire difference is therefore at most
$$
 (x+y/5)^2+(x/10+y)^2\le\tfrac{16}{15}(x^2+3y^2)=\tfrac{16}3Y .
$$
The middle inequality follows by completing a square. Put $u=\sqrt Z$, $v=\sqrt Y$ and let $`h_*`$ be the norm of the discrepancy. Then

```math
 \frac{26/5}{625}\le (5u+h_*)^2
 \le \frac{107}{2}\left(\frac{2u^2+v^2}3\right),
```

by $`h_*^2\le16v^2/3`$ and weighted Cauchy–Schwarz. These scalar implications are checked in [Noise.lean](Noise.lean).

**Preferred protocol for unknown weights.** Randomly choose $Z$ with probability $2/3$ and $Y$ with probability $1/3$ independently per attempt. In every commuting device under the stated assumptions the mixed click probability is at least **155 per million**, rounded down. With ideal measurements 29,709 attempts without a click have probability below 1% throughout that class.

| Justified absolute error per million | Attempts | Reject at or below this many clicks | Maximum false declaration | Minimum power at optimum |
|---:|---:|---:|---:|---:|
| 5 | 50,000 | 1 | 0.470% | 97.35% |
| 10 | 60,000 | 2 | 0.792% | 97.68% |
| 20 | 90,000 | 4 | 0.685% | 96.35% |
| 30 | 130,000 | 7 | 0.860% | 95.46% |
| 50 | 410,000 | 28 | 0.972% | 95.56% |

The same predeclared binomial procedure now uses endpoints $\epsilon$ and $0.000155-\epsilon$. These conservative intervals overlap at 77.5 per million. The numbers measure attempts rather than total coherent calls. The optimum, with both ideal rates zero, does not change when the detector probabilities change. None of these assumed error budgets has been demonstrated on a physical apparatus.
