# What changes when the help goes away?

[IDA](README.md) · [Run the exact example](../../observatory/ida/transfer.py) · [Clinical question](clinical.md) · [Limits of follow-up](../../proofs/ida/README.md)

Sam has a choice next time a paragraph stops making sense. Persist, pause or come back later? The most ambitious result would be a change in what Sam can do when the phone is in a drawer.

**[H] A well-timed question can sometimes teach a person to recognise a useful moment to change course.** The same question may make someone else wait for permission. Measuring immediate relief alone could reward either system.

## Three histories that look alike

Consider one outcome on a fixed scale. In this invented experiment it is the chance of resolving a task to a prespecified standard. Everyone starts at 0.50. Let x be the change retained between sessions and u indicate whether the study aid is present. During a block of assisted sessions let

~~~text
retained change at the next session = r × x + b × u
success chance now = 0.50 + x + u × (0.20 − x)
~~~

Set r = 1/2 and start with x = 0. Consider three possible effects of each assisted session on the next one, b = +0.04, 0 or −0.04. The response to assistance saturates at the same 0.70 in all three worlds. This is a deliberately chosen masking assumption. All probabilities stay inside the unit interval.

| Possible world | Last assisted session | First unaided session after four assisted ones | Next unaided session |
|---|---:|---:|---:|
| Positive carryover | 70% | 57.5% | 53.75% |
| Assistance only | 70% | 50% | 50% |
| Negative carryover | 70% | 42.5% | 46.25% |

With independent Bernoulli observations conditional on this path, even the **joint distribution** of all assisted outcomes is identical. More assisted sessions or a larger sample cannot identify the sign of b from those outcomes. After four sessions, the first unaided difference from the never-assisted path is b × (1 + r + r² + r³). A single change in observation conditions separates three otherwise indistinguishable models. All three converge to baseline here. No one has measured these numbers in a person.

A useful challenge is to break this example. If the aid only masks a fraction m of the retained change, success becomes 0.50 + x + u × (0.20 − m × x). Assisted outcomes now reveal the product (1 − m)b for a given r. At m less than one the sign is visible in exact expectations. The size remains ambiguous when m is unknown. The [exact calculation](../../observatory/ida/transfer.py) gives two observationally identical assisted paths with different amounts of carryover.

## An experiment that could find the opposite result

Start with an ordinary learning task whose outcome can be scored without looking at the wearable. Choose with participants what counts as useful progress and when rest is a successful decision. A harder task is only comparable if difficulty, opportunity and agreed goals are balanced. The equations above illustrate an identification problem. The study need not assume those equations are true.

1. **Before assistance**, collect unaided baseline tasks. Balance alternate task versions and practice across groups. Freeze the rule and choose the smallest useful difference and a separate harm limit with participants.
2. **During practice**, randomly assign consenting participants to self-led choice, a fixed schedule or context-sensitive timing with the same offer budget and wording as the schedule. Everyone may pause, refuse or stop. Compare by assigned group. Monitor interruption, anxiety, missed opportunities and unwanted reliance as outcomes in their own right.
3. **After the study prompts stop**, compare all assigned participants on unfamiliar tasks with no study cues. Keep ordinary accommodations, human help and care available. Use a fixed assessment window and preassigned opportunities. Score tasks independently with assessors unaware of group. Repeat after a longer interval. Measure perceived agency and burden separately.
4. **Estimate transfer** as the difference in mean unaided outcome between the timing group and each comparison group. Account for repeated tasks per person. Predeclare simultaneous intervals, handling of missing tasks, harm stops and subgroup checks. Never restrict the comparison to people who followed the prompts. If apparent gain disappears under plausible missing-outcome assumptions, report uncertainty.

Faster performance with poorer accuracy or worse wellbeing is a warning. Benefit only during use supports an aid. A loss after prompts stop warrants investigating dependence, frustration, fatigue and mismatched task difficulty. Sustained benefit on new tasks supports transfer over the measured window. This experiment alone cannot isolate learning from expectation, changes in confidence or another mechanism.

## Where the biological research begins

One possible future instrument would follow a transition across several timescales. It would mark a real opportunity, an attempted return, successful participation and the ability to do it again in a different setting. The person could correct a mistaken account of the event. A laboratory could ask whether an independently measured physiological change precedes that transfer and predicts it in people the model has never seen.

That sequence leaves three distinct scientific jobs.

- **Measurement.** Show that the signal repeats across devices and sessions after accounting for movement, contact, sleep and task difficulty. Look for the same association in a deliberately irrelevant signal or a shifted time window. If either explains it, inspect the measurement before interpreting biology.
- **Mechanism.** Specify a candidate process, its expected time course and an observation that would distinguish it from practice, expectancy or changed opportunities. A signal that follows improvement could be a consequence. A mechanism requires separate causal evidence.
- **Recovery.** Choose an outcome that matters for a particular condition and ask whether the gain survives outside the trained task. An easier paragraph is no evidence of fewer depressive episodes. [The clinical study](clinical.md) asks a different question and keeps usual care in place.

Even a beneficial future implant, medication, clinical procedure or sensory aid would need its own evidence for indication, safety, mechanism and added value. The framework selects a comparison. It cannot choose a therapy from first principles.
