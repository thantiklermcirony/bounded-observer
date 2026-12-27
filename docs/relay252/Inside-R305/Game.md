[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Game.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# A private deadline for one irreversible count

Daniel John Murray · R305 · 27 December 2026 UTC · [Guide](README.md) · [Model](Ring.md) · [Recovery](Recovery.md) · [Integer checks](../../../papers/relay-2026-12-28/Inside-R305/game.py) · [Result](../../../papers/relay-2026-12-28/Inside-R305/game.txt)

A source commits to any 70-dimensional input, possibly entangled with a reference. It knows the reader's strategy. The reader independently chooses **one** of the first eight outgoing packets to count in the occupation basis. The other packets remain coherent. There is no earlier intervention. The reader uses the time and count in a final joint recovery, without access to the reference. The score is the probability of passing the projector onto the original joint pure state, averaged over every branch. The examiner chooses the input to minimize this probability.

The eight-packet deadline limits when the reader must make a record. The receiver can still collect 521 packets. This is the eight-ticks-per-beat law specified in [Ring](Ring.md). There is no return trip and no inverse evolution of the emitting body.

| Strategy | Lower bound on best worst-case fidelity | Upper bound |
|---|---:|---:|
| Pick a fixed packet through eight | 0.917404 | 0.917405 |
| Pick privately from any distribution through eight | **0.950612** | **0.950620** |

The fixed optimum is attained at packet eight. One strategy attaining the private lower bound draws times 4, 5, 6, 7 and 8 with weights **13,954, 92,169, 211,001, 223,022 and 459,854 per million** respectively. The replay constructs a different recovery for each time and answer. It verifies a single adversarial input that upper bounds *all* independent timing laws and recoveries. The intervals cover both the 521-packet and infinite versions. They leave open the exact optimizer and its uniqueness.

The cost includes a private timing choice. This particular strategy can identify the selected time in three binary cells plus a cell for the answer. Generating the probabilities and implementing a joint decoder have further costs. When the examiner can choose a different input after learning the time, randomization cannot beat the best fixed packet. If the deadline is dropped a nearly empty later packet makes the test much easier. No universal advantage for random observation is asserted.

## 1 · Where the advantage comes from

Let $E_{t1}=E_t$ be the click effect on the input when only packet $t$ is counted and $E_{t0}=I-E_t$. Temporarily grant access to the remaining body as in Ring. Define

```math
 f_t(X)=\sum_{b=0}^1\|\sqrt{E_{tb}}X\|_1^2,
```

where $X$ is the input density matrix obtained by tracing out its reference. By [Recovery §1](Recovery.md), at timing distribution $p$ the optimum worst score is $\min_X\sum_t p_t f_t(X)$. A second finite convex minimax interchange therefore gives

$$
 V=\max_p\min_X\sum_t p_t f_t(X)=\min_X\max_t f_t(X).
$$

The fixed-score benchmark is $\max_t\min_X f_t(X)$. The orders can differ. Each count can have a different most vulnerable state. One state must now challenge all counts at once. The advantage is strict exactly when the sublevel sets $`\{X:f_t(X)\le v_{\rm fixed}\}`$ have empty common intersection, by compactness. No statement about the shape of space is used.

The same test generalizes. Define $`C_t(s)=\{X:f_t(X)\le s\}`$. If these sets have empty intersection, already a subfamily of at most $K^2$ does by the finite-dimensional Helly theorem on the trace-one Hermitian affine space of real dimension $K^2-1$. Taking $s$ up to $V$ from below and extracting a constant subfamily from a finite list gives an optimal schedule supported on at most $K^2$ packet choices, even when the deadline is much larger. This upper bound need not be sharp.

## 2 · Two witnesses suffice

The numerical search is a way to find witnesses. Its convergence is immaterial to either bound. The integer calculations below use exact rational arithmetic on rounded proposals, **without** rounded matrix products after constructing the effects.

For every time and bit propose a square complex matrix $T_{tb}$ with real and imaginary parts multiples of $10^{-17}$. Write $\widehat E$ for the [integer effect](Effect.md). The replay checks

```math
 \|T^\dagger T-\widehat E\|_F<10^{-13}.
```

By [Effect](Effect.md) the discrepancy with the true effect in operator norm is below $1.01\cdot10^{-13}$. Extend the polar factor of $T$ to a unitary $W$ and write $T'=W\sqrt E$. Then $T'$ is achievable by a conditional recovery after undoing the original branch isometry. The operator distance to $T$ is below $3.2\cdot10^{-7}$ by the square-root inequality proved in [Delay](Delay.md).

For each density matrix $X$ either $|\mathrm{Tr}(TX)|$ or $`\|TX\|_1`$ changes by at most this amount, by trace norm duality or the product inequality. The true two-component score vector has Euclidean norm at most one by Cauchy–Schwarz for Schatten norms, $`\|\sqrt E X\|_1\le\|\sqrt E\sqrt X\|_2\|\sqrt X\|_2=\sqrt{\mathrm{Tr}(EX)}`$. Thus each squared score sum changes by less than $10^{-6}$, since $\sqrt2(3.2\cdot10^{-7})(2+\sqrt2(3.2\cdot10^{-7}))<10^{-6}$. This covers the upper and lower tests separately.

**Lower.** With the displayed timing distribution and proposed real coefficients $a_{tb}$ form the Hermitian matrix

$$
 H=\sum_{tb}p_t\left[a_{tb}(T_{tb}+T_{tb}^\dagger)-a_{tb}^2 I\right].
$$

Every $X$ gives $\sum_{tb}p_t|\mathrm{Tr}(T_{tb}X)|^2\ge\mathrm{Tr}(HX)$ by the nonnegative squared distance from $a_{tb}$. The integer residual against a proposed $LL^\dagger$ for $H-0.950614I$ is below $10^{-10}$ in Frobenius norm. Hence the achieved ideal score is at least $0.950614-10^{-10}-10^{-6}$. Transferring the remaining body to actual light costs at most $4\cdot10^{-12}$ by [Recovery §5](Recovery.md). This proves the printed lower bound.

**Upper.** A rounded matrix $J$ defines a genuine density $X=JJ^\dagger/\mathrm{Tr}(JJ^\dagger)$, with positive denominator checked. For each of the 16 branches the script proposes a product $LR$ for $TX$, checking Frobenius residual below $10^{-11}$. Therefore

```math
 \|TX\|_1\le(\|L\|_F^2+\|R\|_F^2)/2+10^{-10}
```

by the product inequality and $\sqrt{70}<10$. The sums of squares of these bounds are below $0.9506185$ for all eight times. Add $10^{-6}$ for the effects and use this common input in the variational formula. Granting the body only helps, proving the claimed upper bound for actual light too.

**Fixed schedules.** For each packet, Rayleigh quotients of rounded trial vectors give $l_t<0.0110110$ and $h_t>0.4033502$ for the smallest and largest eigenvalues of $E_t$. At packet eight, positive-factor residuals below $10^{-11}$ for $\widehat E_8-0.01101096I$ and $0.40335025I-\widehat E_8$ imply $l_8>0.01101095$ and $h_8<0.40335026$. Insert the endpoints into [Recovery §3](Recovery.md). Widening the angle can only lower the fidelity. The script compares the radicals by squaring twice with signs checked. The endpoints give about 0.91740485 and 0.91740477 respectively, with ample room for finite collection. For the first seven packets the script additionally checks $h_t>0.50$, putting all seven below 0.89. The upper bound on all times alone suffices for the advantage.

## 3 · Reconstructing the search

Start with $X=I/70$ and equal weights on the last five candidates. Reverse the polar factors of $\sqrt{E_{tb}}X$ and use these rotations on $\sqrt{E_{tb}}$ for $T_{tb}$. Let $a_{tb}$ be the corresponding trace norm. Add $`5(f_t(X))_t`$ to the weights and project onto the simplex. Form $G=H+(\sum_{tb}p_t a_{tb}^2)I$. Replace $X$ by the trace normalization of $DXD^\dagger$ with $D=I-2.55(G-\lambda_{\min}(G)I)$, then mix in $10^{-8}$ of the maximally mixed state. After 900 steps form proposals at the resulting state. The simple rational weights are fixed in the checker. The upper test includes times one through three even though the final search omitted them. The exploratory [fair two-time strategy](Delay.md) illustrates why changing the rotations matters.

The irreversible record here is a precise observer restriction added to a specified quantum law. The result prices that restriction. It does not derive why nature would choose this law, this instrument or this deadline.
