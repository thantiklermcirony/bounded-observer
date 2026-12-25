[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R132/Record/Supply.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# How long can a finite supply hide a broken copy rule?

**R132 · Exact finite limit and a closed charge model**

[Record theorem](README.md) · [Earlier bound](Finite.md) · [Computation](../../../../papers/signal-2026-12-25/Inside-R132/Record/supply.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R132/Record/supply.txt)

The test need not wait for an infinite number of marks. With exact mean readings there is a best possible bound using the measurements available out to a specified radius. A finite reader with a compensating charge supply attains it.

## A sharp finite test

Suppose $0\le F_j\le B$ on $-N\le j\le N$, $N\ge2$. As before let $G_j=(F_{j+1}+F_{j-1})/2-F_j$ be the first charge change, $R_j=(G_{j+1}+G_{j-1})/2-G_j$ the excess of the second over the first, and $g=G_0$. If $R_j\le0$ throughout $|j|\le N-2$, then

```math
-\frac{B}{N^2}\le g\le\frac{B}{\max_{1\le m<N} q_m},\qquad
q_m=\frac{m(N-m)(mN+1)}{N^2-1}.
```

**Both limits are attainable.** For example, with $g=B/10$, radius eight still permits the copy rule but radius nine forces a violation. That means at most 19 means from $-9$ to 9, covering 15 possible centres. This improves on the sufficient radius twelve in [the earlier estimate](Finite.md).

### Proof

Symmetrize to $f_k=(F_k+F_{-k})/2$. The centre cost and interval constraints are preserved. Write $h_k=(f_{k+1}+f_{k-1})/2-f_k$ and $d_i=h_{i-1}-h_i$ for $`1\le i<N`$. Concavity and evenness of $h$ say exactly that these drops are nonnegative and nondecreasing. Summing twice gives

$$
f_k=f_0+k^2g-\sum_{i=1}^{k-1}(k-i)(k-i+1)d_i.
$$

The negative lower bound on $g$ follows at once from $0\le f_N$ and $f_0\le B$. For the upper bound let $T_k=k(k^2-1)/3$, the sum of the coefficients of $d_i$. For $k\ge2$ divide the coefficients by $T_k$ to get a probability distribution. The mass at indices $i\ge a$ is $T_{k-a+1}/T_k$ for $1\le a\le k$, zero beyond. It increases weakly with $k$ since $T_{k+1}/T_k=(k+2)/(k-1)$ decreases for $k\ge2$. Thus the average of the nondecreasing $d_i$ cannot decrease. Equivalently expand each drop into its successive nonnegative increments and compare their tail weights.

With $\lambda=T_m/T_N$, this gives

$$
f_m\ge(1-\lambda)f_0+\lambda f_N+(m^2-\lambda N^2)g.
$$

This also holds with equality for $m=1$. The coefficient of $g$ simplifies to $q_m$. Use $f_m\le B$ and the nonnegative endpoints. For sharpness take $f_k=B(1-k^2/N^2)$ for the negative limit. For the positive one take $f_k=g q_k$ on $0\le k\le N$ and reflect, with $g=B/\max q_m$. This has constant drops $d_i=3gN/(N^2-1)$ and both endpoints zero. The second-copy excess at the centre is nonpositive and all other tested excesses are zero. Scaling the examples toward zero realizes all intermediate values.

### Allow a finite tolerance

If $R_j\le\epsilon$ with $\epsilon\ge0$, subtract $\epsilon C_k$ from $f_k$, where $C_k=k^2(k^2-1)/6$. Its fourth centred difference divided by four is one and its initial first cost vanishes. The endpoint interpolation inequality did not use positivity, so applying it to the corrected sequence gives

```math
B\ge q_m g-\epsilon\, m(m^2-1)(N-m)/6,\qquad
g\ge-B/N^2-\epsilon(N^2-1)/6 .
```

For $m\ge2$ a positive value of $6(q_m g-B)/(m(m^2-1)(N-m))$ therefore forces at least that much excess at some tested centre. No optimality is claimed for this noisy bound. Use the uncertainty allowances in [Finite](Finite.md) before applying it to measured means.

## Put the writer and supply in the same system

Use $2N+1$ orthogonal labels $j=-N,\ldots,N$. Give the target level $j$ charge $F_j$, the supply label $j$ charge $B-F_j$ and each state of a fresh binary memory zero charge. Allow distinct labels at equal charge. The matched states

$$
|j\rangle_{\rm rel}=|j\rangle_{\rm target}\otimes |j\rangle_{\rm supply}
$$

all have total charge $B$. Cycle these joint states by one step with a unitary $U$ and use identity on the orthogonal complement. This commutes with total charge. Control $U$ and $U^{-1}$ by the two memory states as in the [original operation](README.md). The entire unitary commutes with total charge, including on superpositions. An increase of target charge is paid exactly by the supply. No external translation of target charge is required in this model.

Starting from label zero, coherent shifts prepare every indicated launch. A projective comparison of target charge commutes with total charge. On each coherent label it gives a deterministic reading. The two unread-copy means can be reconstructed from the five neighbouring readings, or estimated by averaging the marked trials. The **total** charge never varies. A meter of total charge alone is blind to the effect.

Is a record really possible? On Fourier states of the matched labels, $U$ has phases $2\pi k/(2N+1)$ up to sign. The controlled operation leaves such a state unchanged while putting its relative phase in the memory. Two alternatives have memory overlap $\cos(2\pi(k-l)/(2N+1))$. Odd length ensures distinct labels never give overlap of magnitude one. Fresh copies make each distinct pair progressively more distinguishable. A memory need not identify the initial charge label. The quantity recorded is a relative phase, while the price is assessed on translated charge preparations.

With the positive extremizer above the inequality even holds on **every** coherent superposition supported on the tested centre labels. Charge is diagonal and translations permute labels, so each excess is a convex combination of the labelled excesses. At the seam of the finite cycle the rule fails. This realizes the sharp counterexample with exact conservation. It also shows why repeating a test near just one starting point can be misleading.

We assumed access to the matched subspace, coherent control within a degenerate energy sector, readable subsystem charge, fresh blank memories and arbitrary level engineering. Charge is the one quantity conserved here. No claim is made about time needed, reset work, a universal supply spectrum, or the existence of such a writer in an Einstein cell. In particular, this construction alone does not give the radiation meter access to the target rather than the total. That distinction is the next test.
