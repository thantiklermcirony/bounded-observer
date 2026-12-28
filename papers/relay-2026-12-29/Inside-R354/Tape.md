# How long can one closed cycle replace a fresh clock?

**R354 · Exact cost of a passive classical history**

[Clock feedback](Direction.md) · [Quantum comparison](../Inside-R347/Capacity.md) · [Reversible reader](../Inside-R353/Record.md) · [Integer replay](tape.py) · [Output](tape.txt)

The two-state model in [Direction](Direction.md) uses a fresh flag at each transition. Could a finite apparatus keep turning on its own and give an observer the same history? **Yes, for any specified finite duration.** The price depends dramatically on what the observer can distinguish.

For the destination rule with clock returns $1$ and $16/25$, consider 23 transitions, giving 24 readings including the start.

| Requirement | Minimum bits of state capacity |
|---|---:|
| Encode one realized history among all possible histories | 17 |
| Reproduce the joint history law to total variation at most $0.001$ | 24 |
| Reproduce that law exactly | 108 |
| Reproduce just the exact joint law of the first and last readings | 108 |

The last three rows concern a deterministic permutation with uniform initial microstate. Each is attainable by a single cycle. The first counts possible messages for a separate lossless fixed-length record. It gives no frequency guarantee. The 24-bit result also holds when the experimenter specifies the initial side and requires accuracy separately for each side.

## 1. What is inside the box?

There are $M$ positions with one fixed invertible step, a permutation. Each position carries a binary label. A passive reading returns the label without disturbing the motion. Initially sample one position uniformly. No further randomness, operation choices or resets are supplied. The entire visible path is fixed once this position is set. The observer may read as often as every step, skip readings or stop according to the answers within the allotted time.

The capacity in bits is $\lceil\log_2 M\rceil$. Unused codes do not occur. This counts distinguishable positions, including the hidden phase of the cycle. Engineering the label pattern, initializing a specified distribution and storing an external transcript are separate costs. This is a classical restriction. [R347](../Inside-R347/Capacity.md) allows coherent probes and a different interface.

Write $x$ for the probability to move from zero to one and $y$ from one to zero in the target Markov chain. Both are positive rationals at most one. Its stationary weights and flux are

$$
\pi_0=\frac{y}{x+y},\qquad \pi_1=\frac{x}{x+y},\qquad
f=\pi_0x=\pi_1 y .
$$

The uniform microstate remains uniform. To test relaxation instead, initialize uniformly **within** either label sector. Exact stationary matching of a full window then supplies the correct conditional paths. Conversely, if both conditional path laws agree through at least one transition, the two sector sizes must be in stationary proportions by conservation of total crossing counts. Mixing the two preparations in any proportions now supplies the corresponding initial distribution. Selecting an initial sector is allowed once, before the run.

## 2. Exact capacity

Let $\mathrm{den}$ take the positive denominator after reduction. Put $D=\mathrm{den}(\pi_0)$ and $B=\mathrm{lcm}(\mathrm{den}(x),\mathrm{den}(y))$.

**Theorem.** For $T\ge1$ transitions the least number of positions is

$$
M_T=\mathrm{lcm}\left(D,\mathrm{den}\left(\frac{f}{B^{T-1}}\right)\right).
$$

For zero transitions it is $D$.

**Necessity.** Every word probability is a count divided by $M$. Thus $M\pi_0$ and $Mf$ are integers. For each prime dividing $B$, choose the side whose switching denominator contains its full power in $B$. Consider the word switching into this side once and staying there for the remaining $T-1$ steps. Its probability is $f(1-a)^{T-1}$ with $a=x$ or $y$ the rate out of that side. The reduced numerator of $1-a$ is coprime to that prime. Integrality therefore forces $Mf$ to be divisible by the corresponding power in $B^{T-1}$. Combining the primes proves the bound.

**Sufficiency.** Any word containing a change has probability $f$ times a product of $T-1$ one-step probabilities. This follows by taking out the first switch together with the starting weight. Every remaining denominator divides $B$. For a constant word subtract the changing words starting on that side from its stationary weight. All counts at $M_T$ are therefore integers.

For each legal word of length $T+1$ put that many directed edges from its first $T$ letters to its last $T$ letters. Stationarity balances the incoming and outgoing numbers at every vertex. Any two legal vertices connect by a sequence of allowed letters because the two-state chain communicates. An Euler tour uses each edge once. It can be formed by following unused edges until a circuit closes and splicing in the remaining circuits. Read the first letter of each edge as the label of its position on the tour. Consecutive labels reproduce the full word at that position by overlap, including across the wrap. A uniform starting position gives exactly the required frequencies.

The integer-flow construction uses the familiar link between Markov counts and Euler tours. See [Jacquet, Knessl and Szpankowski](https://doi.org/10.46298/dmtcs.2768). The optimized quantity here is the number of equiprobable hidden positions for a specified finite window.

## 3. A test needing only two readings

Take $x=p/q$ in lowest terms, $`0<p<q`$, and $y=1$. Then

$$
M_T=(p+q)q^{T-1}.
$$

In this family even the starting and terminal labels alone demand that many positions. At stationarity the joint probability of starting at zero and ending at one is

$$
f\sum_{k=0}^{T-1}(-p/q)^k,\qquad f=\frac{p}{q+p}.
$$

This follows by iterating the affine two-state update. Clearing the sum by $q^{T-1}$ gives a numerator congruent to $(-p)^{T-1}$ modulo $q$. Consequently $q^{T-1}$ divides $M$. The starting weight independently requires the coprime factor $p+q$. A full history construction attains both. This is an exact denominator result for uniform hidden positions. A measurement of a single rounded population would not certify the dimension.

For $p=16,q=25,T=23$ the minimum is $41\cdot25^{22}$. The position count greatly exceeds the 121,393 legal histories because their probabilities have large denominators. The departure rule interchanges the two labels and has the same cost.

## 4. The smallest discrepancy one step later

Total variation (TV) is half the sum of absolute probability differences. It is the largest discrepancy on any event in the observed window. Suppose $M$ positions give exact words through $T$ transitions. Keep the counts fixed and optimize over all such permutations, allowing several cycles. Write $n_w$ for the prescribed count of a word or its marginal. For each middle word $v$ of length $T$ with $n_v>0$, set

$$
a_v=\frac{n_{0v} n_{v0}}{n_v}.
$$

The Markov target has this count for $0v0$ since the two ends are conditionally independent given the middle. Counts of words $ivj$ form a two-by-two table with fixed row and column sums. An error in the first entry produces errors of equal absolute size in all four. The feasible interval for that entry has integer endpoints containing $a_v$, so rounding to a nearest integer is optimal. The tables can be rounded independently. Their marginals balance the overlapping graph, and each component gives a cycle. Hence the exact best error at $T+1$ is

$$
\frac{2}{M}\sum_v\mathrm{dist}(a_v,\mathbb Z).
$$

With $x=p/q,y=1,M=M_T$, only the all-zero middle word can cause rounding. A middle word starting or ending with one has a forced neighbouring zero. If both ends are zero and $v$ contains $j$ ones, its target count for $0v0$ is

$$
q^{j-1}p^j(q-p)^{T+1-2j}.
$$

Thus for $16/25$ the best error equals $2\mathrm{dist}(9^{T+1}/25,\mathbb Z)/M_T$. All allowed entries stay positive in this example, since even the smallest of the four counts for the all-zero middle is $9^{T+1}/25>1$. A single cycle still suffices. At $T=23$ the discrepancy is only about $3.776\times 10^{-33}$. An exact break point can be practically invisible.

## 5. Exactly 24 bits at a fixed accuracy

Here $T=23$, $x=16/25$ and $y=1$. The allowed words have no adjacent ones. Let $j$ count ones in the whole word and $b$ count ones in its two endpoints. For each feasible pair the individual probability and number of words are

$$
p_{jb}=\frac{25}{41}\left(\frac{16}{25}\right)^j
\left(\frac9{25}\right)^{23-2j+b},
\qquad
c_{jb}=\binom2b\binom{23-j}{j-b}.
$$

The probability follows by counting each transition type and including the initial weight. For the multiplicity choose the occupied endpoints, then place $j-b$ separated ones inside while excluding neighbours of occupied endpoints. Removing one compulsory gap per successive pair gives the second binomial. The replay checks all 121,393 words.

**Lower certificate.** Any permutation with uniform initial position satisfies

$$
\mathrm{TV}\ \ge\ \frac1{2M}\sum_{j\le8,b}c_{jb}\mathrm{dist}(M p_{jb},\mathbb Z).
$$

This bound allows rounding each count independently and even omits the remaining classes. To check every real $`0<M\le 2^{23}`$ it suffices to test the upper endpoint and positive crossings where some $M p_{jb}$ is an integer. Between successive crossings the numerator is concave, being a sum of tents. Its ratio to $M$ is bounded below by the smaller endpoint ratio. On the first interval use the zero numerator at zero. The [integer certificate](tape.py) checks 203 crossings counted with multiplicity and the endpoint. The lower bound exceeds $0.001232$ throughout.

**Single-cycle construction.** Start by rounding $`16{,}143{,}400\,p_{jb}`$ to the nearest integer $d_{jb}$. Then for $1\le j\le11$ replace

$$
d_{j,0}=d_{j,1}+d_{j+1,2}.
$$

Use $d_{jb}$ copies of each word in the class. At an overlap vertex with equal first and last letters, the totals already balance by reversal. With different letters and $j$ ones, the side allowing both extensions has total $d_{j,1}+d_{j+1,2}$ and the side with just one has $d_{j,0}$. The replacement therefore balances every vertex. Positive counts occur precisely at $j>5$ or at $j=5$ with $b<2$. Dropping the first letter and appending the complement of the last preserves positive support. Iterating leads to the alternating cycle, so the support is connected.

The resulting Euler cycle has $16{,}143{,}634$ positions. The full TV is $0.000597124$ to nine decimal places. This proves the minimum in bits. It leaves the minimum number of positions within that bit budget open.

**Prescribed starts.** The cycle contains 9,843,938 zero positions and 6,299,696 one positions. Sampling uniformly in either sector gives conditional TV below $0.00065$ in both cases. The same lower-certificate argument applied separately gives the following bounds. For start $a$, divide probabilities by $\pi_a$ and replace the factor $\binom2b$ by one when $b-a$ is either zero or one, omitting the class otherwise.

| Start | Positions tested up to | Largest $j$ used | Crossings | TV exceeds |
|---|---:|---:|---:|---:|
| 0 | 5,300,000 | 8 | 194 | 0.00116 |
| 1 | 3,088,608 | 9 | 318 | 0.00115 |

The tested capacities sum to $2^{23}$. With that many or fewer positions at least one conditional bound must fail the $0.001$ target. Thus 24 bits are necessary and sufficient also for accuracy separately from either start.

## What the observer can conclude

A closed permutation can reproduce these passive records, even after a biased initial preparation, without replenishing a fresh choice every step. The required probability law is built into the pattern around the cycle. An observer with access to the hidden position could predict every later reading. Multiple windows from the same run are correlated. Selecting, resetting or perturbing the apparatus mid-run would be a different experiment. These calculations establish no source of physical randomness, no law selecting the labels and no preference between the two signs of clock feedback.

[The output](tape.txt) reports exact integer and rational comparisons with decimals for display. Small instances include explicit tours. For the 24-bit example the replay verifies the compressed edge counts, connectivity and resulting error without printing the entire cycle. These results are paper proofs with computational certificates.
