# A finite test on one carrier that can remember

**Daniel John Murray · Bounded Observer · R392 · Written theorem with exact decision arithmetic**

[Code](tail.py) · [Output](tail.txt) · [Scalar checks](Tail.lean) · [Entropy comparison](Price.md)

Here is a finite alternative to the overlapping stream of [Price](Price.md). Keep the **same** apparatus throughout. It may remember earlier trials and need not have a stationary input. The null hypothesis includes noisy questions that are compatible in the sense of being marginals of one underlying measurement. The proof uses an explicit bound on memory and the allowed changes of a maximally mixed input. It requires no lower bound on a mixing rate.

## 1. The decision

Carry out 16,384 rounds. The choices are independent fair coins. Each round has two recorded signs $a,b$.

1. Pick $i=0,1$ and ask the first question $i$.
2. Only after that reading, choose between a repeat test and a motion test with equal probability.
3. On a repeat test immediately repeat the same question. Multiply a running product by 1 for agreement, or by $1/2$ for disagreement.
4. On a motion test pick $j=0,1$ independently. Use late question $j$. Multiply by $26/25$ if $ab(-1)^{ij}=+1$, or by $24/25$ otherwise.

Start at one. **Flag the null when the product reaches or exceeds $(1013/1000)^{16384}$ at the prescribed end.** No optional stopping is used. Equivalently use logarithms or compare integer powers. A transcript with 6,992 successful motion trials, 1,200 unsuccessful motion trials and all other trials correct repeats would cross the threshold.

For the ideal alternative use a single qubit, $h=Y/2$, first questions $Z,X$ in that order of labels, Lüders updates. Use a late $Z$ reading after a wait $7\pi/4$ for $j=0$ or $\pi/4$ for $j=1$. These are the effective questions $(Z+X)/\sqrt2,(Z-X)/\sqrt2$. Every incoming state gives perfect repeats and conditional motion success probability $p=(1+1/\sqrt2)/2$. No choice of initial qubit state or reset is necessary.

| Hypothesis | Error probability |
|---|---:|
| Compatible first questions and at most 32 bits of total allowance below | False flag below 0.037% |
| Ideal rotation and specified measurements | Miss below 0.016% |

There are 32,768 binary records plus the choices. These are calculated probabilities under two hypotheses. A failed fit need not identify which physical premise failed, nor distinguish two theories both predicting the ideal qubit.

## 2. Apparatus and the allowance

All information available to later operations must pass through a fixed $d$-dimensional carrier, including any hidden controller. Isolate the written answers and the choice tape from the future apparatus. The first instrument depends on $i$. The repeat uses that same instrument. The late motion instrument includes the wait and depends on $j$ alone. No side signal of $i$ or $a$ reaches that instrument outside the carrier. Prearranged changes between rounds are allowed. Any changes based on past records must be represented in the carrier with the same bounds. In particular the setting source is independent and the apparatus does not know the future choice.

Use binary completely positive branch maps with trace-preserving sums. The first effects in each round must be jointly measurable. For an instrument with unread channel $\Lambda$ define $`\kappa=\|\Lambda(I)\|_\infty\ge1`$. Use $k_r$ to bound both first instruments and $l_r$ to bound all second instruments (including the repeats) in round $r$. The total budget in bits is

```math
L=\log_2(d\mathrm{Tr}\,\rho_1^2)+\sum_r\log_2(k_r l_r).
```

The two terms price different things. The first counts the initial purity relative to the maximally mixed carrier. It is bounded by $\log_2 d$. The second measures any capacity of the operations to concentrate a uniform input. It vanishes for unital unread operations. Thus a carrier of dimension at most $2^{32}$ with arbitrary initial state and unital operations qualifies. A much larger maximally mixed carrier can also qualify. These are mathematical conditions, not a specification of ordinary computer RAM.

For example, an instrument realized by a unitary with one blank answer bit and an independent auxiliary of dimension $m$ in state $\tau$ obeys $`\kappa\le 2m\|\tau\|_\infty`$ by applying the map to $I$ and tracing the extra factors. If each recorded branch lies in an orthogonal answer subspace of the carrier, the factor two drops out. Each diagonal pointer block is bounded by $`m\|\tau\|_\infty I`$ and the two output supports are orthogonal. Thus perfectly repeatable recording with no additional supply gives $\kappa=1$. If this physical fact has not been established, high observed repeat scores **do not** authorize setting $\kappa=1$. The test below allows imperfect repeats subject to the declared budget. Energy, heat and the entropy budget of [Price](Price.md) use different units and hypotheses.

## 3. A bound for one weighted round

Use unnormalized Hilbert–Schmidt norms. If $\Phi_b$ are branches with effects $F_b$ and unread bound $l$, then for any Hermitian inputs $Y_b$,

```math
\left\|\sum_b \Phi_b(Y_b)\right\|_2^2
 \le l\sum_b\mathrm{Tr}\,F_b Y_b^2 . \tag{1}
```

Indeed form the row $K$ of all Kraus operators and the block diagonal $Y$ repeating each input for the corresponding operators. Then $KK^\dagger\le l I$ and $(KYK^\dagger)^2\le l KY^2K^\dagger$. Take traces.

Start a round with any positive matrix $R$, including one weighted by earlier scores. Write $R_{ia}$ for its first branch matrices and $E_{ia}$ for the corresponding effects. Set
$\sigma_i=R_{i+}+R_{i-}$,
$\Delta_i=R_{i+}-R_{i-}$,
$C_i=E_{i+}-E_{i-}$,
$M=(\sigma_0+\sigma_1)/2$ and $V=(\sigma_0-\sigma_1)/2$.
With $`m=\|M\|_2`$, $`v=\|V\|_2`$ and first bound $k$,

```math
m^2+v^2=\tfrac12\sum_i\|\sigma_i\|_2^2\le k\|R\|_2^2 .
```

Define $`r_i=\sum_a\mathrm{Tr}\,E_{i,-a}R_{ia}^2`$ and $r=(r_0+r_1)/2$. This quadratic error is internal to the proof. The actual transcript only needs the scores in section 1.

**Repeat branch.** Average over $i$ and weight repeat disagreements by $w=1/2$. For output $b$ the input to the repeat map is $(1-w)R_{ib}+w\sigma_i$. Convexity of the operator square, (1), and $`\sum_b\mathrm{Tr}\,R_{ib}^2\le\mathrm{Tr}\,\sigma_i^2`$ bound the squared norm of the averaged repeat output by

```math
l\,[m^2+v^2-(1-w)r].
```

**Motion branch.** Write $`a_*=1/25`$ and $D_j=(\Delta_0+(-1)^j\Delta_1)/2$. For setting $j$ the weighted input to late branch $b$ is $`M+b a_* D_j`$. Write $Y_j$ for the late sign effect difference. Average over $j$ and use (1). Divided by $l$, the squared norm of the averaged motion output is at most

```math
m^2+2a_*\,\mathbb E_j\mathrm{Re}\,\mathrm{Tr}\, M Y_j D_j+
 \tfrac12 a_*^2(m^2+v^2).
```

Here $`\mathbb E_j\|D_j\|_2^2=\tfrac14\sum_i\|\Delta_i\|_2^2\le (m^2+v^2)/2`$ by positivity of the branch matrices.

To control the middle term, replace $\Delta_i$ by $\sigma_i C_i$. The difference is $2(R_{i+}E_{i-}-R_{i-}E_{i+})$, of squared norm at most $4r_i$. Indeed multiply the row $(R_{i+}\sqrt{E_{i-}},-R_{i-}\sqrt{E_{i+}})$ by the isometric column with entries $\sqrt{E_{i-}},\sqrt{E_{i+}}$. By the parallelogram identity the root mean squared change to $D_j$ is at most $\sqrt{2r}$. The averaged cross term before the factor $`2a_*`$ therefore changes by at most $m\sqrt{2r}$.

Use the joint dilation of [Price, section 4](Price.md). Write $C_i=W^\dagger S_i W$ with $S_i$ commuting signs and put $\widetilde M=MW^\dagger$, $\widetilde V=VW^\dagger$. The two complementary projections $P_j=(I+(-1)^j S_0 S_1)/2$ split the replacement for $D_j$ as

$$
(\widetilde M P_j+\widetilde V P_{1-j})S_0 W .
$$

In its real inner product against $Y_j M$ the two right supports are orthogonal. Cauchy–Schwarz bounds that inner product by
$\|\widetilde M P_j\|_2^2+
\|\widetilde M P_{1-j}\|_2\|\widetilde V P_{1-j}\|_2$.
Averaging gives at most $(m^2+mv)/2$. This step uses compatibility. Without it the two independent right columns need not exist.

**Combine.** Put $u=\sqrt{2r}$ and $`B=\sqrt k\|R\|_2`$. The squared motion norm divided by $l$ is now bounded by

$$
m^2+(m^2+mv)/25+(m^2+v^2)/1250+2mu/25
\le G(m^2+v^2)+2Bu/25
$$

where $G=1+1/25+1/1250+1/2600$. Use $(m-52v)^2\ge0$. Equal mixing with the repeat branch adds the negative term $-u^2/8$ to the averaged bound. Completing the square in $Bu/25-u^2/8$ gives at most $2B^2/625$. The total weighted output $T(R)$ therefore satisfies

```math
\|T(R)\|_2^2\le k l\, G_*\,\|R\|_2^2,\qquad
G_*=(1+G)/2+2/625 .
```

## 4. One tape, arbitrary internal history

The expected final product $P$ is the trace of the composition of the weighted maps on $\rho_1$. This follows by summing over all branches with their product weights. No outcome independence is used. The trace is bounded by $\sqrt d$ times the final Hilbert–Schmidt norm. Hence with $N$ rounds and $y=1013/1000$,

```math
\Pr(P\ge y^N)\ \le\ 2^{L/2}\,G_*^{N/2}/y^N
```

by Markov's inequality. On the ideal side apply the same inequality to $1/P$. The conditional reciprocal factor has the same mean at every step for every incoming state, so the miss probability is at most

```math
\left[\frac{y}{2}\left(1+\frac{p}{1+a_*}+\frac{1-p}{1-a_*}\right)\right]^N.
```

[The calculation](tail.py) uses exact fractions with $p$ rounded down to 0.85355339, and separately checks synthetic instruments. [Tail.lean](Tail.lean) checks the norm identities, scalar inequalities and iteration used here. The passage from instruments to that bound is written mathematics.

One interpretation is a lower bound on the budget. To flag at a fixed probability $\delta>0$ in the compatible model one needs $`L\ge N\log_2(y^2/G_*)+2\log_2\delta`$. Initial purity alone therefore cannot sustain this performance indefinitely at fixed dimension with unital updates. An uncharged side channel or continual fresh initialization could change that conclusion.
