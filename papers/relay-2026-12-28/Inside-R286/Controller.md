# Running the comparison without a hidden history tape

[Finite-source theorem](Comparison.md) · [Detailed construction and tests](oscillator.py) · [Resource examples](oscillator.txt) · [Checks](Checks.md)

## What the reader pays for

Use $1\le w\le D$ and the independent preparation of [Comparison](Comparison.md). There exists a reader with charge width $w$, a polynomial number of live states including its clock, no new ancilla at each contact, and $O(D^3/w)$ contacts. It has zero false flags on the finite reference of width $4D$ and guaranteed rejection probability at least 95% on all closed width-$`D`$ rivals. The same device also has zero false flags on the common-phase product benchmark.

The program is a fixed unitary for each choice of budgets. The active memory takes $O(\log D)$ bits or qubits **including** clock, control and flags. The program needs exact rotations and a known deadline. The register may be entangled with emitted cells. Information can leave only in those cells, which cannot be revisited. The entire world still needs a stock of incoming cells. No cheap implementation, perpetual reset or hardware precision is assumed.

The proof uses three ideas. Compare two coherent routes to the same output. Equalize their amplitude ratio after each small gain. Reversibly place obsolete control information into the existing outgoing alphabet. The code file contains the full counter ranges and tests of individual operations.

## 1. The comparison

On a neutral label prepare direct and converted arms with amplitudes $(\sqrt a,1)/\sqrt{1+a}$ for $a=78$. Keep them coherent until the end. Direct passes through the gain steps unchanged. Converted uses charge-conserving rotations. Every calculation of a public word below can be read as a decomposition in an orthogonal basis of already emitted cells. No measurements or feedback on those cells are required.

Write $d=2D+2$, $v=\max(1,w-1)$ and $K=\lceil640d/v\rceil$. A gain starts at physical charge zero or one. Copy this label into a clean neutral bit, retaining the charge. For $w\ge2$ count levels upwards from that start. For $w=1$ and a full start, count holes instead and complement the two bits of each carrier logically. This preserves physical conservation, with the ideal phase inverted up to a common phase. All gains begin at logical level zero.

On the continuing subspace of a gain, arrange that for the ideal input the converted vector is exactly $`\sqrt{R_*}`$ times the direct vector before priors, where $`R_*=1+v/(64d)`$. Both end at logical zero. The intervening reversible operation is identical on both arms and preserves proportionality even on states entangled with earlier cells. Iteration gives $`R=R_*^K\ge78^2`$ by $\log(1+x)\ge x/(1+x)$. On the active subspace accept the neutral ray proportional to $(\sqrt a,\sqrt R)$ and reject its complement. All inconclusive outcomes pass. Definitive flags reject.

On a rival the direct arm can never become inconclusive. On the active subspace with unweighted purified residual vectors $x,y$ the missed probability is

```math
 \frac{\|ax+\sqrt R\,y\|^2}{(1+a)(a+R)}
 \le \frac{2a}{(1+a)^2}(\|x\|^2+\|y\|^2).
```

Cauchy and $(a-1)(R-a^2)\ge0$ prove this. Inconclusive mass from the converted arm has coefficient $1/(1+a)$, no larger. Each arm has total squared norm at most one. Thus miss is at most $312/6241<1/20$. This argument does not multiply independent probabilities.

## 2. One gain

Use $n=128d^2$ contacts for filling, $H=4d^2$ individual bits for the middle and $n$ contacts for clearing. Within a contact the two bits are separately addressable. In each of the three stages divert histories as inconclusive on first exceeding absolute sign sum $d$, with signs $+1,-1$ for occupied and empty. A direct paired history cannot do this. Whole contacts give twice the source charge change in magnitude and at most two partial bits are cut.

For a fixed outgoing prefix, $R_j$ is the ideal squared amplitude weight at converted level $j$ relative to the direct word, excluding priors. Within the sector $(j,1),(j+1,0)$ any nonnegative redistribution of the two weights preserving their sum is realized by a rotation of the two positive square roots. The phase is common because the charge is fixed. The controller uses only earlier output counts.

**Clear.** For starting weights $B_k$, let $o,z$ count reported ones and zeros, $M=n+d/2$. Transfer squared mass $jR_j/(M-z+j)$ from $(j,0)$ to $(j-1,1)$ at each bit, for $j\ge1$. Then
$$
 R_j=\sum_{k=j}^v B_k\frac{\binom{o}{k-j}\binom{M-z+j}{j}}{\binom{M+k}{k}} .
$$
On a one the gain comes from the next level by Pascal's identity. On a zero the factor is $(M-z)/(M-z+j)$. At the end $R_0\ge (1-p)\sum B_k$ for $p=3v/(256d)$. Indeed $o\ge n-d/2$, and in the ascending product for $\binom{o}k/\binom{M+k}k$ each of at most $v$ factors loses at most $(d+v)/(M+1)$.

**Fill.** Average the reversed clearing plans in holes $k-j$ for $k=0,\ldots,v$ using equal initial weights, exchanging ones and zeros. Average their squared flows **before** rotating one vector. All start at logical zero. The resulting profile
$$
 R_j=\sum_{k=j}^v \frac{\binom z j\binom{M-o+k-j}{k-j}}{(v+1)\binom{M+k}{k}}
$$
is indexed by one integer and stage time. At the end the $k=j$ term alone gives $R_j\ge (1-p)/(v+1)$.

**Middle.** Let $c$ be its sign sum so far, $A$ the running sum of pre-step values of $c$, and $u_j=\min(j+1,v-j)/(v+1)$ for $`0\le j<v`$, zero at the two exterior indices. Before each bit shift signed squared mass $u_j c/(8d^3)$ from $(j,1)$ to $(j+1,0)$. Squaring the update of $c$ and telescoping gives after $t$ bits

```math
 R_j=R_j(\text{fill})+\frac{u_{j-1}-u_j}2\,\frac{A}{8d^3}
             +\frac{u_{j-1}+u_j}2\,\frac{t-c^2}{16d^3}.
```

The first fraction involving $A$ has magnitude at most $1/2$ and $(t-c^2)/(16d^3)\ge-1/(16d)$. Thus each weight exceeds $1/[2(v+1)]$ before any next legal update, more than required. At the end the latter term has multiplier at least $3/(16d)$ and $\sum_j u_j\ge v/4$. Clearing now leaves at least $`(1-p)(1-p+3v/(64d))\ge R_*`$ at level zero. Divert other levels to an inconclusive label. At zero keep just the fraction $`R_*/R_0`$ in squared amplitude by a controlled rotation into that label. This leaves the same ratio on every continuing word and restores the physical starting charge. No data on the direct route were discarded to achieve this ratio.

## 3. Emptying counters without erasing their information

Combine obsolete counters and the start bit into one integer $`0\le r<M_c`$, with
$$
 M_c=2(2n+1)^2(2d+3)(2Hd+1).
$$
The four numerical counters track fill ones, middle $c,A$ and clear ones. Use modular additions conditioned on the still present output bits. In the middle add old $c$ to $A$ before updating $c$. The clock supplies elapsed time.

In a packing interval the carrier level $s$ is zero or one. In the arriving cell restrict to the three charge directions $00,(01+10)/\sqrt2,11$ by marking the orthogonal middle direction as a definitive flag. This costs no ideal weight. For total charge $q=s+\text{cell charge}$ equal to one or two, there are two continuing inputs per counter value and three physical output basis choices per new value. Write
$$
 2r+s=3r'+j,\qquad 0\le j<3.
$$
For $q=1$ the three choices of new level and physical word are $(0,01),(0,10),(1,00)$. For $q=2$ use $(0,11),(1,01),(1,10)$. Use identity on extreme sectors. The map is injective by quotient and remainder. Complete it unitarily on the unused columns.

Every favorable contact gives $r'-1\le(2/3)(r-1)$. At one, the only hold sets $s'=0$, so two more favorable steps suffice. Zero stays zero. On a direct closed history every $D+1$ consecutive packing contacts contain a favorable step. Otherwise the level stays fixed and every incoming pair is 00 or every pair is 11, violating the range bound. This is a support argument and the symmetric check only mixes equal charges. Hence $E=(D+1)(2\lceil\log_2 M_c\rceil+2)$ contacts suffice. Divert any residual nonzero counter as inconclusive. The two continuing arms are still proportional because they underwent exactly the same operation.

## 4. One reversible program

Use a first-stop label with distinct alternatives for each marking opportunity. A blank-to-time swap conditioned on a predicate, or a controlled two-state rotation for attenuation, is reversible. Subsequent steps bypass earlier labels. Extend paired operations by an off-code check that flags at the first such raw arrival while active. Every prefix of a rival through the first off-code event is legal on its earlier paired contacts. On stopped paths the rest of the tape can pass through. During a gain handle each complete cell's code before processing either bit. There is no implicit register reset.

The total length is $N=K(2n+H/2)+(K-1)E=O(D^3/w)$. The count before the extra finite-reference guard is bounded by $2(w+1)M_c(1+16N)(N+1)$ dimensions including charge, arms, first-stop status and clock. A cyclic clock controls a single repeated unitary $\sum_t |t+1\rangle\langle t|\otimes U_t$, with arbitrary conserving completions on unused indices. This is a uniform operation through the run, programmed for the given budgets. It is not a fixed law independent of the apparatus size.

For the finite reference add the signed output counter and first-exit marker from [Comparison](Comparison.md), at most $(2N+1)(N+1)$ additional factor on paired histories. On raw code failures keep the unconditional flag. The mask is computed before final comparison, from charge counts that do not distinguish the two orientations of a middle word. The output history remains available in principle to the world but is never read again by the device. Live memory is logarithmic. The static table and timing, the initial tape, and the destination of its entropy are real resources.

## What was tested

[oscillator.py](oscillator.py) carries the detailed proof and component tests. The constants are large. The listed example at $D=w=1$ already uses 10,966,884 contacts. A smaller unguarded deadline from the prior study with a general classical controller addresses another resource accounting. There has been no full coherent simulation at these lengths.

An independent unused route keeps a previous block average. [block.py](block.py) tests the initial recurrence only. [recycle.py](recycle.py) replaces a silent overwrite by transferring a counter bit to the outgoing 01 or 10 orientation. If too few such outcomes appear in its service interval, a separate likelihood gain pays for stopping the update. Its block constants differ from the preliminary recurrence. These are component studies, not premises of the packing proof.
