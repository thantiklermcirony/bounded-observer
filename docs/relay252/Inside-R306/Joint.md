[Reading edition](../README.md) · [R306 overview](../R306.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R306/Joint.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html)

# Steering by the complementary count

Daniel John Murray · R306 · 27 December 2026 UTC · [Guide](README.md) · [Integer replay](../../../papers/relay-2026-12-28/Inside-R306/joint.py) · [Results](../../../papers/relay-2026-12-28/Inside-R306/joint.txt)

The source can inspect 13 of 14 sites balancing a time pointer. Take $m=8$ so $M_t=15-t$ for times one to eight. There is only one inaccessible binary site. The best worst-case quantum recovery score of the [model](Model.md) lies in

$$
 \boxed{0.9245 < W_{\rm best}<0.9250 .}
$$

The bounds cover all timing laws on the eight choices and all allowed fixed-charge preparations in [Charge](Charge.md), both after 521 packets and at the limiting receiver. They improve on always counting the eighth packet by more than 0.7095 percentage points. They are at least 2.5612 percentage points below what is achievable when no timing evidence reaches the source.

## Strategy

In order from time eight down to time one, choose weights

$$
 (63045,22998,10970,2541,414,32,0,0)/100000 .
$$

Use the equal-amplitude occupation states of Charge. At time $t$ the source sees count $j=M_t-1$ with probability $M_t/14$ and $j=M_t$ otherwise. The reader knows $t$ and reads the remaining binary site, so it knows $j$ too. For each feasible pair use the conditional decoder specified by the polar factors in the replay. The score averages over every branch. One density matrix for each $j$ provides the adversarial upper bound. The eight matrices bound *every* distribution on times, including those assigning weight to the earliest packets.

## Independent checks of the two sides

There are eight observable values $j=6,\ldots,13$ and fifteen pairs $(t,j)$ with positive conditional probability $H_t(j)$. Each pair has two possible binary answer labels $b$. The Python replay uses a floating-point search only to propose witnesses. Every matrix inequality in the numerical enclosure is checked using integer products of grid representatives with real and imaginary parts in multiples of $10^{-17}$. The preceding [construction of the effects](Effect.md) has a separate rounding bound.

**Replacing approximate branches by physical ones.** For each proposed square matrix $T_{tjb}$ the checker verifies

```math
 \|T^\dagger T-\widehat E_{tb}\|_F <10^{-13},
```

where $\widehat E$ has operator error below $4\cdot10^{-20}$. Extend the polar isometry of $T$ to a unitary $U$. The branch $U\sqrt{E_{tb}}$ is physically allowed after inverting the original isometry. It differs from $T$ by less than $3.2\cdot10^{-7}$ in operator norm. To see this, for positive $A,B$ take a unit eigenvector at maximum absolute eigenvalue of $D=\sqrt A-\sqrt B$. On this vector the expectation of $A-B=\sqrt A D+D\sqrt B$ has magnitude at least $`\|D\|^2`$.

Thus for any density $X$ either the absolute trace of $TX$ or its trace norm moves by at most $3.2\cdot10^{-7}$. The true two-answer vectors of either type have Euclidean norm at most one, by $`\|\sqrt E X\|_1\le\sqrt{\mathrm{Tr}(EX)}`$ from the product bound on the two factors $\sqrt E\sqrt X$ and $\sqrt X$. Each squared score sum changes by less than $10^{-6}$. Averaging with normalized weights preserves this margin.

**Lower.** Put $w_{tj}=p_t H_t(j)$. For each count the checker forms

$$
 L_j=\sum_{tb} w_{tj}
 [a_{tjb}(T_{tjb}+T_{tjb}^\dagger)-a_{tjb}^2 I]
$$

with proposed real $a$. Since $`|z|^2\ge2a\mathrm{Re}\,z-a^2`$, the weighted contribution at that count is at least $\mathrm{Tr}(L_j X_j)$ for every input $X_j$ before the physical replacement. Subtract a proposed floor from each $L_j$ and check Frobenius residual below $10^{-10}$ against a positive product. The floor minus that residual is a lower bound. Count 13 has zero weight under the proposed strategy. The sum of the remaining bounds exceeds 0.924502.

**Upper.** At each $j$ propose a density $X_j=JJ^\dagger/\mathrm{Tr}(JJ^\dagger)$ from a rounded factor with positive trace of the product. For each $T X_j$ propose a product $AB$ with Frobenius residual below $10^{-11}$. The trace norm is at most $`(\|A\|_F^2+\|B\|_F^2)/2+10^{-10}`$ since $\sqrt{70}<10$. The sum of squared bounds over $b$, averaged over $j$ with $H_t(j)$, is below 0.924998 for every $t$. Left multiplication by the chosen unitary does not change the true trace norm. The result follows from Charge §3. Add the physical replacement margin to the upper bound and subtract it from the lower bound. The lower bound also covers the collection loss of less than $4\cdot10^{-12}$.

## Reproducing the proposals

For $j=7$ through 11, only two adjacent times contribute. Use their conditional weights at this count. Start a trial density $Y$ at $I/70$. Reverse the polar factors of $\sqrt{E_{tb}}Y$ to obtain $T$ and take $a$ equal to its trace norm. Form $G$ as the weighted sum of $a(T+T^\dagger)$ using weights normalized at $j$. Update $Y$ by conjugation with $I-c(G-\lambda_{\min}(G)I)$, normalize the trace, then mix in $10^{-6}$ of $I/70$. Use step sizes 2, 1.3, 0.93, 0.70, 0.24 respectively and 350 updates. At the other counts use near-endpoint mixtures or $I/70$ as in the script. These choices are conveniences. The two independently checked inequalities carry the result.

For the independent timing baseline [game.py](../../../papers/relay-2026-12-28/Inside-R306/game.py) applies the same argument to a single count of timing evidence, with one common input witness. That calculation uses denominator $10^6$ for its timing weights and lower comparison 0.950614 before margins. The extra individual bounds there concern a separate erasure test.

The count is a resource. Replacing it by a flag with the same probability of a correct guess need not give either value. See the [two-setting control](Boundary.md) and the [missing receipt](Flag.md).
