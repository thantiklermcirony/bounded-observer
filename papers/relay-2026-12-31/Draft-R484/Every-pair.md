# Every pair agrees. Do the motions commute?

**Daniel John Murray · Bounded Observer · 31 December 2026 · Follow-up calculation after R483**

[Complete finite check](AllWords.py) · [Recorded output](AllWords.txt)

## A local-to-global test with no cutoff on the histories

The anonymous Langlands project's [multiplicity-one clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L23634) concerns a specified kind of arithmetic family. It prompted a separate question. If a laboratory can compare every two histories it can compose, can it tell whether two basic motions commute?

Here a pair comparison means **the squared magnitude** of the ordinary trace overlap. This is directly relevant to the real exchange reader. Full complex traces have different information. The question is much stronger than matching single-step overlaps. Both inputs to every comparison may be words of arbitrary length, including reversed steps.

## Two exact models

Let $I$ be the two-dimensional identity, $Z=\mathrm{diag}(1,-1)$ and $X$ the two-dimensional swap of basis vectors. Use two labelled motions in dimension four.

| Model | First motion $P$ | Second motion $Q$ | Relation |
|---|---|---|---|
| A | $Z\otimes I$ | $I\otimes Z$ | $PQ=QP$ |
| B | $Z\otimes I$ | $X\otimes I$ | $PQ=-QP$ |

Both models take traces of products of reversible matrices, so each obeys the Bounded Observer exchange law. For a word $w$, count the two generator occurrences modulo two to obtain $a(w),b(w)$. Reversal of a letter does not change its action since both generators are involutions. Moving every copy of $P$ before every copy of $Q$ leaves one of four matrices $P^aQ^b$, possibly multiplied in B by a sign $\epsilon(w)$. This sign is the parity sign of the required interchanges. In either model the four normal forms are orthogonal in the matrix trace pairing.

Consequently for **all** histories $u,v$,

```math
 |\mathrm{Tr}(U_u^\dagger U_v)|^2
 =\begin{cases}
 16 & (a(u),b(u))=(a(v),b(v)),\\
 0 & \text{otherwise}.
 \end{cases}
```

Even the unsquared overlaps in B differ from those in A only by the product $\epsilon(u)\epsilon(v)$. Every closed cyclic product of such overlaps is identical in the two models because each sign occurs twice. This includes the usual three-overlap product $T$ on any three words.

## A measurement that decides

Use the three paths $I_4,P,Q$. Each pair trace vanishes. The reverse-order trace in [R482](../Draft-R482/Moving.md) is

```math
 K=\mathrm{Re}\,\mathrm{Tr}(PQ^\dagger P^\dagger Q).
```

It equals $4$ in A and $-4$ in B. The commutator cost $1-K/4$ takes its two extreme values, $0$ and $2$. The exchange memory scores are $1/9$ and $2/15$.

Use these three paths as one repeatable forward bundle in [R483's calibration experiment](../Draft-R483/Calibration.md). On three initially maximally mixed carriers measure the parity of swaps 12 and 23 successively, send each carrier through its path, then measure the same two parities on arrival. Use the product of the four signs. Its expected value is

```math
                  \frac{T+K}{2\cdot4^3}
                     =\begin{cases}+1/32&\text{A},\\-1/32&\text{B}.\end{cases}
```

Thus a single type of experiment separates the models given enough repetitions. A single shot cannot do so reliably. A deterministic transformation of the whole pair table cannot reproduce this measurement. It uses how operators multiply inside a trace, beyond the trace overlaps of the operators as vectors.

The distinction concerns the implemented matrix lifts. In B the global minus sign cancels in the ordinary conjugation channel on a single travelling state, so those single-system channels commute. Relative interference with permutations on separate carriers is the extra access that reveals the difference of these two models. If a complex return for a full commutator word is already given, the two models also separate immediately.

## Verification and limits

The [script](AllWords.py) closes the simultaneous set of image pairs under the two labelled steps, beginning with identity. There are exactly eight joint images. The finite table therefore covers every word, with 64 ordered pairs and 512 ordered triples. Computation uses exact small integers and rational memory scores. The proof for arbitrary lengths follows from the normal forms above. These are synthetic models and the calculation makes no claim about a measured physical system or novelty in representation theory. It uses no theorem from the anonymous repository.
