[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R128/Offer/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Does better timing actually help?

[Start with the two-direction test](Centre.md) · [Joint cue errors](../Recall/README.md)

**IDA · Daniel John Murray · Synthetic decision audit · 25 December 2026**

[Offline calculator](../../../../papers/signal-2026-12-25/Inside-R128/Offer/check.py) · [Four synthetic comparisons](../../../../papers/signal-2026-12-25/Inside-R128/Offer/check.txt)

The test rule and a simple rule each offer the same private next-step note to half the toy cohort, at most once each. They disagree about **who should get the offer at that moment**. Quiet is the other option. Is the more complicated rule worth using?

| Synthetic case | Activity gain, simultaneous interval | Difficulty improvement | Decision |
|---|---:|---:|---|
| Strong difference | +21.2 to +28.2 points per hundred | +2.14 to +2.85 | Meets four margins |
| Same design with missing reports | −3.7 to +37.3 | −0.40 to +3.70 | Inconclusive |
| Better performance, harder experience | +21.2 to +28.2 | −2.86 to −2.15 | Target ruled out |
| Strong difference with safety flags | +21.2 to +28.2 | +2.14 to +2.85 | Hold for review |

These are invented examples. No data were gathered. The calculator selects no cue, device or treatment. It tests whether a **previously specified** timing rule adds value under the following design.

## What must already be true

* Fix one roster of $n$ eligible, consenting, independent people with one occasion apiece, both options acceptable and usual supports unchanged. A refusal excludes prompting. Never delay stopping or safety action to finish a sample.
* Lock both rules and their binary choices before randomization. The simple rule may use stated preferences and context. The test rule might also use another reading. Require equal total offers across the roster. Their **expected** offer counts then match under independent fair coin assignment to rules. Realized counts can differ. Only timing or allocation can differ. Use the same observation procedure and follow-up in both arms. Time, privacy, inconvenience and cost of adding a sensor still need separate evaluation.
* Assign each slot independently by fair coin to the test or simple rule. Conceal which rule supplied the action. When both choose the same action the outcome must be identical under either assignment. No spillovers, carryover, selective exclusions, trial reuse, tuning on this roster or repeated looks. Eligibility, roster and rule outputs must be unaffected by earlier assignments. The file cannot verify these assumptions.
* Judge each person against their chosen activity over a fixed ten-minute interval. Keep declines and missing reports in the assigned rule. A stop, concern or unknown safety status blocks a favourable decision. A truncated roster cannot use the fixed-sample guarantee. The script never requires someone to continue. Human studies require appropriate consent, review and a safety plan.

## Run locally

Run **python -B check.py** for the synthetic checks. For another compatible table run **python -B check.py example.csv --n 4096** with the actual predeclared roster size. The 4,096 toy slots illustrate the calculation only. No names or free text are needed. Use this exact UTF-8 CSV header.

~~~text
slot,simple,test,arm,before,declined,activity,after,intrusive,worse,status
~~~

* **slot** runs from 1 to $n$ once each. **simple** and **test** are the two precomputed choices, 1 for offer and 0 for quiet. **arm** is the assigned rule, simple or test. **declined** is 1 for an offered cue declined, otherwise 0.
* **before** and **after** are 0–10 integer ratings of difficulty turning attention to the chosen activity. **activity** is 1 if that activity started and was sustained. **intrusive** and **worse** are separate reports that the condition was intrusive or made things worse. These three reports use 1 for yes, 0 for no. Leave unknown outcomes blank, including a missing **after**.
* **status** is clear, stop, concern or unknown. Retain adverse reports separately from the safety disposition. Follow the safety plan immediately for any concern. A zero or missing adverse report never establishes safety.

## What the intervals cover

The estimand is the mean difference between the two **offer policies** on this roster, including declines. Orient each outcome $Y$ towards improvement as activity, $10-\mathrm{after}$, $1-\mathrm{intrusive}$, or $1-\mathrm{worse}$. The baseline cancels in the contrast of changes. The respective ranges are $[0,B]$ with $B=1,10,1,1$.

Only $m$ slots with different policy choices can contribute. For each, score $2Y-B$ under test assignment or $B-2Y$ under simple assignment. Average over **all** $n$ slots, using zero on agreements. A missing contribution ranges from $-B$ to $B$. The completion range covers every possible value of the complete-data estimate, even with selective missingness.

To see the uncertainty, fix both potential outcomes $T,S$ on a differing slot. The score has expectation $T-S$ and its error is a fair random sign times $T+S-B$, bounded in magnitude by $B$. Independence makes the moment generating function of summed errors at $t$ at most $\exp(mt^2B^2/2)$ since $\cosh x\le\exp(x^2/2)$ by termwise series comparison. Applying the exponential tail bound and minimizing over $t$, then allowing both tails on four outcomes, gives a joint coverage of at least 95% by widening each completion range on both sides by

$$
B\sqrt{2m\log(8/0.05)}/n.
$$

Intersect with the possible effect range $[-Bm/n,Bm/n]$. If $m=0$ every contrast is exactly zero. In particular, rules differing on less than 10% of slots cannot reach the activity target even with perfect timing.

The illustrative minimum gains are 0.10 for activity, one difficulty point, zero for intrusion and zero for worsening. All four lower limits must reach their margins. Any upper limit below its margin rules out that joint target. Otherwise the result is inconclusive. Safety flags take priority. These conservative intervals cover allocation uncertainty on this roster only. Lasting unaided transfer, added acquisition burden and generalization remain separate tests.
