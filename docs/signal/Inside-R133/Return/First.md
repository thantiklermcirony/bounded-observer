[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Return/First.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Does a reliable way back make it easier to let go?

**IDA · First experiment proposed for review · No human IDA results**

[Why test this?](README.md) · [Calculation](../../../../papers/signal-2026-12-25/Inside-R133/Return/first.py) · [Planning numbers](../../../../papers/signal-2026-12-25/Inside-R133/Return/first.txt) · [Repeated observations](../Timing/README.md)

Here is one test worth running before buying a headset. The [archived experiment](README.md) asked what a person was thinking about. The proposed IDA experiment asks whether they could choose what to attend to and whether the effort felt acceptable. A welcome thought can recur without causing any difficulty.

## One visit per person

Use a reviewed, voluntary study with independent participants, an invented low-stakes task and an ordinary activity each person chooses for a ten-minute break. Form the same kind of simple plan before assignment and make a private note of the next step. Check beforehand that all timings are acceptable. Nobody gives up their own reminders. Keep content private. No need to revisit personal memories.

1. With a fresh fair coin per person, give one of two equally prominent truthful messages after the plan is made. **Early** promises that the note will be available at the start of the return task. **Wait** explains that a fair draw after the break will decide whether the note appears at that start or just after the scored opportunity. Everyone eventually gets it. Match time, contact and presentation.
2. Before any draw or return, ask the primary question once. **“During the break, could you give your attention to what you chose, with effort you found acceptable?”** Accept yes, no or no answer. Record the originally chosen activity, any change of goal, whether it was sustained, difficulty 0–10, intrusive interruptions, feeling worse and requests to stop separately. Record task categories only. Separate a voluntary change of mind from being unable to switch.
3. Only now make the promised independent draw in Wait. Deliver all promised cues, record delivery failures, correct return and duplicate actions. The later test can check the effect of actual availability within Wait. Do not select people for the earlier comparison using later outcomes. A new unaided opportunity with informed consent would address transfer. No real support is removed.
4. Respect refusal, withdraw on request and stop for safety concerns. No result authorizes an intervention. Obtain suitable review, consent, a data plan and participant input on the question, message wording, burden and meaningful difference before collecting anything. Pilot comprehension and feasibility separately. The proposed question is unvalidated.

The timing of the draw prevents actual delivery from causing an earlier response. The comparison estimates the effect of receiving a guarantee versus an explicitly uncertain prospect, including the effects of expectations or disappointment. It does not isolate trust from those effects. This differs from the question of whether a reminder helps more than ordinary quiet. Test that separately with equal time and a voluntary offer. The [four-condition design](../Timing/README.md) isolates whether early information helps when the news is good and harms when it is bad. It carries considerable precision costs.

## A single decision with explicit assumptions

Let $p_E,p_W$ be the probabilities of yes under each assignment. The target is $\Delta=p_E-p_W$. Take an illustrative useful margin of 0.10. Fix one sample size before starting. Independent, identically distributed participants, no interference, one occasion each and **independent fair assignments** are required. A fixed equal group size, adaptive allocation, repeated visits or peeking at intermediate results would need a different calculation.

Give a statistical score of one to an Early yes or a Wait no, zero otherwise. A Wait no is a report of difficulty. Its contribution estimates the contrast and carries no positive value for the person. By total probability

$$
P(\text{score}=1)=\tfrac12 p_E+\tfrac12(1-p_W)=(1+\Delta)/2.
$$

Thus the complete score total is binomial with success probability 0.55 at the proposed margin. The upper tail increases with the effect and the lower tail decreases, by coupling each trial to the same uniform draw. Use at most 0.025 in each tail to decide above or below the margin. Otherwise leave it open. For unknown reports, require the decision to hold for **all** possible binary completions. The test is conservative and unconditional on group counts. It can lose precision to random group imbalance. Report the actual arm rates, denominators, missingness, uncertainty and all adverse outcomes. A score alone is inadequate. Unanswered primary questions without any well-defined response only support bounds over completions.

For illustration at a fixed 800 assignments, totals of 411 or fewer exclude the target, 469 or more clear it. With complete reports and a true 20-point advantage the latter occurs about 80% of the time. At 100 assignments it occurs about 13% of the time. These are operating characteristics of this specific exact-binomial rule under hypothetical effects. They are neither a recruitment instruction nor a universal sample size. Test assumptions and acceptable burden first. Efficacy stopping is excluded. A safety stop overrides the analysis and does not count as efficacy evidence.

**When to walk away.** If an adequately resolved comparison puts the primary effect below the agreed margin, drop this route for that purpose. An improvement in later recall alone supports a memory aid. A material cost to choice, safety, unaided performance or correct return rules out calling the design a success on the broader goal, even if the ease comparison passes. Failure of a reminder does not select a stronger stimulus.

Run **python -B first.py** for the synthetic [planning table](../../../../papers/signal-2026-12-25/Inside-R133/Return/first.txt). To evaluate a fixed aggregate use **python -B first.py --counts N EARLY_YES EARLY_NO WAIT_YES WAIT_NO UNKNOWN**. Supply counts in whole people, with all assignments included. Keep missing reports by arm in the study record. The last argument combines them only for the worst-case check. The code evaluates the binomial tails numerically and checks small cases by rational summation. The identity above is elementary probability. No new theorem of cognition is claimed.
