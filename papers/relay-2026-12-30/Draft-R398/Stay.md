# When a changed answer can stay changed

**Daniel John Murray · Bounded Observer R398 · 30 December 2026**

[Reconstruction being tested](../Draft-R397/Spectrum.md) · [Actual repair](Repair.md) · [Finite sum proofs](Stay.lean) · [Calculations](repair.py) · [Results](repair.txt)

## 1. A test allowing arbitrary hidden mixtures

Start with a definite binary reading. Its value is called blank. Let $p_k$ be the probability of finding the opposite answer upon a **first** inspection $kT$ later. Ask for a record useful at any of the times $T,2T,\ldots,(L-1)T$, where $L\ge3$. A state can be prepared by selecting an event requiring a change. Select that event before choosing the inspection time and assume that the subsequent physical generator is the same for every delay.

Suppose (C) of [Order](../Draft-R397/Order.md) holds for the physical sign being read. Then

```math
 \boxed{\min_{1\le k<L}p_k\ \le\
 \sum_{k=1}^{L-1}\frac{2(L-k)}{L(L-1)}p_k
 \ \le\ \frac{L}{2(L-1)}.} \tag{1}
```

For two possible times the weights are $2/3,1/3$ and the ceiling is $3/4$. For a long row of possible inspection times it approaches $1/2$.

**Proof.** On one block write $v_j=g(jT)$ for the unit vectors of that question in [Spectrum](../Draft-R397/Spectrum.md). Then $2p_{|i-j|}=1-\langle v_i,v_j\rangle$, including $p_0=0$. Indeed the anticommutator divided by two is that scalar, and the initial word has a definite sign. Any mixture uses the direct sum of these vectors weighted by square roots of the initial block probabilities. Coherences between sectors do not affect these probabilities. Summing over ordered pairs of indices $0,\ldots,L-1$ gives

```math
 2\sum_{i,j}p_{|i-j|}=L^2-\left\|\sum_i v_i\right\|^2 .
```

Divide by the number of distinct ordered pairs and use positivity. [Stay.lean](Stay.lean) checks this identity and bound with the given Gram law. Only the same-label part of the representation is needed.

To attain equality at **every** nonzero lag below $L$, choose a uniform mixture of qubit rotations with angles $2\pi j/L$ per tick for $j=1,\ldots,L-1$, around an axis orthogonal to the blank sign. Each satisfies (C) for that sign. The real parts of the corresponding roots of unity sum to $-1$ at every tested lag, as claimed. This is sharp even though the ceiling is usually well below certainty.

## 2. Intervening inspections give a different limit

Now read after every tick. On one block the flips at consecutive equal intervals are independent with probability $p$. The probability of changing once on the first tick and staying changed for the next $L-2$ is
$$
 p(1-p)^{L-2}\le\frac{1}{L-1}\left(1-\frac1{L-1}\right)^{L-2}.
$$
The maximum follows by differentiation, remains true under mixing and is attainable by one appropriately chosen qubit rotation. For $L=3$ it is $1/4$. In the $x=1$ branch of [Repair](Repair.md) the corresponding probability is one. These two experiments must not be pooled. An earlier read generally alters subsequent statistics.

## 3. How to use a short sequence

Draw two distinct indices uniformly among $0,\ldots,L-1$ and wait their **absolute difference** in ticks. This implements exactly the weights in (1) without observing the device between launch and inspection. The two indices specify a single lag from the same launch. The delay choice must remain independent of the incoming system. Conditioning on a time scale chosen before that draw allows arbitrary common calibration fluctuations, provided the actual lag is the selected integer times that scale.

For $L=3$, with a certified per-trial additive success uncertainty of at most 0.02, the null success chance is at most 0.77. A fixed plan with 27 successes out of 27 has probability at most $0.77^{27}<0.001$ under that null. For the schedule reading both times, the corresponding bound is $0.27^6<0.001$ for six full successes in six launches. The product bounds hold if the conditional cap survives given every previous history. A common upper bound on the total variation error of a whole trial suffices. These are alternative plans. Selection of a plan after seeing the outcomes would change its interpretation. There is no experimental error estimate in this paper.

The test concerns a specified physical reading and its evolution. It does not bound the persistence of a parity or a sign decoded using a changing convention unless that decoded observable itself satisfies the hypotheses. [Four](Four.md) and [Encoding](Encoding.md) illustrate the distinction. [Challenge](Challenge.md) instead supplies a fresh intervention and tests a write without selecting an event sector.
