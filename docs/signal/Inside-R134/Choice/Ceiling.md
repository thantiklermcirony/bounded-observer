[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R134/Choice/Ceiling.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Could even a perfect sensor help enough?

**IDA · Decision limits before hardware · R134**

[Explore the examples](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R134/Choice/index.html) · [Two specified rules](README.md) · [Lean proof](../../../../papers/signal-2026-12-25/Inside-R134/Choice/Choice.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R134/Choice/Choice-log.txt) · [Arithmetic](../../../../papers/signal-2026-12-25/Inside-R134/Choice/oracle.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R134/Choice/oracle.txt)

A person wants to set a thought down without losing it. They can choose quiet, or receive an offer of a private way back to the task. They can always decline. The scientific question is whether knowing *when to offer* can improve the person's chosen outcome. A calm-looking recording cannot answer it.

## The first measurement is a choice

For an ordinary low-stakes task, agree what the person would like to do during a break. Before revealing any reminder ask whether they could give attention to that activity with effort they found acceptable. Record stopping, unwanted interruption and worsening separately. Later, check whether the person could actually return, and whether they retained the choice without assistance. A person who values sustained focus may find a prompt intrusive.

This is a research definition of one aspect of centre. A yes is not evidence of healing. It is an unvalidated report. Other goals require their own outcomes. Keep grief, distressing memories, treatment and stimulation outside this study. The [first proposed experiment](https://github.com/thantiklermcirony/bounded-observer/blob/a6b3cb680fd8f40d71be140fdc0c83a42a116f32/apps/ida-lab/Return/First.md) asks about certainty of retrieval. Here the two actions are offering and leaving quiet. Changing the actions requires measuring both rates again.

## The strongest possible selector

Suppose two feasible policies are available on the same eligible population. Always offer when permitted, or leave quiet. Both honor a refusal and share every other condition. Let their true probabilities of success on the **same** binary question be $a$ and $b$. Even a selector that knows each person's responses under both options can only succeed when at least one would work. Its mean is bounded by both 1 and $a+b$. The best fixed policy already gets $\max(a,b)$. Thus the most any selector could add on this outcome is

$$
U=\min(1,a+b)-\max(a,b)=\min(a,b,1-a,1-b).
$$

This is elementary probability, the union bound with the sharp Fréchet limits for two events. Equality is attainable by putting successes under the two choices at opposite ends of a unit interval. Nesting the smaller success set inside the larger instead gives zero gain. Marginal rates alone can never establish a positive value of personalization. Additional restrictions such as binding refusals can lower the ceiling. A stronger comparator incorporating preferences can only shrink it if it is at least as good as the better fixed policy.

* At 95% versus 94%, the most a perfect selector could add is five percentage points. A ten-point target would be impossible for those actions and that outcome.
* At 50% versus 50%, imagine the same half succeeding in both conditions. There is zero room. If opposite halves succeed, a perfect selector could add 50 points. **Equal averages can hide maximum individual differences.** This ambiguity is why a disappointing average effect need not retire personalization.
* For a new action, different delivery or a meaningful change in access the original ceiling need not apply. If both options rarely work, improve the options. If one already works almost always, count the extra burden before adding equipment.

All numbers above are examples. With randomized groups, replace unknown rates by simultaneous confidence limits. In [oracle.py](../../../../papers/signal-2026-12-25/Inside-R134/Choice/oracle.py) the function **upper** takes two triples of total, yes and missing. Use independent people, a fixed analysis and appropriate assignment to the two actual policies. Assume binary potential reports exist and the observed participants in each arm sample the same target population. For each arm take exact one-sided binomial upper limits on success and failure with tail 0.0125, allowing every missing response in turn to count toward each upper limit. Take the minimum of these four limits and 0.5. A union bound gives at least 95% coverage under the model, subject to numerical inversion. This does not account for multiple outcome selection or repeated looks. With invented observations of 95% and 94% in 100 independent people per arm the limit is 12.28 points. At 1,000 per arm it is 6.77 points. A point estimate alone would stop too early.

## The two actual rules

The [disagreement audit](README.md) answers a different question. Compare a locked preference and context rule with a second rule also using a reading. For row $i$ let $p_i,q_i$ denote their offer probabilities. The difference in average success is the mean of $(q_i-p_i)(y_i-z_i)$, where $y_i,z_i$ are the respective success means for an offer and quiet on that row. This assumes the policy has no further effect and the action is randomized independently of the potential responses conditional on that information. Therefore absolute gain is at most the mean of $|q_i-p_i|$. With deterministic rules this is the disagreement fraction. At equal offer frequency a constant offer effect contributes zero. The Lean file proves the sum bounds and constant-effect identity. The sampling model, software and clinical interpretations are outside Lean.

Use the two ceilings with their own comparators. They can be combined directly only when the reference policy is known to be at least as good as the better fixed one. Count time, discomfort, privacy and failures separately in a comparison of the entire device with no device.

## Technology decision

Start with a clock, private note, optional static cue and a person's answers. A sound or bone-conduction channel is an accessibility candidate if requested. Compare it with the same content at the same time and with quiet. Add a quality-checked, synchronized cardiac beat series or EEG feature only to answer a specified question. Record failures and movement, respect refusal and use an identical fallback. A [randomized EEG study](https://www.nature.com/articles/s41598-021-96893-5) found selective alpha learning while the groups did not clearly separate in reported relaxation. For IDA the useful endpoint remains the person's experience and ability to return.

An optical pulse sensor and intentional infrared exposure serve different purposes. No result here selects an exposure, magnetic stimulation or stronger input. [NIMH describes brain stimulation as clinical work requiring training](https://www.nimh.nih.gov/health/topics/brain-stimulation-therapies/brain-stimulation-therapies). See [equipment and evidence](https://github.com/thantiklermcirony/bounded-observer/blob/a6b3cb680fd8f40d71be140fdc0c83a42a116f32/apps/ida-lab/Return/Equipment.md).

A credible upper bound below the agreed target closes that particular bet. A wide bound leaves the question open. Positive evidence would require a reviewed comparison of real choices and outcomes, with safety and return criteria satisfied. No human IDA data are included here.
