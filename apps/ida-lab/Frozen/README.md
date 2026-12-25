# What evidence should an extra reading have to earn?

**I Develop Awareness · 25 December 2026 · Local mathematical design note**

[Published invitation study](https://github.com/thantiklermcirony/bounded-observer/blob/ffd108ac45eb369673b9b77d527885f00a60d45e/apps/ida-lab/Invitation/Choice.md) · [Calculator](frozen.py) · [Replay](frozen.txt)

The invitation study uses a table of **exact population rates**. If the same numbers were counts in a small trial, the answer would change. The apparent 2.5-point advantage could be overwhelmed by sampling error. We give a direct way to price this uncertainty after a rule is chosen. No participant records are used.

## Ask a narrower question

Everyone in this comparison welcomes either quiet or an optional invitation to check a bookmark. The person retains a veto. The outcome is a voluntary report about chosen attention and acceptable effort during the break. Use the same recording conditions for all rules. Unwanted effects, later return, ability to decline, and whether asking changes the experience are separate questions. A study requires independent review, agreed goals and stop conditions. Never approach someone again to fill a missing answer after refusal.

Choose a policy in advance, possibly using earlier independent research. Can the policy beat **the best** of the basic policies that ignore a new reading? For instance the extra category might say whether the next step changed since the pause was planned. Include a category for unavailable readings. Do not change the policy after seeing the trial.

## A bound that does not charge for every category

Assume independent people, one visit per person, random allocation into fixed positive arm sizes, independent sampling from the same population and a fixed preassignment category $i$. Arm 1 assigns the offer and arm 0 assigns quiet. Keep declines in their assigned arm. In this model the offer policy changes only the probability of assignment and all consent, expectation and measurement conditions remain the same. A change in how an offer is described can break this assumption.

Let $p_i$ be the frozen policy's offer probability, $q_i$ that of a comparator, and $d_i=p_i-q_i$. Write $Y=1$ for a verified success, $F=1$ for a verified failure, and both zero for unknown. Any compatible binary outcome lies between $Y$ and $1-F$. Define

$$
L(d)=d_+Y-d_-(1-F),\qquad U(d)=d_+(1-F)-d_-Y
$$

where $d_+=\max(d,0)$ and $d_-=\max(-d,0)$. The weighted outcome lies between these two quantities. The causal gain against $q$ is the difference in the population means of the weighted outcomes under assignment 1 and 0. Thus empirical proxies for lower and upper gains are

```math
l_q=\overline{L(d)}_1-\overline{U(d)}_0,\qquad
u_q=\overline{U(d)}_1-\overline{L(d)}_0 .
```

The averages use **all** assigned occasions in the corresponding arm as denominator. Category counts can differ. The range length of each summand is at most $w_q=\max(0,\max_i d_i)-\min(0,\min_i d_i)$. Under the given sampling assumptions Hoeffding gives one-sided error

$$
e_q(\alpha)= w_q\sqrt{\tfrac12(1/n_1+1/n_0)\log(1/\alpha)} .
$$

**Lower confidence bound.** For any fixed finite list of basic policies, a lower bound with coverage at least $1-\alpha$ for gain over the best is

$$
\min_q [l_q-e_q(\alpha)].
$$

To see why there is no penalty for list size here, fix one population-best comparator $`q_*`$ before considering the sample. The displayed minimum is at most its bound. Failure of the minimum therefore requires failure against this one fixed policy. This is a single conclusion about the minimum. It does not certify all the individual intervals simultaneously. Choosing $p$ on this sample would invalidate the argument.

**Upper confidence bound.** Pick a comparator or convex mixture of the basic policies before the trial. The best basic policy performs at least as well as the mixture. Therefore $u_q+e_q(\alpha)$ is an upper confidence bound for gain over the best. To choose the smallest upper limit after examining a fixed list of $J$ candidates, use $\alpha/J$ per candidate. The same shortcut used for the lower bound would fail for this selection. For simultaneous lower and upper coverage allocate error to both tails.

## The scale of a useful claim

In the invented three-category example, treat the printed numbers as counts of 100 people per arm. The frozen probability vector is $(1,0,1/2)$. Against always offering and always leaving quiet, both lower proxies are 2.5 points. The one-sided 95% lower confidence bound is **−14.81 points**. A prespecified half-and-half comparator cancels the ambiguous category. Its upper proxy is 10 points and its separate 95% upper limit is **27.31 points**. The trial would be inconclusive.

For $w=1$ the equal-arm one-sided 95% error is $\sqrt{\log(20)/n}$. Getting that error strictly below 2.5 percentage points needs 4,794 observations per arm **with this conservative bound**. A five-point margin gives 1,199 per arm. Neither is a universal sample requirement, a power target or an enrollment recommendation. Missing outcomes still affect the proxies even with arbitrarily large samples.

A sensor can change the experience just by being present. Comparing two rules under identical wear tests how the information is used. A comparison against ordinary practice without the sensor is needed to price the whole system. A separate trial can directly randomize those two complete procedures. If an independently justified upper bound on net gain falls below the agreed minimum benefit, retire that version. A wide interval means unresolved.

Run **python -B frozen.py** with Python 3.10 or later and assertions enabled. The script uses exact fractions for weighted counts, checks 1,728 corner comparisons and uses floating point for the sampling radii. No effect has been measured. The calculation makes no treatment recommendation.

## Verification scope

[Four Lean steps](Frozen.lean) cover response bounds, the implication at a fixed minimizer, mixture order and cancellation in the example. [Saved dependencies](Frozen-log.txt). The sampling assumptions and application of Hoeffding are written arguments. There is no formalization of the probability theorem here.

Run **python -B verify.py** for the saved checks and numerical replay. Add **--lean** to recompile with Mathlib available. The environment used Python 3.12.14, Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e.
