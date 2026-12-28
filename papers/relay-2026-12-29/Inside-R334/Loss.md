# How much information did the observer throw away?

**R334 · Written theorem with a finite Lean certificate** · [Guide](README.md) · [Binary theorem](Threshold.md) · [Arithmetic](threshold.py) · [Output](threshold.txt)

What if the observer saves the original label before reducing it to yes or no? The experiment is unchanged. The minimum size of a classical message can change.

Fix the [same protocol](Threshold.md), publicly specified $t=q^g$ and $0\le I\le1$. The sender knows the two input bits. The reader chooses the question after the handoff. They may use independent-of-input shared randomness, with no side channel. Measure classical message size by the number of different symbols available on a single trial. Simulation means matching each conditional output distribution.

**Result.** For every $t\ge512$ and every $I$ in this family, two classical symbols are insufficient for the full three-label report. For $0\le I\le1/2$, precisely **three** symbols suffice and are necessary, while the yes-or-no report needs precisely **two**. One symbol alone would give the same marginal for all inputs, whereas $`v<z`$ for $t>1$. A three-symbol message is a trit, not three bits.

## A score for the unedited record

Label the outcomes N for the site named in the question, O for the other one of sites A and B, and C for the third site. For question A award points according to this table. For question B exchange the two middle rows using the same relative labels.

| Input | N | O | C |
|---|---:|---:|---:|
| 00 | 7 | 0 | 6 |
| 01 | 0 | 9 | 4 |
| 10 | 4 | 0 | 5 |
| 11 | 3 | 1 | 0 |

Let $W$ be the sum of the eight conditional expected rewards. For uniform inputs and questions the expected reward per trial is $W/8$.

**The two-symbol maximum is 38.** At a fixed random seed each message specifies a pair of answers from the nine possibilities NN through CC. For each ordered pair of strings, sum over the four inputs the larger of their two row totals. [Full.lean](Full.lean) checks the 81 cases and bounds every assignment, including finite random mixtures. Fixing every random choice in advance gives the same ceiling for arbitrary independent shared randomness by averaging. Sending OC on 01 and NO elsewhere attains 38. [The numeric check](threshold.py) separately visits all $81\cdot16=1296$ strategies. The coefficients were found by searching for a separating linear score on the limiting family. These proofs of its performance use no optimizer.

## Why the angular family always beats 38 at this scale

Use $u,v,w,z$ from [the protocol](Threshold.md). Denote the O probabilities in the first and third rows of question A by $o_0,o_2$. In the second and fourth rows O and C divide the remaining mass equally. By symmetry of the two questions,

$$
W=36+2u-13v-2w+5z-12o_0-10o_2.
$$

Write $\alpha=\arccos(-I)/\pi$. In the large-scale limit $W\to38+\alpha$. We need a uniform finite inequality, including both endpoints of $I$.

* For a triangle at radius $a$, the half-angle sine is at most the opposite length divided by twice the geometric mean of its adjacent lengths. The former is at most $b+c$ and both latter lengths are at least $a$. The angle divided by $\pi$ is at most its half-angle sine by concavity. This gives $v\le1/t$ and $o_0,o_2\le(t+1)/(2t^2)\le1/t$.
* Angles at positive radius satisfy $w\le\alpha$. For $0\le x,y\le1$ the difference $|\cos(\pi x)-\cos(\pi y)|$ is at least $2|x-y|^2$. Indeed the sine product formula gives at least $2\sin^2(\pi |x-y|/2)$. From the cosine for $u$, its excess over $I$ is at most $1/t$ since $(1+I)(1-2I)\le1$. Thus $u\ge1-\alpha-1/\sqrt{2t}$.
* For the last row $\cos(\pi z)+I=(1+I)(1+2It)/(t^2+2It+1)\le4/t$. To see the bound, the fraction increases with $I$ and at one it equals $2(1+2t)/(t+1)^2$. Hence $z\ge\alpha-\sqrt{2/t}$.

Combining these inequalities and $\alpha\ge1/2$ gives, for $t\ge512$,

$$
W\ge38+\alpha-\frac{2}{\sqrt{2t}}-5\sqrt{\frac2t}-\frac{35}{t}
\ge38+\frac{29}{512}>38.
$$

At the boundary $I=1/2$, $t=512$ the binary mean is only 0.749328. The complete table gives $W=38.641901$ to six decimals. None of these numbers are physical measurements. The finite cutoff is sufficient. Optimality of 512 is not asserted.

## How to simulate all three labels with one trit

For $I\le1/2$ this construction works already at $t\ge1$. The shared seed selects one of these four pairs of inputs with equal probability. Give the two members of the selected pair the same message. The other two inputs get distinct singleton messages. Each row of the next table gives the joint mass of choosing that pair and giving a particular answer to question A, in twelfths. Divide entries by three to obtain the conditional distribution given the pair.

| Merged inputs | N | O | C |
|---|---:|---:|---:|
| 00 and 01 | 0 | 0 | 3 |
| 00 and 10 | 2 | 0 | 1 |
| 01 and 11 | 0 | 2 | 1 |
| 10 and 11 | 2 | 0 | 1 |

For B use the row obtained by exchanging inputs 01 and 10. Relative answer labels already exchange the site names. The reserved masses for question A for the four inputs, still in twelfths, are

$$
(2,0,4),\quad(0,2,4),\quad(4,0,2),\quad(2,2,2).
$$

They fit within the required marginals. On 00 the named site gets at least a third and the smallest radius gets at least a third. On 01 the two smaller radii tie at or above one third. On 10 the named site has the smallest radius and C gets $P(1,1/t,t^2)\ge P(1,1/t,t)=u\ge1/3$ by monotonicity and rescaling. On 11 the named site gets between a third and two thirds, leaving at least one sixth for each other site.

Each input is a singleton half the time. In that case draw the answer using twice the residual distribution after subtracting the reserved masses. Both answers for each of the three messages can be sampled before the question is chosen. The seed fixes the entire codebook. This matches all the conditional probabilities and proves the upper bound.

**Consequence for the programme.** The insertion threshold has a precise operational meaning for one way of recording an observation. Extending that interpretation to the raw event fails. Storing one extra distinction changes which competing explanations can be ruled out. Recording the original label permits both analyses on the same trials. Any physical use still requires the calibration and the information boundary to be established independently.

[Finite certificate](Full-log.txt) · [Intervention controls](Room.md) · [What the binary task costs](Witness.md)
