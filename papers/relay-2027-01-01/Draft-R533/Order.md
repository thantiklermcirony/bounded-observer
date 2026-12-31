# An exact supply of questions from two unknown sharp controls

**Bounded Observer R533 · Mathematical draft**   
[One bit](Switch.md) · [Lean operator proof](Order.lean) · [Exact arithmetic](count.py) · [Matrix checks](order.py)

## 1. Protocol

Use the sign and record rules of [Switch](Switch.md). Alternate two fixed reflections $A,B$, starting at $A$, for $t+1$ readings. Write a one at each change of sign and zero at each repeat, making a string $w$ of length $t$. Retain the initial sign and let $k$ count changes. There are $N_k=\binom tk$ strings in that class.

Fix $M$ possible questions. In a fixed ordering of the class, make $\lfloor N_k/M\rfloor$ complete groups of $M$ consecutive strings. If the string lies in a complete group, emit its position within that group. Otherwise emit nothing. The initial sign, $t,k$, and the group number can all be public. The full string and any unused working records stay private. A position is equally likely conditional on release even when an observer can inspect the entire returned carrier.

**Theorem.** This prescription gives an exact uniform question whenever it emits, for every pair of reflections on the full carrier, every launch and every retained reference carried along by the model. It maximizes the probability of emitting by the deadline among deterministic functions of the prescribed alternating readings required to work exactly for every unknown pair and launch. The result also covers adaptive stopping before the same deadline when only these two sharp reads are available and repeated identical reads have no effect. No independent coin, angle estimate or source reset occurs in this construction. We do assume the stated branch rule and an isolated controller that can retain and process ordinary outcomes. Cold starts, discarded paths and failed releases must be counted.

## 2. Why the state left behind has no copy of the answer

Define the two operators

$$
T=(A+B)/2,\qquad S=(A-B)/2 .
$$

They anticommute and $T^2+S^2=I$. If the current vector has $A$ sign $a$, a $B$ reading that repeats the sign acts as $aT$ and one that changes it acts as $aS$. On switching back the roles reverse and the change operator picks up a minus sign. Thus, writing $P_a$ for the initial projection, the **full branch map** is

$$
K_{a,w}=\pm T^{t-k} S^k P_a .
$$

An adjacent interchange of unlike factors changes only a sign. The assertion concerns maps on the whole space. It survives a coherent superposition of sectors and an arbitrary prior extension on which the same operator identities hold. The inner signs themselves are recorded classically. Comparing raw paths by a later coherent mixing of their private records is a different experiment.

[Order.lean](Order.lean) proves the identity up to sign for any permutation of the change list, using only the algebra of two involutions in a possibly noncommutative ring. Each projected factor there is multiplied by two, the same overall scalar at fixed length. In particular any common continuation multiplies two equal-class branches into vectors with equal squared norms. The probability and the entire returned state agree across the complete group. This is why assigning one label per position works even with an entangled memory.

## 3. Yield and the matching upper bound

Set $Z=S^2$, a positive contraction commuting with $A,B,T,S$. The distribution $\mu$ of $Z$ on the launch means its spectral measure, which includes the weights of different invariant sectors. Then the probability of issuing **no** question is exactly

```math
F_{t,M}=\int_0^1 f_{t,M}(p)\,d\mu(p),\qquad
f_{t,M}(p)=\sum_{k=0}^t \left(\binom tk\bmod M\right)p^k(1-p)^{t-k}.
```

Indeed $`K_{a,w}^*K_{a,w}=P_a(I-Z)^{t-k}Z^k`$. Sum over both first signs. Here $p$ is the change probability within a sector. The unconditional signs need not be independent. Commuting sectors have $p=0$ or $1$ and never emit for $M>1$.

For the upper bound use a two-level launch of definite first sign with $A=\mathrm{diag}(1,-1)$ and $B=(1-2p)A+2\sqrt{p(1-p)}X$ where $X$ exchanges the two coordinates. Any $`0<p<1`$ is allowed. Each change list has probability $p^k(1-p)^{t-k}$. For any two labels subtract their total probabilities. Exact universality makes this difference zero at every $p$. Divide by $(1-p)^t$ to obtain a polynomial in $p/(1-p)$. All coefficients vanish, so each label is used the same number of times **within every class**, separately at each first sign. At most $M\lfloor N_k/M\rfloor$ of the lists in that class can release. The construction attains all these bounds at once. This argument needs an unknown pair or at least a continuum of possible change probabilities. At a known calibrated mutually unbiased pair one can simply use all the switch outcomes, under the appropriate limited access contract in [Echo](Echo.md). They need not be private against inspecting the final carrier.

A deterministic early stop can be padded by further alternating measurements while ignoring their answers. This preserves the probability of each label and proves the same deadline upper bound. One can also attain the bound at **every** deadline with a single stopping rule. At each step group only surviving strings by current count $k$ and remove all complete multiples of $M$ in each class. The surviving counts obey Pascal addition modulo $M$, hence are exactly $\binom tk\bmod M$. New groups at each stopping time have equal branch maps up to sign, so announcing the stopping time is harmless. To operate online, rank survivors recursively. With count $k$ append a repeat by retaining the old rank. Append a change from count $k-1$ by adding the preceding number of repeat extensions into count $k$. There are at most $2(M-1)$ extensions. Remove a full block if present and subtract $M$ from the remaining ranks. This classical logic does not erase its physical history for free.

## 4. Deadlines at sixteen input bits

The R532 parity experiment uses two sixteen-bit masks and one of 64 labels, or 38 bits. Adding a fresh sixteen-bit source word makes 54 bits. The table counts **readings**, including the initial one. The first column gives the minimum for any positive chance at interior $p$. Other columns give the first reading count reaching at least 99% success at that fixed sector, with the universal unknown-pair rule.

| Requested bits | First possible | $p=1/2$ | $p=1/4$ | $p=1/10$ |
|---|---:|---:|---:|---:|
| 1 | 3 | 9 | 19 | 45 |
| 16 | 20 | 27 | 41 | 93 |
| 38 | 43 | 50 | 74 | 150 |
| 54 | 59 | 66 | 96 | 197 |

There is no finite universal deadline attaining 99% over all possible pairs. For the 54-bit choice and 73 readings in the balanced sector, the exact issue probability is $65531/65536$, or about **99.9924%**. With 57 readings and 38 bits it is $262127/262144$. Neither number includes a physical error allowance.

## 5. Predicting yield from one short experiment

The [three-step echo](Echo.md) gives $`\epsilon=\int(1-2p)^2\,d\mu(p)`$, twice the endpoint repeat probability minus one. If the corresponding unsplit pulse is available its repeat probability gives $\epsilon$ directly. A mean rate does not identify the distribution of sectors. For example a mixture of endpoint and balanced sectors can share the same echo as an entirely interior pair while having a permanently silent component.

Nevertheless exact rational inequalities give

$$
F_{56,2^{38}}\le\frac{17}{262144}+\frac{1801}{1000}\epsilon,
\qquad F_{72,2^{54}}\le\frac{5}{65536}+\frac{2317}{1000}\epsilon .
$$

At $\epsilon\le1/256$, the second design issues with probability above 99.08%. For a stable pair with independent calibration launches, zero pulse repeats in 1,177 calibration trials has probability below 1% if $\epsilon\ge1/256$. This optional forecast needs stability. Fairness on actual successful runs follows from the operation identities, independently of the forecast.

**Reproducible inequality certificate.** Substitute $p=(1-z)/2$ in $f$. Symmetry cancels all odd powers, leaving a polynomial $g(e)$ in $e=z^2$. To prove $g(e)\le g(0)+c e$ on $[0,1]$, check the polynomial $c-(g(e)-g(0))/e$, with removable value at zero. For coefficients $a_i$ and degree $d$, its Bernstein coefficients are $\sum_{i\le k}a_i\binom ki/\binom di$. This identity follows by expanding the binomial probabilities, or taking the expectation of the number of $i$-subsets of $d$ trials that all succeed. Nonnegative coefficients suffice. When needed bisect the interval. Repeated adjacent averaging gives the two new coefficient lists by splitting each trial into an equal mixture of two endpoint trials. [count.py](count.py) uses exact rational arithmetic and needs six subintervals in each case. Direct substitution at $e=4723/10000$ and $3563/10000$ respectively shows that neither slope with fixed intercept can be reduced by as much as 0.001. [Transcript](count.txt)

## Prior methods and scope

The conditional change-count law appears in [Marriott and Watrous, Quantum Arthur–Merlin Games, pp. 10–12](https://arxiv.org/pdf/cs/0506068#page=11). Universal equal-count grouping and its deadline converse are related to classical work by Elias and [Seroussi and Weinberger, Optimal algorithms for universal random number generation from finite memory sources](https://arxiv.org/abs/1412.2192). [Liu et al.](https://arxiv.org/abs/2401.06472) study intrinsic randomness in a different sequential scenario. Here the equalities are checked on the full returned maps and used to supply an observer's own subsequent tests. No priority claim is made. A perfect histogram from an uncharacterized apparatus cannot certify the physical model.
