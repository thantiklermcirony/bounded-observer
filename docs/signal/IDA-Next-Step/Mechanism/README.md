[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Does a less reliable reminder make us keep a better backup?

**I Develop Awareness · Mathematical proposal · Synthetic examples only**

[Offline calculation](../../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/check.py) · [Invented counts and checks](../../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/check.txt)

Imagine a puzzle with a note that tells you the next step. Sometimes the note arrives just after you need it. If you know that is likely, you might keep more of the puzzle in mind during your break. How could anyone tell?

Look at **how much worse recall is when the note arrives late**, at several announced chances of delay. In the model below, the more likely the delay, the smaller that gap must become or stay. Even unlimited hidden costs cannot explain a reversal. The test has a second surprise. A smooth change in the average can occur when nobody makes a gradual adjustment.

## 1. Separate what is known from what happens

Use three interior probabilities of a late cue, illustrated by $q=1/4,1/2,3/4$. There are two distinct draws.

1. Assign the advertised probability independently at the start. Give everyone the same kind of invented label, the same external note, preparation time and opportunity to return. Announce the true chance of delay. Leave the choice of how to prepare to the person.
2. Before deciding when the note will actually arrive, elicit the person's expectation and whether they could engage in their chosen activity at acceptable effort. Keep changes of mind, intrusion, worsening and unresolved answers separate. Asking the questions can itself alter preparation.
3. **Only then** draw whether the note appears at the return opportunity or just after it, with the advertised chance of being late. Score the agreed next step in the same window. The note eventually appears in both cases.

Inside each probability group, the second draw samples the performance of the same mix of preparations with and without a timely cue. There is no need to observe the private preparation. Use assigned conditions, keep delivery problems visible, and never classify an unresolved return as a known error or success. The first draw makes comparable groups plausible. Both draws and complete follow-up matter.

Earlier IDA work asked how much storage a note can replace, whether knowing about it changes the break, and whether the same offer helps someone stay or switch. This test asks what the **pattern of later errors** can reveal about the strategies chosen before the break ends. It provides no evidence of relief by itself.

## 2. A prediction that can fail

Take one unit of loss for an incorrect next step. A strategy $i$ has on-time error probability $a_i$, late error probability $b_i$, and an unobserved nonnegative cost $c_i$ in the same decision units. Define $L_i=b_i-a_i$. Expected cost at a stated probability $q$ is

$$
f_i(q)=c_i+a_i+qL_i .
$$

One can write this as an intercept plus a slope. The intercept includes on-time errors. Those are observable and cannot simply be renamed hidden effort. If a strategy can always ignore the note and decode optimally in each condition, also require $L_i\ge0$. The algebra below permits negative gaps to allow for a disruptive note.

Assume the same menu is available throughout. Reusing a given preparation and response rule at another probability would keep both conditional error rates and its hidden cost fixed. The observer minimizes expected cost using the stated chances. These are strong behavioural assumptions. Distrust, a change of priorities or a direct effect of the announcement on performance can break them.

Order the probabilities $`0<q_1<\cdots<q_n<1`$ and label the strategy chosen at $q_i$ by $i$, allowing ties. The optimized cost is the minimum of lines and is concave. Comparing the strategies chosen at neighbouring probabilities in both directions gives

$$
q_i(L_i-L_{i+1})\le
(a_{i+1}+c_{i+1})-(a_i+c_i)
\le q_{i+1}(L_i-L_{i+1}).
$$

Thus $L_i\ge L_{i+1}$. The **extra loss from lateness** must not increase as lateness becomes more likely. Neither the overall error rate nor reported ease has to follow that pattern.

The inequalities also survive averaging over different people if each has their own stable menu and costs in the stated units, optimizes at every probability, and the same population is represented at each level. The resulting hidden costs are averages for the selected strategies. A fit to averages cannot establish how any individual chose.

## 3. How much hidden cost would the records require?

Write $\Delta_i=L_i-L_{i+1}$ and set

$$
l_i=q_i\Delta_i+a_i-a_{i+1},\qquad
u_i=q_{i+1}\Delta_i+a_i-a_{i+1}.
$$

The comparison says $l_i\le c_{i+1}-c_i\le u_i$. These adjacent comparisons suffice. Summing from $i$ to $j-1$ bounds the intercept difference between $q_i(L_i-L_j)$ and $q_j(L_i-L_j)$ because all $\Delta_i$ are nonnegative. This supplies every pairwise comparison.

**Sharp inverse.** If a gap rises, no fit exists. Otherwise the following vector is simultaneously the smallest nonnegative fit in every coordinate.

```math
c_i^*=\max\left(0,\ \max_{j<i}\sum_{h=j}^{i-1}l_h,\quad
\max_{j>i}-\sum_{h=i}^{j-1}u_h\right).
```

Omit empty maxima. To see why, put a directed weight $l_i$ on the step from $i$ to $i+1$ and $-u_i$ on the return step. Any feasible cost at the end of a path must be at least its starting cost plus the path weight. Backtracking contributes $l_i-u_i\le0$. The heaviest path ending at a given position can therefore be taken straight, starting anywhere at zero. Its weight is the formula above. Extending a maximizing path by one step proves both required inequalities for the resulting vector.

Consequences for an otherwise unrestricted menu containing the selected plans are exact.

* A common cap $C$ on hidden costs is feasible precisely when $`C\ge\max_i c_i^*`$. Equal costs, including free preparation, work precisely when every interval $[l_i,u_i]$ contains zero.
* If a perfect backup with $a=b=0$ is always available at a hidden cost also capped by $C$, the sharp required cap rises to $`\max_i(c_i^*+a_i+q_i L_i)`$. A cheaper perfect plan would undercut a selected plan. Giving it exactly that maximum cost suffices.
* These are lower limits within a specified model. Adding the same constant to all costs leaves choices unchanged. The actual costs, their biological origin and the experience of effort are unidentified.

## 4. The same gap can mean different things

Each row lists the on-time and late error percentages at the three announced probabilities. The [transcript](../../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/check.txt) uses 400 invented visits per probability and gives **every example the same ease reports** of 80%, 60% and 40%.

| Example | On-time errors | Late errors | Extra loss from lateness | Least hidden costs |
|---|---|---|---|---|
| A | 0, 0, 0 | 80, 50, 20 | 80, 50, 20 | 0, 0.075, 0.225 |
| B | 10, 20, 40 | 90, 70, 60 | 80, 50, 20 | 0, 0, 0 |
| C | 10, 10, 10 | 80, 30, 50 | 70, 20, 40 | Impossible |

A requires a cap of at least $9/40$ of one error unit, or $3/8$ if a perfect backup must be on the menu. B can trade poorer on-time performance for better late performance without any hidden cost. C gives a 20-point reversal. Each gap depends on two rates, so repairing this reversal requires moving at least one of the four implicated rates by at least five percentage points. The script checks that five points suffice here.

These statements treat the displayed rates as exact population quantities. They are **not significance tests**. For example, if a cell of size $n$ has $f$ known failures and $u$ unresolved outcomes, allow $[f/n,(f+u)/n]$ before accounting for sampling uncertainty. With simultaneous rate intervals, subtract opposite endpoints for each gap. A later gap whose lower endpoint exceeds an earlier upper endpoint rules out monotonicity throughout those intervals. An inconclusive comparison does not validate the model.

**How much survives an error allowance?** Suppose each of A's six rates could be off by two percentage points in either direction, clipped to $[0,1]$. The required cap on selected plans is still at least **0.19**. The path from the first to the third setting gives

$$
c_3-c_1\ge (a_1+q_1 L_1)+(q_2-q_1)L_2-(a_3+q_2 L_3).
$$

The three terms can fall by at most 0.005, 0.01 and 0.02 respectively, since $a_1$ cannot fall below zero. Subtract their sum from 0.225. The bound is attained at on-time rates $(0,0.02,0.02)$ and late rates $(0.78,0.48,0.22)$. This is an illustrative tolerance box with no assumed probability of coverage.

## 5. What free storage predicts, and a second way to tell

With a fixed capacity of $D$ internal labels, $V$ distinct notes, and $K$ equiprobable tasks, an ideal decoder can retrieve at most $\min(K,D)$ tasks late and $\min(K,DV)$ on time. It can reach both limits with the same encoding. Number the tasks starting from zero and write the remainder modulo $D$ internally and the quotient modulo $V$ externally. Decode the two digits together on time and the remainder alone when late. Both conditional optima are simultaneous. At every interior $q$, a free optimum with fixed capacities must attain both. **Changing the announced chance alone then changes neither conditional error rate.** If extra internal storage is also free and available, use the maximum. Free storage alone supplies no prediction about feeling calmer.

Now allow costly internal preparation with ten equally likely tasks and a complete note. Example A has two exact explanations.

* Everyone keeps two, five or eight internal alternatives as $q$ rises. Charge zero for one or two alternatives, $3/40$ for three through five, $9/40$ for six through eight and $3/8$ for nine or ten. At the three probabilities the stated choices minimize total cost. Ties are allowed.
* Each person either keeps one alternative for free or keeps all ten at cost $0.9\theta$. They choose all ten when $q>\theta$. Give the thresholds $0,1/4,1/2,3/4$ respective population weights $1/9,3/9,3/9,2/9$. Both the error rates and the **average selected hidden costs** are identical to the first explanation.

There is a further discriminator. At $q=1/2$, take two independent invented labels for the same person on separate occasions and condition on both cues being late. Assume stable individual rules, independent labels and timing draws, and no carryover. The graded explanation gives probability $0.5^2=0.25$ of two errors. The all-or-none explanation gives $(5/9)(0.9)^2=0.45$. In general the excess over the square of the mean late-error rate equals the variance of the individual late-error probabilities under these assumptions. Other stable differences or learning could explain an observed excess. Two visits do not identify a unique mechanism.

## Reproduce

Run **python -B check.py** with Python 3. The script uses exact fractions, checks both explanations against their full menus, and compares the inverse with an independent enumeration of 729 six-rate tables. The synthetic exercise contains no human records or clinical recommendations. Any human study would require independent review, voluntary participation, privacy safeguards, stopping rules and a prespecified uncertainty analysis. Real commitments and usual supports should remain untouched.
