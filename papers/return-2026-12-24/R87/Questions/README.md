# Five signs, six questions and sixteen linear directions

[Try the experiment](../Demo/index.html) · [General theorem](Questions.lean) · [Finite certificates](../Interview/Interview.lean) · [Independent search](check.py) · [Results](results.txt) · [Essay](../What-remains.md)

Suppose a fictional committee keeps five good or bad assessments of a project. It says yes if at least three are good. We can ask what it would say if a specified subset were reversed. Every question is relative to the same original assessment. In a device that changes its state on each reversal, flip the difference between the previous mask and the desired one. All answers are noiseless. The interviewer sees only the replies.

## What has to be carried forward?

A current yes or no divides 32 possible patterns into two groups of 16. To produce today's answer alone, two labels suffice. To answer **all** permitted questions correctly, the device needs all 32 states. Even if just one sign may be changed at a time, the numbers of classes after allowing at most zero, one and two such changes are 2, 22 and 32 respectively.

[Questions.distinguish](Questions.lean) works for any number of signs. Write the answer rule as $f$, and assume it is monotone under improving a sign and each sign is pivotal in at least one setting. If two patterns $x,y$ give identical answers after every reversal $q$, then $f$ is invariant under reversing the set where $x$ and $y$ differ. Choose a changed sign and a setting where improving that sign alone tips the answer from no to yes. Reversing the whole difference set reverses the order of that pair while preserving its answers. This violates monotonicity.

Consequently every state is distinguishable. [Questions.sharpLower and exactModel](Questions.lean) give the lower bound $2^d$ for $d$ signs and a realization storing exactly the vector. Constant rules or inaccessible interventions can break the conclusion. Parity, for instance, uses every sign but violates monotonicity and only needs two states for these questions.

## Why exactly six in the worst case?

One might expect five binary answers to recover five bits. Yet the questions allowed here are restricted. Renaming the original pattern by reversing the first mask lets us take the first question to be plain majority, with no loss. Consider the branch on which the first reply is yes.

| Signs reversed on question two | Of the 16, how many say yes again? | How many say no? |
|---|---:|---:|
| 0 | 16 | 0 |
| 1 or 2 | 10 | 6 |
| 3 or 4 | 6 | 10 |
| 5 | 0 | 16 |

No second question splits 16 into 8 and 8. Even the best split can leave ten. Three further binary answers separate at most eight. This rules out every five-question policy, including ones that choose the next question in light of all previous replies.

Six fixed questions suffice. Number signs from one. Reverse no signs, then sign 1, then sign 2, then pairs (1,3), (2,4), (3,4), each time starting afresh. The six replies are distinct as a string across all 32 starting patterns. In particular we recover sign 5 **without ever reversing it**. This is possible because it enters every majority decision.

[Interview.lean](../Interview/Interview.lean) checks the first count, all 32 second counts after the normalized first yes, and the six-question uniqueness certificate. The argument about renaming and the binary decision tree is given above. A separate [exhaustive computation](results.txt) searches fixed menus and recursively tries all possible adaptive splits. It finds 192 working sets of six up to complementing questions, with sign names fixed. Complementing the mask just reverses the response. No prior distribution is required.

## How many dimensions?

Let $r(z)$ count good signs and let $x\oplus q$ mean reversal. Two instruments use the **same** five stored signs and dynamics.

| Instrument | Centered reading at $z=x\oplus q$ | Real matrix rank |
|---|---|---:|
| Fraction good, rescaled | $2r(z)-5$ | 5 |
| Majority, rescaled | $`2{\bf1}_{r(z)\geq3}-1`$ | 16 |

Form a matrix with one row per original state and one column per question. The columns already have zero mean. The real rank equals the minimum number of coordinates in an unrestricted state embedding with **linear** readouts for all these columns. A factorization proves both directions. The entries depend only on the reversal difference, so the vectors $(-1)^{a\cdot x}$ form an eigenbasis. The [integer check](check.py) verifies the full basis and all eigenvalues. Majority has six eigenvalues of −12 and ten of 4, the other sixteen vanish. The fractional readout has five of −32.

Both instruments can distinguish the same 32 states. One integer from 0 to 31 is enough if the decoder can be nonlinear. With enough precision it could also be stored in a single real coordinate. **Bits, number of questions, matrix rank, smooth state dimension and spatial dimension are different quantities.** This example cannot identify the intrinsic dimension of human experience.

[Lean log](Lean-log.txt) · [Finite log](../Interview/Lean-log.txt) · [Human reports](../Reports/README.md)
