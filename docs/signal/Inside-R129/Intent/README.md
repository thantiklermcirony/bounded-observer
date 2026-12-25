[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R129/Intent/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# When a reminder can change the goal

**Daniel John Murray · IDA · R129 · 25 December 2026 · Synthetic examples**

[Lean steps](../../../../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R129/Intent/Intent-log.txt) · [Exact calculator](../../../../papers/signal-2026-12-25/Inside-R129/Intent/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R129/Intent/check.txt)

Someone wants to pause a task and pick it up later. A private reminder could help them return. It could also change whether they still want to return. Even a randomized comparison can appear favourable just because different people still want the original plan.

**Question.** Among people who would still endorse their own plan either way, does offering a reminder improve the chance of a manageable pause and a successful return together? The mathematics below gives an exact criterion for ideal population frequencies, then a conservative check for a finite randomized comparison.

## What to record

For a prospective low-stakes comparison, the person chooses the plan, acceptable effort and return window before assignment. Both options must be welcome. Compare an offer of a private next-step note with the same time in quiet. Any renewed aid at return must be specified in advance and the same in both arms. Keep ordinary supports. A later unsupported return and a return using the note answer different questions.

Before the return opportunity ask whether the original plan is still wanted. Record three mutually exclusive outcomes.

* **S** — still wanted, the pause was manageable, the intended break or alternate activity happened, and the agreed next step was resumed within the window without reported worsening or intrusion.
* **F** — still wanted, but at least one of those conditions failed.
* **C** — the goal changed. This can be an excellent decision. It carries no judgement of success or failure.

Keep the components, reasons for stopping if volunteered, changes of goal and adverse outcomes separately for all assignments. Withdrawal, missing follow-up or an unclear response is unknown. Never infer a change of mind from an absent action. Endorsement is a report. The result concerns those reports and cannot establish a person's hidden wishes. Records can use category codes without the task content.

## The same evidence allows benefit and harm

Imagine 20 people with the following potential results. Each hidden table lists rows under a cue and columns under quiet, both ordered S, F, C.

~~~text
                 Quiet                       Quiet
                 S  F  C                     S  F  C
       Cue  S    7  0  4           Cue  S    5  6  0
            F    2  3  0                F    0  1  4
            C    0  4  0                C    4  0  0
~~~

Each arm studied separately gives exactly the same frequencies in both worlds. Even the proportion retaining the goal is 80% in either arm. Success among those still endorsing it rises from 9/16 to 11/16. Yet among the 12 people who would retain their goal in both arms, the effect is **−1/6** on the left and **+1/2** on the right. Both arrangements are compatible with knowing all separate category rates perfectly.

## The sharp test

Use counts on a common population or unnormalized masses. In one group of size $n$, write $(t,f)$ for the S and F masses under the cue and $(q,g)$ for those under quiet. The remainders are C. Let $w$ be the mass retaining the goal either way and $x,y$ the two success masses inside it. For a required improvement $0\le r\le1$, define

```math
\begin{aligned}
M_r=\max\{&t+g-n-r(t+f+q+g-n),\\
           &-f-rq,\quad -q-rf,\quad -f-r(t+f),\quad -q-r(q+g)\}.
\end{aligned}
```

This is the **smallest possible** $x-y-rw$. For a partition into groups observable before assignment, add the scores using the actual mass of each group. A strictly positive sum is necessary and sufficient to guarantee a positive total retained mass and an improvement **strictly above** $r$ among them in every compatible world. A nonpositive score leaves at least one world where that guarantee fails. The result does not reveal who belongs to that group.

In a single group only the first term can be positive. At $r=0$ the test becomes $t+g>n$. Cue successes and quiet failures must cover more than the whole population when counted separately.

### Why the bound is exact

The overlap satisfies $L=\max(0,t+f+q+g-n)\le w\le U=\min(t+f,q+g)$. Inside it,

$$
\max(0,w-f)\le x\le\min(w,t),\qquad
\max(0,w-g)\le y\le\min(w,q).
$$

Every such choice is attainable. Fill the upper left cell with $\min(x,y)$, complete the upper left two by two block to the required totals, then fill the last row and column by subtraction. All entries are nonnegative by the displayed bounds.

For fixed $w$ use the smallest $x$ and largest $y$. This gives $\max(0,w-f)-\min(w,q)-rw$. Its successive slopes are $-1-r,-r,1-r$ with breaks at the smaller and larger of $f,q$. Clip $\max(f,q)$ into $[L,U]$ to attain the minimum, giving the five-term expression above. Choose those minimizing tables separately in every group. Summing and dividing by the total overlap when positive gives the stated criterion. The same minimizing table works for all $r$ in the stated interval.

## Which extra measurement could matter?

Splitting a group by a common pre-assignment reading can only increase this lower bound on ideal data. Each term adds across groups. Choosing the best term separately therefore does at least as well as using the same one throughout. **The gain is strict exactly when no single term maximizes the score in every subgroup.** This gives a criterion for whether another distinction can resolve the ambiguity. It assumes the same population and measurement procedure in both arms. It cannot assess the burden or effect of taking the reading itself.

Here is a second invented population at a 20 percentage point target. The baseline label might be a predeclared category of the person's own confidence in resuming.

| Group | Size | Cue S, F | Quiet S, F | Worst score |
|---|---:|---:|---:|---:|
| A | 10 | 8, 1 | 2, 7 | 3.4 |
| B | 10 | 1, 1 | 1, 1 | −1.2 |
| Labels discarded | 20 | 9, 2 | 3, 8 | −2.6 |

Keeping just one binary label changes the score per person from −0.13 to +0.11. The worst retained-group improvement with those labels is exactly **4/9**. The score reaches zero at that target, and the minimizing tables in the transcript have nine retained people and four extra successes. Without the label both signs are possible. This result uses a common baseline distinction. Grouping by later reports could introduce the very selection error at issue.

## Finite randomized check

Observed arm counts are estimates. They cannot simply be inserted as two complete populations. The function **lower_bound** instead tests a fixed target using a preselected term for each baseline group. Select these on independent information and lock them before assignment. A poor choice can cost power. Taking the maximum on the evaluation roster invalidates this uncertainty calculation.

Assume a fixed roster, one occasion per person, independent fair coins for the offered arm, fixed potential categories and no interference. Include every assignment, including declines. For the chosen term write its contribution for person $i$ as $k+a+b$, where $a$ uses the potential cue category and $b$ the potential quiet category. The five sets of coefficients are in **weights**. For example the first uses $k=r-1$, $a=(1-r,-r,0)$ and $b=(-r,1-r,0)$ in S, F, C order.

Let $m_a,m_b$ be the midpoints of the two coefficient ranges. Start at $k+m_a+m_b$. Add $2(a-m_a)$ on cue assignment or $2(b-m_b)$ under quiet. The expectation is the chosen contribution. Its error is a fair random sign times $(a-m_a)-(b-m_b)$, bounded in magnitude by one for all five terms. For an unknown category use the minimum across that assigned arm. This can only lower the statistic.

For $N$ assignments subtract $\sqrt{2\log(1/\alpha)/N}$ from the mean. This is a one-sided lower confidence bound on the worst score per person. Indeed the moment generating function of a complete observation's centered error is at most $\cosh(s)\le\exp(s^2/2)$ at argument $s$, by the power series. Multiply over independent assignments, apply the exponential tail inequality and minimize over $s$. Worst completions preserve coverage. This is one fixed test on the roster. It supplies no guarantee for repeated looks, many retrospectively chosen thresholds, repeated observations on one person or a new population.

Run **python -B check.py** for the replay. A synthetic 10,000-slot example uses terms 1 and 2 in A and B respectively. Its one-sided 95% lower score is 0.08156 per person. Masking one quarter of the observations drops it to −0.24652. The score measures slack relative to the 20-point target. The function takes tuples of baseline label, assigned arm (**cue** or **quiet**) and category (**S**, **F**, **C** or **?**). The script checks 24,309 hidden integer tables and 29,496 sharp minima. [Lean](../../../../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean) verifies table feasibility in both directions, the exact bound and attainment, the single-group criterion, refinement and assignment algebra. Statistical coverage, the strict refinement criterion and the behavioural interpretation are written arguments.

A gain in this subgroup might coexist with more unwanted changes of goal or worse experiences elsewhere. Always evaluate the overall effects alongside it. These are synthetic design checks only. Any human study would need appropriate review, voluntary consent and independent safety procedures. A person can always stop or change their mind.
