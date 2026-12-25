# When silence is also a message

**Daniel John Murray · I Develop Awareness · Mathematical design study · 25 December 2026**

[Try the two examples](index.html) · [Exact calculator](silence.py) · [Checked examples](silence.txt) · [Lean](Silence.lean) · [Dependencies](Silence-log.txt) · [Reproduce](verify.py)

Imagine taking a break from a puzzle. The next step will be waiting when you return. The app offers to show it early more often when the step has changed. The offer window passes and nothing appears. You have just learned something about the puzzle, even if you never touched the phone.

Does that free your attention, or have you spent the break watching the clock? **The comparison must include what a person expects the device to do.** This is a missing condition in any attempt to evaluate a new rule by rearranging responses recorded under another rule. It matters even with perfect sensors.

[The earlier study](https://github.com/thantiklermcirony/bounded-observer/blob/ffd108ac45eb369673b9b77d527885f00a60d45e/apps/ida-lab/Invitation/Choice.md) asks when an extra reading can improve an invitation. This note tests its assumption that the response to each action carries over. All values here are invented. The calculations make no prediction of an individual's mental state.

## 1. How much a missing invitation reveals

Fix what a person already knows. The next step has either changed ($X=1$) or stayed the same ($X=0$). Let $h$ be the chance of change, strictly between zero and one. A known rule makes an offer with probability $a$ after change and $b$ otherwise. There is one known deadline and reliable delivery. Let $A=1$ denote an offer. The chance of an offer is $m=ha+(1-h)b$.

The updated probabilities of change after seeing an offer or observing silence are

$$
h_1=ha/m,\qquad h_0=h(1-a)/(1-m).
$$

Ignore a zero-probability event. With $h=1/2$, $a=0.8$ and $b=0.2$, seeing the offer gives 80% and seeing no offer gives 20%. A fair coin independent of change leaves both at 50%. Both rules issue the same number of offers on average. These numbers describe available evidence. An actual person need not use this calculation.

The two signed quantities $m(h_1-h)$ and $(1-m)(h_0-h)$ are opposites, of magnitude $h(1-h)|a-b|$. Consequently the mean absolute change of belief under this probability model is

$$
J=2h(1-h)|a-b|.
$$

Suppose the app uses only $X$ and independent randomness. Define success in advance, for instance a voluntary report of attending to the chosen activity with acceptable effort before returning. Let $\Delta_x$ be the causal change in success probability from offering in state $x$, assumed to transfer across rules. The nominal advantage over an independent coin with the same offer rate is

$$
G_0=h(1-h)(a-b)(\Delta_1-\Delta_0).
$$

This follows by subtracting the two weighted action means. Thus $|G_0|\le J$, with equality possible when one action is always better in one state and always worse in the other by a full unit. **If this one hidden fact is the only input, every strict advantage from matching the action to it gives the recipient some information about it.** There is no harm or benefit implied by information alone.

## 2. An apparent win can reverse

Use the same rule with $a=0.8$ and $b=0.2$. Under the independent coin suppose the population probabilities of success are as follows.

| State | Silence | Offer |
|---|---:|---:|
| Changed | 30% | 70% |
| Unchanged | 70% | 30% |

Quiet, always offering and the independent coin each give 50% if the same responses apply. The adaptive calculation gives 62%. Now allow both silent cells to fall by $\delta$ under the adaptive rule while offer responses stay fixed. Up to $\delta=0.30$ the true result is $0.62-\delta/2$. A 24-point fall exactly erases the advantage. At 27 points the result is 48.5%. Every one of these worlds gives the same observations in the coin arm.

More generally, let $v_{xj}$ be the joint state and action probabilities under the new rule and $u_{xj}$ the old response probabilities. If cell changes can independently reduce success by at most $\delta_j$, the sharp lower value of the new rule is

$$
\sum_{x,j} v_{xj}\big[u_{xj}-\min(u_{xj},\delta_j)\big].
$$

Each term can attain its lower endpoint together. This sensitivity calculation requires external justification for the limits. It does not estimate them.

## 3. Can a device adapt without telling us whether the task changed?

Set a narrower design target. The state of the puzzle should be equally likely before and after the offer deadline under this specified knowledge model. The app sees a category $i$ drawn from distributions $q^1,q^0$ conditional on the change. It uses only the category and private fresh randomness to offer with probability $p_i$. Let $c_i=q_i^1-q_i^0$. Then $a-b=c\cdot p$. The requirement for no information about this particular change is $c\cdot p=0$.

* With two categories that differ in frequency across states, the requirement forces $p_1=p_2$. No targeting survives.
* With three or more categories, variation can survive. It helps only if the category carries useful differences in response beyond the single protected fact. A third label obtained by arbitrary random splitting does not create such evidence.

This is a one-event condition. It does not protect everything the app knows, guarantee that a person's mind is quiet, or guarantee safety under repeated use. If recipients also know the category, the time of an early computation, a device failure, or the history of previous offers, compute the condition **given all their observations**. Marginal balance can then be insufficient. For example, two successive individually fair bits can have a parity equal to the hidden fact.

### Exact cost of the constraint

Assume for the moment that the conditional response to an offer versus silence within each category carries over. Weight this difference by the frequency of the category to form $w_i$. The nominal gain over silence is $w\cdot p$. Put an upper limit $\tau$ on the absolute difference of offer rates between the two hidden states. Then

$$
\max_{0\le p_i\le1,\ |c\cdot p|\le\tau} w\cdot p
=\min_{\lambda\in\mathbb R}\left(\tau|\lambda|+\sum_i\max(0,w_i-\lambda c_i)\right).
$$

For the gain over the better constant rule subtract $\max(0,\sum_i w_i)$. To compare each rule to its own matched coin, first replace each $w_i$ by $w_i-\Pr(i)\sum_j w_j$.

**Proof and algorithm.** Split $w\cdot p$ into $\lambda(c\cdot p)$ and the remaining sum. Each term is bounded by its counterpart on the right. The right side is convex and piecewise linear. It has a minimum at zero or one of the ratios $w_i/c_i$ for $c_i\ne0$, since it is nonnegative and linear between and beyond those points. Take a minimizing price. Use $p_i=1$ for positive remainder, zero for negative. Each tie allows a full interval of contributions to $c\cdot p$. Let the possible total range be $[L,U]$. The left and right slopes of the sum of positive parts are $-U$ and $-L$. For a positive price, minimality therefore gives $L\le\tau\le U$. For a negative one the target is $-\tau$. At zero the interval must meet $[-\tau,\tau]$. In each case move from the lowest contribution through ties until the target is reached. At most one category needs partial assignment. This gives equality and proves the formula.

### A case where three categories earn their place

Take equal chances of change and no change. The table describes a second synthetic problem.

| Category | Frequency if changed | Frequency if unchanged | Offer effect | Weighted effect |
|---|---:|---:|---:|---:|
| A | 50% | 10% | +60 points | +18 points |
| B | 40% | 20% | −60 points | −18 points |
| C | 10% | 70% | −15 points | −6 points |

These differences are feasible, for example with quiet response probabilities 20%, 80%, 50% respectively. The best fixed choice is quiet. Every merge into two categories leaves unequal frequencies, so the best rule that gives away nothing about change after a merge has zero gain.

Keeping all three, offer always in A, never in B and two times in three in C. This gives exactly $17/30$ offer probability in each state and **14 percentage points** of nominal gain over quiet. At price $1/10$ the general bound gives 14 points plus $10\tau$ points. The unconstrained ceiling is 18 points by offering only in A. Both bounds are attained by

$$
p=\left(1,0,\max\left(0,\frac{0.4-\tau}{0.6}\right)\right).
$$

So the exact frontier in points is $\min(18,14+10\tau)$. A sensor must earn its place on measured responses and total burden. This example proves no actual sensor has these properties. If the category probabilities are uncertain, exact balance on a fitted table is inadequate. For example if each conditional distribution differs from the assumed one by total variation at most $\eta_x$, the actual absolute gap can exceed the fitted one by at most $\eta_0+\eta_1$ because $0\le p_i\le1$. If the cap matters, leave that margin or withhold the claim.

## 4. The test that could overturn the design

Use one low-stakes invented task. This is a proposal requiring independent review and participant input before involving people. Leave existing plans alone. Ask what the person wants and respect a refusal or change of mind immediately. Include only people who would welcome either option. The return card is always available at the agreed return time.

1. Generate an innocuous change of task step with a known chance. Before assignment fix the task, the actual change, the eligible population and any categories. Do not expose the answer. The first test needs no sensor.
2. Randomly assign independent people to the **whole disclosed procedure**, either adaptive $T$ or an independent coin $R$ at its matched rate. Explain each truthfully and make the deadline observable. Use the same invitation, task, delivery checks and final card. An offer is optional. Never require someone to check their phone.
3. Before showing the answer, ask once about the chosen activity, effort, unwanted interruption and whether waiting for the offer occupied attention. A question can itself intrude. Use the same measurement conditions across groups. Keep later task recovery, awareness and changed intentions separate. Respect skipped questions and withdrawal.
4. Compare the average outcome of **everyone assigned** to each procedure, including those who never received an offer. A third condition with no early offer window is needed to see whether either procedure beats simply letting the person be. Fix meaningful improvement and unacceptable disruption in advance. Stop that design if meaningful gain is ruled out or costs are unacceptable. A wide interval leaves it unresolved.

### A separate check of the earlier assumption

In the binary example let $p_1=a$, $p_0=b$ and assume $`0<m<1`$. For recorded assignment $A$ define

$$
r(x,1)=p_x/m,\qquad r(x,0)=(1-p_x)/(1-m).
$$

Let $Y$ be the prespecified binary outcome. The following comparison uses *all assigned denominators* even for the silence term

$$
D_j=E_T[1_{A=j}Y]-E_R[r(X,A)1_{A=j}Y].
$$

If allocation probabilities are implemented correctly and responses to actions transfer, both residuals vanish. This follows by expanding into the four cells. The total gain is exactly $E_R[(r-1)Y]+D_0+D_1$. In the 24-point reversal example $D_0=-0.12$ and $D_1=0$. A nonzero population residual rejects the stated transfer model under the assignment assumptions. It cannot identify the psychological cause. A zero average can also conceal opposite effects in different cells. When the rule additionally uses the category, the weights must use its actual assignment probabilities given that category.

For an uncertainty check assume independent people, fixed arm sizes, complete recording of assignment and state, one visit, no interference and a fixed rule. Write $r_{\max,j}=\max_x r(x,j)$. For either prespecified one-sided test of $D_j$, Hoeffding's inequality gives a radius

$$
\sqrt{\tfrac12\log(1/\alpha)(1/n_T+r_{\max,j}^2/n_R)}.
$$

Indeed the two independent sample means have score ranges at most $1$ and $r_{\max,j}$. For missing outcomes bound the contrast below by filling unknown adaptive outcomes with zero and unknown coin outcomes with one. Reverse for the upper endpoint. These endpoint inequalities hold before applying the sampling bound to the underlying complete scores. Split error across multiple tails or conclusions. Avoid conclusions if opt-outs preclude even the required counts. Delivery failure changes what silence means. Retain assignment for the primary comparison and audit implementation separately.

**Decision for the prototype.** Let the person choose a return card and a quiet interval with no expectation of an early signal. Compare that with the optional window before adding more sensors. Easy resumption alone supports a restart aid. To support the proposed benefit during a pause, the chosen attention and effort outcomes must improve during the pause. Neither result would establish healing or memory rewriting.

## Reproduction and limits

Run **python -B verify.py** for hashes, links, saved dependency checks and the exact arithmetic replay. Add **--lean** to recompile and **--browser** followed by a Chromium executable path for Playwright. Python 3.12.14, Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e were used. The one-file interactive example works offline.

The nine Lean statements cover the signed mass changes, nominal advantage, two-category restriction, the upper certificate for any finite list, steps in the concrete frontier and the reversal threshold. The existence argument for an optimal policy, causal assumptions and sampling guarantees are written mathematics. The Python function **frontier** accepts rational weights and frequency differences. It checks the upper bound against an attaining rule. The independent enumeration tests every vertex for 12,500 small optimization problems. All results are hypothetical.
