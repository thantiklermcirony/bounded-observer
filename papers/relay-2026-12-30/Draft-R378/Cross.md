# Why five independent beginnings can reveal more than one endless movie

**R378 pilot · 29 December 2026 · Local mathematical result for review**

[Exact arithmetic](cross.py) · [Output](cross.txt)

The previous study used one continuous string of signs and assumed all hidden states are unchanged under physical time reversal. Dropping that assumption allowed a reversible mechanism to imitate the whole visible law. This note gives a different solution for the noisy ring. Two complementary readouts suffice, although either one alone fails even with unlimited data. Each event need yield only one sign.

**Claim.** For the specified alternative and the reversible null class below, five independently initialized blocks suffice to keep both errors below 5%. Four cannot attain that accuracy, regardless of their length, even with both readouts whenever desired. The exact minimum is about independent stationary preparations. It is not a general minimum for arbitrary experiments on a device.

## 1. The measurement available inside the model

Every counted event carries two potential binary readings $(A,B)$. Both are even observables of the physical **event channel**, meaning a reversed marked jump has the same potential reports. The observer may passively retain one or both. Neither choosing a readout nor storing it feeds back on the source. This is a physical specification of the apparatus. It must be checked independently of the recorded string. A readout of the hidden state after a jump is not automatically an even event mark.

The null includes all stationary mechanisms for which the joint potential marked record at typical events is time-reversal invariant. In particular it includes reversible dynamics with hidden variables of either parity under the stated readout rule. Both continuously distributed and discrete hidden variables are allowed. Counted events are not lost on reversal. Blocks are independent stationary preparations. The observer cannot set or read a private variable omitted from this interface.

The alternative is the four-site process of R377, now with a second possible reading. Sites are cyclically ordered $0,1,2,3$. At unit-rate Poisson marks step clockwise with probability $9/10$ and anticlockwise otherwise. Start in uniform phase. On the new site the ideal reports are

| Site | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $A$ | + | + | − | − |
| $B$ | − | + | + | − |

Each observed mark is independently flipped with probability $1/10$. Model the potential reports as parallel marked channels. The two error bits at the same mark can be independent. Either single readout has the same law as before by rotation of the ring. Reflection preserves that one sign function and reverses the walk. Every word seen by that readout alone has the same probability as its reverse. Their *relative* orientation is the additional information.

## 2. An experiment with 130 recorded signs

In each independent block, flip one fair coin, independent of the entire system. Start with $A$ or $B$ accordingly and alternate the chosen readout for 26 consecutive events. For each of the 25 neighbouring pairs multiply the two recorded signs, and multiply again by $+1$ if the order was $AB$ or by $-1$ if it was $BA$. Sum the 25 results and give the block a positive vote if the sum exceeds zero. **Reject the reversible null precisely when all five blocks vote positive.** Fix this rule before seeing the data.

Reversing the joint potential record and reversing the chosen mask preserves the null law. For even block length reversing the mask exchanges the two equally likely starting choices. Reversing a paired reading changes the order but preserves the product of signs. Thus the total changes sign and cannot tie. A block votes positive with probability exactly $1/2$, regardless of dependence inside it. Five independent votes give false rejection $`1/32=3.125\%`$.

On the ring let $d_j=\pm1$ be the direction of motion between marks, with probability $9/10$ for clockwise, and let $\epsilon_j=\pm1$ be the sign error multiplier, positive with probability $9/10$. Inspection of the table shows that the scored pair is exactly
$$
 Z_j=d_j\epsilon_j\epsilon_{j+1}.
$$
This holds for both orders and every starting site. Each pair is positive with probability $0.756$. Adjacent pairs share an error. Treating the 25 outcomes as independent would give incorrect power.

Let $W_m(e,s)$ be the probability weight of the current error multiplier $e$ and sum $s$ after $m$ signs. Start with $W_1(e,0)=p(e)$, where $p(+)=0.9$. For each next multiplier $b$ and step $d$, add
$$
 W_m(e,s)p(b)p(d)\quad\text{to}\quad W_{m+1}(b,s+ebd).
$$
The resulting one-block success probability is $q=0.991345241077\ldots$. The probability of missing the ring is $1-q^5=0.042531200922\ldots$, below 5%. The exact script also propagates hidden site, mask, report and total directly. Both calculations agree for every even length through 26. With 24 readings this rule misses the ring with probability $0.05454\ldots$. No claim is made that 26 is the shortest possible block for other rules.

## 3. Why four independent starts cannot do it

Write $P$ for the full stationary law of the alternative, including both potential readings and all delays. Let $P^\dagger$ be its reversed law. A device chooses a fair unobserved sign at each independent initialization. In the positive branch it runs the original stationary mechanism and in the negative branch the stationary reversed one. Physical reversal exchanges branches. This is a reversible realization with the same even mark interface. Its law is
$$
 Q=\tfrac12(P+P^\dagger).
$$
For finite jump rates the reversed branch uses, from $x$ to $y$, the paired rate back multiplied by $\pi_y/\pi_x$. The branches have equal stationary event intensity. The typical-event mixture is therefore fair too.

For $m$ independent stationary starts, the all-positive branch alone implies
$$
 Q^{\otimes m}\ \ge\ 2^{-m} P^{\otimes m}
$$
as measures. Passive processing and any decision rule including independent randomization preserve this inequality on rejection. A test with power at least $0.95$ against the alternative must reject this reversible device with probability at least $0.95/2^m$. At $m=4$ that is $0.059375$. With one start the floor is $0.475$ even on an entire infinite sequence. Cutting a long record into pieces does not provide independent starts.

The construction would no longer prove this bound if the observer could set the hidden branch, had an independent guarantee that every physical state was even, or could inspect additional channels outside the interface. R377 used the stronger parity premise for its one-path test.

## 4. Why eventual mixing is not enough for a finite horizon

Add hidden jumps switching branches at constant rate $\eta>0$ without changing the site. Each switch reverses to itself under branch exchange. This finite process is irreducible with uniform stationary distribution and reversible under that involution. The public events still have unit rate.

In a block of $k$ marks the probability of no switch in the intervening waits is $(1+\eta)^{-(k-1)}$. For **mark-only** decisions on independent blocks this multiplies the all-positive floor of Section 3 once per block. The reports in the original ring are independent of the wait lengths. For four blocks of 26 at $\eta=10^{-4}$ this gives a false rejection floor of $0.05878\ldots$ at power 95%.

For decisions using waits, conditioning on no switch biases those waits. Instead couple the two mechanisms through the first switch. For rejection event $R$ on $m$ blocks of $k$ marks,
$$
 Q_\eta^{\otimes m}(R)\ \ge\
 2^{-m}\big[P^{\otimes m}(R)-1+(1+\eta)^{-m(k-1)}\big].
$$
The bracket bounds from below the joint probability of rejection and no switch given the positive initial branches. For every fixed finite horizon this tends to the old bound. Irreducibility alone supplies no uniform finite sample size.

## 5. What has to be built next

Exact independence is sufficient. More generally, the false rejection chance is at most $(0.5+\delta)^5$ if after every previous history of four or fewer successful blocks the next null probability of a positive vote is at most $0.5+\delta$. At $\delta=0.04$ this is below $0.046$. To keep the miss probability below 5% one also needs an alternative guarantee, for instance conditional success at least $0.9913$ for each block. Repeating a reset label alone establishes neither condition.

The observer needs a mechanism to prepare or isolate several histories well enough to justify multiplying their evidence. The proof supplied that ability from outside. A theory of the whole apparatus must account for its origin, the cost of the mask coin and the memory, and the ability to verify evenness of the channels. No physical measurement is claimed.

[Parity.lean](Parity.lean) verifies the finite reversal pairing and selected numerical implications. [Dependency report](Parity-log.txt). The physical reduction, exact power recursion, product-law construction and limiting argument are written proofs. This local pilot is separate from the R377 review archive.
