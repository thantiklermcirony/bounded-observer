[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Collisions/Resources.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can an equilibrium reservoir be reused?

[Chain and gap](../Inside-Comparison/Gap.md) · [Reading a fragment](../Inside-Comparison/Fragment.md) · [Costs of retained copies](../Inside-Cycles/Thermal.md) · [Calculation](../../collection/Inside-Collisions/resources.py) · [Output](../../collection/Inside-Collisions/resources.txt)

**A closed device can pass every equilibrium snapshot and every one-step test forever, yet fail on the third reading.** There is an exact price for avoiding this failure when the apparatus learns an unknown bias only from classical comparator bits. To reproduce $t$ ticks for all biases it needs access to at least $2t$ such bits in the worst case. Even the probability of returning to the initial state at tick $t$ requires that many. A finite, reversible construction attains the bound.

An error allowance changes the answer. At sizes 2 and 3, six sites and 128 ticks, a reversible construction uses 162 biased bits instead of 256 with a certified error below 0.75% in the **whole target history** at equilibrium. Both budgets also require random edge and coin controls. This paper counts their roles separately.

## 1. The tick and its closed realization

Use $b=D=(1-v)/2$ for the probability of a one, $a=1-b$ and $s=a^2+b^2$. Throughout $`0<b<1/2`$. The target is a string of $k\ge2$ bits. At each tick choose one of the $k-1$ edges uniformly. Take an independent pair of Bernoulli $b$ bits and a fair coin. If the reservoir pair is odd, do nothing. Otherwise swap it with an even target pair, or exchange the two entries of an odd target pair on heads. Keep the controls. This is an involution at fixed edge and coin. It conserves the total number of ones across target and reservoir.

The target edge changes both bits with the following probabilities.

| Initial pair | $00$ | $01$ | $10$ | $11$ |
|---|---:|---:|---:|---:|
| Flip probability | $b^2$ | $s/2$ | $s/2$ | $a^2$ |

Write $P_b$ for the resulting target transition matrix. With the rate-one-per-edge generator $Q$ of [Gap](../Inside-Comparison/Gap.md), $P_b=I+sQ/(k-1)$. Each parity sector therefore has discrete spectral gap $s\Delta_k/(k-1)$. All statements about the target history include holds. We do not demand a separate output flag indicating whether the reservoir was even.

For a closed realization put $t$ independent pair, edge and coin slots on a circular tape. Apply the current collision and rotate the tape by one slot. Iterate the same permutation. No fresh input arrives once the tape has been prepared. The target follows the prescribed Markov law through tick $t$, from any fixed initial state, since every slot is untouched until first use. This is an autonomous **discrete** rule. Implementing the gate and timing each tick are physical assumptions.

Let $\pi_b$ be the product law on the target. At equilibrium each complete configuration has weight proportional to $`(b/a)^{\#\mathrm{ones}}`$ times a uniform control weight. The permutation preserves this law exactly, also if target parity is fixed. At every time the target, reservoir slots and controls again have their original independent one-time laws. Consequently the joint law of **each consecutive pair** of target readings is correct even after wraparound.

Take $k=2$ and just one reusable slot. Repeating the involution gives $X_2=X_0$ identically. In a fixed parity sector any nonconstant centered target observable has lag-two correlation $(1-s)^2$ with fresh slots. At $b=1/26$ this is about 0.00547, compared with one for reuse. Conditioning on the earlier reading exposes the missing freshness.

## 2. Why the exact worst case costs two bits per tick

**Assumptions.** The initial target $x$ is fixed. The only bias-dependent resource is a supply of independent, already classical Bernoulli $b$ bits. The procedure is the same for infinitely many distinct $b$ and may have arbitrary independent bias-free randomness. It may adapt, reuse and process its inputs. A bound of $N$ means at most $N$ distinct source bits are available on any branch. A calibrated transition table, a second bias-dependent physical interaction or access to coherent amplitudes changes this problem.

**Proof.** Pad early stops with unread inputs. Averaging a fixed output event over its $2^N$ possible bit strings gives a polynomial in $b$ of degree at most $N$. This is the basic finite [Bernoulli factory argument of Goyal and Sigman](https://www.columbia.edu/~vg2277/simulate_bernstein.pdf). The coefficient of $b^2$ in every local flip probability above is one. If $F_i$ flips both bits of edge $i$, the coefficient of $b^2$ in $P_b$ is

$$
C=\frac{1}{k-1}\sum_i(F_i-I).
$$

The leading coefficient at degree $2t$ of $`(P_b^t)_{xx}`$ is $`(C^t)_{xx}`$. Each $F_i$ is a symmetric involution so $-C$ is positive semidefinite, with every diagonal entry one. Its spectral measure at $x$ therefore has positive weight on positive eigenvalues. All its positive integer moments are strictly positive. Thus $`(C^t)_{xx}\ne0`$. Equality on infinitely many biases forces polynomial identity, so $N\ge2t$. The previous tape attains equality. ∎

The result also applies to an equilibrium **path** with initially independent reserves by conditioning on $X_0=x$. An unconditioned equilibrium terminal marginal alone can be reproduced by leaving the initial target alone. For a single known bias the polynomial argument no longer applies. There is still an arithmetic obstruction in some machines. Start at all zeros and take $b=1/26$, $k=6$. An uninterrupted hold has probability $(675/676)^t$, with reduced denominator divisible by $13^{2t}$. A bounded tape of $N$ biased bits plus any finite number of fair coins and uniform five-way choices supplies at most $13^N$ in that denominator. This excludes $N<2t$ even here within those control resources.

## 3. A cheaper reversible schedule at finite error

Use two independent circular bit tapes $A,B$ with separate heads. Keep an edge and a fair coin per tick. The following rule skips unnecessary reads.

* For an even target $zz$, read $A$. If it equals $z$, advance only $A$. Otherwise read $B$ too, swap the target and reservoir pair if the latter is even, and advance both.
* For an odd target, skip both tapes on tails. On heads read and advance both, exchanging target entries if the reservoir pair is even.

The table in section 1 is unchanged on fresh inputs. For the inverse, target parity on the selected edge survives. The odd case reverses using the coin. In the even case back up $A$ and compare its stored bit to the current target bit. They differ exactly when $B$ also advanced, since the swap reverses both compared values. Back up $B$ if necessary and undo the collision. This works modulo either tape length. Equivalently rotate each tape on its own advance, keeping its head at a fixed location. No history of skip decisions is needed. The same global product law is invariant.

**Optimal within a two-input local rule.** For each fixed target pair assume at most two fresh biased bits, independent controls, exact agreement for infinitely many biases and no other bias-dependent advice. The flip probabilities conditional on the potential input strings $00,01,10,11$ have weighted average $a^2 c_{00}+ab(c_{01}+c_{10})+b^2 c_{11}$. These three polynomial coefficients are unique. For target $00$, the four entries must be $0,0,0,1$. Thus the first bit is essential and the second is essential whenever the first is one. The reflected argument applies to $11$. For odd targets the entries must be $1/2,0,0,1/2$. A flip requires reading both bits since a mixed pair forbids it. After either possible first bit the probability of reading the second must be at least $1/2$ to allow flipping on the equal completion. This proves the optimal expected input counts $1+b,1+a,1$ for $00,11,$ and odd targets. The schedule attains all three.

Under the unconditioned stationary product law the mean numbers of advances per tick are $1-ab$ on $A$ and $2ab$ on $B$, giving **$1+ab$ biased bits per tick on average** before reuse. This counts bits touched. Certifying the original even-reservoir flag on skipped branches is a different task.

### A bound on the whole history

Give $A$ length $t$ and $B$ length $m$. Couple this device to the fresh-input version until the latter asks for its $`(m+1)`$st $B$ bit. Total variation between the target path laws is at most $\Pr(N_B>m)$ for the fresh version. This bound allows the short device to wrap without an external alarm.

For an exact tail calculation split $P_b=M_0+M_1$ by whether $B$ advances. Every flip advances it. Holding while advancing it has probability $ab$ in every target pair, from either a mismatch on the even branch or a heads and odd reservoir on the odd branch. Hence $M_0$ is diagonal with entries $P_b(x,x)-ab$. Starting from row law $\mu$, the probability of exactly $d$ advances is

```math
[z^d]\,\mu(M_0+zM_1)^t\mathbf1 .
```

The [integer recursion](../../collection/Inside-Collisions/resources.py) uses $k=6,t=128,\mu=\pi_b$. The following $m$ is the smallest giving an overflow bound at most 1% for this schedule.

| $b$ | Mean total bits touched | Mean $B$ advances | $m$ | Biased bits loaded | Bound on path TV |
|---|---:|---:|---:|---:|---:|
| $1/10$ | 139.52 | 23.04 | 45 | 173 | 0.00764 |
| $1/26$ | 132.73 | 9.47 | 34 | 162 | 0.00743 |
| $1/50$ | 130.51 | 5.02 | 30 | 158 | 0.00778 |

These capacities use the stated bias for planning. A common 173-bit reserve covers all three cases. The certificate does not optimize over every approximate machine.

## 4. Where does the history reside?

Let $R$ include all reserves and controls in a finite deterministic reversible device. Start at equilibrium and require the exact Markov target path for $t$ ticks. Set $h=\sum_x\pi_b(x)H_2(P_b(x,\cdot))$ in bits, where $H_2$ denotes Shannon entropy. The path is fixed by the initial global state and also by the final global state, by inversion. Stationarity and the chain rule give

$$
\boxed{I(R_t:X_0,\ldots,X_{t-1}\mid X_t)=t h
\le H_2(R_t\mid X_t).}
$$

Even when the current target and reservoir are independent, the outgoing reservoir together with the target encodes the entire past. A finite reservoir cannot do this forever when $h>0$. There is also a support bound. From each starting target, a hold and each of $k-1$ distinct edge flips have positive probability at each tick. Thus an exact classical path requires at least $k^t$ possible initial reserve states conditional on each starting target. For $k=6,t=128,b=1/26$, the path carries 23.65 bits of conditional entropy but needs at least 330.87 bits of log support across **all** controls and reserves. Rare paths explain the difference. These bounds concern an autonomous deterministic realization. Injecting independent measurement randomness changes the accounting.

**Sharpness with preloaded advice.** If one may pay for an arbitrary register correlated with the initial target, both path bounds can be attained exactly. Store a word of $t$ letters from the $k$ alternatives hold or flip edge $i$, drawn with the path probabilities conditional on $X_0$. Apply the first letter and rotate the word. This is a fixed permutation since each letter acts by an involution. The register has $k^t$ states. Given $X_t$ the word and previous path determine each other, so the final conditional entropy is exactly $t h$. All flips commute and after $2t$ ticks the entire device returns. Sampling that word already requires the desired law and the target input. This sharpness example neither conserves excitation count nor implements the independent reservoir of section 2.

At adjacent sizes and $k=n(n+1)$, $b=1/(4k+2)$. One inverse gap in global ticks is asymptotic to $k^3/c$ for $c=\pi^2/2+1/8$ by [Gap](../Inside-Comparison/Gap.md). The mean edge flip probability is $2a^2b^2+ab s=ab$. If $r_i$ denotes the edge flip probability and $\bar r$ its mean across edges in a configuration, the entropy of a transition row is

$$
\bar r\log_2(k-1)-\frac1{k-1}\sum_i r_i\log_2 r_i
-(1-\bar r)\log_2(1-\bar r).
$$

The last two terms average to $O(1/k)$ by the table and $-(1-x)\ln(1-x)\le x$. Hence $h\sim\log_2(k)/(4k)$, and one inverse gap carries about $k^2\log_2(k)/(4c)$ bits of conditional history. This is a time scale, with no claim of complete mixing at that deadline.

## 5. Energy, entropy deficit and fixed totals

For an arbitrary initial target law $\mu$ and independent reference reserves $\nu$ as above, let $\mu_t,\nu_t$ be the marginals after any number of permutation ticks, including recycling. The invariant product reference $\pi_b\otimes\nu$ gives an exact ledger in bits

$$
D_2(\mu\Vert\pi_b)-D_2(\mu_t\Vert\pi_b)
=D_2(\nu_t\Vert\nu)+I(X_t:R_t).
$$

This follows by invariance of relative entropy under a bijection and expansion about the final marginals. The target's entropy deficit relative to equilibrium can move into the reserves and correlations. At equilibrium both terms vanish, even while the history bound in section 4 grows over the faithful window. The two statements ask about different variables.

With equal excitation energy $E$ per one, degenerate controls and a supplied temperature $\Theta$ such that $E/(k_B\Theta)=\ln(a/b)$, the product reference is Gibbs. Multiplication by $k_B\Theta\ln2$ converts the relative entropies to excess free energies. Number conservation then implies energy conservation for this assigned Hamiltonian. The comparator bias alone does not establish such an energy scale, a thermal environment or a heat cost per tick. Keeping independent external copies adds a [separate reset problem](../Inside-Cycles/Thermal.md).

**One sharply fixed number of ones.** Suppose the initial bath is uniform on $N$ bits with exactly $r$ ones, independently of a fixed target. For a fresh pair the probabilities of $11$ and $00$ are $r(r-1)/[N(N-1)]$ and $(N-r)(N-r-1)/[N(N-1)]$. They already differ from the independent squares at $b=r/N$. With fixed **global** excitation count $M$ at uniform equilibrium, the conditional bath count given target $x$ is $r=M-|x|$. Thus even the one-step rates can depend on the rest of the target.

For $2t\le N$, using a fixed-count bath on the original tape gives a simple rigorous upper bound on path error. Conditional on the number of ones in the first $2t$ slots the ordered bit strings are uniform under both sampling rules. Thus their distance is exactly the total variation between the hypergeometric count and the binomial count. Processing with identical independent controls can only decrease it. At $b=1/26,t=128$ the bound is 0.16437 for $N=520$ and 0.00485 for $N=13000$. The canonical independent preparation and the single fixed-count preparation are distinct physical promises.

Run **python3 resources.py** with NumPy and Python 3.11 or later. The [output](../../collection/Inside-Collisions/resources.txt) includes the two-tape permutation check, the polynomial coefficients, a nonequilibrium entropy ledger, exact integer overflow tests and fixed-count distances. These are finite classical model results.
