# Can a short test detect a missing part of the law?

**R168 · Exact closure of a chosen set of readings**

[Overview](README.md) · [Five-site model](Wire.md) · [Forecasting from both ends](Forecast.md) · [Lean](Memory.lean) · [Checks](Checks.md)

Suppose a model keeps only what a specified instrument can read. After every tick it discards everything else. If it predicts the next reading perfectly, can that replacement be repeated indefinitely?

There is a two-tick answer under a symmetry assumption. Without that assumption even a perfect two-tick match can mislead the observer.

## 1. The test

Work in a finite real inner product space of observables, for example with the stationary second-moment inner product in [the propagation bound](Front.md). Let $P$ be orthogonal projection onto the visible linear space $V$, and $T$ the update on observables. Assume $`T=T^*`$ in this **same** metric. This is stronger than invariance of the reference state. Write $C_k=PT^kP$ on $V$. Then

```math
C_2-C_1^2=PT(I-P)TP=((I-P)TP)^*((I-P)TP).
```

For each visible $v$ the diagonal difference is

```math
\langle v,T^2v\rangle-\langle v,TPTv\rangle
=\|Tv-PTv\|^2.
```

The left side compares an uninterrupted return with the return calculated by composing the complete one-step visible map twice. A physical interruption implements the same test only when that operation actually induces $P$. The right side measures the part lost in replacing the full update by the visible one.

**Closure criterion.** If the return differences vanish for a spanning set, every one of those vectors stays in $V$ after updating. Linearity gives $TV\subseteq V$. Thus $C_k=C_1^k$ for all $k$. Conversely, equality at all lengths includes length two. For a menu of steps satisfying the assumptions with the same $P$, check each step twice in isolation. If each passes, induction gives exact agreement for every word of those steps. Any extra intervention has to preserve visibility as well, or be included in the tests.

This establishes a prediction statement for the specified space. It does not mean that hidden quantities cease to exist or have no other observable effects. In particular, one zero return difference alone need not certify closure of the whole space. One strictly positive difference suffices to refute it.

## 2. Accumulation of small errors

Suppose the steps are contractions. For step $j$ put $`\epsilon_j=\|(I-P)T_jP\|`$, the square root of the operator norm of the positive return defect. The sum of the measured diagonal differences on an orthonormal basis bounds $\epsilon_j^2$ above. Start with a visible vector of norm at most one. Propagate in the order of action on that vector. Let $h_j$ be the norm of the full vector's hidden part and $g_j$ the discrepancy between its visible projection and the reduced evolution.

Both start at zero. By contraction, the hidden part already present contributes at most $h_j$ to the next hidden part. The new contribution has norm at most $\epsilon_j$. The return block is the adjoint of the escape block, so

$$
h_{j+1}\le h_j+\epsilon_j,\qquad
g_{j+1}\le g_j+\epsilon_j h_j.
$$

Summing yields $`2g_m\le(\sum_{j<m}\epsilon_j)^2-\sum_{j<m}\epsilon_j^2`$. The time horizon matters even for a tiny return defect. [Memory.lean](Memory.lean) proves the return identity, its zero case, exact propagation under switching given the visible tests and the scalar error induction. The norm estimates and application to a specific instrument are analytic steps.

## 3. What fails without symmetry

Cyclically permute three independent fair signs. Retain the constant and the first sign. For the centered sign, one- and two-step returns are both zero, agreeing with the compressed prediction. At step three the original sign returns perfectly. The stationary reference, finite dimension and even exact reversibility by an inverse are insufficient. Here $`T^{-1}=T^*`$ but $`T\ne T^*`$.

If the actual adjoint step can be implemented, the replacement test uses $`PT^*TP-(PTP)^*(PTP)`$. Its factorization is valid for any $T$. Assuming access to the adjoint inserts a new experimental resource.

## 4. A calibrated inference

For the five-site [wire](Wire.md), use the real symmetric one-body matrices with the Frobenius inner product and let $P=D$ keep the diagonal. A visible matrix unit $E_{jj}$ corresponds to writing at $j$ against an otherwise uniform background. A reading at $i$ gives a contrast, the difference of the probabilities of finding that site occupied under the two possible writes. The sequence here compares fresh runs of different durations. Reading on every tick can itself erase the missing information.

The update is $W_r=K_r G K_r$, with $K_r=D+x(I-D)$ and $x=(1-r)^2$. Its visible one-step map is independent of $r$. Its hidden block on visible inputs is $x(I-D)GD$. The [exact enumeration](five.txt) therefore gives the two-step **return contrast at the sender**

$$
\langle E_{00},W_r^2 E_{00}\rangle
=\frac{26605}{28561}+\frac{363}{57122}(1-r)^4.
$$

At $r=0$ this is $317/338$. At $r=1$ only the first term survives. Within this calibrated family the return uniquely identifies $r$ by a fourth root. An observed interval incompatible with the allowed range rejects the joint assumptions at that precision. An interval covering both endpoints cannot select either law. In particular, high numerical precision in the model supplies no precision in the apparatus.

Put $B=363/57122$. If two candidates differ in return by $\Delta$ in absolute value, their $x$ values differ by at most $\sqrt{\Delta/B}$. The operator norm difference of the steps is at most twice that difference by expanding $K G K$. Telescoping bounds their contrast separation at tick $t$ by $2t\sqrt{\Delta/B}$. This conservative bound can become useless rapidly. The [endpoint forecast](Forecast.md) uses a different method to make a later decision with explicit tolerance.

A positive defect can arise from a classical hidden record too. Its direct meaning is failure of the chosen repeated compression. Identifying the lost quantity as quantum phase here uses the specified gates and the preparation model.
