[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R138/Choice/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can the same offer help people stay and switch?

**I Develop Awareness · Daniel John Murray · R138 · Proposed nonclinical test**

[Interactive example](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R138/Choice/index.html) · [Offline calculator](../../../../papers/signal-2026-12-25/Inside-R138/Choice/check.py) · [Worked examples and checks](../../../../papers/signal-2026-12-25/Inside-R138/Choice/check.txt)

A reader wants to finish a page. Another reader wants to put the book down. If the same reminder makes both of them close the book, it helped one person do what they originally wanted. An experiment that recruited only people seeking a break would miss the other half of the question.

The working idea of **centre** here is being able to direct attention either way at an effort the person finds acceptable. Relief, freedom to choose, and a change in a physiological reading are distinct outcomes. This page tests one observable part of the idea. No person was tested and no treatment benefit is claimed.

## Two offers that look identical in a one-way test

The entries below are invented percentages who **switched**. Each example has its own comparison with quiet.

| Condition | Wanted to stay | Wanted to switch | Smaller gain in matching the initial goal |
|---|---:|---:|---:|
| Quiet | 40% | 60% | Reference |
| Offer A | 20% | 80% | +20 points |
| Offer B | 60% | 80% | −20 points |

Both offers reach 80% among people who wanted to switch. A improves matching in both groups. B increases switching by 20 points in each group. The examples even give the two offers identical reports of ease. The contrast would be lost by defining success as quietness, a change of task or a single yes answer.

## The comparison

This is a proposal for review. The earlier IDA tests ask whether a reminder helps someone let go and whether a signal helps choose its timing. The new comparison asks whether **the same offer also preserves a person's ability to stay engaged**.

1. Use an ordinary, low-stakes activity with an available alternative. Agree on a fixed observation window and how to distinguish staying with the activity from moving to the alternative. Before assignment ask which the person wants. Someone who is undecided need not choose. Neither a headset nor a disclosure of thought content is needed.
2. Among people who would accept either condition, compare quiet with the same optional offer in both goal groups. For example, a private next-step card is available if wanted. Keep the original activity, alternative, duration and opportunity to return the same. Preserve the person's ordinary supports. Keep declines and delivery failures in the assigned group.
3. Record the action and separately ask if the original goal changed. A stop, a third activity or an ambiguous action is unresolved for this binary comparison. Keep its reason separately. A person can freely reconsider. Never reassign a person to a different starting group after the offer.
4. Ask separately, “Could you give your attention to what you wanted at an effort you found acceptable?” Also ask whether the offer or quiet period felt intrusive or made things worse. Keep adverse events, stops, delivery problems, later return and any subsequent unaided choice separately. The calculator retains an aggregate flag for any reported harm. A performance gain cannot cancel it.

Get independent review, consent, participant input on wording and meaningful differences, privacy arrangements and safety stops before human research. Respect withdrawal and permission to retain data. An unresolved answer stays unknown. If a permitted aggregate denominator cannot be established, the proposed complete-roster calculation is unavailable.

A randomized offer within each initial goal group compares offers for the people who chose that goal. It cannot establish that one person improved in both directions, that changing the goal causes the difference, or that a person felt better. A later within-person question would need willing occasions of both kinds and a separate analysis for repeated visits.

## A joint criterion and sharp bounds

Let $u$ be the offer-minus-quiet change in switching rate among people who initially wanted to switch. Let $v$ be the same change among those who wanted to stay. The two gains in matching the initial goal are $u$ and $-v$. Define

$$
D=(u-v)/2,\qquad B=(u+v)/2,\qquad
G=\min(u,-v)=D-|B|.
$$

Here $D$ measures the change in how strongly the action tracks the stated goal. $B$ measures the overall shift toward switching when both goals receive equal weight. **Both matching rates improve exactly when $D>|B|$.** For a useful improvement exceeding $m$ in each direction require $G>m$. A large gain in the more common goal cannot cover a loss in the other. The formula describes rates and does not identify a psychological mechanism.

For one group and assignment let $n$ be the total, $s$ the known switches and $a$ the unresolved actions. The known matches $k$ are $s$ in the switch group and $n-s-a$ in the stay group. The match rate lies in $[k/n,(k+a)/n]$. Subtract opposite endpoints for offer minus quiet. Call the resulting gain intervals $[L_1,U_1]$ and $[L_2,U_2]$. Then

$$
\boxed{\min(L_1,L_2)\ \le\ G\ \le\ \min(U_1,U_2).}
$$

Both endpoints are attainable. The four cells are disjoint, so one may set all unknown offered actions against their initial goals and all unknown quiet actions in favour, then reverse the choices. These are exact bounds for binary completions of the recorded table. They do not include sampling uncertainty. When a stop makes a binary action undefined, the calculation is a sensitivity check over assignments of a score.

### A change of mind is a separate finding

The first score only describes agreement with the **initial** goal. To see how much that interpretation matters, allow either score whenever the person changed their mind or their later intent is unknown. Let $c$ count these two disjoint categories combined. With only the separate totals, the sharp range for the number of matches under this convention is

$$
[\max(0,k-c),\ \min(n,k+a+c)] .
$$

At most $c$ known matches can be lost. Put the uncertain intentions on known matches first and score all unresolved actions as mismatches to reach the lower limit. Reverse the argument for the upper limit. Apply the same difference and minimum rules. If linked counts are available, known overlaps can narrow the range. This calculation does not assume that changed intentions are mistakes.

The interactive page uses invented A and B counts. Its missing-answers preset is a separate case with 75 and 55 known matches plus 15 unresolved per offer group. This gives a smaller gain of −5 to +10 points against 60 in each quiet group. The sliders show known matches, so their maximum falls when more actions are unresolved.

**Example C.** In each offer group of 100, 78 actions match the original goal and four are unknown. Quiet has 60 matches and complete actions. The smaller gain is between 18 and 22 points. In each offer group 18 people changed their intention and four intentions are unknown. Quiet has no changes or unknown intentions in this example. Allowing either score for those occasions widens the range to **−4 to +40 points**. The change in reported ease spans −10 to +5 points. Two people in each offer group report harm and three have unknown harm status. The behavioural score cannot establish success.

## An optional sampling test for both directions together

This separate calculation requires a fixed design, independent identically distributed eligible visits within each goal, one visit per person, no interference and a **fresh independent fair coin** for offer versus quiet. Goal is recorded before the coin. The numbers of people per goal may be conditioned on. Do not condition on the observed assignment totals. Forced equal allocation, repeated use, selective exclusions, choosing a winning offer after seeing results or repeated looks require a different analysis.

Within a goal, give one point for an offer followed by a match or quiet followed by a mismatch. If the true offer effect on the match probability is $\tau$, a point has probability $(1+\tau)/2$ by conditioning on the coin. The total is binomial under these assumptions. For an unresolved action take the lower possible point, zero. This gives a conservative test for any well-defined underlying binary outcomes. It cannot create an outcome where none exists.

For each goal with $N$ assignments and $S$ points, compute the exact upper tail of $\mathrm{Binomial}(N,(1+m)/2)$ at $S$. Use the **larger** of the two tail probabilities to test whether both true gains exceed the prespecified margin $m$. If at least one gain is at most $m$, rejecting requires that particular goal's valid one-sided test to reject. Thus the chance of incorrectly declaring both gains above the margin is bounded by the chosen level. This extends the earlier IDA single-goal fair-coin calculation. It supplies no simultaneous safety or ease guarantee.

With the invented counts in A and a five-point margin the joint one-sided probability is about 0.0197 under that model. For B it is about 0.99985. Even C gives about 0.0380 for original goal matching, illustrating why changed intent and harm must remain visible. These numbers are demonstrations. No efficacy decision has been made.

## Run offline

Use Python 3.10 or later. The script needs no packages. The first command runs all invented examples and checks. The other commands accept a local aggregate CSV with one row for each combination of goal and arm. Only request the optional coin test if its assumptions apply.

~~~text
python -B check.py
python -B check.py counts.csv
python -B check.py counts.csv --coin-margin 0.05
~~~

~~~text
goal,arm,n,switched,action_unknown,changed,goal_unknown,ease_yes,ease_unknown,harm_yes,harm_unknown
~~~

Use **stay** or **switch** and **quiet** or **offer**. Use nonnegative integers and a positive total in each row. For each question, yes and unknown counts are disjoint and the remaining answers are no. Different questions can overlap. See the [transcript](../../../../papers/signal-2026-12-25/Inside-R138/Choice/check.txt) for complete sample tables. The checker verifies overlap bounds for 461 small tables. It cannot verify consent, randomization, completeness or the meaning of a reported answer. Keep private records outside the repository.
