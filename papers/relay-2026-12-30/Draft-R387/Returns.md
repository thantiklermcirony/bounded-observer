# How many controls reveal the hidden order?

**Daniel John Murray · Bounded Observer · R387 · 29 December 2026 · Written proof with selected formal checks**

[Why an order exists](Order.md) · [One mark at a time](Singles.md) · [Four rotations on a rectangle](Rectangle.md) · [Physical interactions](Boundary.md) · [Reproduce](returns.py) · [Results](returns.txt)

A chain in which only one new mark can be made at a time, a square array and a collection of independent switches can answer **every** count-only experiment identically from blank. Even a researcher who knows how to ask the next question based on the previous answers cannot distinguish them. Yet the same final detector, reduced to the question “is it blank again?”, can determine all the prerequisites if the researcher can change phases during the journey.

## 1. Exact access threshold

Consider the clocks characterized in [Order](Order.md), with $m$ varying marks, in time units $g=1$. Assume both tests there unless otherwise indicated. The blank state is supplied afresh. The observer can wait under $K$, apply the count phase $e^{i\pi R/3}$ and its inverse, and finally ask if the record is blank. There are also $r$ individual binary control switches. Each applies a fixed sign depending on the parity of a subset of the marks. Write $c_a$ for the $r$-bit column specifying which switches affect mark $a$. Combined switches indexed by $h$ act by

$$
D_h|I\rangle=(-1)^{\sum_{a\in I} h\cdot c_a}|I\rangle .
$$

The columns are known, or are themselves used as the names of the marks when they are distinct and the occupied list is known. The controls do not report the values of those marks.

**Theorem.** For a fixed assignment of columns, recovery of the labelled order is possible uniformly over this class if and only if no two columns agree. With freely designed assignments the minimum is therefore $\lceil\log_2 m\rceil$ additional binary switches, including the option of a zero column. One can attain error probability at most $\delta$ with at most $2m^2$ fresh binary trials and polynomially many ideal elementary operations in $m$ and $1/\sqrt\delta$ for $0<\delta<1$. The order fixes the strengths by R386 uniqueness. This last inference can use an exponentially large linear system. A separate [signed return](Rectangle.md#3-which-way-does-the-arrow-point) estimates strengths directly.

The number of switches counts *types of control in this model*. It does not count wires, marks contacted, switching operations, implementation time or the information used to specify the columns. One switch can touch many marks. Arbitrarily precise analogue controls, other preparations, direct record access or other Hamiltonian families change the question. The distinction between a small control alphabet and cheap local apparatus is essential.

### If each extra switch can touch at most $d$ marks

For $r\ge1$ and $m\le2^r$, let $W(r,m)$ be the sum of the $m$ smallest Hamming weights of $r$-bit columns. Use the weights $0,1,\ldots,r$ with multiplicities $\binom r0,\binom r1,\ldots,\binom rr$ in increasing order. The exact additional feasibility condition is

$$
W(r,m)\le rd.
$$

Necessity counts incidences. For sufficiency choose $m$ different columns attaining $W$, minimizing the sum of squared row loads among all such choices. If one row has load at least two larger than another, more columns have pattern $10$ on the pair than $01$. At least one can be swapped to $01$ without duplicating a column. This preserves total weight and strictly decreases the sum of squares. Thus the largest load is exactly $\lceil W/r\rceil$. A single mark needs no extra switch.

| Marks | Extra switches | Smallest possible largest number of marks per extra switch |
|---:|---:|---:|
| 8 | 3 | 4 |
| 8 | 4 | 3 |
| 8 | 5 | 2 |
| 8 | 6 | 2 |
| 8 | 7 | 1 |

Even a perfectly chosen collection has to touch at least $m-1$ distinct marks, since only one can carry the all-zero column. The **shared count phase** remains a separate global resource. This counts contacts without charging an extra distance or requiring a switch's targets to be neighbours. [The enumeration](returns.py) checks all 65,808 nonempty choices of distinct columns for one through four switches.

## 2. Why counting cannot suffice

With $X$ raising, $Y=X^\dagger$ and $[Y,X]=m-2R$, the normalized vectors proportional to $X^k|\emptyset\rangle$, $k=0,\ldots,m$, form a reducing subspace for $K$ and $R$. On it the count is $k$ and the only upward matrix elements of $K$ are $\sqrt{(k+1)(m-k)}$. This follows from the [ladder identities](../Draft-R386/Growth.lean). A scalar energy offset is immaterial for ordinary evolution. The count from blank is binomial with parameter $p=\sin^2 t$.

More is true. Every operation built from free waits and functions of $R$ with arbitrary ancillary coefficients acts on that same ladder and the ancillary system. This includes count projections with no extra resolution, coherent controls on the count and instruments whose individual Kraus operators have that form. Corresponding matrices, unnormalized conditional states and all outcome probabilities agree after each operation by induction. The argument applies to multiple blank copies and adaptive decisions. Resolving the marks and then forgetting which were seen is a different physical operation. Its effect was calculated in [Order, section 5](Order.md#5-two-switches-that-settle-the-logical-issue).

If two columns coincide, place just those two marks in an isolated component, choosing either a chain with squared strengths $2,2$ or independent marks with squared strengths $1,1$. Give each remaining mark an independent unit flip. Both obey both laws. Every switch on the ambiguous component acts through its count. The ladder argument on this component tensored with the rest proves exact indistinguishability even though the two orders have different numbers of legal strings. This proves necessity for uniform recovery. Particular orders can be easier.

## 3. A passive photograph and its cost

Write $e(S)$ for the number of linear extensions of the inherited order on $S$. Let $P$ be the full event set and $I$ an ideal of size $k$. At the first quarter-cycle the probability of $I$ is exactly

$$
\Pr_p(I)=\binom{m}{k}p^k(1-p)^{m-k}
\frac{e(I)e(P\setminus I)}{e(P)} . \tag{1}
$$

Indeed $X^k|\emptyset\rangle$ and $Y^{m-k}|P\rangle$ are proportional on the same ladder. The product of their entries at $I$ is $e(I)e(P\setminus I)$ times the product of all mark strengths. Summing over the grade counts every legal ordering once. Normalization gives the conditional distribution, and the binomial law supplies the grade probability. Equivalently choose a uniform legal ordering and take an independent binomial prefix. Choosing $p$ uniformly then gives a uniform prefix length by the beta integral.

This distribution is also obtained by choosing a uniform point of the order polytope $0\le u_a\le u_b\le1$ for $a\le b$, with each coordinate in $[0,1]$, and declaring $a$ present when $u_a\le p$. Each ordering simplex has equal volume and the coordinates within it are sorted independent uniforms. See Stanley's [Two poset polytopes](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf). This is a description of the distribution at one time. A coherent sequence of readings need not be a prewritten random ordering.

With exact probabilities at any $`0<p<1`$, $a\le b$ precisely when “$`b`$ present, $a$ absent” has probability zero. Indeed if $a\not\le b$ the ideal of all prerequisites of $b$ witnesses the contrary and has positive mass. Restricting an ordering to the two parts and remembering the interleaving gives $e(P)\le\binom mk e(I)e(P\setminus I)$. At $p=1/2$ every possible ideal therefore has probability at least $2^{-m}$. For $m\ge2$, $\lceil2^m\log(m(m-1)/\delta)\rceil$ fresh **full** photographs suffice by a union bound to find witnesses for all false implications with confidence $1-\delta$.

Two disjoint length-$`n`$ chains attain this $2^{-m}$ for $m=2n$. Seeing the last mark of one while missing the first of the other requires exactly the first chain, with probability $[p(1-p)]^n$. Even an adaptive choice of times cannot increase it above $4^{-n}$ per fresh shot. A connected two-row rectangle has a similar example with probability $(n+1)[p(1-p)]^n$, using the single top-row ordering and the top-row weight product $`(n+1)!\,n!`$ in the amplitude formula of [Rectangle](Rectangle.md). The exponential cost applies to waiting for **that particular witness**. Other inference methods can take advantage of relations among the probabilities. [Singles](Singles.md) proves reconstruction up to isomorphism for several families from exact separate single-mark traces.

## 4. Isolating a move without knowing the wiring

Write $K=\sum_a T_a$ after removing a constant. Each $T_a$ connects the legal pairs differing by $a$ and acts as zero on blocked strings. Every active block has strength $\sqrt{w_a}$. The lower bound $w_a\ge1$ follows from the imbalance difference on adding $a$. It equals two, and is $2w_a$ minus the weights of newly blocked removals and newly enabled additions. Also $`\|K\|=m`$ by [the rotation in Order](Order.md#4-what-recording-the-route-costs), hence $\sqrt{w_a}\le m$.

Total parity $(-1)^R$ is the cube of the supplied count phase and reverses $K$. The masks give the identity

$$
T_a=2^{-r}\sum_h(-1)^{h\cdot c_a}D_h K D_h^\dagger .
$$

Indeed every unwanted sign cancels in pairs, by toggling a switch separating the two columns. If redundant switches are provided, a polynomial list of masks still suffices. For example, assign a random binary linear map to $k=\lceil\log_2(2m^2)\rceil$ bits. The chance of any collision is at most $\binom m2 2^{-k}<1/4$. Test the known columns before any experiment. Alternatively choose each matrix entry to minimize the conditional expected number of colliding pairs. Each pair's probability is a product over rows, with a factor one half when a relevant bit remains free, otherwise zero or one. The final integer is zero. Combinations of the original switches realize the new masks. For a minimal assignment take the original masks directly, numbering fewer than $2m$.

Set $\tau=1/(2m)$. Approximate $V=e^{-i\tau T_a}$ by $N$ cycles through the $M$ conjugated signed generators, each for time $\tau/(MN)$. The norm error is at most $\tau^2 m^2/(2N)=1/(8N)$. For two terms the difference between the product and the exponential of the sum is bounded by the integrated commutator, at most half the time squared times the commutator norm. This follows by differentiating the product in the interaction picture and integrating the conjugation of one generator by the other. Combining terms successively and summing over pairs uses $`\|[A,B]\|\le2m^2`$. Telescope the unitary cycles. The inverse circuit has the same accuracy. This is the usual principle of [selective decoupling](https://arxiv.org/abs/1311.6787). No bounded-speed implementation of the masks is assumed.

## 5. A reliable toggle without calibrating each strength

Put $z=e^{i\pi/3}$ and $D=z^R$. Starting at $V_0=V$, form

$$
V_{j+1}=V_j D^\dagger V_j^\dagger D V_j .
$$

Each legal two-state block has consecutive counts. The two phase matrices therefore supply, up to cancelling scalar phases, the phase $z$ on the lower state and $z$ on the upper state respectively. The whole operation is the [fixed-point search step of Grover](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.95.150501) applied simultaneously to all the legal pairs. The rule applies to every mark using the **same count phase**.

In a block let $q$ be the probability of staying at the lower state. Its amplitude in the new step is its old value multiplied, up to phase, by

$$
1+(z-1)(q+z(1-q))=zq.
$$

The new failure probability is $q^3$. The other diagonal entry has the same magnitude by two-dimensional unitarity. A blocked state stays fixed. At the start, success on each active pair is at least $\sin^2(1/(2m))\ge1/(\pi^2m^2)$. With $B=3^j$ calls to the primitive or its inverse, failure is at most $\exp[-B/(\pi^2m^2)]$. Up to phases on the output strings the repeated circuit is within operator norm $2\sqrt{q_{\max}}$ of a permutation toggling $a$ where possible. Indeed replace each off-diagonal entry by its unit phase, remove the diagonal, and use the two-dimensional Frobenius norm. Take $q_{\max}$ to be the final maximum failure on active blocks.

For desired error $\epsilon$ in this permutation approximation, take the smallest power of three with $B\ge\pi^2m^2\log(16/\epsilon^2)$ and use $N\ge B/(4\epsilon)$ cycles per primitive. The block error is then at most $\epsilon/2$ and the accumulated synthesis error is at most $B/(8N)\le\epsilon/2$. No use is made of the unknown phases of the permutation. For clocks passing A alone the same construction works given a known uniform positive lower amplitude bound $\lambda$, replacing the factor $\pi^2m^2$ by $\pi^2m^2/\lambda^2$. Uniform polynomial cost in $m$ would then require an inverse-polynomial floor. A alone allows arbitrarily weak edges.

## 6. Learning from the return bit

Let $W$ be the word of toggles already accepted for an ascending path. To try a mark $b$ outside that path, run $W$, its proposed toggle, then $W^\dagger$. Inspect blank. For exact permutations with phases, the answer is **blank precisely if the move was blocked**. Distinct strings stay distinct under the inverse, so an allowed move cannot also return blank. This is [the reversible query](Records.lean). Implement each experiment on a fresh blank and keep the accepted word classically.

1. Repeatedly try the remaining marks until one succeeds. Append it and continue. An unfinished ideal always admits at least one addition. This costs at most $m(m+1)/2$ trials and gives a legal ordering of all marks.
2. For each mark $a$, start a new empty word and scan that same ordering once, omitting $a$. Append a mark exactly when the query says it is allowed. After each prefix the accepted set is exactly that prefix minus all $b$ with $a\le b$. If $a$ is a strict prerequisite it is missing. If it is not, no prerequisite of $b$ could depend on $a$, by transitivity. The skipped mark itself accounts for equality. [Records.lean](Records.lean) checks this induction. These scans cost $m(m-1)$ trials.

There are at most $2m^2$ trials, with at most $2m+1$ approximate toggles apiece. Choose $\epsilon=1/[8(2m+1)]$. The state error per trial is at most $1/8$, hence the chance of the wrong binary result is at most $1/64$ conditional on a correct prefix of earlier answers. To retain the stated **single-shot** trial count for arbitrary $\delta$, instead choose $\epsilon=\sqrt{\delta/(2m^2)}/(2m+1)$. A union bound gives risk at most $\delta$. This choice costs polynomially many operations in $m$ and $1/\sqrt\delta$ up to logarithms. An alternative with the fixed $1/8$ state bound and a majority of independent repetitions costs only logarithmically many repetitions in $m/\delta$ per query, with a corresponding increase in fresh trials.

**A numerical warning.** The [replay](returns.txt) uses a four-mark diamond. With six levels of amplification, a single crude averaging cycle gave a worst binary error near **99%** across 24 queries. With four cycles symmetrized by traversing the masks forward and backward at half duration, the worst error fell below **0.009%** in the calculation. Those are different control budgets. The example shows why exact averaging in an equation is insufficient to certify a finite implementation. Tiny displayed errors near floating-point precision are numerical, including rounding drift in long products.

## 7. What survives even perfect learning

Recovering the order and the effective transition strengths fixes the legal dynamics in the specified model, up to the stated conventions. It does not fix how the rest of the world implements them. [Boundary](Boundary.md) constructs distinct interaction graphs agreeing on all the legal histories. The observation that distinguishes a line from a triangle requires access to states outside those histories and, for one pair, a calibrated phase axis. This is where a claim that the observations uniquely select physical space would have to do additional work.
