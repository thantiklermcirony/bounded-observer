# IDA · Is this a useful moment to offer a reminder?

**A virtual study of optional prompts.** Imagine someone who can already decide when to pause. Would a reminder help enough to earn the interruption? Would a band improve on a simple phone? The [simulation](virtual_study.py) invents every opportunity, cue, response and cost. It collects no data, connects to no device and issues no prompts.

[IDA branch](../../branches/ida/README.md) · [Observatory](../README.md) · [Earlier evidence](Earlier-evidence.md) · [IDA Live audit](Instrument-audit.md)

For a separate experiment on what happens when prompts stop, [read the transfer model](../../branches/ida/transfer.md) or run **python -B observatory/ida/transfer.py**. It uses exact fractions.

## Try it

From the repository root with Python 3.11 or later. The study and its [ten tests](test_virtual_study.py) use only the standard library and run offline.

~~~sh
python -B observatory/ida/virtual_study.py
python -B observatory/ida/virtual_study.py --json
python -B observatory/ida/optimal.py
python -B -m unittest discover -s observatory/ida
~~~

The default seed is 20261218. Each world uses the same random draws across 1,000 independent pairs of episodes, each episode with 24 eligible moments. Try `--seed 811 --pairs 160` for the smaller comparison used in the tests. JSON includes coverage, prompt and disagreement rates, costs and uncertainty.

## Six possible worlds

Average net gain per eligible moment in **invented units**. Self-led choice earns zero incremental gain by definition. Positive is better. The last column uses the unrounded means.

| World | Simple phone | Phone + band | Matched replay | Band minus phone |
|---|---:|---:|---:|---:|
| Extra independent clue | +0.256 | +0.827 | −0.467 | +0.570 |
| Band copies the phone | +0.256 | +0.178 | −0.505 | −0.078 |
| Higher cost of wearing it | +0.256 | +0.077 | −1.217 | −0.180 |
| Accuracy drifts | +0.256 | −0.161 | −0.450 | −0.417 |
| Drift and selective gaps | +0.256 | −0.191 | −0.451 | −0.447 |
| Little benefit from prompts | −0.538 | −0.513 | −1.240 | +0.025 |

**The last row matters.** The band beats the phone while leaving the person worse off than making their own choice. In the first row, replay and the band prompt on exactly 44% of moments and incur identical total costs. Their difference of 1.293 isolates the value of matching the prompt to the episode under the model.

### Would better timing change the first result?

[Exact calculation](optimal.py) · [Derivation and open problems](../../branches/ida/replicate.md)

The first world has few enough possible clues to average over them exactly. Every reminder makes future ones more expensive. A rule that plans ahead can choose to save an interruption. Both rules below pay the same prices and see the same clues for a given column.

| Expected net per moment in the first world | Simple phone | Phone + band |
|---|---:|---:|
| Fixed rule in the simulator | 0.24580734 | 0.81102744 |
| Best 24-moment plan under the stated model | 0.26640962 | 0.81189812 |

The table above gives population expectations rounded to eight places. The six-world table uses one random sample. A sample average can exceed an optimal expected value. The exact calculation checks the fixed rule twice, by averaging future values backwards and by propagating prompt counts forwards.

## Rules set before scoring

1. Every moment is already eligible. A fair coin determines whether a reminder would help (+4) or hinder (−4) relative to leaving the decision alone. In the last world a helpful reminder earns only +0.5. These differences include any imagined response to an offer.
2. The phone gets a binary clue with 68% accuracy. The band adds a conditionally independent clue with 90% accuracy, or 65% on a flagged weak reading one quarter of the time. Missing band data fall back to phone evidence. The default missing rate is 10%.
3. Both rules assume equal prior odds and multiply the likelihood ratios of the available clues. At posterior probability p of help, they offer a reminder only if 4(2p − 1) exceeds the interruption cost by more than 0.30. Ambiguous evidence leaves the choice alone. A reminder costs 0.35 plus 0.10 per earlier reminder that episode. Wearing the band costs 0.10 per moment, even during gaps or silence. The costly world raises that to 0.85.
4. Each episode's **replay** uses its independent partner's complete band schedule at the same slots. This keeps the distribution of timing, count, fatigue and wear costs exactly matched across each pair. It removes the link to current evidence. Self-led and phone comparisons separately test whether bearing those costs is worthwhile.

Policies remain frozen. In the copy world the band repeats the phone cue and the rule double-counts the evidence. In both drift worlds strong readings fall to 15% accuracy halfway through each episode. These are deliberate failures of the rule's assumptions.

## What incomplete scoring hides

Normally 5% of outcomes are hidden. In the selective world band dropout is 55% on helpful and 5% on unhelpful moments. Outcome loss is 5% and 85% respectively. Scoring only the visible 55.4% suggests a loss of 0.077 against the phone. The simulation knows the full loss is 0.447.

Keep all known costs. When a hidden outcome could change the contrast because actions differ, allow its gross contribution to range from −4 to +4. When actions agree, the gross difference is zero. The resulting full-sample bounds **[−0.942, +0.571]** leave even the sign unresolved. This calculation uses paired simulated outcomes. A real experiment ordinarily observes only the assigned action.

The reported Monte Carlo standard error uses the variation of independent pair averages divided by the square root of the pair count. It measures simulation noise only. The rules are short-sighted. Future opportunities are independent, fatigue affects price alone, and the phone is a simple benchmark. No participant benefit, long-term learning, biological mechanism or sensor accuracy is established.

## Separate checks of previous work

- [Instrument audit](Instrument-audit.md) · With NumPy installed, run `python -B observatory/ida/audit_gate.py apps/ida-live` against this trusted checkout. The IDA Live v1 comparison can favour identical maps. A future paired gate should use the same tick transform, aggregation, eligible training and test rows, folds and coverage checks for both maps. Keep v1 for replication.
- [Earlier evidence](Earlier-evidence.md) · [Recalculate the published aggregate contrasts](summary_sensitivity.py) with two separately obtained pinned StateAtlas summaries. This optional analysis is independent of the virtual study. The linked note gives the offline command, checksums and limits.
