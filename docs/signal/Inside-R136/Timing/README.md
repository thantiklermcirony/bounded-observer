[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R136/Timing/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can the reading choose a better moment?

**I Develop Awareness · Daniel John Murray · Active research · 25 December 2026**

[Evidence from five studies](Evidence.md) · [Calculator](../../../../papers/signal-2026-12-25/Inside-R136/Timing/check.py) · [Example counts](../../../../papers/signal-2026-12-25/Inside-R136/Timing/example.csv) · [Replay](../../../../papers/signal-2026-12-25/Inside-R136/Timing/check.txt) · [Exact interval](../../../../papers/signal-2026-12-25/Inside-R136/Timing/exact.py) · [Exact replay](../../../../papers/signal-2026-12-25/Inside-R136/Timing/exact.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R136/Timing/Timing.lean) · [Report](../../../../papers/signal-2026-12-25/Inside-R136/Timing/Timing-log.txt)

A friend says, “I've written it down. You can pick it up later.” Does **when** you hear that change how easily you can turn to something else? Could a reading help choose the moment?

A reading could predict every answer correctly and be useless for choosing a time. Imagine that half the people always feel at ease and half never do. A sensor can identify the halves perfectly. Moving the message helps no one. The missing observation is how people respond when the time is changed independently of the reading.

## First test the idea without hardware

Define centre here as the freedom to give attention to a chosen activity at an effort the person finds acceptable, with a reliable way back to what mattered. That is one proposed outcome. It leaves room for excitement and active thought. It carries no claim about treating distress or measuring a person's whole inner life.

First compare an earlier confirmation with a later one. Use a harmless interrupted puzzle. Both arms have the same externally stored return label, the same timing of its availability and the same opportunity to resume. Give one truthful confirmation of storage and one matched neutral status message, in opposite orders. Everyone knows the design. Use a genuinely verifiable confirmation. If people are already equally sure in both arms, this manipulation may have changed little. Never put real commitments at risk.

* At baseline, elicit a chosen break activity. In the interval **after the first message and before the second**, ask “Could you give attention to what you chose with effort you found acceptable?” Record yes, no or unresolved. Count voluntary checks separately. A count cannot replace a person's answer.
* At return, score the agreed next step. Record refusal, interruption, worsening, failure of delivery and subsequent unaided choice separately. Keep these as independent requirements. A benefit on one measure cannot overrule a failure of another.
* Compare with ordinary quiet separately if evaluating the whole service. Establish consent, independent review, privacy, stop rules, the smallest useful improvement and burden limits before any human work. This package contains no such trial. Averages can hide an effect of timing in opposite directions for different people.

This variant tests the timing of a confirmation. The [earlier uncertainty test](https://github.com/thantiklermcirony/bounded-observer/tree/a6b3cb680fd8f40d71be140fdc0c83a42a116f32/apps/ida-lab/Timing) varies availability as well. The two designs answer different questions.

## What would justify a sensor?

Start with a clock, static text and the person's answers. If access is the barrier, compare a preferred audible route with the same content and timing. Bone conduction would be a delivery option. If the problem is choosing when, compare a frozen prediction using preference, task and recent history with one additional pre-message reading. Examples are a quality-checked interval series between heartbeats or a synchronized EEG feature. Record contact loss, movement and relevant confounds. A change in the reading has no intrinsic positive score. Infrared tissue exposure and TMS do not follow from this calculation and are outside this lab. [Equipment and references](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/Return/Equipment.md).

For the following analysis use one eligible visit per person, no interference between people and one fixed set of visits. Require either schedule to be acceptable at entry. Freeze the policy on separate data. Use the same equipment in both arms. Set groups from baseline information shared with the comparison policy, including task, preference and which sensors passed. Within a group the remaining variation in recommendations should come only from the extra reading if that is the claim. Keep failed readings in separate groups with a common fixed fallback. Don't train on outcomes, use later signals, replace difficult visits or choose the best sensor after seeing the results.

1. Record a **hidden** recommendation for early (1) or late (0) confirmation before any assignment. The application makes no automatic change to the person.
2. Independently toss a fair coin per visitor for which schedule is actually offered. Preserve assigned timing even when delivery fails or the person stops. Keep unobserved answers unresolved and respect withdrawal. The offer and the person's freedom to decline are part of each policy.
3. Compare following the recommendations with **shuffling those same recommendations inside each group**. Shuffling preserves the exact number of early and late offers. Average over all shuffles. Actual assignments remain independent fair coins, so their counts can differ. No one has to encounter both conditions.

This isolates information in the pairing. It cannot tell us whether to buy a headset, whether an always-early schedule would do better, or what happens on repeated use. Those require separate comparisons against available simpler alternatives and the full cost of wearing the device. Benefit may come from an unrecorded feature correlated with a reading.

## Calculation

Let $q_i$ be the recommendation and $f_g$ its mean in group $g$. Set $w_i=q_i-f_g$. Denote the fixed potential binary answers under early and late assignment by $e_i,l_i$. The improvement in mean success over the shuffle on these $N$ visits is

$$
\Delta=\frac1N\sum_i w_i(e_i-l_i).
$$

If the effect of time is constant within each group, the answer is zero. For a group of size $n$ with $k$ early recommendations, its contribution to the largest possible absolute gain is $2k(n-k)/(nN)$. Only variation inside the group can help. The total ceiling is

$$
C=\frac{\sum |w_i|}{N}=\frac{2\sum w_i^2}{N}\le 1/2 .
$$

Equality in $|\Delta|\le C$ can be attained when the recommended time always succeeds and its alternative always fails. If the ceiling is below a declared target, stop that specific comparison. More precise measurements that never change the recommendations cannot rescue it.

With actual timing $A_i$ and answer $Y_i$, the score is $w_i(2A_i-1)(2Y_i-1)$. Averaging over the two assignments gives $w_i(e_i-l_i)$. The average observed score therefore estimates $\Delta$. A missing answer spans both signs. Use the full resulting range and widen both ends by $\sqrt{C\log(40)/N}$, intersecting with $[-C,C]$. The independent summands have widths at most $2|w_i|$, so [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) gives at least 95% coverage for this single prespecified comparison. It is conditional on these potential answers and assignments. Carryover, unknown exclusions, repeated looks and generalization to other people are outside that guarantee.

## A tighter interval when the recommendations split evenly

Use this method, specified in advance, when every group either has a single recommendation throughout or exactly half of each kind. This condition concerns the hidden recommendations. Balancing the actual assignments by force would invalidate the independent-coin analysis. Never discard visits to manufacture balance.

There are $D$ informative rows with $|w_i|=1/2$. Multiply the average score and the true gain by $2N$, giving an observed sign sum $S$ and an unknown integer $j$. A row contributes a fixed +1 if only the recommended time succeeds, fixed −1 if only the other time succeeds, or a fair random sign if the two potential answers agree. Thus

$$
S=j+Z_r,\qquad 0\le r\le D-|j|,\qquad r\equiv D-j\pmod 2 ,
$$

where $Z_r$ is a sum of $r$ independent fair signs. For an observed $s>j$, the largest possible upper tail occurs at $r=D-|j|$. Indeed, adding two signs changes the tail above or at $b=s-j$ by $[\Pr(Z_r=b-2)-\Pr(Z_r=b)]/4$, nonnegative by symmetry and unimodality. For $s\le j$ the upper tail is at least half. As $j$ increases the maximal-noise distribution moves right, replacing one fixed −1 by a fair sign or a fair sign by +1.

Reject a candidate on the low side when its maximum upper tail is at most $1/40$. Reflect the calculation for the high side. The union bound gives at least 95% coverage by integer arithmetic. Missing scores take both extremes. This is inversion of randomization tests, related to [Li and Ding on binary causal effects](https://arxiv.org/abs/1509.07138). This version uses independent coins and a fixed recommendation rule. Lean checks the algebra of the score and ceiling. The probability arguments here are written proofs. The program checks every possible effect composition and attainable score through 22 informative rows.

## What the archive can tell us

The [previous signal audit](https://github.com/thantiklermcirony/bounded-observer/blob/952940452a4d4bf18f32a4adcf3a1634ae5d871b/apps/ida-lab/coverage/audit.txt) reported 109 eyes-open baselines. A total of 86 failed on every lead. The six passing patterns occurred 1, 16, 1, 2, 2 and 1 times. If the rule divided each even group equally, the 20 visits in those groups would count toward timing. The three singleton recommendations cannot be shuffled. With a common fallback on failures, $C=10/109$, about 9.17 percentage points. This reproduces the earlier number under a different comparison. For odd groups larger than one the two ceilings can differ.

**No timing assignments or answers exist in those recordings.** Imagine a new cohort with those same group sizes, no missing answers and the specified recommendations. A positive sign is a yes when the assignment matches the recommendation or a no when it differs. Negative signs are the converse. These are observed signs, never labels of who was helped.

| Invented positive signs among 20 | Score in points | Exact 95% interval in points |
|---:|---:|---:|
| 20 | 9.17 | 6.88 to 9.17 |
| 19 | 8.26 | 5.50 to 8.72 |
| 18 | 7.34 | 4.13 to 8.26 |
| 10 | 0 | −3.21 to 3.21 |

For an illustrative five-point target the exact lower limit exceeds the target at 19 or 20. Even a perfect observed score has a generic lower limit of just 3.60 points. A result spanning a threshold leaves the question open. A sufficiently low upper limit retires the specified timing rule for that target. Neither decision licenses a clinical claim.

## Run offline

Use Python 3.10 or later. The included CSV is a separate 400-visit synthetic example. Run from this folder.

~~~text
python -B check.py
python -B exact.py
python -B check.py example.csv
python -B exact.py example.csv
~~~

Use one line for every combination of group (nonnegative integer), pick and actual (0 late or 1 early), including zero cells. Total counts everyone assigned, yes counts observed successes, missing counts unresolved answers. The rest are observed no. The program checks counts only. It cannot verify consent, correct timing, a frozen rule, random assignment or completeness. Work locally with aggregate counts. Never commit private study records.
