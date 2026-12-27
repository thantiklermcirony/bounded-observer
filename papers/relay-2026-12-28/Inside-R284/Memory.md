# What an extra memory changes

[Guide](README.md) · [Lower bound](Neighbors.md) · [Full measurements](Horizon.md) · [Construction and detailed proofs](history.py)

For every **fixed** window length $K\ge2$, the smallest trace distance to the common phase average achievable by a stationary width-$`D`$ apparatus with arbitrary finite neutral memory is of order $(D+2)^{-6}$ as $D$ grows. One can simultaneously match every count probability in that window. The design may depend on $K$. The [lower bound](Neighbors.md) prices the entire energy range. This page explains why an upper bound of the same order is possible.

## One state at each charge

After a fresh unit arrives, emit the triplet letter with $1-s$ pairs and update $x$ to $x+s$ for $s=-1,0,1$. The ideal step probabilities are $p=(1,2,1)/4$. Take the positive square roots of the transition probabilities as amplitudes. Different starting charges ensure orthogonal columns. Start with the stationary diagonal law.

With $L=D+2$ label the levels by $`1\le x<L`$ and set $h(x)=[x(L-x)]^4$, zero outside. Let $P$ be the walk with weights $p$ killed at the boundaries. The transition rule and stationary law are

$$
 T_{xy}=P_{xy}h(y)/(Ph)(x),\qquad
 \pi_x\propto h(x)(Ph)(x).
$$

Each pair of histories with the same endpoints differs only in a middle factor $\sqrt{h/(Ph)}$. This varies by order $L^{-3}$ per site in the bulk, and the detector sees a squared difference. For the adjacent flag, $L^6 f\to25415/28$. The cost is a stay probability above one half by approximately $17/(7L^2)$ and a full two-output trace distance approximately $51/(14L^2)$. This device passes the phase test much more often than its count statistics would suggest.

Now insist on the exact one-contact law. In a stationary three-letter isometry with **one state per charge and no extra memory**, let $b$ denote the conditional mean step at a level and put $M=E b^2$. Stationarity of charge squared gives $E[(x-E x)b]=-1/4$. Thus $M\ge1/(4D^2)$. Reversibility of the resulting path chain gives adjacent count covariance $-M$. Consequently the trace distance is at least $M/2$ using the bounded squared two-step displacement divided by four. The flag also satisfies $M\le3\sqrt f$ by the two return paths and detailed balance, so $f\ge1/(144D^4)$. Both orders are attainable. The [proof and examples](chain.py) cover varying stay rates, endpoint estimates, a sharper clamped-beam limit for constant stay, and saturation of the count variance. [Replay](chain.txt)

## A stationary source with neutral memory

The extra register carries a cyclic time label, a choice of two walks and a nonorthogonal record of recent steps. The same controlled isometry acts at every contact. Its stationary state randomizes the origin of the cycle. There is no chosen observation boundary, fresh random reset or record of the absolute pair phase. Neutral controls, preparation, and a tick for each fresh input remain resources.

The [full proof](history.py) has four essential steps.

1. Use $h(x)=[x(L-x)]^8$. Give each step amplitude squared proportional to $p_s h(x+s)\exp(\lambda_t s)$ at the current level. One chain has zero bias. The other uses $\lambda_t=(16/L)\cos(2\pi t/M)$ on an even period $M$ asymptotic to $\epsilon L^2$. For fixed sufficiently small positive $\epsilon$, the chains have opposite one-site count biases. Mix their stationary laws to obtain exactly the desired counts. A drift bound for $x^{-4}+(L-x)^{-4}$ controls the rare approaches to the endpoints.
2. The residual errors of the neighboring count moments are of order $L^{-3}$ or smaller. Reweight the next step by products of centered features of the previous and next steps. Centering preserves the stationary distribution on the context and previous letter. The response tends to an invertible covariance product. A small linear correction removes the errors exactly while retaining nonnegative probabilities.
3. At a context use a normalized ket $m_j$ whose components are the square roots of the corrected next-letter probabilities given previous letter $j$. Emit the letter and update to its new context ket. This preserves inner products because summing the products of the two transition amplitudes gives the incoming Gram matrix. The apparatus can retain information about the past without leaving orthogonal labels that would erase the phase comparison.
4. For equal total count, divide each final amplitude vector by its ideal amplitude. These vectors have mean squared norm one by count calibration. Their differences have mean squared norm $O(L^{-6})$. All entries are real, so one minus the averaged inner product equals half the mean squared difference. The resulting two-output trace distance lies between $f$ and $3f$.

For a longer fixed window center the endpoint features conditional on each middle word. Each correction preserves the shorter distributions and fixes one longer distribution. The memory ket now holds square roots of the next $K-1$ word probabilities. After $K-1$ common letters the starting histories agree, so appending another letter preserves the Gram. This costs up to $3^{K-1}$ neutral components per context. The finite period and the constants can depend on the window. The construction provides no uniform bound for growing $K$.

## What actually ran

| Width | Calibrated outputs | Count words | Trace distance |
|---|---|---|---|
| 22 | 2 | 9 | 0.00032062 |
| 46 | 2 | 9 | 0.00000557 |
| 46 | 3 | 27 | 0.00002364 |
| 46 | 4 | 81 | 0.00006049 |
| 126 | 2 | 9 | 0.00000001549 |

Each row uses its own source. The [two-site replay](history.txt) and [longer windows](longer.txt) used $\epsilon=0.04$ and directly verified the required sign and normalization conditions at the tested sizes. The [longer-window code](longer.py) checks every word, every active memory Gram and stationarity to tolerance. These finite checks complement the asymptotic argument, which chooses a sufficiently small fixed $\epsilon$ without identifying the largest allowed value.

This is an existence result for conserving quantum operations. It does not price the preparation of the neutral register, impose a local two-body Hamiltonian, or claim that an unobserved phase actually exists. The apparatus mimics the outputs without supplying that phase.
