# Who could set it down and still come back?

**IDA · Daniel John Murray · 25 December 2026 · Exploratory study of existing aggregate data**

[Try both answers](index.html) · [Group results and uncertainty](Analysis.md) · [Two artificial tables](pairs.csv) · [Mathematical checks](Choice.lean) · [Reproduce](Checks.md)

A person sits down to rest but keeps going over what they need to remember. Perhaps that repeated thought is doing a job. If they could trust a way back to the task, would they have more freedom to rest?

Our proposal for one aspect of **centre** is the ability to give attention to what you choose, at a cost you find acceptable, while retaining what you still need. Sometimes that means carrying on with a thought. Calling fewer thoughts a success is a choice about this experiment that a person can reject.

## What changed when the reminder stayed the same?

In part of [Dupre and Ball's study](https://doi.org/10.3758/s13423-026-02985-6), students had already experienced reminders. Two groups were told before studying that a reminder was certain or had a 50% chance. Both received it. During an intervening task students reported their thoughts four times. They later had four opportunities to remember a target and respond correctly.

* **26 of 52** told 100% never mentioned the intention on a probe and got at least three targets right. The corresponding figure was **18 of 56** told 50%. Meanwhile total accuracy was almost identical at 75.48% and 75.45%.
* Across 34 ways of crediting good returns with at most two mentions, all favored the 100% group in these data. One change in classification reverses the narrowest lead. Allow three mentions and the group ordering can reverse with the answers unchanged. These are related exploratory comparisons. [All 125 rules, controls, exclusions and conservative simultaneous bounds](Analysis.md)
* An [earlier study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11246708/) saw better later performance without a corresponding reduction in earlier thoughts. Reliable delivery does not by itself settle what the intervening time felt like.

It would be tempting to conclude that some specific fraction of people could stop rehearsing without losing performance. **Even perfect knowledge of both observed tables would leave that fraction unresolved.**

## Two answers from exactly the same observations

For an imaginary comparison of the same person in both situations require three things together under the 100% instruction.

1. Fewer mentions than under the 50% instruction.
2. At least three correct responses.
3. At least as many correct responses as under the 50% instruction.

Treat the observed distributions as fixed. Each of the 52 observations in the first group has weight 14 and each of the 56 in the second has weight 13. Both sides now have 728 units. Pair units across sides while keeping each original count of mentions and correct responses intact. This is a calculation on probabilities. It does not link identities, enlarge the sample or assume we can observe a person twice at the same moment.

| Hypothetical pairing | Meets all three | Both group tables reproduced |
|---|---:|---|
| Lower extreme | 0 of 728 | Yes |
| Upper extreme | 377 of 728 | Yes |

The upper extreme is exact. Of the 56 students told 50%, 27 already mentioned the task zero times. Only the remaining 29 could have fewer mentions. That gives a limit of $29/56=377/728$. The [two tables](pairs.csv) attain both endpoints. Mixing them in any proportion preserves both group distributions. This gives the entire interval from zero through 51.79%. Requiring four correct shrinks the upper limit to $11/26$. In the other sample with the reminders absent, requiring three correct gives a range from zero through $2/17$. [Calculations](witness.txt)

A method that takes only the first two group tables as input must make the same numerical estimate for both pairings. Its worst possible absolute error over those tables is at least half their separation, $29/112$, or **25.89 percentage points**. The midpoint attains this mathematical limit. It has no special status as a prediction about people.

This is a sharp bound on **compatibility with fixed empirical distributions**. It is not a confidence interval or an estimate of how many students benefited. Applying a pairing to potential outcomes for a common population would require additional assumptions about assignment, selection, generalization and measurement. Sampling uncertainty remains even if those assumptions hold. The task did not measure felt ease and no participant used IDA.

## What the calculation checks

The [calculation](match.py) places the weighted rows for the two instructions on opposite sides of a network. A link is allowed when the two outcomes would satisfy the question being asked. It pushes as much weight as possible along allowed links and verifies a cut with exactly that capacity. No greater flow could cross the cut. The residual rows can be paired arbitrarily to fill both margins. The program checks both completed margins. Maximizing the complementary event gives the other endpoint. The [saved examples](witness.py) allow direct inspection without relying on the optimization.

For a single yes/no definition with rates $x,y$, the proportion passing only under the first instruction lies between $\max(0,x-y)$ and $\min(x,1-y)$. The [five Lean statements](Choice.lean) cover necessity and attainability for those binary rates, the common-estimate error bound, its midpoint and the numerical implication given both extreme pairings. The two empirical constructions and data mapping are checked separately. The binary bound overlaps the [earlier IDA decision analysis](https://github.com/thantiklermcirony/bounded-observer/blob/671b44c19c806fe5b37699ba8fda2af55510eed9/apps/ida-lab/Choice/Ceiling.md). Here we keep the full joint outcome within each group and change the question across groups.

## What IDA should build next

The individual comparison is unknowable from these tables, but the **average result of offering a particular tool** can be tested directly. No estimate of the unobserved pairing is necessary for that decision.

* **Ask first.** Would the person like to stay with a thought, switch, or pause? Is any cue welcome? Use a low-stakes task, leave existing supports in place and allow quiet, changing one's mind and stopping. No disclosure of private thought content is needed.
* **Test the promise.** Offer a checkable next-step note. In a reviewed comparison, supply the same real cue in both arms. Randomize whether its availability is truthfully confirmed early or only after asking about the break. Keep contact time comparable. Anyone may decline. Never claim unreliable support is certain. Compare the whole tool separately with an ordinary plan or quiet.
* **Read the experience before the outcome.** Ask whether the person could attend to what they chose at acceptable effort, and whether the prompt was intrusive or made things worse. Then check the promised return and later unaided choice. A device can help resumption and do nothing for the pause. Count missing outcomes and disclosed harms. [First comparison](https://github.com/thantiklermcirony/bounded-observer/blob/671b44c19c806fe5b37699ba8fda2af55510eed9/apps/ida-lab/Return/First.md) · [Timing rehearsal](https://github.com/thantiklermcirony/bounded-observer/tree/671b44c19c806fe5b37699ba8fda2af55510eed9/apps/ida-lab/TimingReplay)
* **Make hardware earn its place.** A paper bookmark or static display can test this idea. Ordinary audio or bone conduction could change how a cue is delivered. The latter is a [hearing technology](https://www.accessdata.fda.gov/cdrh_docs/pdf8/k082108.pdf). A signal changing is insufficient evidence that the user feels better. A [controlled EEG experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC8445968/) illustrates the distinction. Only add EEG or quality-checked heartbeat intervals if the readings improve a specified choice over asking and using task history. Freeze both decision rules, compare them prospectively with matched equipment and prompt burden, then compare the complete system to no hardware.
* **Keep a stopping rule.** Define a worthwhile change and acceptable costs with participants before testing. If a precise comparison excludes that improvement during the pause, retire this design for that claim. If only retrieval improves, evaluate it as a resumption aid. A wide interval leaves the claim open. Escalating stimulation does not resolve missing outcomes. The framework supplies no indication for infrared exposure or TMS. [Equipment review](https://github.com/thantiklermcirony/bounded-observer/blob/671b44c19c806fe5b37699ba8fda2af55510eed9/apps/ida-lab/Return/Equipment.md) · [Clinical guidance on brain stimulation](https://www.nimh.nih.gov/health/topics/brain-stimulation-therapies/brain-stimulation-therapies)

This hypothesis concerns the burden of an everyday unfinished intention. It does not establish a method for healing a mind, processing trauma or changing memories. The research software uses public aggregate counts and artificial pairings, with no sensor input, treatment or participant enrollment.
