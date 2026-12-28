# How much room does a verdict take?

**R353 · Exact memory for a finite reversible reader**

[The experiment](../Source-R352/Late.md) · [The shorter test](Reach.md) · [Replay](record.py) · [Results](record.txt)

One bit says whether a threshold was reached. How much working memory must a reader inside the apparatus have to make that bit reliable?

For the 2,400-reading experiment the answer can be **2,401 levels** of initialized memory, exactly. Supply one unused direction per setting on each departing signal and it falls to **531**. Allow the entire memory to start in any state, supply no unused directions and insist on one repeated interaction. In the eight-dimensional signal example the exact answer becomes **$2^{7200}$ levels**. The same question and the same binary answer have radically different physical costs. Here are the assumptions behind those numbers.

## 1. A closed experiment with a specified interface

Use $N$ separate input slots. Every slot has $D=a+b$ active directions, split orthogonally into hit and miss spaces of respective positive ranks $a,b$. Optionally it has $s$ more directions that are initially empty. All dimensions count complex Hilbert space levels. $1\le h\le N$ hits are required to pass.

In the exact [R352 frame model](../Inside-R352/Share.md), with $K$ settings and signal dimension $d$, the joint hit projection on a slot is

$$
H=\sum_{j=1}^{K}|j\rangle\langle j|\otimes E_j,
\qquad E_j=L_j^\ast p_j L_j .
$$

Here $L_j$ routes the chosen ray to its rank-one read port $p_j$. Then $a=K$, $b=K(d-1)$. We use $K=d=8$ for the long example. The shorter test uses $K=2,d=8$. The volume fraction $a/D=1/8$ in both is a dimension ratio. Actual hit probabilities depend on the source.

* Supply one live memory of dimension $W$, initially independent of the slots with support rank $R$. A pure start has $R=1$. Full support means $R=W$, even if the state is far from uniform.
* At each step a unitary acts on that memory and the next slot. Its outgoing slot remains in the closed world, inaccessible to the reader for the rest of the pass. No other channel carries information to later steps. At the agreed end a binary effect on memory alone reads the verdict.
* Exactness means correct with certainty for **every** active basis string, with the basis adapted to hits and misses. This also gives the correct threshold probabilities for any joint input on the active slots. Indeed an effect between zero and identity with diagonal entries zero or one acts on each such basis vector by that eigenvalue. The same argument extends exactness from a mixed start to every vector in its support.
* In the **scheduled** version the unitary can depend on the step. Its clock and program are supplied. In the **stationary** version the same unitary repeats. One fixed unitary on the whole device can apply that gate at the front and cycle the tape. The terminal read is specified at tick $N$. Subsequent cycles can change the answer.

For the statistical test, independent uniform internal setting registers can be supplied as a product of maximally mixed states independent of the source, without an outside coin. This pays for the registers and assumes their isolation. The rank arguments below certify exact branchwise operation even on settings that are fixed. They do not establish independence. An apparatus reproducing just one average probability has a weaker task. A preloaded signal tape may be entangled. For a source adapting to previous readouts one must also implement the feedback records and their access restrictions. The verdict circuit alone provides no such interface.

Coherent control by $H$ is additional access. One can route by the setting, increment conditionally at the port and undo the routing. Having measured private probabilities alone gives no controlled gate or inverse. The model uses tensor factors, an ordered tape and controllable unitaries. It requires no spatial embedding. These assumptions specify a possible finite implementation within the matrix representation.

## 2. An exact count for any initial rank

After $t$ slots let $r=N-t$ remain. A prefix with $k$ hits needs

$$
j=\mathrm{clamp}(h-k,0,r+1)
$$

more hits, where zero means certain acceptance and $r+1$ certain rejection. Distinct $j$ are distinguishable by some common suffix. On a hit $x=1$ or miss $x=0$ the new class is $f_r(j,x)=\mathrm{clamp}(j-x,0,r)$. Write $d_1=a,d_0=b$.

**Theorem 1.** Start with $m_0(h)=R$ and all other entries zero. Set

$$
m_{t+1}(\ell)=
\left\lceil\frac{\sum_{j,x:\ f_r(j,x)=\ell}m_t(j)d_x}{D+s}\right\rceil .
$$

The exact minimum scheduled width is

$$
W_{\rm sched}=\max_{0\le t\le N}\sum_j m_t(j).
$$

**Lower bound.** For each class take the span of reachable reduced memory supports over all its basis prefixes. Two distinct classes have orthogonal spans. A common distinguishing continuation induces a single memory effect which must have eigenvalue one throughout one span and zero throughout the other. This argument works with arbitrarily entangled past outputs because they never return.

For each pair $(j,x)$ the old span tensored with the letter space maps inside the next class span tensored with the whole outgoing slot. To see the inclusion, contract the earlier output registers of a pure trajectory against arbitrary bras. Those contractions span its reduced support and commute with the next gate. Different incoming pairs occupy orthogonal domains. Unitarity preserves the sum of their dimensions, while an outgoing memory direction can accommodate at most $D+s$ such directions. Induction gives the recurrence as a lower bound.

**Construction.** At each layer assign orthogonal memory cells of the calculated dimensions. For every next class inject the incoming basis pairs into its cell times the outgoing slot basis. The ceiling guarantees enough space. Complete this partial permutation on the unused domain and range. Iterate and read the two final cells. This explicitly permits information to leave in a used slot. If the setting must be preserved and $s$ is a multiple of $K$, repeat the same construction separately within each setting using $(a,b,s)/K$. The ratios and ceilings are identical.

## 3. Initialized memory and the price of stopping early

**Theorem 2.** For a pure start the scheduled minimum is attained by **one repeated gate**. For $s>0$ put $L_+=\lceil a/s\rceil$ and $L_-=\lceil b/s\rceil$. For $s=0$ take both infinite. Then

```math
W_{\min}=\min\{N+1,\ h+L_+,\ N-h+1+L_-\}.
```

**Proof.** Each reachable undecided class needs one direction in the recurrence. Each corresponds to a single count with at most one incoming hit and one incoming miss from those classes. The accepted tail first appears at $t=h$. Its size updates from $m$ to $\lceil(Dm+a)/(D+s)\rceil$ because one more boundary class can enter on a hit each tick. Starting at zero, this grows by one until $L_+$, then stays there. Rejection works the same way with $b$ starting at $t=N-h+1$. Thus the sum at layer $t$ is

```math
t+1-[t-h+1-L_+]_+-[t-N+h-L_-]_+,\qquad [z]_+=\max(z,0)
```

with an infinite cap contributing zero subtraction. The peak is the claimed minimum.

If $N+1$ wins, cyclically increment on hits and leave misses alone. On active slots the gate is $H\otimes X+(I-H)\otimes I$ where $X$ shifts memory by one modulo $N+1$. There is no wrap during the intended pass starting at zero.

If $h+L_+$ wins, use ordinary levels $0,\ldots,h-1$ and $L_+$ accepting levels. Number the active hit directions $i=0,\ldots,a-1$. In (memory, slot) order use the disjoint cycles

$$
(0,i)\to(1,i)\to\cdots\to(h-1,i)\to
\big(h+\lfloor i/s\rfloor,D+(i\bmod s)\big)\to(0,i).
$$

Leave all remaining basis pairs fixed. The last member of each cycle uses an initially empty direction. On reaching threshold the slot takes that mark and memory remains accepting on all later active inputs. The outgoing tape now reveals the crossing time. For the third candidate interchange hits and misses, count to $N-h+1$ and invert the final verdict. This proves attainment.

| Test, $d=8$ | Spare slot directions $s$ | Pure-start minimum $W$ |
|---|---:|---:|
| 530 hits in 2,400 | 0 | 2,401 |
| Same | 1 | 538 |
| Same | 2 | 534 |
| Same | 4 | 532 |
| Same | 8 | 531 |
| 23 hits in 23 | 0 | 24 |
| Same | 1 | 15 |
| Same | 2 | 8 |
| Same | 14 | 2 |

With $s=8$ in the long test one can preserve the setting using one spare direction per signal sector. The long counter then fits in ten initialized qubits, down from twelve. For the short test one can use a single clean verdict bit if each departing setting sector has seven spare directions to absorb the **first miss**. The savings charge every available blank sector, even though only one slot ever uses it per branch. A single unrestricted spare direction shared across settings can require changing the setting.

## 4. Using less prepared memory

When $s=0$ the theorem for a pure start still requires $N+1$ levels even if slot rewriting is allowed. For larger initial ranks the scheduled construction can move part of the old memory into the outgoing signals. Here are exact values for the long test.

| Initial support rank $R$ | Minimum scheduled $W$ |
|---:|---:|
| 1 | 2,401 |
| 2 | 2,931 |
| 4 | 3,991 |
| 8 | 5,581 |
| 524,288 | 1,330,462 |
| 1,048,576 | 1,849,387 |

In twelve memory qubits, ten initialized qubits and two arbitrary ones suffice. Nine initialized and three arbitrary ones fail. With twenty-one memory qubits a single pure qubit suffices for this scheduled construction. A step-dependent controller starting in a known phase would carry preparation of its own.

**Read-only alternative.** Suppose the slot stays unchanged and its classical letter only controls a memory unitary, which may depend on the step. The exact minimum becomes $(N+1)R$. Take one representative for each count $k$, namely $1^k0^{N-k}$ below $h$ and $0^{N-k}1^k$ at or above $h$. For $`k<l<h`$, at tick $l$ a suffix with $h-l$ hits could separate the two prefixes. Their actual remaining suffixes coincide, so the orthogonality persists to the end. For $`h\le k<l`$, at tick $N-k$ the prefix counts are zero and $l-k$. A suffix with $h-1$ hits could separate them and their actual remaining suffixes again coincide. Opposite final decisions already separate the rest. Each representative carries a rank $R$ support. A cyclic count with an untouched $R$-dimensional factor attains the bound.

For a pure start and worst-case error $\epsilon\le1/2$ on each word this same family has pairwise overlaps at most $2\sqrt{\epsilon(1-\epsilon)}$. Apply Cauchy–Schwarz to the two parts of the distinguishing binary effect and use the common remaining unitary. The Gram matrix has trace $N+1$ and squared Frobenius norm at most $(N+1)(1+4N\epsilon(1-\epsilon))$. Its rank therefore gives

$$
W\ge \left\lceil\frac{N+1}{1+4N\epsilon(1-\epsilon)}\right\rceil .
$$

Even $10^{-6}$ uniform error still requires at least 2,379 levels in the long example for this read-only model. This error concerns the counter on a definite word. The statistical error of a scientific inference is a separate quantity.

## 5. No initialized directions anywhere in the reader

Set $s=0$ and $R=W$. The input may use every active direction. Write $p=a/D=u/q$ in lowest terms.

**Theorem 3.** For scheduled gates take the least common multiple of the reduced denominators of all the following masses over all $t=0,\ldots,N$ and classes $j$:

$$
B_t(j)=\sum_{k:\ \mathrm{clamp}(h-k,0,N-t+1)=j}
{t\choose k}p^k(1-p)^{t-k}.
$$

That integer is the exact minimum $W$. For **one repeated gate** the exact minimum is always $q^N$.

**Scheduled proof.** Exactness on full support lets us test the reader on maximally mixed memory and maximally mixed slots. Unitarity preserves this total state at every tick. Orthogonality of the class supports means the memory dimension of class $j$ must be $WB_t(j)$. Indeed those supports exhaust the full memory and the tracial weight of each equals its dimension fraction. Conversely when all those products are integers they satisfy Theorem 1 with no rounding, hence are attainable.

For $N=2400,h=530,p=1/8$ all layers before the last have denominators dividing $2^{7197}$. The final acceptance numerator over $8^{2400}$ is

$$
\sum_{k=530}^{2400}{2400\choose k}7^{2400-k}.
$$

The [integer replay](record.py) checks that it is divisible by four and indivisible by eight. The scheduled answer is $2^{7198}$.

**Stationary proof.** Exactness from every memory state and repetition of one gate imply that after any $N$ consecutive inputs the memory can answer for that window. No intermediate observation is needed. Start the argument at the first slot of the window. Any correlation with inaccessible older outputs can be traced away for a fixed future basis string.

Choose one word $x$ whose last $N-1$ letters contain exactly $h-1$ hits and $N-h$ misses. For any rival $y$, let $i$ be their last differing position, numbered from one. Let $k$ be the hit count strictly after $i$. Append $i-1$ letters containing $h-1-k$ hits. This is possible since their shared suffix contains at most $h-1$ hits and at most $N-h$ misses. The new window at that point passes precisely according to the original letter at $i$. Thus after the first $N$ slots the memory support for $x$ is orthogonal to **all** rival supports.

The same tracial test forces its dimension to equal $Wp^{|x|}(1-p)^{N-|x|}$, with $|x|$ the number of hits. Both $u$ and $q-u$ are coprime to $q$. The reduced denominator is $q^N$, proving necessity even for a single threshold.

To attain it, split the $D$ directions into $q$ symbols of equal multiplicity, $u$ symbols indicating a hit. Put $N$ such symbols in memory. Swap the incoming symbol with the oldest stored symbol and rotate by one position each step. After $N$ steps all old memory has gone to the outgoing slots. Read the threshold on the new symbols. In the examples the multiplicity can be the setting itself. The result is $2^{7200}$ levels for the long test and $2^{69}$ for the short test. For the all-hit short test the scheduled minimum already equals $2^{69}$ from the final mass alone.

## 6. What survives the experiment?

A record of all eight-way choices in the long test needs $8^{2400}$ distinguishable states, or 7,200 bits. If both outcomes are possible at each choice, an independently readable complete choice and outcome log needs $16^{2400}$, or 9,600 bits. Existing outgoing slots may already carry those records. They need not be copied into working memory. The equality of the first number with the stationary full-support cost here follows from $K=d=8$. Changing the number of settings changes the log cost while $q=d$ stays fixed.

A reset sending orthogonal memory states to one fixed state with nothing else changing cannot be unitary. The absorbing circuit marks the departing slot. The rolling circuit exports old memory. The ordinary counter can be undone by running the same slots backwards, provided they are still available. To keep the answer across that reversal copy the binary verdict coherently to a fresh bit first. For superposed inputs the saved bit can remain entangled with the tape. Erasing the choice generator by simply reversing its preparation generally fails once it is correlated with the record.

**Scope.** This gives a finite, reversible implementation and matching lower bounds for a stated interface. It leaves open why independent choices, prepared support, controllable contacts and the read time are available in a physical world. These are paper proofs with finite arithmetic checks. No device was measured.

The read-only comparison is related to [quantum branching programs](https://arxiv.org/abs/1103.2809). The moving-window argument uses the type of task studied in [sliding-window streaming](https://arxiv.org/abs/2402.13385). The writable slots and full-support unitary accounting above are explicit additional conditions. No priority claim is made.
