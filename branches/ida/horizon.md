# How many late events would change the answer?

[Try the calculation](https://thantiklermcirony.github.io/bounded-observer/ida.html#horizon) · [Clinical proposal](clinical.md) · [Lean source](../../proofs/ida/FollowUp.lean) · [Reproduction](replicate.md)

Imagine two groups of 100. A year on, 78 people in group A and 64 in group B are confirmed alive without a new episode. Can we tell which group will have more people alive without a first recurrence at two years?

**It depends on what we are willing to assume about the people we could not assess and the year we have yet to observe.** The table is invented. Its purpose is to show exactly how much an answer costs in assumptions.

| Status at month 12 | Group A | Group B |
|---|---:|---:|
| Confirmed alive with no recurrence since assignment | 78 | 64 |
| First recurrence or death confirmed | 18 | 30 |
| Unresolved | 4 | 6 |
| Assigned | 100 | 100 |

## A finite question with an exact answer

Freeze the denominator at assignment. The outcome here is **alive without a first recurrence through a fixed date**. It can only be lost as the date moves forward. Someone who has another episode and then fully recovers by year two still had an episode. That person can do well on a separate functioning measure.

Write f for the proportion confirmed event-free at the first date, m for the unresolved proportion and b for an assumed upper bound on subsequent first events among that confirmed group, expressed as a fraction of **all assigned**. Include death as an event. For an arm let h be the actual later loss from f and z the fraction originally unresolved who are event-free through the later date.

~~~text
0 ≤ h ≤ b ≤ f        0 ≤ z ≤ m
later fraction y = f − h + z
f − b ≤ y ≤ f + m

smallest possible A minus B = (fA − bA) − (fB + mB)
largest  possible A minus B = (fA + mA) − (fB − bB)
~~~

Both endpoints are attainable under these assumptions. For the lower endpoint use all of A's permitted late losses and none of B's, and give B every unresolved success and A none. Reverse those choices for the upper endpoint. The formulas also work with integer counts when the denominators match.

Assume for illustration that each arm can lose at most 12 of its initially confirmed successes. A can finish anywhere from 66 to 82 and B from 52 to 70. The gap ranges from **−4 to +30 percentage points**. A five-point benefit, no benefit and some harm all remain possible.

With the same cap b per 100 in each arm, the worst difference is 8 − b for b up to 64. A strictly positive difference therefore requires b below 8. To guarantee **more than five points** requires b below 3. Without any limit on late events the lower bound for either arm is zero and the gap can range from −70 to +82. Finding new evidence about the late loss in A is especially informative for the lower endpoint. Tightening the late loss in B alone cannot improve it.

## What an expert would still have to establish

- These are **logical bounds on two fixed groups**. They are neither confidence intervals nor a population treatment effect. Sampling uncertainty and uncertainty in any external bound need separate treatment. Even an exact answer about these groups would leave the causal effect in another population open.
- A cap is a sensitivity assumption. Justify its source, transportability and date before looking at the comparison. A rate among survivors must be multiplied by the original confirmed share. A reassuring-looking curve does not supply a cap. With no credible restriction, show the unrestricted range and collect the missing follow-up.
- Keep recurrence and death visible separately. This exercise uses the composite from the [proposed trial](clinical.md), which also estimates recurrence itself in the presence of competing mortality. Do not substitute this composite for the primary comparison. Neither endpoint measures functioning or biological repair.
- An observed interval without events cannot identify a permanently cured subgroup on its own. Work on [assessing sufficient follow-up in survival models](https://onlinelibrary.wiley.com/doi/10.1002/bimj.70121) asks what extra distributional support such an inference needs. It supplies no estimate for IDA or depression. See also [ICH E9(R1) on defining the target and sensitivity analyses](https://www.ema.europa.eu/en/scientific-guidelines/ich-e9-statistical-principles-clinical-trials).

**Open problem.** Allocate a fixed budget between resolving early missing outcomes, extending blinded follow-up and enrolling more people. Under what assumptions is one more follow-up worth more than one more participant? Report the worst admissible gap and the sampling error separately. A larger cohort by itself does not remove lack of identification.
