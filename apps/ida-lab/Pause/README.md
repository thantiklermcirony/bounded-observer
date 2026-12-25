# How much can we know about the quiet pause?

**Daniel John Murray · I Develop Awareness · 25 December 2026**

[Try the four routes](index.html) · [Group calculation](Strata.md) · [Lean proof](Quiet.lean) · [Saved checks](Quiet-log.txt) · [Reproduce](Checks.md)

Imagine sorting parcels for a ferry. You want to leave the pier for a while. Part of your attention is still busy remembering the instruction. Would knowing that the instruction is safe to look up later make it easier to enjoy the break?

**The hypothesis is that rehearsal sometimes serves a purpose.** If it is keeping the next step available, making that step reliably retrievable might release some attention. If someone wants to keep thinking, the same message could be intrusive. Their chosen activity and the effort they find acceptable are the starting points. Here we use “centre” to mean the freedom to stay, shift, rest or return on those terms.

## Try the comparison

Download and open [index.html](index.html) in a browser. This is a design rehearsal with a made-up puzzle. It works offline. You can stay with the puzzle, take a break, change your mind or stop. There is no score. The page discards the example answers without reading or sending them. It has no account, storage or analytics. A person looking at the screen can still see the page.

| Route | When you learn the card is available | During the break |
|---|---|---|
| A | Before | Two optional questions |
| B | Before | Quiet |
| C | After | Two optional questions |
| D | After | Quiet |

Compare A with C to see when a report could be obtained before the later message. Compare A with B to see the interruption itself. The same folded card is available at return. A correct choice while the card is closed could be a guess. Opening it cannot show whether it was necessary. A change of plan has its own meaning.

**Everyone who reads this knows the card is coming.** The walkthrough cannot test uncertainty, and repeat visits change familiarity. Even a real trial with a universally known guarantee would test the timing of a message. It would have no contrast in actual certainty about card availability.

## What to measure in a reviewed experiment

Use voluntary, independent visits with a harmless invented task. Preserve all ordinary reminders. Set eligibility, acceptable timings, missing data rules, useful effects, precision and stop criteria with participants and independent reviewers before starting. The following design extends the [timing comparison](https://github.com/thantiklermcirony/bounded-observer/blob/611d6ca45a2452edc14d56600434e4c4d5c3e44b/apps/ida-lab/Timing/README.md) and [question design](https://github.com/thantiklermcirony/bounded-observer/blob/611d6ca45a2452edc14d56600434e4c4d5c3e44b/apps/ida-lab/Asking/README.md).

* Record the chosen goal and an agreed simple detail such as whether a next step is already in place. Keep private content out. Establish these **before assignment**. Use a predeclared population and avoid recruiting only people who fit the hypothesis.
* With consent, independently randomize whether the card appears at the return opportunity or just after it, whether that fact is truthfully disclosed before the break or after the report window, and whether the pause includes a question. Explain the chances. Match neutral contact at the other message time. Everyone eventually gets the card. These are eight combinations. The walkthrough illustrates the four with the card available at return.
* For those asked, measure chosen attention and acceptable effort separately, just before any late disclosure. Compare early versus late within the same actual availability condition. Report the effect of disclosure when access will be immediate separately from when it will be delayed. This estimates the effect of the information policy. A claim about belief as the mechanism needs additional evidence and any belief check can itself change attention.
* Compare return behavior in both question conditions, including unaided choice, opening the card, errors, goal changes, missed delivery, interruptions and unwanted effects. Keep the assigned groups, including stops. Never equate choosing to leave with forgetting. If a measure becomes undefined, report that explicitly. Test longer-term unaided return separately.
* If the card helps only after the break, keep the restart result and withdraw the claim of supporting attention during this pause. If a precise test rules out a useful gain or finds unacceptable costs, retire that design. If uncertainty remains wide, leave the question open. Compare the full tool with ordinary planning or leaving the person in peace before recommending it.

## The missing link between asking and feeling

There is a subtle limit even with perfect measurement of every chosen endpoint. Let $Y$ mean that **if asked** the person would report both chosen attention and acceptable effort. Let $R_0$ mean success on a predeclared return measure **without asking**. Let $F$ denote a separately specified yes/no criterion for the experience at the corresponding unprompted moment, if such a criterion is meaningful. This is a hypothetical quantity. The equation does not supply its meaning or a way to read it.

For one fixed information and delivery policy, write $r=P(R_0=1)$. [The group argument](Strata.md) gives an attainable interval $[l,h]$ for $x=P(Y=1,R_0=1)$ from randomized observations, optionally under a limit on how often asking can change return. The number we might actually care about is $t=P(F=1,R_0=1)$. Suppose we can defend an upper bound $e$ on the population fraction with $F\ne Y$. This is an **additional sensitivity assumption**, encompassing any mismatch between a report under prompting and the quiet criterion.

$$
\boxed{\max(0,l-e)\ \le\ t\ \le\ \min(r,h+e).}
$$

**Why the limits are exact.** Of the mass $x$ who would report yes and return in quiet, at most $x$ can move out. Of the mass $r-x$ who would report otherwise and return in quiet, at most $r-x$ can move in. The sum of both moves is at most $e$. Conversely choose the nearest $x$ in $[l,h]$ to the desired $t$, use only one direction of change and set $F=Y$ outside quiet returners. This preserves the entire observed table and the return-change constraint. The construction assumes freely divisible population masses and no other restrictions on $F$. [Quiet.sharp](Quiet.lean) verifies the exact scalar equivalence.

| Assumed maximum mismatch in each invented population | Population A | Population B |
|---|---:|---:|
| 0% | 0–20% | 30–50% |
| 4% | 0–24% | 26–50% |
| 5% | 0–25% | 25–50% |
| Unrestricted | 0–50% | 0–50% |

These populations from [Strata.md](Strata.md) have identical pooled reports and returns. Their letters are unrelated to the walkthrough routes. The separation disappears at exactly five percentage points in this example. **Five percent is a mathematical threshold for invented data. No experiment here establishes such accuracy.** With unrestricted mismatch even knowing every person's possible answer and return leaves the full interval $[0,r]$. Return behavior alone cannot certify a felt experience. A direct, optional report is worthwhile on its own terms.

## Which technology earns its place?

The [original design audit](https://github.com/thantiklermcirony/bounded-observer/blob/611d6ca45a2452edc14d56600434e4c4d5c3e44b/apps/ida-lab/ORIGINAL.md) keeps the question about recovery history. The simulator logged intended actions and its signal evolved independently. A closed feedback effect still has to be measured. The [existing signal reader](https://github.com/thantiklermcirony/bounded-observer/tree/611d6ca45a2452edc14d56600434e4c4d5c3e44b/apps/ida-lab) remains a separate offline research tool.

Start with a card, a clock and optional answers. Keep a fallback the person can check. Extra technology has two distinct tests.

1. **Can it teach us something?** A record obtained before assignment can narrow the population interval in [Strata.md](Strata.md). Check against the simple plan and task history. No record automatically bounds the mismatch between a possible report and quiet experience.
2. **Can it improve a decision?** For one optional offer, let $\Delta$ be its expected causal gain over quiet given the earlier record and a new sensor, including the cost of the offer. Within the earlier record, the information value before sensor costs is $\mathbb E\max(0,\Delta)-\max(0,\mathbb E\Delta)$. This follows by choosing the better action before and after seeing the reading. It is zero if the preferred action never switches. Estimate choices on new randomized opportunities and include missing readings, nuisance, wear and fallback. The formula assumes the reading itself leaves outcomes unchanged. Test the effect of wearing separately. The person can always decline. [Decision analysis](https://github.com/thantiklermcirony/bounded-observer/blob/611d6ca45a2452edc14d56600434e4c4d5c3e44b/apps/ida-lab/WhatChanges.md)

| Technology | Its job, if needed |
|---|---|
| Text, a still image or ordinary sound | Present the same chosen information accessibly. Compare timing, effort and intrusion with silence. Bone conduction is an alternative way to [deliver sound](https://www.accessdata.fda.gov/cdrh_docs/pdf8/k082108.pdf). |
| EEG | Test whether pre-offer features change a useful choice after contact, timing, motion and eye checks. In a [randomized neurofeedback study](https://pubmed.ncbi.nlm.nih.gov/34531416/), selective change in alpha activity did not yield a significant between-group difference in reported relaxation. |
| ECG or optical pulse | Retain synchronized beat times, quality flags and relevant movement, posture and breathing information. Mean heart rate alone loses beat timing. [Measurement guidance](https://knowledge.uchicago.edu/nanna/record/12658/files/Publication-guidelines-for-human-heart-rate-and-heart-rate-variability-studies-in-psychophysiology.pdf?registerDownload=1&version=1&withMetadata=0&withWatermark=0) |
| Infrared exposure or TMS | Neither follows from this calculation. Optical sensing and intentional stimulation are different interventions. A [near-infrared trial](https://pubmed.ncbi.nlm.nih.gov/35950904/) studied depression, a different question. [TMS is a clinical intervention](https://www.nimh.nih.gov/health/topics/brain-stimulation-therapies/brain-stimulation-therapies). The prototype has no stimulation functions. |

This proposal addresses an everyday unfinished intention. No evidence here shows that a technique can rewrite emotional history, treat distress or heal a mind. A preference for quiet is already a valid decision.
