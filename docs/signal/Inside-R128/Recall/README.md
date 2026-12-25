[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R128/Recall/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# When two reminders make the same mistake

[Why measure both staying and switching?](../Offer/Centre.md) · [When would better timing help?](../Offer/README.md)

**Daniel John Murray · IDA · 25 December 2026 · Mathematical model**

[Lean proof](../../../../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean) · [Dependency report](../../../../papers/signal-2026-12-25/Inside-R128/Recall/Recall-log.txt) · [Exact calculator](../../../../papers/signal-2026-12-25/Inside-R128/Recall/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R128/Recall/check.txt)

Suppose a person wants to set aside a small task and come back to the correct next step. What would justify paying attention to a second cue? Even knowing the accuracy of each cue **and every frequency of agreement and disagreement** can leave three different answers possible.

## An example with no missing readings

Consider two possible next steps. Step 0 occurs 82% of the time, step 1 the other 18%. If a reminder is visibly missing 20% of the time independently of the step and otherwise correct, following it when present and guessing 0 when absent gives 96.4% accuracy. Replace the visible gaps with silent flips. Now each cue gives the wrong step 20% of the time in each class. With just one cue the best rule always chooses 0, scoring 82%. Even when the cue says 1, the correct step is more often 0.

Here are three possible worlds. Out of 1,000 cases the paired readings **11, 10, 01, 00** occur **248, 60, 60, 632** times respectively in every world. Both cues also have the same separate error rates in every world.

| Hidden counts of true 1 in those four cells | Best rule if that row is known | Accuracy |
|---|---|---:|
| 144, 0, 0, 36 | Choose 1 only on 11 | 86.0% |
| 118, 26, 26, 10 | Always choose 0 | 82.0% |
| 108, 36, 36, 0 | Choose 1 only on disagreement | 84.4% |

The remaining observations in each cell are true 0. For example, in the last row the cues disagree 120 times and step 1 is correct in 72. **The missing measurement is which step was right on the same occasions that the two cues were read.** More unlabelled pairs alone cannot resolve these worlds.

## A sharp guarantee without assuming independence

Condition on whatever reliable information is already retained. Let step 0 have probability $p\ge 1/2$. Each binary cue has conditional error $q\le 1/2$ for either true step. Assume these rates and the pair frequencies are exact. Errors may be coupled differently on each step. There is one answer, scored by exact correctness, and no other information.

If the cues disagree with probability $d$, their total probability of being wrong together is $z=q-d/2$. This follows by counting individual errors. Define $a=(1-p)(1-2q)$ and $b=(2p-1)q$. The greatest **guaranteed** accuracy against all compatible joint laws is

```math
V=\max\{p,\ 1-q,\ p+a-z\}.
```

Choose the largest term. Its rule is respectively to guess 0, follow the first cue, or choose 1 only on 11. If using both costs an extra $c\ge0$ in accuracy units over the better of guessing and one free cue, it strictly pays precisely when

$$
z+c<\min(a,b).
$$

In the example $a=0.108$, $b=0.128$, and $z=0.14$, so buying the second cue guarantees no improvement. With the same individual accuracies but 32% disagreement, $z=0.04$. Choosing 1 only on 11 now guarantees **88.8%**. If the errors were also known to be conditionally independent the score would be 90.24%. Copying the first cue gives $z=0.20$ and no gain.

### Proof

Let $h$ equal double-error mass on true 0 minus double-error mass on true 1. These masses are $(z+h)/2$ and $(z-h)/2$. Each can range from zero to its class probability times $q$, subject to their sum. Every such split works. In each class subtract double errors from each marginal error mass to get each disagreement cell, then assign the remainder to both correct. The remainder is nonnegative since $q\le1/2$. The resulting four visible probabilities are $a+z,q-z,q-z,p(1-2q)+z$.

Starting from always guessing 0, the gains from switching to 1 on each of the four cells are

$$
a-h,\quad h-b,\quad h-b,\quad -p(1-2q)-h.
$$

Since $h\le z$, the three stated rules guarantee their terms. For the upper bound choose $h=\min(z,b)$. This is feasible for every $0\le z\le q$ since $z+h\le q+b=2pq$ and $z-h\le q-b=2(1-p)q$. Only the first gain can be positive. Its best use gives $p+\max(0,a-\min(z,b))=V$, even allowing randomization. Subtracting the best single-cue or default score gives the cost test. [Lean](../../../../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean) checks the cell identities, score algebra, matching lower and upper bounds and cost test.

## Unequal cues and a concrete test

The [calculator](../../../../papers/signal-2026-12-25/Inside-R128/Recall/check.py) allows different accuracies for every class and cue. Supply the four observed totals $n$ in the order above, the total $r$ of true 1, and the totals $u,v$ of true 1 accompanied by a 1 from the first and second cue respectively. Use compatible integer counts in common units, as in this example.

~~~python
from check import solve
print(solve((248, 60, 60, 632), 180, 144, 144))
# (820, [(0, 0, 0, 0)], (108, 144))
~~~

The true 1 counts must be $(k,u-k,v-k,r-u-v+k)$. Requiring each to lie between zero and its cell total gives the interval for $k$. Any fixed decision rule scores linearly across that interval, so the calculator checks both ends for all sixteen deterministic rules.

This also attains the randomized guarantee. Minimize the sum of the larger class masses in each cell over the interval. This convex piecewise linear function gives an upper bound against any rule. At a minimum, select each cell's majority label. For tied cells either answer works there. Each tie can change the slope of the selected rule's score from $-1$ to $+1$ in that cell. At an interior minimum the possible total slopes straddle zero, and four unit slopes sum to an even integer. Choose ties to make the total slope zero. At a left or right endpoint choose a nonnegative or nonpositive slope respectively. A singleton interval needs no choice of slope. The rule then guarantees the upper bound everywhere. This general argument is a written proof. Run **python -B check.py** to replay the exact comparisons on 19,448 tables and the equal-error grid.

For IDA, first use invented, low-stakes tasks with known answers and consent. Keep both readings, the intended step and the actual answer together. Check joint errors on held-out occasions. Compare the locked paired rule against the person's own choice and the best single cue at matched burden. Freeze the acceptable cost and include uncertainty in estimated frequencies before treating any margin as positive. Independently measure whether the person could move on, how difficult that felt and whether the cue disrupted them. Easier recall can coexist with a more intrusive experience. This calculation establishes no relief or treatment effect and selects no stimulation method.
