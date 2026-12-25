# Could equipment help enough to justify wearing it?

**I Develop Awareness · Daniel John Murray · 25 December 2026 · Design proposal with synthetic examples**

[Try the calculator](index.html) · [Python](check.py) · [Results](check.txt) · [Lean](Wear.lean) · [Reproduce](Checks.md)

Picture someone sitting down with a friend while part of their attention is still at work. Rehearsing a next step might keep it available for later. A trustworthy way back might let them give the conversation their attention now. Or they might want to keep thinking. The proposed target is **freedom to stay, shift, pause and return at acceptable effort**. The person decides which matters.

The first version can be a pencil and a card. Ask whether a cue is wanted, let the person check a next step and leave them in control of when to look. Offer quiet and keep any reliable existing support available. For an experiment use a made-up task. Test whether knowing the next step is available changes the break, while holding the actual later help fixed. See [the timing design](https://github.com/thantiklermcirony/bounded-observer/tree/671b44c19c806fe5b37699ba8fda2af55510eed9/apps/ida-lab/Timing) and [the original engine audit](https://github.com/thantiklermcirony/bounded-observer/blob/671b44c19c806fe5b37699ba8fda2af55510eed9/apps/ida-lab/ORIGINAL.md).

A sensor would have to improve a choice. It can also change the experience just by being there. **We can sometimes rule out a proposed sensor rule before letting it act.** The key count is how often it recommends something different on an occasion when the simpler rule failed. This is a limit on possible benefit. No IDA participant result or healing effect is claimed.

## 1. Make it possible to lose the bet

With participant input and independent review, choose a meaningful benefit and acceptable limits on costs before a comparison. Specify a voluntary, low-stakes task, one visit per independent person, a fixed enrollment target, truthful instructions, safety stops, consent and minimal data. The software here does not enroll people.

1. Freeze an ordinary rule using asked preferences, task history and context. For instance offer a visible confirmation of a saved next step in an agreed window, or leave the break quiet. Freeze a candidate rule using those same inputs and one extra reading taken **before** the offer. Protect refusals and stopping in both. If the signal is unusable, both use the ordinary rule. Do not train on this evaluation sample.
2. Randomly assign a no-equipment group and an equipment group. **Both receive the ordinary rule.** In the second group, record what the candidate would have offered without displaying or acting on that recommendation. Explain this honestly. Compare the entire offer including timing, format and fallback. An ordinary failure to deliver is an outcome worth counting.
3. Before the later cue, ask whether the person could give attention to their chosen activity and whether the effort was acceptable. A yes to both gives one success. Preserve the separate answers, unwanted interruption and worsening. A person may stop or decline to answer. Afterward check retrieval, actual delivery, ability to change plans and later choice without the aid. No thought content or identifying trace is needed in the calculator.
4. Keep the original denominators. Unknown or unverified combinations stay unknown. Protect against adverse effects independently of the average. Disqualify the proposed rule for this purpose if the upper limit excludes the prespecified worthwhile gain under credible assumptions. If the result depends on a fragile assumption or is too imprecise, leave the question open. A positive upper limit cannot show a benefit.
5. If worth pursuing after review, directly randomize the active rule against the inactive rule with identical equipment, and compare the active tool to no equipment. Check actual behavior and missingness. An improvement only on resumption would support a restart aid. The proposed benefit during the pause needs its own evidence.

## 2. Two worlds with identical headline rates

The following **invented** counts use 400 independent visits per group. Without equipment, 320 of 400 succeed. In both versions of the wearable group, 280 succeed and 120 would receive a different offer.

| Wearable group, ordinary rule in use | Few failures reached | Many failures reached |
|---|---:|---:|
| Same offer, success | 180 | 260 |
| Same offer, failure | 100 | 20 |
| Different offer, success | 100 | 20 |
| Different offer, failure | 20 | 100 |
| Highest possible active success if unchanged offers preserve outcomes | 75% | 95% |
| Highest gain over 80% at the given rates | −5 points | +15 points |

In the first example the wearable group is ten points behind. Even converting all 20 reachable failures to successes while preserving every success adds only five points. In the second example the 100 reachable failures give the rule room to help. Whether it actually helps is unknown. Identical aggregate accuracy or disagreement figures miss the difference.

## 3. Exact population bound

Use fractions of the **whole** assigned wearable group. In table order call the four masses $a,b,c,d$, with $a+b+c+d=1$. Let $p$ be the comparable no-equipment success probability. Define gain as the active wearable success probability minus $p$. This includes any effect of wearing the equipment, including setup, attention and expectations.

Assume the recorded recommendations remain the relevant potential actions under activation. For now assume identical offers retain their outcomes. The active success mass on disagreements can range anywhere from zero through $c+d$. Hence

$$
a-p\ \le\ \text{gain}\ \le\ 1-b-p = d-\big[p-(a+c)\big].
$$

Every intermediate value is attainable in this unconstrained population model by assigning successes within the two disagreement cells. The model allows helpful and harmful changes. It imposes no relation between the two arms beyond comparison of the target rates.

**How much might knowing the device is active matter?** Let $k$ bound the absolute change of success mass among agreements, expressed as a fraction of the entire wearable group. Then the sharp range is

$$
\max(0,a-k)-p\ \le\ \text{gain}\ \le\ \min(1,1-b+k)-p .
$$

To reach the bottom, remove up to $k$ from agreement successes and let all disagreements fail. To reach the top, convert up to $k$ agreement failures and let all disagreements succeed. Mixing the allocations fills the interval. The [eight Lean statements](Wear.lean) include these witnesses. A bound on all agreement flips is sufficient. It is stronger than limiting the net change.

This assumption can fail. A person who knows the device is active may feel more confident or more watched. Their behavior and the input before the decision could change. If that prevents defining the same decisions in the two conditions, the simple mechanism interpretation fails. A bound on the net change within the originally recorded agreement group would have to cover all such effects. With no credible restriction, use $k=1$ or compare active policies directly.

## 4. Missing reports and sampling

Let $a_o,b_o$ be the fractions with confirmed agreement success and failure in the equipment group. Let $g,h$ be the fractions with verified success and failure without equipment. Count all assignments in each denominator. The conservative range treating entered rates as fixed is

$$
[\max(0,a_o-k)+h-1,\quad \min(1,1-b_o+k)-g].
$$

For example, the upper estimate allows every unknown wearable observation to succeed under activation and every unknown control to fail. The illustrative calculator separately gives a **one-sided** population upper limit. For independent draws, fixed group sizes $n_W,n_0$, random comparable assignment, a single fixed rule and a valid $k$, let $\hat b_o,\hat g$ be the two sample fractions. Put

$$
e=\sqrt{\frac{\log(20)}2(1/n_W+1/n_0)},\qquad
U=\min(1,1-\hat b_o-\hat g+k+e).
$$

With probability at least 95% the true gain is at most $U$. To see this, sum the independent indicators for verified wearable agreement failure and verified no-equipment success weighted by the reciprocal of their respective group sizes. The sum of squared ranges is $V=1/n_W+1/n_0$. For one centered summand of range length $l$, the second derivative of its log moment generating function is the variance under exponential weighting, at most $l^2/4$ by comparison with the midpoint. Integrate twice from zero to bound that log by $\lambda^2l^2/8$. Independence, Markov's inequality and $\lambda=4e/V$ give an upper tail at most $\exp(-2e^2/V)=0.05$. Verified masses cannot exceed their underlying full masses. This proves the bound, including incomplete reports. The confidence argument is written mathematics. Lean takes the joint error condition as a premise.

Use the unrounded upper limit for the decision. The first example has a 3.65 point upper limit at $k=0$, below a hypothetical five-point target. Allow three points of agreement change and the upper limit becomes 6.65. At 100 independent visits per group with the original proportions and $k=0$, it is 12.31. Repeating a person's data does not increase independent sample size. These illustrations are not a sample size recommendation. Multiple targets, repeated looks, shared households or repeated visits need a different analysis. The calculator adds its allowance before the final cap at one. Applying the fixed-rate clipping to a noisy estimate beforehand would need a separate justification.

## 5. Which technology would answer which question?

| Option | Decision to test |
|---|---|
| Quiet, paper or a static display | Does checking a reliable way back change the effort of the pause? Start here. |
| Image or ordinary sound, including a preferred accessible route | Hold content, frequency and timing fixed when comparing delivery formats. Bone conduction is an alternative way of [delivering sound](https://www.accessdata.fda.gov/cdrh_docs/pdf8/k082108.pdf). No unique calming effect follows. |
| EEG | Record synchronized windows and flag contact, eye and movement artifacts. Freeze the decision before the cue. A [randomized alpha feedback study](https://pubmed.ncbi.nlm.nih.gov/34531416/) found a selective signal change without a significant between-group difference in reported relaxation. |
| Heartbeat timing | Preserve verified beat intervals and relevant motion, posture and breathing information. Test the incremental decision against asking and task history. [Measurement guidance](https://pubmed.ncbi.nlm.nih.gov/42495990/) cautions against assigning a unique autonomic meaning to variability. |
| Infrared and TMS | Optical pulse sensing and exposure intended to change tissue are different proposals. A [near-infrared clinical experiment](https://pubmed.ncbi.nlm.nih.gov/35950904/) addresses a different outcome. [NIMH describes TMS](https://www.nimh.nih.gov/health/topics/brain-stimulation-therapies/brain-stimulation-therapies) as a clinical procedure with risks. This model selects no indication, exposure or stimulation protocol. |

The framework suggests a question about the cost of keeping an intention available. It cannot identify a person's preferred state from a trace, establish a treatment for distress or show that memories can be rewritten. A failed cue does not license escalation to stimulation.
