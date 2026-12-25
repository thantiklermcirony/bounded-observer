# What would count as helping a busy mind?

**I Develop Awareness · Daniel John Murray · 25 December 2026 · Research design**

[Try the temporary bookmark](https://thantiklermcirony.github.io/bounded-observer/ida-card.html) · [Study design](Return/First.md) · [Sensor lab](README.md) · [Equipment review](Return/Equipment.md)

Suppose someone wants to sit with a friend but keeps rehearsing where they left a job. Rehearsal might be doing useful work. The smallest intervention worth testing is to make the next step easy to recover, let the person verify that, then get out of the way. Someone who wants to keep thinking might reasonably prefer silence.

**The proposed target is freedom to stay, shift, rest and return with an effort the person finds acceptable.** The person chooses the goal. The definition is a design choice. The framework can tell us when the readings are insufficient to act on it.

## Four things that can move in different directions

| What changes | What a study found | Consequence for IDA |
|---|---|---|
| Feeling better | In a [randomized comparison of 123 people](https://pubmed.ncbi.nlm.nih.gov/25153936/) after a stressful task, self-selected music improved mood. The groups did not show a significant difference in rumination. Systolic pressure recovered more slowly in the music conditions than in the controls. | Ask separately about enjoyment, unwanted rehearsal and effort. A cardiovascular change cannot stand in for the answer. |
| A brain signal | In a [double-blind neurofeedback study](https://pubmed.ncbi.nlm.nih.gov/34531416/), alpha activity increased selectively in the feedback group. Reported relaxation improved without a significant separation from the control group. | A successful change in the target signal leaves the experiential question open. |
| Workload on return | In our [paired analysis of an interrupted task](ReturnEvidence/README.md), 22 of 25 people rated workload lower with next-action cues in the fatigue session. Six of those 22 also reported lower awareness. | Retain both reports and check actual errors. Measure the pause itself before the return. |
| Dependence on the cue | In [two prospective memory experiments](https://pubmed.ncbi.nlm.nih.gov/42241083/), reminders helped the task they covered. After removal, performance on that task was worse than for those who had never relied on reminders. | Include an agreed later opportunity without the experimental aid on a low-stakes task. Preserve ordinary reminders throughout. |

These studies use different tasks and populations. None tests IDA or demonstrates healing. A nonsignificant difference can reflect imprecision.

## Which reading could change the decision?

First ask whether a prompt is welcome. An explicit refusal ends the decision. Suppose a volunteer is interested and the remaining options are quiet and an offered bookmark. For the following calculation only, assume a chosen scalar outcome that gives credit for ease and counts agreed burdens. Keep safety, consent, access and separate protected outcomes as constraints. A scalar score cannot override them.

Let $X$ be the person's stated preference, whether a plan already exists and the task history. Let $S$ be an optional signal available before the offer, with a separate value for failed readings. Let $\Delta(X,S)$ be the conditional mean gain from offering the bookmark over quiet. This is a causal contrast, requiring an appropriate randomized study or additional identification assumptions. Predicting who is busy cannot supply it.

For baseline information $X$, the best expected gain is the positive part of the conditional mean of $\Delta$. With the signal, it is the conditional mean of the positive part. Their difference is

$$
\frac{\mathbb E(|\Delta|\mid X)-|\mathbb E(\Delta\mid X)|}{2}.
$$

Use $\max(0,d)=(|d|+d)/2$ in the two decisions and subtract. This is a standard value-of-information calculation. The extra information has positive value exactly when some recorded states favour quiet and others favour the offer with positive probability at that same baseline. When the benefit merely changes size, and its sign never changes, the optimal choice stays the same. A separate acquisition burden must still be paid.

For example, assume two equally frequent states and gains of 1 and 3 points. The extra information is worth zero. Change the gains to −1 and 3. Always offering gives one point on average. Conditioning on state gives 1.5. Even perfect identification then buys only half a point before costs. These numbers are invented. The formula assumes the sensor supplies information without itself changing the outcomes or available actions. If wearing it changes the experience, compare the whole device against a no-device arm too.

## The decision today

1. Begin with ordinary quiet and an optional visual note that can be verified, changed and dismissed. Offer accessible alternatives where needed. The demo is temporary. Keep real obligations elsewhere.
2. To test the proposed mechanism, vary truthful advance information about the return cue. Compare ease **during the pause**, before the late information or cue arrives. Test return help separately. Use the [timing design](Timing/README.md) to separate good news from certainty. Work with participants and independent reviewers on consent, burden, outcomes, meaningful effects and stopping criteria before collecting data.
3. If only return improves, call it a restart aid. If the useful effect is ruled out or the cost is unacceptable, drop that design. If results are imprecise, keep the hypothesis open.
4. Compare ordinary audio and visual delivery with identical content and timing if delivery is the unresolved question. Bone conduction is another access route for sound. For EEG or beat intervals, require prospective improvement over asking, task history and an unchanging cue, including abstentions, artifacts and burden. Test on new people. The [equipment evidence](Return/Equipment.md) supplies no reason to escalate to infrared stimulation or TMS for this purpose.

What remains missing is a demonstration that someone feels freer to direct their attention **and** keeps the ability to return. The physics of a record can help frame that question. Only the person can report how the pause feels.
