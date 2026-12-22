[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Collisions/Discriminate.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One visible bit can distinguish two clocks

[Equilibrium and relaxation](../Inside-Comparison/Gap.md) · [Exact enumeration](../../collection/Inside-Collisions/discriminate.py) · [Results](../../collection/Inside-Collisions/discriminate.txt)

The same bath can leave the same equilibrium under two different collision rules. **Prepare a pair, allow one possible collision and read just the first bit. If it changed, remember whether the pair started odd.** For a 3 versus 4 comparator, among those changes the two rules predict **50% versus 3.92%** odd starts. No measurement of elapsed time enters that comparison.

## 1. What differs

Use fresh classical bath bits of probability $b=(1-v)/2$ of being one, where $v=2mn/(n^2+m^2)$ comes from the [comparator](../Inside-Comparison/Control.md). Write $r=2b(1-b)$ for the odd probability of an independent pair and $s=1-r$ for even. Assume $`0<b<1/2`$. The target and bath each have two bits.

| Rule | Even target | Odd target |
|---|---|---|
| A | Exchange target and bath if bath even | If bath even, reverse the two target bits with probability $1/2$ |
| B | Exchange target and bath if bath even | Exchange target and bath if bath odd |

Every other case holds. The fair reversal in A must be independent. These operations are reversible for fixed coin when both pairs are retained. Both preserve their combined number of ones. The two rules have the same even transition probabilities $00\to11$ and $11\to00$, namely $b^2$ and $(1-b)^2$. The odd transitions $01\leftrightarrow10$ have probabilities $s/2$ and $r/2$ respectively. This proves detailed balance with the product bath law within each parity sector. On a line, any fixed mixture of edges independent of the configuration preserves the product law too.

A single passive equilibrium snapshot cannot separate the rules. Even observing the entire target path on an isolated even pair fails. On an isolated odd pair with unobserved bath, a chance $r/s$ of an actual A contact per trial exactly mimics a certain B contact. The symmetric flip probabilities agree. We can remove this clock ambiguity by changing the preparation or by observing the bath parity.

## 2. Two levels of access

**If a bath tag is visible, one change suffices.** Prepare the odd target and record the incoming bath parity before its one possible contact. A target change on an even tag selects A, a change on an odd tag selects B. Missed contacts give no evidence by this rule. To force a one-trial decision when contact is certain, select an odd bath and set the target to its reverse. B always changes it and A always holds. Acquiring that selected bath costs $1/r$ fresh pairs on average. These tests assume the tag belongs to the actual incoming pair, without unobserved intervening contacts, and that reading it does not alter the rule. They test a conditional microscopic action. They cannot establish the unconditional frequency of odd baths.

**If the bath is hidden, randomize the target.** Use independent fair bits $U,G$ to prepare $(U,U\oplus G)$. Here $G=1$ denotes odd parity. Allow at most one contact, with unknown probability $c$ independent of the preparation. Read whether the first output differs from $U$, and call this event a change. Keep all trials in the attempt log. The core decision circuit advances only on changes.

| Probability | A | B |
|---|---:|---:|
| Change given $G=0$ | $cs/2$ | $cs/2$ |
| Change given $G=1$ | $cs/2$ | $cr/2$ |
| Change on a randomized trial | $cs/2$ | $c/4$ |
| $G=1$ given a change | $1/2$ | $r$ |

An accepted exchange overwrites the first bit with a value independent of its fair start. It disagrees half the time even if the two bath orientations are very uneven. A's accepted odd reversal gives the same probability. Thus the table still holds for an arbitrary fresh pair distribution if $r$ is its actual odd probability on contacted trials. The equilibrium interpretation above needs the stated product law. With two distinct independent bit probabilities $b_1,b_2$, use $r=b_1+b_2-2b_1b_2$. Correlation requires the joint probability. Estimating just the single-bit average can be misleading.

The unknown contact probability cancels when positive. A spectator reading only one fixed sector could not do this under arbitrary common clock rescaling. If $b=1/2$, the two untagged target kernels coincide even with controlled parity. The tagged experiment retains power.

### What the observed fraction measures

More generally let the four flip probabilities per opportunity, in the order $00,11,01,10$, be $u,d,h,h$. With a uniform input the fraction $q$ of changes from odd starts satisfies

$$
q=\frac{2h}{u+d+2h},\qquad
1-2q=\frac{u+d-2h}{u+d+2h}.
$$

In the spin representation of [Contact.closure](../../collection/Inside-Collisions/Contact.lean) the right side is exactly the ratio of the cubic spin coefficient to the central linear coefficient in the mean drift. Both coefficients have a common minus sign and a factor of one half. Provided changes occur, **the observable equality $q=1/2$ is equivalent to closure of the one-spin means in this symmetric rate family**. At $q=1/2$ the cubic term vanishes. Rule B gives $1-2q=v^2$. The four input labels can be retained separately to check the assumed equality of the two odd rates before making this inference. With unequal odd rates the fraction only reads their sum.

### If the total target parity is protected

An isolated third spectator set to $G$ keeps total parity even. There are also versions with all sites active and at most one edge attempted in the whole line. The edge or miss must be chosen independently of the randomized word.

* **Three sites.** Prepare a uniformly chosen even word $000,011,101,110$. Observe just the middle bit. On either edge the presented pair is uniform. Among middle-bit changes the share from $101$ is $1/4$ for A, since this word always offers an odd pair. For B this share is the probability of the opposite odd bath orientation on the chosen edge, at most $r$ and equal to $r/2$ for identical independent bits. Indeed under B the total change probability per attempted edge is $1/4$ and only one bath word changes a given input. With $r\le0.0392$, report A at four or more such origins in 29 changes. The two error bounds are 4.56% and 2.57%, rounded up.
* **Four sites, fixed number of ones.** Append the bitwise complement of the initial pair. The four possible words $0011,1100,0110,1001$ all contain two ones. Read just the left endpoint. Only edge $12$ can affect it. The original two-bit table applies with $c$ equal to the unknown probability of contact on that edge.
* **Four sites, unknown local edge.** Choose the two constant and two alternating words uniformly. Every adjacent edge then has the same input parity. Read one specified site. Among incident edges, B gives the average of their odd bath probabilities weighted by contact frequencies. A gives $1/2$. In the [uneven example](../../collection/Inside-Collisions/discriminate.txt), the two incident edges have probabilities $0.3,0.1$ of contact and odd bath fractions $0.0392,0.07$. The B answer is $0.0469$.

These experiments compare changes, so the reader must retain the prepared value at the visible site and its trial label. Producing fresh words and resetting the apparatus are additional resources.

## 3. A four-bit decision register

For $n=3,m=4$, $v=24/25,\ b=1/50,\ r=49/1250$. Use the two-bit table or either four-site version with that contacted bath. Count odd and even origins of changes.

* Stop at **two odd** changes and report A.
* Stop at **seven even** changes and report B.
* A watchdog may terminate an unfinished run with **no decision**.

The two counters have $2\cdot7=14$ nonterminal combinations. Including the two decisions gives sixteen states. Four bits store this decision state. Randomization, the trial controls, any watchdog and a separate audit log are outside it.

This race gives exactly the decision from eight change labels with at least two odd selecting A. For independent fresh trials the errors are

$$
\Pr_A(\text{report B})=\frac{9}{256}=0.03515625,\qquad
\Pr_B(\text{report A})=1-s^8-8rs^7=0.03675509\ldots .
$$

Eight is minimal for both errors at most 5% **when the only data are these change labels**. With seven labels the likelihood ratio favouring B decreases with odd count. Spending exactly 5% A error most effectively means reporting B on zero odd labels and with probability $w=(0.05-1/128)/(7/128)$ on one. Exchanging any probability mass from a smaller to a larger count at equal A cost lowers B success. Even this randomized optimum has B error $1-s^7-7wrs^6=0.07763\ldots$. Earlier stops can be padded to seven labels, so they cannot evade this bound.

With a contact on each attempt, the expected numbers of attempts are 8.15 under A and 28.66 under B. Constant common misses multiply these means by $1/c$. At $c=1$, a cap of 64 attempts has noncompletion probability at most $\Pr[\mathrm{Bin}(64,1/4)<8]<0.00432$. A cap can only reduce the unconditional probability of reporting a wrong answer. It can bias the distribution among completed trials. At zero contact rate there is no decision.

## 4. Hidden repeats and clock error

On an **isolated pair**, let $L$ be the unknown number of fresh contacts between preparation and readout. Take the same distribution for both randomized sectors, independent of the initial bits, the bath draws and the reversal coins. Multiple contacts on other edges of a longer line are outside this calculation.

A change is possible only after at least one accepted update. Then the final first bit disagrees with its fair preparation half the time. Under A both sectors have change probability $(1-r^L)/2$ conditional on $L$. Under B the even sector has that value and the odd sector has $(1-s^L)/2$. Thus among changes A still gives $1/2$, whereas B gives

$$
q_B=\frac{\mathbb E(1-s^L)}{\mathbb E(1-s^L)+\mathbb E(1-r^L)}.
$$

Average the change probabilities before dividing. If $0\le L\le D$ with positive chance of a contact,

$$
r\le q_B\le \frac{1-s^D}{2-s^D-r^D}.
$$

Indeed $`(1-s^L)/(1-r^L)=(r/s)\sum_{i<L}s^i/\sum_{i<L}r^i`$ increases with positive $L$, by adding successively larger term ratios. The endpoint bounds are attained. With independent uneven baths and an upper bound $r_i\le r_0<1/2$ on each contacted odd probability, the probability of any odd is at most $1-(1-r_0)^L$ and of any even at least $1-r_0^L$. Thus the same upper bound applies using $r_0$. At arbitrarily long unknown exposures B can approach $1/2$ as closely as desired. There is no uniform finite separation without a repeat bound or another control.

For the $3,4$ example the following fixed designs report A when the number of odd origins in $N$ changes is **greater than** $h$. The [exact calculations](../../collection/Inside-Collisions/discriminate.txt) use binomial tails at the worst endpoints and round the displayed error bounds up.

| Maximum contacts $D$ | B upper limit, approximately | $N$ | $h$ | A error below | B error below |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.03920 | 8 | 1 | 3.52% | 3.68% |
| 2 | 0.07148 | 11 | 2 | 3.28% | 3.91% |
| 4 | 0.12878 | 16 | 4 | 3.85% | 4.55% |
| 8 | 0.21494 | 30 | 10 | 4.94% | 4.17% |

The one-sided binomial bounds also hold when each next change has the respective probability bound conditional on the entire preceding history. Couple the next label to a fresh uniform draw and compare its threshold with the worst endpoint. This covers bounded drift under fresh blinded preparation. An average bath fraction over a selected record alone does not give that conditional guarantee.

## 5. What can imitate the contrast?

**Different contact probabilities by sector.** With at most one contact put $u=c_{\rm odd}/c_{\rm even}$. The odd share becomes $u/(1+u)$ under A and $ur/(s+ur)$ under B. A with $u=r/s$ mimics B with $u=1$. Randomize after fixing the port and independently monitor contact opportunities. If controls bound $0.9\le u\le1.1$, the eight-change design still works at $r=0.0392$, with errors below 4.83% and 4.35%.

**Readout errors and many misses.** If a recorded change indicator independently flips with probability $f<1/2$ on every trial, a true change probability $a$ becomes $f+(1-2f)a$. Under common contacts A still gives $1/2$. Under B the observed fraction is $(r+z)/(1+2z)$ where $z=2f/[(1-2f)c]$. A low contact rate amplifies false changes. With $f\le0.01,c\ge0.8$, use eleven changes and $h=2$. The two errors are below 3.28% and 2.66%. Include no-contact trials to estimate false changes, known-input readout checks and a lower contact bound. If calibration is inferred from data, include its error probability in the final risk. The examples isolate one imperfection at a time.

**Alternative dynamics.** Any rule giving the same conditional change frequencies can pass the limited observation. Testing the rule more closely requires tagged incoming pairs, outgoing bath checks, controlled repeats and scrutiny of unused attempts. In particular, selecting changes alone cannot prove the destination bath is fresh, reconstruct a reversible gate or fix absolute time. These are predictions for two implementations and controls on what a bounded reader can learn.

Run **python -B discriminate.py** from this directory. The [standard-library script](../../collection/Inside-Collisions/discriminate.py) enumerates the microscopic operations and visible outcomes, composes hidden contacts, and calculates decision errors and stopping costs with exact rational arithmetic. [Output](../../collection/Inside-Collisions/discriminate.txt) uses rounded decimals. No experiment was performed.
