# Can the same record answer again?

**Daniel John Murray · Bounded Observer · R313 · Paper argument for review**

[Guide](README.md) · [One query](Coin.md) · [Calculation](repeat.py) · [Integer bounds](repeat.txt)

For the sixteen-cell example a single sample fits into three quantum levels. **An exact promise covering 272 successive samples forces nine levels**, even if the reader can choose between just two fixed neighbours. The proof uses branches so unlikely that a separate, longer test is needed for a useful guessing score.

## 1. One preparation

The hidden label $j=0,\ldots,8$ counts pairs of lengths $3/4,5/4$ among sixteen otherwise ordinary cells, all with unit lapse. Every visible pair of averages equals $(1,1)$. Write

$$
 w_j=1+j\alpha,\qquad \alpha=\frac{1489}{27000},\qquad p_j(q)=\frac{q}{q+w_j}.
$$

A known neighbour of lapse two has total inverse-cube weight $16q$. A yes chooses the neighbour. Each question concerns the same original block. Sequentially absorbing new neighbours would change the target.

Use the [one-query resource assumptions](Coin.md). Exactly one initial record $\rho_j$ of dimension $d$ reaches the reader. Classical labels are included as diagonal states. All accessible information from the source is counted jointly. Subsequent resources may include unlimited independent scratch space and randomness. The reader may disturb the state and use feedback. Every transcript event induces an effect $0\le E\le I$ on the original record by pulling its final indicator back through the linear operations. Its probability is $\mathrm{tr}(E\rho_j)$. Different protocols must use the same encoding.

For every positive-probability prefix and hidden label require

$$
 \left|\Pr(X_t=1\mid j,X_1,\ldots,X_{t-1})-p_j(q)\right|\le\epsilon
$$

through the promised horizon at the selected setting. Every call must return a bit. This permits correlated biases. Marginal accuracy alone fails to certify reuse. For one known setting the encoder can sample one bit and repeat it forever. Fresh records on every call instead give the reader a joint input with dimension as large as $d^N$ after $N$ calls.

## 2. A short witness using rare events

Take nine effects $E_i$, possibly overlapping or from different protocols. Put $f_{ij}=\sqrt{\mathrm{tr}(E_i\rho_j)}$. If positive row factors $c_i$ satisfy

$$
 c_j f_{jj}>\sum_{i\ne j}c_i f_{ij}\qquad\text{for every }j,
$$

then $d\ge9$. To see this, decompose each mixed state as a sum of outer products of subnormalised vectors. For each $j$ one of its vectors $u_j$ satisfies the same strict column inequality with $f_{ij}$ replaced by $`\|\sqrt{E_i}u_j\|`$. Otherwise taking the Euclidean norm over the vector index and applying the triangle inequality contradicts the displayed inequality. If $\sum_j a_j u_j=0$, applying $\sqrt{E_i}$ and separating term $i$ gives

```math
 |a_i|\|\sqrt{E_i}u_i\|\le\sum_{j\ne i}|a_j|\|\sqrt{E_i}u_j\|.
```

Multiplying by $c_i$ and summing over $i$ contradicts strict column dominance unless all coefficients vanish.

Set $E_4=I$. Going left from row four, extend an all-yes prefix at $q_L$. Going right extend an all-no prefix at $q_R$. Edge $h$ between $h,h+1$ adds $m_h$ calls. Let $o$ be its endpoint farther from four and $b$ the nearer. Put $r_h(j)=p_j(q_L)$ on the left and $r_h(j)=1-p_j(q_R)$ on the right. Define

$$
 L_h=r_h(o)-\epsilon,\qquad H_h=r_h(b)+\epsilon,\qquad
 \frac{c_o}{c_b}=\frac{v_o}{v_b}(L_h H_h)^{-m_h/4}
$$

for positive design factors $v_i$. By the conditional promise the ratio of the outer to inner event probabilities is between $(r_h(j)\pm\epsilon)^{m_h}$. Thus

$$
 \frac{c_o f_{oj}}{c_b f_{bj}}
 \le\frac{v_o}{v_b}\left(\frac{(r_h(j)+\epsilon)^2}{L_hH_h}\right)^{m_h/4},\qquad
 \frac{c_b f_{bj}}{c_o f_{oj}}
 \le\frac{v_b}{v_o}\left(\frac{L_hH_h}{(r_h(j)-\epsilon)^2}\right)^{m_h/4}.
$$

Multiply along each path from row $j$ to row $i$ in column $j$. The [calculation](repeat.py) gives all design vectors and checks these bounds by rational arithmetic. Each $m_h$ is divisible by four.

| $q_L$ | $q_R$ | $\epsilon$ | Calls sufficient | Largest off-diagonal sum divided by diagonal, upper bound |
|---|---|---|---|---|
| $1/16$ | $16$ | $0$ | 272 | 0.9949328 |
| $1$ | $1$ | $0$ | 564 | 0.9964074 |
| $3/8$ | $5$ | 0.001 | 428 | 0.9944197 |
| $1$ | $2$ | 0.004 | 1,772 | 0.9989466 |

For the first row $m=(36,68,68,100,60,80,88,44)$. Only one side is run per preparation. The all-yes event for $j=0$ has probability $17^{-272}<10^{-330}$. These sufficient horizons depend on promises even on such paths. No minimality or practical observation of those probabilities is assumed.

## 3. A test based on ordinary counts

At fixed $q$ count yes answers $Y$ in $N$ calls. Choose decreasing integer cuts $k_0,\ldots,k_7$ with $k_{-1}=N+1,k_8=0$. Guess $j$ when $`k_j\le Y<k_{j-1}`$. Let $B_j^\pm$ have binomial law with parameters $N,p_j(q)\pm\epsilon$ in the interior cases below. Comparing each conditional coin to a fresh uniform random number couples $B_j^-\le Y\le B_j^+$ pathwise. For the nine guess effects $D_j$ summing to identity,

```math
 d\ \ge\ \sum_j\mathrm{tr}(D_j\rho_j)\ \ge\ 9-L,\qquad
 L=\sum_{j=0}^7 \left[\Pr(B_j^-<k_j)+\Pr(B_{j+1}^+\ge k_j)\right].
```

The first bound uses $\rho_j\le I$. Thus $L<1$ forces nine levels.

At $q=5/4$ with exact conditional answers the sequence is independent given $j$. Its likelihood depends only on the count. Each adjacent likelihood ratio increases with that count. The checked crossings occur in descending order, hence give maximum likelihood for uniform labels. The right inequality is then equality. The [integer bounds](repeat.txt) place $L$ above 1 at 18,567 and below 1 at **18,568**. Since a reader can ignore the last answer, this is the first horizon at that fixed setting where optimal average guessing success exceeds $8/9$. Section 2 uses a different witness. With $\epsilon=0.001$, 27,656 calls suffice for the count bound.

The replay scales the probability at the binomial mode to $10^{26}$, recurs outward using ratios of consecutive weights with integer rounding in both directions, and divides enclosed partial sums by enclosed totals. Once an upper weight is one unit all further weights on that side are at most one unit.

For a finite test use 120,000 calls per trial at $q=5/4$, $\epsilon=0.001$, and the fixed cuts in the calculation. The uniform-label failure probability is at most $L/9<0.00207$. Use 57 independent trials, each with a fresh uniform hidden label and **one** fresh preparation. Require at least 56 correct guesses. The pass probability for success rate $p$ is $p^{57}+57(1-p)p^{56}$. It is below 0.00987 for $d\le8$ and above 0.9936 under the promise. This proposed trial costs 6,840,000 calls. It tests the resource assumptions together with the response model.

## 4. Sharp error boundary for unlimited reuse

The smallest adjacent gap at any $q$ occurs at $j=7,8$, since the gap is $q\alpha/[(q+w_j)(q+w_{j+1})]$. Dividing its denominator by $q$ gives the maximum gap for that pair at $`q_*=\sqrt{w_7w_8}`$. Half this maximum is

```math
 \epsilon_*=\frac{\sqrt{w_8}-\sqrt{w_7}}{2(\sqrt{w_8}+\sqrt{w_7})}
 \simeq 0.004876995.
```

For $`\epsilon<\epsilon_*`$ query at $`q_*`$ and place cuts between the disjoint probability intervals. Each bounding binomial has variance at most $N/4$ and distance from the cut growing linearly in $N$. Bounding the tail by variance divided by squared distance sends $L$ to zero. Nine labels always suffice by storing $j$ and sampling afresh. At or above the boundary, eight labels suffice for every positive $q$ by merging 7 and 8 and sampling at the midpoint of their two probabilities. This works even if the next setting depends on past answers. The sharp boundary assumes arbitrary positive settings. For a restricted menu use half the largest available last-pair gap.
