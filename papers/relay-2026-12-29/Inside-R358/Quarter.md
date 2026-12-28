# How accurately must an observer control a phase?

**R358 · Two steps, four settings and a sharp separation**

[Longer records](Access.md) · [Scalar proof](Quarter.lean) · [Lean report](Quarter-log.txt) · [Arithmetic and matrices](quarter.py) · [Output](quarter.txt)

Send a signal out from home. Give it two steps. Halfway through, either read its location or turn a switch at home. The detector distinguishes only home and away. What is the smallest pure reversible device that could give these answers?

For the target below, two internal dimensions suffice while the switch can only preserve or reverse the sign. Adding one reliable quarter turn forces **at least four** for exact agreement, and four suffice. A three-dimensional device must miss one of the target probabilities by at least **15.45 percentage points**. If the switch turns clockwise or anticlockwise with equal probability and nobody records which, the guaranteed difference drops to zero.

Dimension here counts the total Hilbert space of the signal and internal memory in the rival. It is unrelated to the dimensions of space or a person's mental capacity. These are calculations for a proposed test. No physical trials have run.

## Four settings

Use the balanced two-mode target of [Access](Access.md) with $w=0$. For example, let the relative phase in the energy basis be $+1$ or $-1$ independently and fairly at each step. In the site basis each step then acts as an equally likely stay or swap. The last step makes either final outcome equally likely regardless of the intermediate site phase.

| Action halfway through | Record | Target |
|---|---|---|
| Read the site and continue | Both outcomes in order | Four pairs, each with probability $1/4$ |
| Leave it alone | Final site | Home with probability $1/2$ |
| Reverse the sign at home | Final site | Home with probability $1/2$ |
| Turn the home phase through a quarter circle | Final site | Home with probability $1/2$ |

The rival begins in the same pure state at home on each trial. Its two movements are unitary and fixed across settings. They may differ from one another. An intermediate read projects onto the two sites by the Lüders rule. Gates act as scalars on these same subspaces. No extra apparatus changes the hidden state while carrying out the gate or read. No future movement depends on the first outcome. The final site test uses two complementary projections. No events may be discarded.

Allow the third gate to apply a random unit phase of mean $c+id$, with $c^2+d^2\le1$. This external gate randomness is independent of the paths. A stable reversed convention has $d=-1$ in place of $d=1$. With probability $p$ of a positive quarter turn and $1-p$ of the negative one, $d=2p-1$. Keeping a separate orientation record would change the experiment.

## Exact answer

Define the discrepancy $t$ as the maximum of the four shortfalls below $1/4$ for the pairs and the three absolute final deviations from $1/2$. The minimum discrepancy over rivals of total dimension at most three is

$$
g(d)=\frac{|d|\sqrt{4+d^2}-d^2}{8}.
$$

The same answer holds for the largest total variation distance among the four settings. Total variation dominates each individual event error, and the attaining example has total variation exactly $g(d)$ on the joint trial.

### Why every small device misses

One final outcome occupies at most one complex dimension. If it occupies none, it misses by $1/2$. Otherwise its two paths have scalar amplitudes $u,v$, the first passing through home. Put $a=|u|^2$, $b=|v|^2$. With the intervening reading they are joint probabilities. Without a reading the probability for a phase $z$ is $|zu+v|^2$. Write $s=a+b$ and let $x,y$ be the interference terms for $1,i$ respectively. Then

$$
x^2+y^2=4ab,\qquad
p_+=s+x,\quad p_-=s-x,\quad p_3=s+cx+dy.
$$

Average the probability after the random gate. Replacing the phase by its mean before squaring would give a different result.

Suppose the discrepancy is at most $t\le1/4$. Then $a,b\ge 1/4-t$ and $s\ge 1/2-t$ by averaging the first two gate probabilities. Expanding $(a-1/4+t)(b-1/4+t)\ge 0$ gives $4ab\ge 1/4-t$. Put $z'=cx+dy$. Differences between gate probabilities give $|x-z'|,|x+z'|\le 2t$. Weighting their squares by $(1+c)/2$ and $(1-c)/2$ gives

$$
d^2(x^2+y^2)\le d^2(x^2+y^2)+(1-c^2-d^2)x^2\le 4t^2.
$$

Thus $d^2(1/4-t)\le4t^2$. Solving for the nonnegative root gives the claimed lower bound. Larger $t$ automatically satisfy it. For an ideal quarter turn the root is $(\sqrt5-1)/8$.

### A fixed device on the boundary

Use basis vectors $e_1,e_2,e_3$ with home spanned by $e_1,e_3$ and launch $e_1$. Put $t=g(d)$, $h=1/\sqrt2$, $l=\sqrt{1/2-2t}$, $r=2\sqrt{t}$ and $j=i$ for $d\ge0$ or $-i$ otherwise. Take these columns for the same movement twice,

```math
(h,h,0)^T,\qquad (-jl,jl,r)^T,\qquad (hr,-hr,-j\sqrt2\,l)^T.
```

The columns are orthonormal by $2l^2+r^2=1$. The joint table, with home first in both rows and columns, is

```math
\begin{pmatrix}1/4&1/4\\1/4+t&1/4-t\end{pmatrix}.
```

The two paths to away have amplitudes $1/2$ and $jhl$. The three final away probabilities are $1/2-t,1/2-t,1/2+t$ since $|d|\sqrt{1/4-t}=2t$. At $d=0$ the first two basis vectors form an invariant two-dimensional space. The four-dimensional exact implementation for every gate follows from [Access, section 4](Access.md).

## A prospective test with 1,600 launches

Choose this design before collecting data. The calibrated third phase must have $|d|\ge0.95$. The conditional probability of each scored event after **any** prior trial history must stay within 0.005 of the corresponding entry of **one fixed** rival table or the target table, respectively. This includes calibration and implementation errors within the allowance. Arbitrary switching between small devices falls outside the guarantee.

* Run 400 launches per setting. Count each whole trial once.
* Require each of the four joint counts in the first setting to reach 68.
* Require the final home count in each other setting to lie between 168 and 232 inclusive.
* Only when all requirements hold, reject the specified small-device class. Any other outcome is inconclusive.

For a compliant small device at least one fixed event misses by more than $0.15$ since $(0.95)^2(0.25-0.15)>4(0.15)^2$. With drift included, it is a joint event with conditional probability at most $0.105$, or a final outcome (possibly away) with probability at most $0.355$. The chance of passing the whole test is bounded by the larger of their upper binomial tails at 68 and 168 respectively. Each model has such an obstruction before sampling.

For the target, count failures. The upper bound is four binomial tails at 333 with probability 0.755 plus six at 233 with probability 0.505, by the union bound. Each tail comparison follows by generating a binary indicator from a fresh uniform number and its conditional chance of success given the past. Replacing that chance by a constant upper bound increases the sum pointwise. Independence between scored events is unnecessary.

| True model within the stated allowances | Calculated bound |
|---|---:|
| At most three dimensions, test wrongly rules it out | Below 0.4171% |
| Target, test fails to rule out the small class | Below 0.7171% |

[Exact rational arithmetic](quarter.py) checks the tail bounds. The same script checks 8,080 numerical switch examples and the matrices. [Lean](Quarter.lean) verifies the scalar amplitude inequality, the sharp ideal value at the scalar level and the noisy lower bound. The dimension argument, attaining unitary and statistical reasoning are given on paper.

## What the decision means

A fresh classical random bit at each step could make this table. The cost concerns a pure reversible apparatus without that supply. Other escapes include a mixed launch, an uncounted environment, an extra route to learn the setting or a disturbance during the read. A positive test challenges the joint assumptions. It cannot identify the mechanism of time or confirm the complete Bounded Observer programme.

Related work treats [reconstruction with limited control](https://arxiv.org/abs/1610.02152), [environment dimension from temporal correlations](https://arxiv.org/abs/2305.19175) and [dimension requirements for sequential measurements](https://arxiv.org/abs/2004.14854). The calculation here concerns the sharp error for one site switch, an imperfect third phase and a fixed projective instrument. No priority claim is made.
