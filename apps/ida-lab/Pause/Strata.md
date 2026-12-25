# What a record from before the break can tell us

**I Develop Awareness · A population bound for the pause experiment**

[Finite check in Python](strata.py) · [Saved output](strata.txt) · [Earlier one-group bound](https://github.com/thantiklermcirony/bounded-observer/blob/611d6ca45a2452edc14d56600434e4c4d5c3e44b/apps/ida-lab/Asking/README.md)

Imagine a person who would say they could focus on what they chose and that the effort was acceptable. Would they also pick up the puzzle again if the break went uninterrupted? Asking the question might remind them about the puzzle. It might also distract them.

**An ordinary fact recorded before assignment can narrow the answer.** Try whether a person already has a plan, or how an earlier practice round went. No sensor is needed for the calculation. The record need only help predict one side of the question. A person can be entirely predictable on a puzzle and still have an experience no device can infer.

## Identical totals, incompatible conclusions

Here are two **invented** populations. Each contains two equally common groups identifiable before assignment. Within each group, imagine assigning a question or quiet by a fair coin. Quiet means no question during the pause. Everyone can know in advance that a question is possible. Fix the same reminder and message schedule throughout.

| Group | Yes if asked | Return if asked | Both if asked | Quiet return in A | Quiet return in B |
|---|---:|---:|---:|---:|---:|
| First half | 80% | 80% | 70% | 20% | 80% |
| Second half | 20% | 20% | 10% | 80% | 20% |
| Pooled | 50% | 50% | 40% | 50% | 50% |

We want the proportion who **would say yes if asked and would return in quiet**. No visit reveals both. These are exact population ranges with no assumption about how many returns the question changes.

| Information retained | Possible joint proportion | Minimum proportion whose return changes |
|---|---:|---:|
| Pooled results alone | 0–50% | 0% |
| Groups retained in A | 0–20% | 60% |
| Groups retained in B | 30–50% | 0% |

In A the two outcomes can overlap for at most 20% in each group. In B both rates in the first group are 80%, forcing at least 60% overlap there, or 30% of the whole population. In A the two return rates differ by 60 percentage points in each group, in opposite directions. The changes cancel in the totals. Even with perfect pooled figures the two conclusions are disjoint.

## What is observed

Fix one schedule and population. Use a common distribution of question times, with an undisclosed silent time for quiet. Let $Z$ be a finite record established **before assignment** and available in either arm. Use one eligible visit per person. Within every group of positive mass, assume positive probabilities of both assignments, randomization independent of potential outcomes, consistent delivery of the assigned policy as defined, no interference, and complete, well-defined responses. Do not group by behavior caused by asking.

Let $Y$ be the potential yes answer under questioning, requiring both chosen attention and acceptable effort. Keep the two answers separately as well. Let $R_1$ and $R_0$ be the potential outcomes of the same agreed binary return task with and without a question. For each value of $Z$, suppress conditioning in the notation and write

$$
y=P(Y=1),\quad s=P(R_1=1),\quad a=P(Y=1,R_1=1),\quad r=P(R_0=1).
$$

The question arm gives the first three group probabilities. Quiet gives the fourth. The unknown group quantity is $x=P(Y=1,R_0=1)$. The target is $\mathbb E x$, averaging over groups in the target population. It concerns a possible report under asking. It cannot establish how an unasked person felt.

## The sharp interval

Put $l=\max(0,y+r-1)$ and $u=\min(y,r)$. With no extra restrictions,

$$
\mathbb E l \le \mathbb E x \le \mathbb E u,\qquad
\text{width}=\mathbb E\min(y,1-y,r,1-r).
$$

Indeed $x$ and $r-x$ must fit in the yes and other groups of sizes $y$ and $1-y$. Any such split is attainable by placing the quiet returns inside those groups. Subtracting the endpoints gives the width by considering $y+r\le 1$ and $y+r\ge 1$.

A finer record can only narrow this population interval. Averaging finer lower bounds gives at least the old lower bound because the maximum of two affine functions is convex. The corresponding minimum is concave. The width vanishes exactly when in each group of positive mass either the report or quiet return is deterministic. A change in prediction accuracy can also leave the width unchanged. For example, when quiet return remains the smallest of the four quantities in every subgroup, the width stays at its original average.

## A single limit on changes across all groups

Suppose at most a fraction $K$ of visits would change their return outcome in either direction under questioning. This is a sensitivity assumption on the **total** population. It imposes no separate cap on each group. Use $K=1$ to leave changes unrestricted. Define

$$
h=r-s,\qquad B=\mathbb E|h|,\qquad
l_0=\max(l,a+\min(0,h)),\qquad u_0=\min(u,a+\max(0,h)).
$$

The cap is feasible exactly when $K\ge B$. For a feasible cap the sharp interval is

$$
\boxed{
\max\left(\mathbb E l,\ \mathbb E l_0-\frac{K-B}{2}\right)
\le \mathbb E x \le
\min\left(\mathbb E u,\ \mathbb E u_0+\frac{K-B}{2}\right).
}
$$

For population A even a cap of 50% is impossible. A cap of 60% gives 10–20%, and 70% gives 5–20%. Identical pooled return rates alone cannot justify a cap of zero.

**Proof.** Within the yes group the return mass must change from $a$ to $x$. In the remaining group it must change from $s-a$ to $r-x$. Nesting the smaller set of returners inside the larger in each group attains the minimum fraction of changes

```math
c(x)=|x-a|+|h-(x-a)|=|h|+2\,\mathrm{dist}(x,I),
\qquad I=[a+\min(0,h),\,a+\max(0,h)].
```

Here distance is zero inside the interval and the distance to its nearest endpoint outside it. The identity follows by locating $x-a$ below, between or above $0$ and $h$. The feasible range $[l,u]$ intersects $I$. When $r\ge s$, keep all who return if asked and add $r-s$ others to form the quiet return set. When $`r<s`$, retain a subset of mass $r$ from those who return if asked. Both constructions preserve the observed question table and attain cost $|h|$. Thus the cost-minimizing segment is exactly $[l_0,u_0]$.

Averaging gives minimum change mass $B$. At this cost any average between $\mathbb E l_0$ and $\mathbb E u_0$ is attainable by mixing endpoint constructions. To go lower, start at each $l_0$ and move toward $l$. Each unit of population decrease costs exactly two extra changes until all available capacity is exhausted. Formally set $x=l_0-t(l_0-l)$ with one common $0\le t\le1$. The cost is $B+2t\mathbb E(l_0-l)$, and no cheaper decrease is possible since $c(x)\ge |h|+2(l_0-x)$ on the feasible range. Moving from $u_0$ to $u$ proves the upper result. These are constructions on probability masses, allowing fractions of mass to be split. Every intermediate value is attainable. The proof is written mathematics with independent finite checks.

## What this changes for IDA

1. Keep a few useful facts already available before the break. Use the same group definitions in both arms. Compare the width before and after retaining those facts. When comparing early and late confirmations, fix the same actual delivery conditions, compute the two ranges separately and subtract opposite endpoints. A promise everyone already knows may change only the salience of the message.
2. An extra record can help **learn about the experiment** even when it never changes the best action. A narrower interval by itself gives no reason to wear a device. If measuring alters the experience, the bounds describe the measured setting. Assess the burden and the effect of wearing separately. Data collected only after the question cannot stand in for the earlier record.
3. Keep the directly observed outcomes primary. In the question arm compare attention and effort before any late reveal. In both arms compare actual return and check changed intentions, missed cues, unwanted interruption and worsening. The joint interval answers an additional question about two possible versions of the same visit. Neither outcome by itself establishes relief or a lasting benefit.

These formulas treat probabilities as known. Small groups can exaggerate apparent differences and the estimated minimum change. For a real study, prespecify groups, estimands, uncertainty, missingness and stop rules with independent review and consent. One conservative approach is to take the union of the intervals over a simultaneous confidence region for the group probabilities and weights, including every compatible completion of well-defined missing outcomes. Empty cells cannot establish certainty. A response that is undefined after a change of plan needs its own treatment in the design.

## Finite check

Run **python -B strata.py**. The script independently enumerates every integer table on the eight possible triples $(Y,R_1,R_0)$ for groups of one through five units. It combines all unordered pairs of observed records, including unequal sizes, and checks every whole-unit cap against all possible joint counts. It treats a cap as an upper limit. A fractional endpoint can fall halfway between possible counts. The script checks inward rounding on the original grid and attains the unrounded endpoints by combining two copies with the same margins and twice the cap.

The [saved run](strata.txt) covers 1,891,575 combinations of a pair of records and a cap, including 635,040 incompatible caps and 97,457 feasible cases with a half-unit endpoint. All inputs are invented. These checks concern arithmetic and identification, with no observations about IDA users.
