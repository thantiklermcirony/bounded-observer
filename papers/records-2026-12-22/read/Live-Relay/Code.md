[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Code.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When can the relative entropy be used to send a message?

[Guide](README.md) · [Optical bound](Area.md) · [Bit test](Quantum.md)

The number in [Area](Area.md) is the relative entropy $S$ of a restricted coherent input state $\rho$ against the restricted vacuum $\sigma$. Logs are natural throughout. Here we make the distinction between that number and communication explicit.

## 1. An upper bound on readable information

Give each symbol an input state $\rho_i$ with the same reference state $\sigma$ and $`D(\rho_i\|\sigma)\le S`$. The reader may use a common uncorrelated apparatus. Suppose the final measurement pulls back to a measurement on the incident interval algebra, with no additional information supplied by the source or geometry. For its output distributions $P_i$ and the reference output $Q$, monotonicity of relative entropy implies

```math
 I(\text{symbol};\text{output})+D(\bar P\|Q)
 =\sum_i p_i D(P_i\|Q)\le S,\qquad \bar P=\sum_i p_i P_i .
```

The equality follows by splitting the logarithm through the average distribution. Thus a binary equal-prior decision with success $p\ge1/2$ requires $\log 2-H_2(p)\le S$, with $H_2$ the binary entropy in nats. This follows by conditioning on the binary error flag. The upper bound also applies additively to product inputs over independent trials, even if the final measurement is collective. See the related communication question in [Bousso](https://arxiv.org/abs/1611.05821).

The opposite signs in [Equations](Equations.md) have the same mean stress at all times. This removes a particular gravitational side channel. It does not prove that a local detector achieves the information bound.

## 2. What would suffice to approach the number

Here is a conditional coding argument. It prices neither the number of independent field species nor the apparatus for collective decisions. Fix the incident pulse, including its stress, and take $n$ independent repetitions. Give each repetition $M_n$ independently addressable, identical incoming modes. Send symbol $i$ by exciting slot $i$ with $\rho$ in every repetition and leaving the other slots at $\sigma$. Every symbol has the same excess flux because one and only one slot is excited. The reference is the product vacuum. Each word has relative entropy $nS$ against that reference.

Use the independent-state case of the quantum Stein lemma for normal states on a von Neumann algebra with finite relative entropy, for example the singleton alternative in [Gao, Theorem 1.2](https://arxiv.org/pdf/2610.02134#page=3). For any exponent $`b<S`$ the tests on $n$ copies can have false alarm probability at most $e^{-nb}$ under $\sigma^{\otimes n}$ and a miss probability tending to zero under $\rho^{\otimes n}$. The vanishing miss formulation follows by diagonalizing over successively smaller fixed tolerances. This step uses a mathematical testing theorem, with no bound on the hardware cost.

Take $M_n=\lfloor e^{nR}\rfloor$, $`0<R<b`$. Apply the test to each slot across the repetitions. Tests of distinct slots commute. Declare success only on a unique positive outcome. The total error is at most the miss probability plus $(M_n-1)e^{-nb}$ by the union bound. It vanishes, giving rate $R$ nats per repetition. In this idealized family, rates can approach $S$ across growing resources.

## 3. The missing bill

The construction increases the number of separately addressable modes exponentially with the block length. It assumes a common vacuum, a fixed gravitational response to the same excess stress for all slots, no metric dependence of the decoding algebra across symbols, storage across repetitions and unrestricted collective tests. Vacuum effects of additional species, the gravitational stress of a reader and the time available before the rays meet are excluded. A hard limit of $d$ perfectly distinguishable final outcomes would already impose $nR\lesssim\log d$ for small error, by the entropy of the outcome.

Consequently the high-slope example in [Area](Area.md) is **not** a demonstration of a self-contained observer sending more than a quarter-area allowance. It locates precisely which idealized input comparison can fail. An additional survival or resource condition may restore a bound even when the input comparison fails.
