[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R130/Receipt/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# IDA · Does knowing you can come back make it easier to let go?

**Daniel John Murray · I Develop Awareness · R130 · 25 December 2026 · Proposed experiment and synthetic tests**

[Interactive example](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R130/index.html) · [Calculator](../../../../papers/signal-2026-12-25/Inside-R130/Receipt/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R130/Receipt/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt-log.txt) · [Public IDA lab](https://github.com/thantiklermcirony/bounded-observer/tree/4cad3da5a9f86e8d3dda772ef48224c64de0f5b1/apps/ida-lab)

A person can remember the next step and still spend the whole break thinking about it. Does learning how likely the step is to be there later change what they can do **during** the break? This can be asked before introducing a new sensor or a new kind of stimulation.

A useful first target for “centre” is the person's freedom to continue, pause or return by choice at an effort they find acceptable. A quiet signal is insufficient. A private return point is one candidate support for an unfinished task. It does not address every reason a mind might be busy.

## The prediction from the smallest model

A person can buy a guaranteed backup of an invented task label at cost $c$ in game points. The only loss without it is one point if their automatic copy is unavailable. Suppose the objective is to minimize expected points lost. The person understands the probabilities, trusts the display and can use it without extra cost. At risk $p$ the best expected loss is $\min(c,p)$.

A truthful forecast before the decision gives a low risk $a$ or a high risk $b$, where $`0\le a<b\le1`$. The high forecast has probability $`0<w<1`$ and the earlier risk estimate is $p=(1-w)a+wb$. Without advance information the same forecast arrives too late to change the choice. The distribution of the automatic copy is identical.

The improvement in expected score from seeing the forecast early is
$$
 G=\min(c,p)-(1-w)\min(c,a)-w\min(c,b)
 =\max(0,\min((1-w)(c-a),w(b-c))).
$$
Below both risks, always buy. Above both, never buy. Between them, buy only at high risk. The two linear expressions cross at $c=p$, where the greatest possible gain is $w(1-w)(b-a)$. The [seven Lean statements](../../../../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean) verify these regions, strict gain criterion and peak. A fixed display cost in the same units must be subtracted from the gain. Real inconvenience has no automatic exchange rate in game points.

**Advance information has positive value exactly when the two possible forecasts lead to opposite strict preferences.** More precise readings on the same side of the decision boundary can be worthless for this purpose. The result says nothing about which physical signal a person should receive.

| Risk starts at 40%, then becomes 10% or 70% with equal probability | Backup before forecast | Backup after forecast | Expected points saved |
|---|---:|---:|---:|
| Backup costs 0.25 | 100% | 50% | 0.075 |
| Backup costs 0.55 | 0% | 50% | 0.075 |

The same gain can mean **less checking or more checking** if backup use is the observed precaution. We cannot infer relief in either row. The effect on effort has to be measured.

## One way to falsify the simple model

In a prospective, independently reviewed, voluntary nonclinical task use only invented items with no consequences outside the task. A static display, one optional backup button and a stop control suffice. Keep all real reminders and ordinary supports. Set a single cost beforehand, for example 0.25 game points. Do not use money, private histories, distressing images or a real obligation. Let each person choose an acceptable break activity and a minimum duration before assignment. No personal text is needed.

Independently assign each roster slot to one of three equally probable schedules and to one of the two equally probable risks. Draw the automatic copy outcome with the corresponding probability of unavailability, unaffected by assignment to schedule. Both forecasts are truthful. Match the durations, number of displays and opportunity to buy. Use neutral timing text where a message is absent.

| Schedule | Initial message | Before the backup choice | After the break |
|---|---|---|---|
| Direct | Neutral | 10% or 70% | Same final risk |
| Early | 40% | 10% or 70% | Same final risk |
| Late | 40% | Neutral | 10% or 70% |

Lock the backup choice before the break. Obtain the difficulty and activity readings before the final reveal. Then reveal the automatic outcome and any guaranteed backup, and record the agreed return opportunity. A backup changes access by design. Early versus late estimates the total effect of information timing, including altered backup choices. For the separate question about confirmation alone, remove the backup option and keep actual access identical across schedules. The backup predictions and this calculator would then no longer be the appropriate analysis.

* **Path prediction.** At the same final risk, direct and early schedules predict equal backup rates under a decision rule depending only on current risk and cost, even with a mixture of stable individual thresholds. A difference indicates a missing variable such as trust, anchoring, attention or how the update was presented. It cannot distinguish those explanations. The strict expected-points model also predicts zero and one at the low and high risks for the stated example. Equality alone is weaker.
* **Concealment check.** Within the late group the hidden risk should have no effect on the earlier backup choice. A reproducible difference calls for checking leakage and randomization.
* **Experience.** Compare early with late on the person's own difficulty setting the item aside, activity completed, return completed, intrusion and worsening. Do not score a change of goal as a symptom or treat a missing report as a voluntary change. Keep changed goals separate in the study record. The calculator measures completion of the originally agreed tasks across all assignments. It cannot isolate people who would retain their goal either way. R129 Intent explains that distinction.

The three path checks can fail even when the experience comparison looks favourable. Conversely the score model can work exactly while difficulty stays unchanged. Matching the paths does not prove that people use the model internally. This is a test of an engineered task. A test of voluntary help in ordinary life requires separate evidence on later choice and return, including whether a benefit persists without the display.

## Using the offline audit

Run **python -B check.py** for 15,379 exact cost settings and four synthetic rosters. The constructed examples are logic checks. Their sizes are arbitrary. For an appropriately obtained complete anonymous roster use **python -B check.py table.csv N** with the prespecified size in place of N and this UTF-8 header.

~~~text
slot,arm,risk,backup,difficulty,activity,return,intrusive,worse,status
~~~

One independent assignment per person. Slots 1 to N exactly once each. Use direct, early or late and low or high. Code backup use, agreed activity sustained through the break, agreed return completed within the window, intrusive and worse as 0 or 1. Difficulty during the break ranges from 0 to 10, higher meaning harder. Leave unknown outcomes blank, including any unobserved because the person stopped. Use clear, stop, concern or unknown for status. A stop or concern takes priority immediately. Never seek more observations to complete a row against a person's wishes. The script verifies roster shape. It cannot verify randomization, consent or correct implementation.

## What the intervals mean

Use one fixed analysis with independent uniform assignments to six cells, fixed potential outcomes per person and cell, and no interference. One can condition on potential random draws for the automatic copies, shared across schedules within each risk. Denote the outcome range by $[0,B]$. For a comparison between cells use per-slot score $6s(Y-B/2)$ with $s=+1$ for the first cell, $-1$ for the second and zero elsewhere. For two entire schedules use 3 in place of 6. Reversing the sign for adverse outcomes makes a reduction positive. The expectation equals the chosen difference by uniform assignment. The three backup differences are early minus direct for each risk and late high minus late low.

With multiplier $k=6$ or $3$, bound each absolute score by $kB/2$. Use zero for a missing score and widen the roster mean by $kBm/(2N)$ for $m$ relevant missing observations. Add
$$
 \frac{kB}{2}\sqrt{\frac{2\log(16/0.05)}{N}}
$$
on each side by Hoeffding's inequality and the union bound over eight two-sided comparisons. Intersect with the logical range. These are conservative simultaneous 95% bounds over assignment for this roster. Repeated looks, choosing the best threshold afterwards, one person tested many times or generalization to other people require other methods.

A path interval excluding zero challenges its corresponding prediction. A proposed joint experience target requires at least one point less difficulty, ten percentage points more activity completion and no loss in return or increase in intrusion or worsening. If an upper endpoint misses its margin the target fails. All lower endpoints must meet their margins to pass. These choices are proposals for review. Even zero worsening reports in both arms cannot establish the strict no-increase margin with this bound. Any worsening or non-clear status is separately flagged for review regardless of the average. No statistical result authorizes treatment.

## The hardware decision

1. Start with the person's report and the ordinary screen. Research on [forming a plan](https://pubmed.ncbi.nlm.nih.gov/21688924/) and [confidence in reminders](https://pubmed.ncbi.nlm.nih.gov/25666463/) motivates this test. Neither study demonstrates this intervention.
2. If the cue is inaccessible, adapt the interface. Sound and [bone-conducted sound](https://www.accessdata.fda.gov/cdrh_docs/pdf8/k082108.pdf) can carry the same message. Compare timing, comprehension and burden. The formula ranks the information and decision cost under its assumptions. It does not rank transducers.
3. EEG or pulse timing would have to change a decision on held-out occasions and improve outcomes over an equally frequent simple offer. Preserve movement, contact and abstention indicators. The [existing EEG screen](https://github.com/thantiklermcirony/bounded-observer/blob/4cad3da5a9f86e8d3dda772ef48224c64de0f5b1/apps/ida-lab/PLACEMENT.md) failed its minimum coverage requirement on all 109 AF7 eyes-open recordings.
4. This model supplies no target or safety case for delivering energy to the brain. Infrared sensing and intentional exposure answer different questions. A [sham-controlled light study](https://pubmed.ncbi.nlm.nih.gov/35950904/) concerns a different clinical question. [TMS](https://www.nimh.nih.gov/health/topics/brain-stimulation-therapies/brain-stimulation-therapies) is a clinical procedure. Both exposure proposals remain outside IDA. This package has no hardware control or clinical use.
