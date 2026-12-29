# How many copies can an exchange record force?

**Daniel John Murray · Bounded Observer · R391 · Written proof and finite checks**

[The earlier exchange test](../Draft-R388/Parts.md) · [Hidden memory](../Draft-R390/Source.md) · [Calculation](exchange.py) · [Output](exchange.txt)

An experimenter labels three buttons 12, 13 and 23. Each returns a plus or a minus. Every sequence of answers has exactly the probabilities predicted for exchanging three maximally mixed qubits. How much must be inside the box?

* **Three levels suffice.** Four readings can certify that two levels cannot do it.
* **Four levels suffice with a maximally mixed start.** For fixed projective signs with the update below and that start, the dimension must be a multiple of four.
* **Eight levels are required to contain three qubits.** Under the same projective and preparation conditions, if the same system passes the four-slot tests with all six pair comparisons, its signs admit a tensor representation with all four qubits.

The distinction survives at large sizes. Exchange signs alone can force an exponential amount of memory even with noise. They can still leave the identity of the individual parts undetermined.

## 1. What the buttons mean

The target uses $n\ge2$ slots of dimension $d\ge2$, starts in $I/d^n$, and has a sign $F_{ij}$ exchanging each pair of slots. A sign is a Hermitian involution. Outcome $s=\pm1$ updates the unnormalized state by $X\mapsto P_s X P_s$ with $P_s=(I+sF_{ij})/2$. A fresh run starts over. Within a run there is no reset. There is no drift between questions.

A candidate need have no slots. The general memory bound below allows arbitrary state updates. Its one requirement is that all information available across a specified cut passes through a $D$-dimensional quantum system. Include any classical memory in that count. The later reader receives no earlier record, correlated random seed, timing signal or other side information. The reader uses fresh randomness and a fixed schedule. These conditions are essential.

For the sharper **tracial test** in section 5 the candidate has fixed projective signs with the stated update and starts in $I/D$. Between questions evolution is the identity. There is no additional memory outside the stated dimension. The sign labels have a calibrated orientation. Neither a permutation action nor a tensor decomposition is assumed for the candidate.

## 2. A four-reading dimension test

For three binary slots choose a uniform random pair and read its sign. Read pair 12. Draw the cut. Read pair 12 again, then a fresh uniform random pair. Keep only the signs.

On either side classify as $C$ if pair 12 gives minus. Otherwise classify as $A$ if the random sign was plus, $B$ if it was minus. More generally use $M$ independent random pair choices on each outer end of the schedule, declaring $A$ only for all plus and a positive 12. Each question uses the same evolving box.

For $e=2^{-M}$ the target joint table, in order $A,B,C$, is

```math
P=\frac14\begin{pmatrix}
2+e^2&e(1-e)&0\\
e(1-e)&(1-e)^2&0\\
0&0&1
\end{pmatrix}.
```

To see this directly, the three-bit basis splits by number of ones. The singleton classes 000 and 111 each give a trivial representation. Each three-word class gives a fixed line and the two-dimensional plane of coordinates summing to zero. Thus half the state is always positive. On either plane the sum of the three exchanges vanishes, so the next random sign is fair for every state on that plane. The 12 sign splits the plane into two lines of equal initial weight and repeats perfectly at the cut. Starting from a tracial state on the plane, each random sign leaves that tracial state unchanged when the pair choice is forgotten and the sign retained. These facts give the table.

For any candidate joint distribution $Q$, write $q_i=\sum_j Q_{ij}$. Conditional on first label $i$, let the transmitted state be $\rho_i$ and let $E_j$ be the later reader's measurement effects. Then

```math
D\ \ge\ S(Q):=\sum_{i:q_i>0}\frac{Q_{ii}}{q_i},
\qquad \mathrm{Tr}(\rho_i E_i)\le\mathrm{Tr}\, E_i,\qquad \sum_i E_i=I.
\tag{1}
```

For the target $S(P)=6/(2+e)$. A single random read on each end gives $12/5>2$. Thus **four signs suffice**. This comparison uses only the observed table, with the information constraint of section 1.

For total variation distance $\delta$ between the two tables and $p_{\min}=\min_i\sum_jP_{ij}>0$, the score falls by at most $2\delta/p_{\min}$. Indeed write $c_i=Q_{ii}/q_i$, using zero on missing rows. Then

$$
\sum_i |P_{ii}-c_i p_i|
=\sum_i\left|\sum_j(\mathbf1_{i=j}-c_i)(P_{ij}-Q_{ij})\right|
\le 2\delta .
$$

Here $p_i$ is the target row sum. For $M=1,2,4$ the sufficient strict thresholds for $D\ge3$ are respectively $1/40,1/16,75/704$. These are bounds on probability laws. Estimates from data would need confidence limits.

**Sharpness for every history.** On three coordinates let the buttons literally permute coordinates and start in $(3I+J)/12$, with $J$ the all-ones matrix. The fixed line has weight $1/2$ and the perpendicular plane is tracial with weight $1/2$, exactly as above. Every sequence has the target law because the repeated planes and lines in the target undergo identical operations within their type. Adding a fourth, always-positive coordinate gives the same law from $I/4$. Neither space holds three independent qubits.

## 3. Reading a large memory with exchange signs

A single fixed experiment generalizes the test. For $r=n,n-1,\ldots,2$ ask $M$ times for the exchange of a fresh uniform pair among the first $r$ slots. At $r=2$ one question suffices. After the cut reverse the list of sizes, with fresh pair choices. Forget which pairs were used. Save each sign and its group size.

Let $Z_r$ be the sum of all transpositions on the first $r$ slots and let $B_r=Z_r/\binom r2$. Each $Z_r$ commutes with every permutation of those $r$ slots, so the $B_r$ commute. At any downward step the unnormalized state so far commutes with every available exchange, initially by the tracial start. Conditioning on a sign and averaging over the pair therefore multiplies that state by $(I+sB_r)/2$. This preserves the commutation needed for the next step. The effect of the upward half, propagated backwards from $I$, is calculated in exactly the same descending order.

Consequently the joint law is a mixture of independent signs given a common label $T$ on the two sides of the cut. The label is a simultaneous eigenspace of the $B_r$, its probability is its dimension divided by $d^n$, and its eigenvalues $\theta_r(T)$ are the sign means. This is a probability identity for the chosen experiment. Individual transpositions need not commute.

Here are the representation facts used to count the labels. In the permutation action on $(\mathbb C^d)^{\otimes n}$ the distinct irreducible types correspond to partitions $\lambda$ of $n$ with at most $d$ rows. Type $\lambda$ occurs $m_\lambda$ times and has dimension $f_\lambda$. Within one copy of the type the simultaneous eigenlines are indexed by the $f_\lambda$ standard Young tableaux. One tableau is a path starting with a single square, adding a square at each step to reach $\lambda$ while keeping row lengths nonincreasing. For a square in row $i$, column $j$, its content is $j-i$. With $Z_1=0$, the eigenvalue of $Z_r-Z_{r-1}$ is the content added at step $r$. See [Schur–Weyl duality and multiplicities, §§5.18–5.22](https://math.mit.edu/~etingof/reprbook.pdf) and [Vershik and Okounkov, §§4–5](https://arxiv.org/pdf/math/0503040).

Thus the number of labels, their weights and their means are

$$
K=\sum_\lambda f_\lambda,\qquad p_T=m_{\lambda(T)}/d^n,\qquad
\theta_r(T)=\frac{\text{sum of contents through step }r}{\binom r2}.
\tag{2}
$$

These vectors distinguish paths because the possible next squares have distinct contents. At first divergence two vectors differ by at least $1/\binom n2$ in that coordinate.

**Finite decoding.** On each side choose the nearest vector of means in maximum norm, breaking ties by a fixed rule. Write $b=\binom n2$. An error smaller than $1/(3b)$ in each mean suffices. The size-two sign is deterministic given the label. For all other sizes the bounded independent sign tail bound gives total error probability across both sides at most $4(n-1)\exp[-M/(18b^2)]$. To keep this below $\eta$ take

$$
M\ge 18b^2\log(4(n-1)/\eta).
$$

This is a conservative construction. The number of questions is polynomial in $n$ and $\log(1/\eta)$. Enumerating every path is unnecessary. Round each estimated sum of contents to the nearest integer and take successive differences to find the next square. Invalid paths can return a fixed fallback label. The same success guarantee holds.

## 4. Exact minimum and a noisy bound

For this experiment the target decoded table is within $\eta$ of the ideal diagonal table with entries $p_T$. If any candidate is within $\delta$ of the actual target table, put $\epsilon=\eta+\delta$. For $\epsilon<1$,

$$
D\ge \frac{(1-\epsilon)^2}{\max_T p_T}
\ \ge\ \frac{(1-\epsilon)^2 d^n}{\sqrt{\binom{n+d^2-1}{d^2-1}}}.
\tag{3}
$$

Indeed the overlap of the candidate with the ideal diagonal satisfies

```math
1-\epsilon\le\sum_i\min(p_i,Q_{ii})
\le\sqrt{\max p_i}\sum_i\sqrt{q_i\mathrm{Tr}\, E_i}
\le\sqrt{D\max p_i}.
```

For the second inequality in (3), the algebra commuting with all exchanges has dimension $\sum_\lambda m_\lambda^2$. In the word basis a commuting matrix is constant on each simultaneous permutation orbit of two words. The orbit is specified by counts of the $d^2$ possible letter pairs. Their sum is $n$, giving the binomial coefficient in (3).

For fixed $d$ this forces $\log_2 D\ge n\log_2 d-O_d(\log n)$ at fixed error below one. For $d=2$ the multiplicities are $n-2k+1$ for shapes $(n-k,k)$, giving the sharper denominator $n+1$ in (3) in place of the square root. Almost the full number of bits needed to label a basis is forced, even though the physical parts may be ambiguous.

**The exact minimum for all histories is $K$.** For the lower bound set $\delta=0$ and take $\eta<\min_T p_T/2$. By (1) and its error estimate, the score exceeds $K-1$. The integer dimension must reach $K$. Conversely take each irreducible type once with the corresponding exchange matrices. Put the state $m_\lambda I_{f_\lambda}/d^n$ in each block. Tracing out the original multiplicities gives exactly this model for every history, including unread signs and adaptive schedules. In particular $K=\binom n{\lfloor n/2\rfloor}$ for two-level slots, by summing $f_{(n-k,k)}=\binom nk-\binom n{k-1}$ with the out-of-range term zero.

| Slots | Levels each | Full tensor | Minimum tracial sign model | Minimum with arbitrary start |
|---:|---:|---:|---:|---:|
| 3 | 2 | 8 | 4 | 3 |
| 4 | 2 | 16 | 16 | 6 |
| 5 | 2 | 32 | 16 | 10 |
| 12 | 2 | 4096 | 4096 | 924 |
| 4 | 3 | 81 | 27 | 9 |
| 6 | 4 | 4096 | 2048 | 70 |

## 5. When is a tensor representation forced?

Now impose the tracial conditions of section 1. Write $\tau=\mathrm{Tr}/D$ and $A_a$ for the candidate sign labelled by the transposition $a$. The following finite tests are necessary and sufficient to match **every** target history.

**Conjugation test.** For every pair $a,b$, let $c=aba$ as a permutation of labels. With $s_x$ the answer to button $x$, require

```math
2\,\mathbb E_{b,a,c}[s_b s_c]
-\mathbb E_{b,c}[s_b s_c]=1 .
\tag{4}
```

The middle question in the first schedule is asked with its answer discarded. The subscript specifies the schedule.

**Cycle test.** For each partition of $n$, draw a forest on the labels whose tree sizes are the parts, including isolated vertices. Read its edges once in any fixed order. For $k$ edges require a mean product of signs $d^{-k}$. One representative forest per partition suffices.

**Why this works.** The unread intervention averages $X$ and $A_a X A_a$. The left side of (4) is $\tau(A_b A_a A_c A_a)$. Its deficit from one equals $\mathrm{Tr}[(A_b-A_a A_c A_a)^2]/(2D)$. This is the positive discrepancy principle of [R373](../Draft-R373/LawPair.md) accessed with ordinary readings. Equality forces the conjugation laws. Disjoint pairs commute and adjacent pairs satisfy the braid relation, since conjugating either by the other produces the same third transposition. Together with involutivity these present the symmetric group, and conjugation by adjacent pairs produces every other labelled sign. We have a unitary representation of $S_n$.

A read weighted by its sign sends $X$ to $(A_aX+XA_a)/2$. Expanding the forest mean therefore averages normalized traces of products in several orders. In **every** order each edge joins two previously disjoint components and merges their permutation cycles. Each component ends as a single cycle. The products belong to one conjugacy class and have the same trace. Thus the forest means give the entire normalized character. The target trace is $d^{-k}$ since a fixed word must be constant on each cycle.

Conversely every history probability expands into normalized traces of words in these matrices. Equal normalized characters give all the same probabilities. In particular the tests need no coherent path superposition, control of individual input vectors or assumption about the physical layout.

If $d$ is unspecified, a single edge gives the proposed value by taking the reciprocal of its mean sign. It must be an integer at least two for the nontrivial finite target used here. A wrong assignment of buttons can pass this first test. In the four-qubit replay, connecting button 12 to exchange 13 leaves every single mean correct and drops (4) for $a=13,b=12$ from one to $1/4$.

### Exact divisibility

Write $g=d/\gcd(d,n)$. The dimensions of all tracial models passing the tests are exactly the positive multiples of

$$
D_0=d^n/g=d^{n-1}\gcd(d,n).
\tag{5}
$$

The signs admit a unitary identification as true swaps of $n$ factors of dimension $d$ with an untouched auxiliary factor **if and only if** $d^n$ divides $D$.

For the second assertion necessity follows from dimension. Sufficiency follows because the ordinary character then agrees with $D/d^n$ copies of the tensor representation. Equal characters of complex finite-group representations imply unitary equivalence.

For (5), put $q=D/d^n$. Group basis words by their counts of the $d$ letters, sorted into a partition $\lambda$ padded with zeros. For fixed ordered counts the permutation action is a single module $M_\lambda$ on words with those counts. Permuting letter names gives equivalent modules. If $k_j$ letters occur $j$ times, the number of such modules is

$$
a_\lambda=\frac{d!}{\prod_{j=0}^n k_j!}.
$$

We show that every $q a_\lambda$ must be integral. For each shape $\mu$ take its column heights $`\mu'_j`$. Divide the $n$ positions into blocks of these sizes. Project onto the subspace antisymmetric in each block by averaging signed block permutations. Its rank in any representation is an integer linear functional of the representation in the sense that ranks add on direct sums and are computed linearly from the character.

On $M_\lambda$ the rank equals the number of zero-one matrices with row sums $\lambda$ and column sums $\mu'$. A block containing a repeated letter contributes zero by antisymmetry. Otherwise each orbit of assignments to blocks contributes a single signed sum. Such a matrix requires $`\sum_{i\le h}\lambda_i\le\sum_j\min(h,\mu'_j)=\sum_{i\le h}\mu_i`$ for all $h$. With $\lambda=\mu$ the unique matrix fills each column from the top. Ordering shapes by these partial sums gives a triangular rank matrix with ones on the diagonal. Its inverse has integer entries. Applying the same rank tests to the candidate with ordinary character $q$ times the target therefore forces every $q a_\lambda$ to be an integer. Conversely any such coefficients directly build the required representation as a sum of word modules.

It remains to compute $\gcd_\lambda a_\lambda$. For all ordered count vectors of one shape, the sum of the first coordinates is $a_\lambda n/d$ by symmetry. Thus $g$ divides every $a_\lambda$. The shape $(n)$ gives $a_\lambda=d$. For a prime $p$ dividing $d$ set $s=\min(v_p(d),v_p(n))$. Choose $p^s$ equal positive counts $n/p^s$ and the rest zero. This gives $\binom d{p^s}$ with valuation $v_p(d)-s$. Indeed in $\binom{d-1}{p^s-1}$ each numerator $d-j$ and denominator $j$ have the same valuation for $`1\le j<p^s`$. This attains the required valuation at every prime. The gcd is exactly $g$, proving (5).

### One extra slot and several kinds of exchange

For $d\mid n$, (5) already forces a tensor representation. For any $d$, test **one extra slot** on the very same system, retaining the original signs. The model for $n+1$ has dimension divisible by $d^n$. Restriction to the first $n$ labels therefore forces a tensor representation for those $n$ slots with an auxiliary factor. If $d$ does not divide $n$, section 5 supplies examples where the original $n$ alone cannot force this. A fresh box at each size would lose the implication.

For several separately labelled kinds of button, with desired dimensions $d_1,\ldots,d_l$ on each slot, test (4) within each family and between families with $c=b$ for distinct families. For every tuple of partitions, including choices with empty forests, use one representative forest per family in a joint mean, requiring $\prod_i d_i^{-k_i}$. This gives the direct product $S_n^l$ and its entire normalized character. The same rank tests tensor together, so the gcd of module counts is the product of the individual gcds. Hence the minimum tracial dimension is $\prod_i d_i^{n-1}\gcd(d_i,n)$. An extra slot forces a simultaneous tensor representation for the first $n$ slots. To identify a separately supplied whole exchange as the product of its stages one must also test this equality. For commuting stage signs, a mean of one for the product of their answers followed by the whole sign suffices, by the same squared-distance identity.

## 6. What remains invisible

Having room for the tensor description does not select which operations a laboratory can perform on one part. On binary slots a diagonal unitary multiplying a word by $`(-1)^{\sum_{i<j}x_i x_j}`$ commutes with every slot permutation. It leaves every exchange sign fixed yet sends a bit flip $X_1$ to $X_1 Z_2\cdots Z_n$ by conjugation. The two choices of what counts as a single-slot flip disagree on other slots. For several families apply the same construction within one family. Independent control and the identity of the physical carriers still need evidence beyond these histories. This is where the assumed copy access in [R388](../Draft-R388/Parts.md) matters.

The memory bound (3) tolerates finite errors. The group laws and divisibility in section 5 require exact equality and a calibrated maximally mixed start. Taking a tracial start for granted would misclassify the three-level example. No spacetime geometry or direction of motion was used or recovered.

The comparison is related to [dimension bounds from preparations and measurements](https://arxiv.org/abs/1809.02414). Here the earlier and later labels come from two halves of an exchange record. The source of that record is a specified finite model. No priority claim or experimental observation is implied.

[The standard-library replay](exchange.py) compares the three small models on every four-question schedule. It propagates the projectors independently of the tableau formulas for five nested schedules, including ten questions for the binary three-slot case. It also checks the arithmetic on 165 pairs of sizes using the hook-length and Weyl dimension formulas. Run `python exchange.py` without optimization. The checks are exact synthetic calculations. The general proofs are written mathematics.
