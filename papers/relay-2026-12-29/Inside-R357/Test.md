# One sign switch, four settings and a finite rejection rule

**R357 · A dimension-independent test with both error probabilities below 1%**

[Four-probability bound](Four.md) · [Integer certificate and calculator](test.py) · [Report](test.txt) · [Hidden memory](Cost.md)

The question is whether one fixed unitary, a pure launch and a sign and detector acting on exactly that launch ray can explain the readings. The proposed alternative is the balanced two-phase example in [Four](Four.md), with probability $1/4$ of two microscopic ticks per bell and single-tick gap cosine $-4/5$.

Choose **one** budget in advance. Each has its own guarantee. The second allows a half percentage point of probability error **after any previous trial history**.

| Budget | Conditional deviation allowed | False rejection at most | Power at least |
|---|---:|---:|---:|
| 8,000 launches | 0 | 0.8711% | 99.0227% |
| 24,000 launches | 0.005 | 0.0802% | 99.1250% |

These are bounds from arithmetic and probability, without measured trials. Power is for this particular alternative and its stated error allowance. A weaker violation can be much harder to see.

## 1. The entire decision rule

Let $k=1$ for the first budget and $k=3$ for the second. Use a fixed schedule. Prepare the same launch each time and record one terminal yes or no. The sign is $I-2|v\rangle\langle v|$ at the launch $v$. There is no intermediate readout.

| Count of yes answers | Instruction | Launches |
|---|---|---:|
| $A$ | One bell | $4000k$ |
| $B$ | Two bells | $1200k$ |
| $C$ | Three bells | $800k$ |
| $E$ | One bell, reverse the root sign, one more bell | $2000k$ |

The total is $12800k$ bell intervals and $2000k$ sign reversals. No other site controls, timing readings, inverse operations or phase references are needed. Count every trial under a declared binary readout rule. Losses or mistakes in that rule must fit within the probability allowance. Discarding inconvenient trials, stopping early or trying both budgets until one rejects is outside the guarantee.

**Reject the fixed rank-one model** exactly when

```math
3(A-1840k)^2+10(B-984k)^2+15(C-216k)^2+6(E-1720k)^2
\ \le\ 4\,800\,000\,k^2 .
```

The four offsets are chosen for separation. They are different from the predicted counts. To score an illustrative table run `python -B test.py 1 940 742 368 1325`. Its score is 4,298,350 and the cutoff is 4,800,000. Replace the five integers with the chosen multiplier and the four actual counts. With no arguments the script checks the error bounds.

## 2. Why every fixed rank-one model is on the far side

Write $p=(x,y,z,e)=(p_1,p_2,p_3,e)$ for the ideal probabilities and $\widehat p$ for the sample proportions. Define

$$
n=(4000,1200,800,2000),\quad c=(0.46,0.82,0.27,0.86),\quad
Q(p)=\sum_i n_i(p_i-c_i)^2 .
$$

The integer rule is precisely $Q(\widehat p)\le400$. [Four](Four.md) proves $D-4\delta\le0$ for any fixed unitary with the stated launch, sign and terminal detector, where

$$
D=(1-x)(1-z)-(x-y)^2,\qquad
\delta=(1-x)^2+x^2-(y+e)/2.
$$

A direct completion of squares gives

```math
\begin{aligned}
Q(p)+400(D-4\delta)={}&\frac{34804}{75}
+150(x-22/75)^2+800(y+x/2-73/100)^2\\
&+800(z+x/4-13/25)^2+2000(e-33/50)^2 .
\end{aligned}
```

Therefore $\sqrt{Q(p)}\ge\sqrt{34804/75}>21.54$ throughout the null hypothesis. The rejection region has radius 20. The test spends its statistical effort separating the two radii instead of estimating four unrelated intervals.

**Allow for drift.** For trial $j$ in setting $i$, require its conditional yes probability $\mu_j$ given all earlier observations to obey $|\mu_j-p_i|\le\epsilon$ for a **single** ideal table $p$. This is stronger than a bound only on average bias. It allows correlations under the stated conditional bound. The allowance $\epsilon$ is in return probabilities. It is not directly a tolerance on the phase angle or gate norm.

Take the fixed unit vector $u$ in the direction of $`(\sqrt{n_i}(p_i-c_i))_i`$. Rejection requires the projection of $`(\sqrt{n_i}(\widehat p_i-p_i))_i`$ onto $u$ to be below $-1.54$. Replacing each trial mean $p_i$ by $\mu_j$ changes this projection by at most $\epsilon\sum_i |u_i|\sqrt{n_i}<90\epsilon$ for $\epsilon>0$, and by zero otherwise. Each centered binary trial now has weight $u_i/(k\sqrt{n_i})$. Their squared weights sum to $1/k$.

For completeness, a centered Bernoulli variable of weight $a$ has conditional log moment generating function at most $t^2a^2/8$. Its value and first derivative vanish at zero and its second derivative is the variance of a tilted variable taking two values $|a|$ apart, at most $a^2/4$. Iterating conditional expectations and minimizing the exponential tail bound proves

$$
\Pr_{\rm null}(\text{reject})\le
\exp\big[-2k(1.54-90\epsilon)^2\big].
$$

The direction used in this proof may depend on the true null. The implemented decision rule never estimates it.

## 3. A lower bound on the chance of detecting the example

The independent-delay calculation gives the ideal table

$$
t=(47/200,\ 773/1250,\ 460621/1000000,\ 53/80).
$$

The script obtains it by enumerating tick lengths. With equal launch amplitudes the root sign exchanges the two phase coordinates up to a common sign. Consequently the switched run uses the difference of the two tick counts, while the ordinary run uses their sum. The cosine recurrence with initial values $1,-4/5$ keeps the calculation rational.

For zero drift the counts are independent binomials, with trials $kn_i$ and probabilities $t_i$. For the larger budget allow each conditional probability to lie within $\epsilon$ of $t_i$. The corner farthest from the score center, one coordinate at a time, is

$$
t^-=(t_1-\epsilon,t_2-\epsilon,t_3+\epsilon,t_4-\epsilon).
$$

Couple the actual trials and independent trials with probabilities $t^-$ using the same independent uniform numbers and the respective conditional thresholds. In settings 1, 2 and 4 the actual counts are at least the corner counts, and in setting 3 they are at most the corner counts. Thus whenever the corner table rejects, the actual table also rejects unless an actual sample proportion has crossed the center $c_i$ in the favourable direction and gone too far. The chance of crossing any one center is bounded by

$$
\exp[-2kn_i(|c_i-t_i|-\epsilon)^2]<\exp(-50)
$$

for $k=3,\epsilon=1/200$, by the same conditional argument. Subtract $4\exp(-50)$ for this possibility. At zero drift the tables coincide, so no such subtraction is needed.

**Exact certificate.** For $j$ yes answers in setting $i$, the contribution to $Q$ is $(j-kn_i c_i)^2/(k^2 n_i)$. Round each contribution **up** to a multiple of $1/20$. Round each binomial mass **down** to a multiple of $2^{-56}$. Sum the rounded masses of all tuples whose rounded total score is at most 400. Both roundings reduce the credited success probability.

The script groups equal score bins into polynomials and multiplies them with integer arithmetic. Each coefficient in any partial product is at most $2^{224}$ before division by the final scale. Packing coefficients in base $2^{232}$ therefore introduces no carries. Discarding terms above degree 8,000 is exact for this rounded event because all subsequent exponents are nonnegative. For $a>0$, the reciprocal of $\sum_{j=0}^{24}a^j/j!$ bounds $\exp(-a)$ from above. The [reported limits](test.txt) use outward rounding to parts per million.

## 4. What a rejection means

The result challenges the **joint assumptions** of a fixed coherent step, the same pure launch each time, and a sign and detector selecting exactly that ray in the full space. Adding unobserved dimensions while keeping those assumptions does not evade the bound. A visible site with an unread memory can correspond to a higher-rank return projector on the full space. Such a unitary model remains possible. Timing fluctuations, other decoherence, source variability and errors beyond the allowance can also produce rejection.

The experiment alone cannot establish which explanation is true, or certify independence of future ticks. Failing to reject leaves the question open. The ball is designed to catch a specified alternative and misses some other impossible tables.
