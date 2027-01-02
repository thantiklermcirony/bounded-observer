# A work cycle that every proper laboratory misses

**Daniel John Murray · Bounded Observer R583 · Research draft · 2 January 2027**  
[Which states are invisible?](Omission.md) · [Interactive test](../R583-walls.html) · [Exact sorting](walls.py) · [Transcript](walls.txt) · [Lean](Activation.lean) · [Axiom log](Activation-log.txt) · [Ideal circuit](cycle.qasm) · [Replay](paritylab.py) · [Outcomes](paritylab.txt)

A chain can agree exactly with a thermal state on the **entire experimental history of every laboratory missing even one site**. Combining observations across the last cut makes a finite work cycle possible. We can prescribe the first number of copies at which work becomes available, solve the optimal work at that threshold and give a test that needs no prior assumption about the form of the prepared state.

Work here means the reduction of the mean energy of a specified closed system by a cyclic unitary with the same Hamiltonian at the two ends. It excludes the engineering costs of preparing, controlling, measuring and resetting an apparatus. The examples are calculations and simulations. A run of successful comparisons is not evidence that nature realized such a preparation.

## 1. A family with the same temperature readings everywhere

Take an open chain of $n\ge2$ spins with gap $\Delta>0$ and inverse temperature $\beta>0$. Put

$$
 d_j=(I-Z_j Z_{j+1})/2,\quad H=\Delta\sum_{j=1}^{n-1}d_j,\quad
 q=e^{-\beta\Delta},\quad P=X_1\cdots X_n,\qquad
 \tau=\frac{e^{-\beta H}}{2(1+q)^{n-1}} .
$$

A wall is a bond where two neighboring bits differ. A string of wall bits and the first spin specify the entire chain. Complementing all spins preserves the walls. Therefore $[H,P]=0$, and $P$ has zero diagonal in the string basis.

For $`0<c<1`$ prepare

$$
 \rho_c=\tau(I+cP).
$$

This is normalized, full rank and stationary. For each wall pattern $w$ the equal and opposite superpositions of its two strings have $P$ eigenvalues $+$ and $-$. Their probabilities factor into a wall distribution and an independent sign,

$$
 p(w,\pm)=\frac{q^{|w|}}{(1+q)^{n-1}}\frac{1\pm c}{2}.
$$

In particular all wall energies, all string probabilities and the mean energy agree with the Gibbs preparation. All proper experimental histories agree too, by [the omission theorem](Omission.md). Every omitted spin's $Z$ is conserved throughout a run on the others. The difference is off-diagonal on that spin. This remains true with arbitrary instruments, adaptive controls and joint processing of independently prepared copies subject to the same restriction per copy.

An observer with records from **every** site can measure the local $X$ values and multiply them. The mean of the product is $c$ here and zero for $\tau$. No party needs access to anybody else's qubit for that statistic. The entropy deficit relative to the Gibbs state is $\log2-h_2((1+c)/2)$ in nats, with $h_2$ the binary entropy using natural logs. Even for very long chains the deficit stays below a single bit.

## 2. Exact activation threshold

Write $r=(1+c)/(1-c)$. For $k$ independent copies and the sum Hamiltonian,

$$
 \boxed{\rho_c^{\otimes k}\text{ is passive }\Longleftrightarrow q r^k\le1 .}
$$

In particular the first active number is $\lfloor\beta\Delta/\log r\rfloor+1$. Equality at an integer still gives passivity. With $c=0$ every number is passive.

In the joint eigenbasis each population is a common factor times $q^j r^a$, where $j$ counts all walls and $a$ the positive parity signs. At the next energy the largest possible ratio to a lower population is $qr^k$. This ratio is attained by comparing zero walls with all signs negative to one wall with all signs positive. If it exceeds one, swapping the two levels lowers energy. Otherwise populations are ordered across energies and doubly stochastic mixing under any unitary cannot lower energy. [Activation.depth](Activation.lean) proves the scalar ordering criterion.

**A second, spatial restriction.** Suppose unitary layers act only on single sites or disjoint neighbor pairs along the chain, with arbitrary joint gates across the copies at such sites. In $D$ layers each final energy term depends on at most $2+2D$ consecutive initial positions. If $`2+2D<n`$, its entire past omits a position and has exactly the Gibbs expectation after the same circuit. The Gibbs input cannot supply work. So **no such circuit of that depth can extract positive work**, however many copies are supplied. This is a circuit-depth statement. Count every operation carrying influence, including any intervening evolution. Unrestricted communication or free entangling gates would change the premise.

## 3. How much can one get at the first active number?

Let $k\ge2$ be the first active number, $N=k(n-1)$ and

$$
 D_k=\frac{q(1+c)^k-(1-c)^k}{2^k}>0 .
$$

Then the exact largest mean reduction of energy by any cyclic unitary is

```math
 \boxed{\frac{W_{\max}}{\Delta}=
 \frac{D_k}{(1+q)^N}\sum_{j=0}^{N-1}q^j
 \min\!\left\{\binom Nj,\binom N{j+1}\right\}.}
```

To invert a pair now requires a change of all $k$ signs. A change of $k-1$ or fewer could not have defeated the previous passive bound. Nor can the energies differ by two or more gaps, since $q^2r^k=(qr^{k-1})(qr)\le1$. Thus inversions occur only between all negative signs at $j$ and all positive signs at $j+1$. These sets are disjoint for different adjacent pairs. Each swap gains $\Delta q^j D_k/(1+q)^N$. Match as many as possible. Every other pair was already in order, and after these swaps the energy buckets are filled in descending probability order. This attains the rearrangement optimum. Lean checks the extreme-sign restriction and the scalar two-gap bound. The counting and optimization are written arguments.

There is an exact link to [the one-site emptying problem](Edge.md). Its maximum probability $K_{N+1}$ at occupation $q/(1+q)$ equals the factor multiplying $D_k$ in this formula. In one problem an occupied site must empty into an extra wall slot. In the other a positive parity must be exchanged against a one-wall difference. Both maps run out of orthogonal partners at exactly the same rank. The first-passage construction in that paper is an explicit matching. The common factor tends to one at fixed $`0<q<1`$ as the chain grows, since a walk with downward drift eventually hits −1 with probability one.

## 4. A simpler cycle with an assumption-light test

Only one chosen wall, the first bond in copy one, needs to change. Write $d=d_1^{(1)}$. Write $P_i$ for the full parity on copy $i$. Define the two events

* **Pay** if $d=1$ and every $P_i=+1$.
* **Cost** if $d=0$ and every $P_i=-1$.

All these observables commute. Their joint projectors $A,B$ are orthogonal. Keep every other wall unchanged and exchange these events. A unitary doing this is easy to specify. Use the product $V=X_1^{(1)}\prod_{i=1}^k Z_1^{(i)}$ in the indicated order. It toggles the first wall and every parity. With $L=V A$ one has $L^\dagger L=A$, $LL^\dagger=B$ and

$$
 U=I-A-B+L+L^\dagger,\qquad H_{\rm tot}-U^\dagger H_{\rm tot}U=\Delta(A-B).
$$

Indeed $L$ lowers energy by $\Delta$ on $A$ and its adjoint raises it on $B$. Arbitrary phases on the exchanged labels preserve the energy identity. **This identity holds for any input state**, even with coherences or correlations. For the product examples it gives $W/\Delta=D_k/(1+q)$, independent of chain length. Implementation can use nearest-neighbor gates in linear depth at fixed $k$. To decode, apply controlled flips from $j$ to $j+1$ in descending $j$, in parallel across copies, then a Hadamard on each root. This leaves the signs and walls as classical basis labels. The required permutation acts at positions one and two. Re-encode by reversing the decoding circuit. This gives order-$`n`$ depth, matching the lower bound in order of growth.

A test of the work identity can be run on **separate fresh groups** without performing the extraction. Measure $Z_1Z_2$ and $X_1X_2$ together in the Bell basis on the first two spins of copy one, then $X$ on its remaining spins. On other copies measure each $X$. Compute the two events. A measurement that first reads each spin separately in the $Z$ basis would erase the needed phase. Do not count the act of measuring or retaining a successful subgroup as extracted work.

## 5. An explicit decision at three copies

Set $q=1/5$ and $c=1/3$. The three ordering ratios are $2/5,4/5,8/5$. The state is two-copy passive and three-copy active. The simple operation pays with probability $4/81$ and costs with probability $5/162$, for a mean of **$\Delta/54$**. Applied to the true thermal state, it instead costs $\Delta/12$. The exact optimal gain on three two-site chains is $0.021090535\Delta$ to nine places.

A prespecified ideal experiment uses at most 6,400 independent groups of three. Stop recording informative outcomes after 420 pay-or-cost events. If fewer occur by the cap, report no rejection. Otherwise reject the null of nonpositive mean gain if at least 235 of those 420 events pay. For independent identically distributed groups, conditional on being informative the labels are independent with pay probability at most $1/2$ under the null. Reaching the cap uses only the informative indicator. Thus the false-rejection probability is at most **0.00835101**. For the specified alternative the conditional pay probability is $8/13$ and total power including the cap is **0.99151**. [Exact rational sums](walls.txt) give both. The event test assumes valid joint readout, fixed apparatus and sampling. It tests this cycle. It cannot prove a passive state from silence or identify the preparation uniquely.

The [six-spin QASM unitary](cycle.qasm) implements the permutation for $n=2,k=3$. The [local Aer script](paritylab.py) checks all 64 columns of both the original and the compiled circuit against an independent analytical matrix up to global phase. Six additional untouched reference wires purify the input and label its initial energy. For 32,768 ideal simulated shots in each condition the thermal and correlated runs gave $-0.0884094$ and $+0.0161438$ in gap units. These are noisy averages around the exact values above. The reference labels used in this simulation are unnecessary in the separate decision design. [Full simulation record](paritylab.txt)

## Scope and context

The [complete-passivity theorem of Pusz and Woronowicz](https://doi.org/10.1007/BF01614224) and [finite-copy results of Salvia and Giovannetti](https://arxiv.org/abs/1912.02099) provide the general background. [Perarnau-Llobet and collaborators](https://arxiv.org/abs/1407.7765) study work from correlations, and [Alicki and Fannes](https://arxiv.org/abs/1211.1209) the many-copy limit. Here the claims concern a specified finite family, full histories on fixed omissions, a first-activation optimum and a concrete finite comparison. They do not establish historical priority.

[Cycle.gain](Cycle.lean) checks the matrix work identity given the partial-isometry and energy-step relations. [Axiom log](Cycle-log.txt)

The local laboratories can agree exactly on an apparent thermal law and still lack one globally observable piece. An assumption letting them pool a single run across all sites changes the answer. This is an explicit reason why a collection of locally consistent clocks in [R582](../Draft-R582/Weights.md) is insufficient to fix the global record weights.
