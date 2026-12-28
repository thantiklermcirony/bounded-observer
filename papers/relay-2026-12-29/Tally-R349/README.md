# One launch, sixteen comparisons and one readable total

**Daniel John Murray · Bounded Observer · R349 supplement · 29 December 2026 · Local research draft**

[One-bit solution for the two promised layouts](Answer.pdf) · [Source](Answer.md) · [All checks](Checks.md) · [Main study](../Inside-R349/README.md) · [Apparatus](../Inside-R349/Room.md) · [Calculation](tally.py) · [Results](tally.txt) · [Lean mixing step](Mix.lean) · [Lean log](Mix-log.txt)

The seven-tick experiment can tell a star from a triangle. The problem is that keeping an answer interferes with resetting the signal. Can one launch suffice for the full statistical **total** of sixteen comparisons?

**Yes, in the specified coherent model.** On these two networks a fixed program takes 144 forward ticks, one prepared signal and a counter with 17 distinguishable states. Its single final reading has exactly the distribution of the number of failures in sixteen independent trials. The apparatus never makes sixteen separately available records. Reading intermediate results can spoil the total.

The return probabilities are calculated from the two actual wave matrices, with no hidden layout selector in the counter. The conditional errors of the stated classification rule are 0.0977% and 0.1080% in ideal arithmetic. These are theoretical probabilities, not measured performance.

## 1. The resource question

Let $P=|e\rangle\langle e|$, let $W$ be a repeatable unitary and write $p=|\langle e|W|e\rangle|^2$. Assume we can alternate $W$ and $`W^*`$, and at each arrival apply a known counter unitary conditioned coherently on $P$ versus $I-P$. The counter starts blank. The final measurement is on the counter alone. No access to matrix entries, no controlled choice of whether to run the unknown word, and no further signal launches are required. This assumes stronger controls than the single local phase plate of [the main theorem](../Inside-R349/Port.md).

**Theorem.** For any fixed positive integer $n$, counter dimension $n+1$ suffices to sample the exact distribution $\mathrm{Bin}(n,1-p)$ with $n$ alternating applications. This dimension is minimal if the counter alone must report that full distribution under one fixed readout for every $p\in[0,1]$, even allowing mixed counter states and general positive operator measurements. The lower bound does not cover a binary decision restricted to two promised values.

Alternating measurements to estimate an overlap already appear in [Farhi and colleagues, Alternating Projections](https://arxiv.org/pdf/0912.3823#page=8) and [the programme's earlier R161](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-25/Inside-R161/Loops.md). Equal outcomes on successive tests have probability $p$ independent of earlier signs. This paper asks about the coherent storage and eventual readout of their total. The binomial factors are related to [symmetric state compression and Dicke state preparation](https://arxiv.org/abs/1904.07358). We make no priority claim.

## 2. A two-dimensional calculation independent of the hidden wiring

Absorb one scalar phase into $W$ so $\langle e|W|e\rangle=c=\sqrt p$ is real and nonnegative. This is a coordinate choice only. An overall phase on one application does not change any probability. Put $s=\sqrt{1-p}$. For $s>0$ set

```math
u=(W^*e-ce)/s,\qquad v=(We-ce)/s .
```

Then $e,u$ and $e,v$ are orthonormal pairs. In these respective input and output bases, $W$ and the reverse map $`W^*`$ both have matrix

```math
\begin{pmatrix} c & s\\ s & -c\end{pmatrix}.
```

Indeed $Wu=(e-cWe)/s=se-cv$. Neither $u$ nor $v$ must be built by the experimenter. Only the original $P$ is addressed. The case $s=0$ stays on $e$ with counter zero throughout.

After $t$ applications and counter updates the joint state, up to an overall phase, will be

$$
\sum_{j=0}^t A_{t,j}|b_{t,j}\rangle|j\rangle,\qquad
A_{t,j}=\sqrt{\binom tj}\ c^{t-j}s^j .
$$

The signal $b_{t,j}$ equals $e$ for even $j$. For odd $j$ it equals $v$ after forward application and $u$ after reverse. At time zero the sum is the given preparation. The counter tracks changes of sign, so $n-j$ is the number of agreements.

## 3. The counter update

For each new label $j=1,\ldots,t$ take the branch $P$ for even $j$ and $I-P$ for odd $j$. Within that branch consider labels $(j,j-1)$ in that order. Their amplitudes immediately after the next physical application are

```math
\begin{pmatrix}(-1)^j c A_{t-1,j}\\s A_{t-1,j-1}\end{pmatrix}
=A_{t,j}\begin{pmatrix}(-1)^j\sqrt{(t-j)/t}\\\sqrt{j/t}\end{pmatrix}.
```

The unavailable coefficient at $j=t$ on the left is zero. Both equalities are the two standard ratios of binomial coefficients. Put $a=(-1)^j\sqrt{(t-j)/t}$ and $b=\sqrt{j/t}$. Apply the real rotation

```math
\begin{pmatrix}a&b\\-b&a\end{pmatrix}
```

to those two labels. The result is $(A_{t,j},0)$. Pairs for a fixed branch are disjoint. On every unused counter label apply the identity. The $P$ branch also has the unchanged amplitude $c A_{t-1,0}=A_{t,0}$ at zero. Thus the entire operation is unitary, determined by the time and label alone. This proves the formula by induction and the final probabilities by squaring.

The proof avoids a many-to-one map on arbitrary histories. Each pair of amplitudes arrives in a known ratio. Its orthogonal combination is empty on the prepared state. The inverse of the rotation still exists on the full space.

The [six Lean statements](Mix.lean) prove the exact rotation identities and binomial merge including the zero cases. The moving two-dimensional bases, scheduling and general lower bound are paper proofs.

## 4. Why even a generalized readout needs this much space

Write $x=1-p$ and suppose the same positive effects $E_0,\ldots,E_n$ summing to identity on a $D$-dimensional space give the required probabilities from states $\rho_x$. Let $S_j=\sum_{k=j}^n E_k$. Clearly $E_n$ is nonzero. For $`j<n`$, suppose the range of $E_j$ lies inside the range of $S_{j+1}$. Since this positive matrix has a smallest positive eigenvalue on its support, $E_j\le C S_{j+1}$ for some finite constant $C$. Taking expectations contradicts

$$
\frac{\binom nj x^j(1-x)^{n-j}}{\sum_{k>j}\binom nk x^k(1-x)^{n-k}}
\sim\frac{j+1}{(n-j)x}\quad(x\downarrow0).
$$

Adding $E_j$ therefore strictly increases the support dimension each time. Since $S_0=I$, this forces $D\ge n+1$. The proof uses no continuity of the family of states. A special detector capable of returning many possible random labels from one fixed state cannot evade the simultaneous constraint.

**With approximate probabilities.** If total variation error is at most $\delta$ at each of $m$ chosen parameters $x_i$, then

$$
D\ge\sum_{j=0}^n\max_i\left[\binom nj x_i^j(1-x_i)^{n-j}\right]-m\delta.
$$

Assign each count to a most likely input, breaking ties consistently. The corresponding disjoint sets give effects $F_i$ summing to identity. Each success probability is at most $`\mathrm{Tr}\,F_i`$, and at least its ideal value minus $\delta$. Sum the inequalities. The script evaluates rational grids on $[0.02,0.98]$. At error 0.01 they give necessary dimensions of at least 5, 9 and 12 for 16, 64 and 144 comparisons. These are lower bounds only. The exact endpoint argument does not settle approximation on a restricted interval.

## 5. What an unnoticed record does

At the first update let the counter mark two normalized states $r_0,r_1$ of the environment. At the second merge, the two amplitudes directed into the odd signal branch are $`-cs\,r_1`$ and $`cs\,r_0`$. The unwanted label zero there now has probability

```math
\Pr(\text{odd signal and even count zero})
=\frac{p(1-p)}{2}\|r_1-r_0\|^2 .
```

This is exactly half the reset deficit in [the notebook calculation](../Inside-R349/Room.md) for the same two record vectors. With an orthogonal leaked bit and $p=1/2$ the forbidden combination appears with probability $1/4$. The same test supplies a direct check for loss of coherence in the counter. Other implementation errors can also produce the event.

After $n$ ideal comparisons the chance that the signal itself is back on $e$ is the even-count probability

$$
\Pr(P)=\frac{1+(2p-1)^n}{2}.
$$

No promise of restoring the entire device follows. The register stores a sample of the sufficient statistic, and a permanent copy of the old outcomes cannot be requested retrospectively.

## 6. The four-site experiment

For the two marked graphs in [the network calculation](../Inside-R349/Local.md), the same word $W$ is implemented by two forward ticks, flip $f$, three forward ticks, flip $g$, two forward ticks. Since $U^6=I$ after removing a common phase, the adjoint uses four forward ticks, flip $g$, three, flip $f$, four. Eight such pairs take 144 ticks. The counter update occurs immediately after each word. A fixed cyclic clock with 144 positions can encode the schedule as in [the 24-step device](../Inside-R349/Room.md). Its states and the ten signal dimensions are additional to the counter. This gives a 24,480-dimensional implementation, with one specified initial vector. The simulation follows the occupied clock position block by block.

For $n=16$ choose the triangle if $j\le10$, equivalent to at least six agreements. Sum the corresponding binomial tails using the two actual probabilities $81/1024$ and $729/1024$.

| Device | Conditional decision error | Signal ready at the end |
|---|---:|---:|
| Star | 0.000977125 | 0.531789738 |
| Triangle | 0.001079609 | 0.500000542 |

These errors coincide with the independent-trial calculation by construction of the **total**. Even if the initial signal is costly to produce, the total can be obtained from that one launch, provided coherence and reversibility are available. The protocol uses one initialized counter, a clock and exact conditional rotations. It gives up a record of the individual outcomes. It supplies no general way of choosing the physical Hamiltonian, maintaining coherence, preparing a blank or generating subjective experience.

## Replay

Extract the study with Tally-R349 beside Inside-R349. Run **python -B tally.py** in Tally-R349 using Python 3.11 and NumPy. The output must match [tally.txt](tally.txt). The script tests 65 unitaries at all 32 stages, simulates the two full ten-dimensional wave devices with no inverse provided, checks a dephasing failure and calculates rational dimension bounds. The [main checks](../Inside-R349/Checks.md) give the Lean environment. Run **lake env lean -j3 -DwarningAsError=true PATH/Mix.lean** from that environment and compare with [Mix-log.txt](Mix-log.txt). No new physical data are used.
