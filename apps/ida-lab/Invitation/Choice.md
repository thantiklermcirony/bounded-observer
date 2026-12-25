# When would one more reading earn its place?

**Daniel John Murray · I Develop Awareness · 25 December 2026 · Mathematical design study**

[Exact calculation](choice.py) · [Saved checks](choice.txt) · [Earlier decision limits](https://github.com/thantiklermcirony/bounded-observer/blob/fe50a754a60faf9ef3d9f058de240fd18efdd2d6/apps/ida-lab/Choice/Ceiling.md) · [Asking about the pause](https://github.com/thantiklermcirony/bounded-observer/blob/fe50a754a60faf9ef3d9f058de240fd18efdd2d6/apps/ida-lab/Pause/README.md)

A person wants to set a task aside. They have said an invitation to check a private bookmark would be welcome, and leaving the break uninterrupted would also be fine. Could knowing one more thing, such as whether the next step changed since their last pause, improve which option they get?

**Even when a reading would be useful in every world compatible with the evidence, the evidence can still leave us unable to pick a reliable yes-or-no rule.** In the example below, getting a better answer about the outcome of an invitation is worth considering before acquiring a more detailed signal. All numbers are invented.

## Keep the person's decision first

A request or refusal settles the choice. The calculation concerns occasions where the person welcomes either option. An invitation can be declined. Stopping, changing plans and retaining ordinary supports must always be possible. A probability in this paper applies to whether an agreed invitation is offered. It never decides what someone must do.

Choose one group with the same stated preference and the same relevant information already available. Call a rule that uses just these facts a **basic rule**. Within this group it either offers the invitation or leaves the person alone. We compare with the better of these in the actual population, even if we do not yet know which is better. Mixing the two without further information cannot beat that benchmark on average.

Choose an extra reading obtained before assignment. Divide it into a few fixed categories. For example, the next step might be unchanged, changed or newly created. An existing task record could supply that distinction without asking for private content. The model compares what can be done with this information under identical conditions of measurement. A rule may use only the category in addition to the shared facts. It has no access to a person's two possible outcomes.

For a possible study, ask separately about chosen attention and acceptable effort before showing any later cue. Count two yes answers as success for this particular comparison. Keep the separate answers, later return, unaided return, interruptions, changed plans and unwanted effects visible. The person defines the goal. This unvalidated outcome concerns a report under agreed questioning. It cannot establish how the same moment would have felt without a question.

## Three invented categories

These are population masses **per 100 in each assignment**. They are exact inputs to a thought experiment. The entries give yes, no and unknown for the agreed outcome. Unknown responses can differ systematically between assignments.

| Category | Invitation | No invitation | Possible gain in points of the whole group |
|---|---:|---:|---:|
| A | 20 / 10 / 0 | 10 / 20 / 0 | +10 |
| B | 10 / 20 / 0 | 20 / 10 / 0 | −10 |
| C | 15 / 10 / 15 | 15 / 10 / 15 | −15 to +15 |

Offer in A and keep B quiet. Suppose the true gain in C is $d$ points. The gain of always offering over always leaving quiet is $10-10+d=d$. If we knew $d$, we could invite in C when it is positive and skip C otherwise. That would beat the better basic rule by **exactly 10 points whatever the missing answers were**.

But we must decide before knowing $d$. If we always invite in C, we can lose five points when $d=-15$. If we never invite in C, we can lose five points when $d=15$. A rule fixed in advance with an independent half chance in C gains at least **2.5 points** against the better basic rule in every compatible population. No probability works better in the worst case. The gain is an expectation over occasions and assignments. It is no promise about one person's experience.

A five-point target illustrates the decision. With the present uncertainty we cannot guarantee it. If five points of the previously unknown mass in each assignment were already ascertainable under the same conditions, a rule chosen after that information became available could guarantee at least five points whatever those answers turned out to be. The proof below also shows when a yes-or-no rule suffices. A refusal remains final. The calculation provides no reason to pursue a missing answer or add a question that changes the conditions.

## What a randomized invitation can identify

Let $i$ index the categories. Within the group take $y_{ji}$ and $m_{ji}$ to be the joint population masses in category $i$ with a verified success or an unknown outcome respectively, under invitation assignment $j=1$ or quiet assignment $j=0$. They include the category frequency, so the denominator for each is the whole group under that assignment. The total mass in each category is the same under either assignment.

The intended comparison assumes randomized assignment after classification, positive probability of both conditions, comparable populations, no interference and a well-defined binary outcome under each assignment. An invitation includes the possibility of declining it. Count outcomes by assignment even after a decline or delivery failure. Missing outcomes can be arbitrarily informative. For example, some people may refuse to answer precisely because they disliked the invitation. If the outcome has no meaning after a change of plan, the binary completion model needs reconsideration. It does not decide the meaning of a change of plan.

Write $D_i$ for the category's contribution to the invitation success rate minus the quiet success rate. With no additional restrictions, the sharp bounds are

$$
l_i=y_{1i}-y_{0i}-m_{0i}
\ \le D_i\le\
u_i=y_{1i}+m_{1i}-y_{0i}.
$$

To reach the lower end, let every unknown invitation outcome fail and every unknown quiet outcome succeed. Reverse the two for the upper end. Dividing the unknown masses allows all intermediate differences. Any such assignments can coexist across categories. Within each category we may pair the two assignment distributions independently because their joint distribution is unrestricted. This proves that the entire box of intervals is possible for divisible populations. It requires neither random nonresponse nor independent personal outcomes.

If a preassignment veto or a failed reading forces an identical fallback in both policies, retain its group weight with a zero contrast under that shared fallback. Compare policies with the same access to the fallback flag. A later refusal of the invitation itself remains in its assigned group. Coding all later refusals as zero contrast would impose an additional assumption about the effect of receiving an invitation.

## Two orders of decision

Let $p_i$ be the chance of inviting in category $i$. The draw must be independent of the possible outcomes given the category. Assume actions have the same consequences whether selected by the basic rule or the new one. If being told about randomization, sensing or rule activation changes experience, that assumption needs its own test. Here we study the value of using the reading within one common measurement arrangement.

Subtracting the better basic rule gives the gain

$$
G(p,D)=\sum_i p_iD_i-\max\left(0,\sum_iD_i\right)
 =\min\left(\sum_i p_iD_i,\ \sum_i(p_i-1)D_i\right).
$$

The first sum compares with quiet. The second compares with always offering. The minimum compares with whichever is better. Define the certain gains in the two directions by

$$
P=\sum_i\max(l_i,0),\qquad N=\sum_i\max(-u_i,0).
$$

**If the rates were learned first**, invite exactly where $D_i>0$. This gives the smaller of the total positive contributions and the magnitude of the total negative contributions. The worst possible value with true rates available is therefore

$$
M=\min_D\max_p G(p,D)=\min(P,N).
$$

Choose the point nearest zero in each interval to attain this lower end. At the other extreme the highest compatible value is

$$
\max_D\max_p G(p,D)=
\max_{J}\min\left(\sum_{i\in J}u_i,\ -\sum_{i\notin J}l_i\right).
$$

For a fixed invitation set $J$, take all the selected intervals at their upper end and all others at their lower end. This maximizes both comparisons at once. For any true rates a deterministic rule suffices, so searching these sets is exhaustive. This upper limit can rule out a target for the specified categories and actions, even if the missing labels were supplied. Different actions or additional information require a new analysis.

**If the rule has to be fixed first**, the guaranteed gain is

$$
L(p)=\min_D G(p,D)
=\min\left(\sum_i p_i l_i,\ -\sum_i(1-p_i)u_i\right).
$$

Each sum is bounded below by its displayed endpoint value. Set every interval to its lower end or every interval to its upper end to realize the smaller value. Only one comparison has to reach that minimum. There is no requirement to realize both adverse cases together.

We seek $V=\max_p L(p)$. Increasing $p_i$ to one helps or leaves both comparisons unchanged when $l_i\ge0$. Setting it to zero works the same way when $u_i\le0$. If both are zero any choice works. For each remaining interval write $[l_i,u_i]=[-a_i,b_i]$ with $a_i,b_i>0$. Only these ambiguous categories enter the sums from here through the next section. The problem is now

$$
V=\max_{0\le p_i\le1}
\min\left(P-\sum_i a_i p_i,\ N-\sum_i b_i(1-p_i)\right).
$$

## How much can missing answers cost?

Write $w_i=a_i+b_i$ and $W=\sum_iw_i$. For the exact population inputs above, $W$ equals the sum of the unknown outcome masses across the **ambiguous** categories under both assignments. It can exceed one because it combines two conditions. With wider uncertainty intervals use their widths instead.

**Sharp loss bound.** Write $V_{\rm fixed}$ for the largest guarantee when every $p_i$ is either zero or one. Then

$$
0\le M-V\le\sum_i\frac{a_i b_i}{a_i+b_i}\le\frac W4,
\qquad
0\le M-V_{\rm fixed}\le\frac W2.
$$

Learning rates first cannot hurt. For the other inequalities choose $p_i=b_i/(a_i+b_i)$. The losses in the two comparisons both equal $a_i b_i/(a_i+b_i)$ in category $i$. The square $(a_i-b_i)^2\ge0$ gives the quarter bound. For a yes-or-no rule choose the less costly side in each category. It loses at most $\min(a_i,b_i)\le w_i/2$ on either comparison. This proves both claims. One ambiguous category with $a=b$ and $P=N$ attains both constants, as in the table.

**Exact optimal allocation.** The simple probabilities just used need not be optimal. Order the ambiguous categories by increasing $a_i/w_i$. Let $B=\sum_i b_i$. Fill the categories in order, taking the entire width $w_i$ until reaching a total of

```math
t_*=\max(0,\min(W,P-N+B)).
```

The fraction of each width taken is its invitation probability. At most one category needs a probability strictly between zero and one.

To see why, fix $t=\sum_i w_i p_i$. Both safeguards have the same subtraction in

$$
L(p)=\min(P,N-B+t)-\sum_i a_i p_i .
$$

Moving any available amount of width from a higher ratio to a lower one can only reduce the subtraction. Thus filling in order minimizes that cost at given $t$. As $t$ increases, the cost rises with slopes $a_i/w_i$ strictly between zero and one. Before the two terms in the minimum meet, the gain rises. Afterwards it falls. Clipping the crossing to the available width yields the rule, including the case with no ambiguous categories.

If the last partially filled category has probability $p$ and bounds $[-a,b]$, rounding down or up loses at most $bp$ or $a(1-p)$ respectively. Taking the better rounding loses at most $ab/(a+b)\le(a+b)/4$. So the single partially filled category bounds what randomization can add to the best deterministic rule. A person may prefer to avoid randomized offers altogether.

With one ambiguous category the crossing lies at $p=(P-N+b)/(a+b)$. When that is a valid probability, the optimum is $(bP+aN-ab)/(a+b)$. Otherwise use the nearer endpoint. The [Lean file](Invitation.lean) checks the finite-sum comparison, the two extreme completions, the scalar quarter bound, the one-category formula and the example arithmetic. [Dependency report](Invitation-log.txt)

**A check on the optimum.** For any $0\le q\le1$, a weighted average of the two safeguards bounds their minimum from above. Maximizing that average over independent choices gives

$$
V\le qP+(1-q)N-\sum_i\min(q a_i,(1-q)b_i).
$$

The [calculation](choice.py) tests the constructed gain against these upper bounds at zero, one and every $q=b_i/w_i$. It also enumerates deterministic rules and compatible grids of rates. The [transcript](choice.txt) separates those checks from the proof.

## What would resolve the example?

Use percentage points in this section. The single uncertain interval in C starts at $[-15,15]$. Suppose $s$ points of unknown mass across both conditions become resolved, without changing any action or outcome. Assume the split of those answers is unrestricted. The remaining interval has width $30-s$. It can lie entirely to one side of zero, which would make the choice easier. In the worst case the interval shrinks symmetrically. The quarter and half bounds give the following guarantees, and the symmetric interval attains them.

| Resolved mass across conditions | Best yes-or-no rule, worst guarantee | Best rule allowing probabilities, worst guarantee |
|---:|---:|---:|
| 0 | −5 | 2.5 |
| 10 | 0 | 5 |
| 20 | 5 | 7.5 |
| 30 | 10 | 10 |

These guarantees allow the rule to be chosen **after** learning the newly available answers and before future use. The units are mass over the two assignments. There is no implied number of individuals to contact. Obtaining fresh reports by asking a different question or at a different time can change the outcome itself. The calculation applies only to information already permitted that resolves the same outcome. A cost expressed on the same scale must also be paid. For example, at zero resolved mass a fixed cost of 2.5 points would consume the entire mixed guarantee. Privacy, consent, unwanted interruption and safety need separate limits.

## How a comparison could fail

**Proposed test.** In a voluntary, independently reviewed, low-stakes study, start with an ordinary agreed plan. Preserve usual reminders. With participant input, fix the group, outcome, invitation, reading, categories, failure rule, useful gain, burden limits and stopping criteria beforehand. Assess the information in one simple task-history distinction before adding equipment. Randomize invitation versus quiet within the eligible group and record outcomes by assignment. Make an informed choice about any randomization in future use. Compare a frozen rule prospectively on new people against both basic rules with the same measurement and against actual ordinary practice without extra measurement.

Population rates are unknown in a sample. For one prespecified group with $K$ fixed categories, independent people, one visit each, uniform random allocation into fixed positive arm sizes $n_1,n_0$ and independent sampling from a common population, form empirical joint frequencies using each entire arm as denominator. The category sizes in the sample need not be equal. Use the formulas for $\hat l_i,\hat u_i$ above. A conservative simultaneous box at coverage at least $1-\alpha$ is

```math
\left[\max(-1,\hat l_i-e),\,\min(1,\hat u_i+e)\right],
\qquad e=\sqrt{\tfrac12(1/n_1+1/n_0)\log(2K/\alpha)} .
```

Each endpoint is a difference of two means of binary indicators. For example the lower endpoint uses verified invitation successes minus quiet successes or unknowns. The one-sided Hoeffding bound on a deviation $e$ in the adverse direction is $\exp(-2e^2/(1/n_1+1/n_0))$. Taking a union bound over the two directions for each of the $K$ categories gives the stated coverage. On that event every rule using these categories satisfies its lower comparison, even if selected using the same box. Sample boxes can contain impossible population combinations. Guarantees from them can be conservative. The sharp population interpretation applies to exact inputs with freely varying completions. The code uses exact invented inputs only. Repeated visits, category searches or sequential stopping require different uncertainty accounting.

If even the upper limit rules out the agreed useful improvement, retire that reading for those actions and that target. A negative lower limit alone leaves the decision unresolved. If a frozen rule improves only task return, evaluate it as a restart aid. The experience during the break requires its own evidence. A comparison holding sensing constant cannot establish the value of wearing a device. The [equipment analysis](https://github.com/thantiklermcirony/bounded-observer/blob/fe50a754a60faf9ef3d9f058de240fd18efdd2d6/apps/ida-lab/Wear/README.md) explains that separate comparison.

**Replay.** Run **python -B choice.py** with assertions enabled. These are standard decision and interval arguments applied to optional invitations. No participant was tested, no treatment was evaluated and the calculations cannot identify a preferred mental state.
