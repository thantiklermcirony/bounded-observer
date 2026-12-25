# IDA · Recoverability Lab

**I Develop Awareness · Daniel John Murray · 25 December 2026 · Active research software**

[Open the lab](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html) · [What would count as finding centre?](CENTRE.md) · [Experiment](PROTOCOL.md) · [June corrections](ORIGINAL.md) · [EEG benchmark](BASELINE.md) · [Signal format](SIGNALS.md) · [Evidence](EVIDENCE.md)

A busy mind and a focused one might give a device the same reading. Would the person welcome a prompt? Could they leave an unfinished thought and return to a chosen activity? Ask first. A sensor earns a role only if it helps answer a question that remains unresolved.

## What if the quiet break has a deadline?

**[Try the silence experiment](https://thantiklermcirony.github.io/bounded-observer/ida-silence.html)**. You know an offer is more likely when the next step in a puzzle changes. The deadline passes. No offer appears. What have you learned, and did waiting get in the way of the break?

A rule can seem to help when calculated from an existing table, yet work less well once a person knows how it is being used. [The test](Silence/README.md) compares an adaptive offer with a matched coin and a break without an early offer window. [The uncertainty calculation](Frozen/README.md) explains why even a correct table needs a separate check after the rule has been chosen. Both examples use synthetic outcomes. A person can decline at any point.

[Silence code](Silence/silence.py) · [Proof](Silence/Silence.lean) · [Checks](IDA-Silence-checks.txt) · [ZIP](IDA-Silence.zip) · [Digest](IDA-Silence.zip.sha256)

[Frozen rule code](Frozen/frozen.py) · [Proof](Frozen/Frozen.lean) · [Checks](IDA-Frozen-checks.txt) · [ZIP](IDA-Frozen.zip) · [Digest](IDA-Frozen.zip.sha256)

## Would one extra reading change the decision?

**[Try the invitation calculator](https://thantiklermcirony.github.io/bounded-observer/ida-invitation.html)**. Someone is happy with either quiet or an offer to check a bookmark. Would knowing that the task changed help decide when to offer? A request or a refusal settles the choice. The calculator works offline with invented numbers and no sensors.

In the example, complete knowledge of response rates would make the signal worth ten percentage points over the better of always offering and always leaving quiet. Missing answers change what we can guarantee in advance. Try giving the offer a half chance in the uncertain group, then raise the burden of the device. At **2.5 points** the guaranteed advantage disappears. These numbers illustrate the mathematics. There is no measured IDA benefit yet.

[Proposed experiment](Invitation/README.md) · [Decision bounds](Invitation/Choice.md) · [Lean steps](Invitation/Invitation.lean) · [Reproduce](Invitation/Checks.md) · [Saved checks](IDA-Choice-checks.txt) · [Invitation ZIP](IDA-Choice.zip) · [Digest](IDA-Choice.zip.sha256)

## Can someone set a task down and still come back?

**[Try the four routes in A pause by the water](https://thantiklermcirony.github.io/bounded-observer/ida-pause.html)**. Sort parcels for a ferry. Step away, stay with the puzzle or change your plan. Every return offers the same instruction card. Vary when you hear about it and whether a question interrupts the break. This offline rehearsal saves no answers. Knowing the design in advance means you cannot test the effect of real uncertainty here.

**What can the numbers tell us?** In [two invented populations](Pause/Strata.md), half would report chosen attention with acceptable effort if asked. Half would return to the task if left quiet. How many would do both under those alternatives? Keeping one detail from before assignment narrows the possible overlap from **0–50%** to **0–20%** in the first example and **30–50%** in the second. Even an exact report leaves a separate question about experience in quiet.

[Study proposal and limits](Pause/README.md) · [Lean proof of the mismatch bound](Pause/Quiet.lean) · [Reproduce the checks](Pause/Checks.md) · [Pause ZIP](IDA-Pause.zip) · [Digest](IDA-Pause.zip.sha256)

A person might welcome a reminder but find a question about their attention distracting. We want to know whether they could give attention to what they chose, at an effort they found acceptable, and return if they wanted to. Three [interactive comparisons](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#centre-checks) show why those questions need separate measurements.

| Try the comparison | What the evidence allows | Offline visual, code and checks |
|---|---|---|
| [Who benefited?](https://thantiklermcirony.github.io/bounded-observer/ida-pairings.html) | [Two student groups](Pairings/README.md) received the same reminder. In the group told it was certain, 26 of 52 never mentioned the intention on four checks and got at least three of four targets right. In the group told the chance was 50%, 18 of 56 did both. We cannot see how each person would have responded to the other message. | [Pairings ZIP](IDA-Pairings.zip) · [Digest](IDA-Pairings.zip.sha256) |
| [Could asking change who returns?](https://thantiklermcirony.github.io/bounded-observer/ida-asking.html) | In our [exploratory comparison of a metronome experiment](Asking/README.md), 74 of 121 reported less mind-wandering when they could see when the questions would arrive. Of those 74, 40 kept less consistent time just before the questions and 34 kept more consistent time. Both conditions included questions. [Counts and block order](Asking/study.txt) | [Asking ZIP](IDA-Asking.zip) · [Digest](IDA-Asking.zip.sha256) |
| [Would a wearable earn its place?](https://thantiklermcirony.github.io/bounded-observer/ida-wear.html) | In [two invented examples](Wear/README.md) a sensor changes 120 of 400 offers. In one it reaches only 20 failures and in the other it reaches 100. If unchanged offers preserve outcomes, even perfect results on changed offers could leave the first rule five points behind going without equipment. | [Wear ZIP](IDA-Wear.zip) · [Digest](IDA-Wear.zip.sha256) |

The two outside experiments did not test IDA or measure relief during a chosen break. The [next comparison](CENTRE.md#could-the-question-itself-be-a-reminder) would check whether asking about the break changes later behaviour. To reproduce the mathematical examples from this directory run **python -B Pairings/witness.py**, **python -B Asking/check.py** and **python -B Wear/check.py**. The [Asking study](Asking/README.md) explains the optional replay using the authors' published data.

## Puzzles, practice and earlier tests

**[Which digit will the note give back?](Coordination/README.md)** You can keep one digit. If all you can do is copy, knowing which digit will return matters. If you can keep a sum, you can recover both digits either way. [Five Lean statements](Coordination/SideRecord.lean) check parts of the coding argument. How the two strategies feel remains open. [Download the puzzle and proofs](IDA-Coordination.zip) · [SHA-256](IDA-Coordination.zip.sha256)

**[Did the answer arrive too soon?](TimingReplay/README.md)** In a synthetic rehearsal, the timing of one message spoils the comparison even though every recorded answer stays the same. The audit catches it in the [event log](TimingReplay/events.csv) when the log faithfully records the disclosure. Run **python -B TimingReplay/replay.py** from this directory. [Download the rehearsal and calculator](IDA-Timing-Replay.zip) · [SHA-256](IDA-Timing-Replay.zip.sha256)

**[What can I set down?](https://thantiklermcirony.github.io/bounded-observer/ida-code.html)** Try keeping the amount of saved information fixed while changing which part you need. The [proof and protocol](ReturnCode/README.md) separate the memory requirement from the feeling of relief. [Download](IDA-Return-Code.zip) · [Digest](IDA-Return-Code.zip.sha256)

**[What would count as helping a busy mind?](WhatChanges.md)** Four studies separate mood, brain signals, workload and later independence. A decision calculation shows when even a perfectly accurate sensor adds no value to a choice between quiet and a bookmark.

**This release tests measurement and prediction.** A static visual task changes what the person is doing. The independent outcome is a later choice response. The browser works without a headset and exports local event timing. Python can pair the events with prealigned recordings. A faster response is not a measure of peace of mind. The separate [centre experiment](CENTRE.md) describes how to test relief and agency directly. No clinical benefit, mind reading, diagnosis, or stimulation has been demonstrated here.

**[What should a cue tell you?](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#next-cue)** In a study of interrupted work, 22 of 25 participants in the fatigue session rated workload lower with next-action cues than without a cue. Six of those 22 also gave a lower situation awareness rating. [Paired calculations and a mismatch with one reported test](ReturnEvidence/README.md) · [How much could a sensor add?](ReturnEvidence/ceiling.txt) · [Separate workplace evidence](ReturnEvidence/Field.md). These studies did not use IDA or test relief during a chosen break.

**[When should a message arrive?](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#match-test)** A signal can predict every answer and still choose the wrong time to interrupt. Compare timing against a shuffle that preserves the number of offers. [Study design and exact interval](Match/README.md) · [Evidence from five studies](Match/Evidence.md) · [Run the calculator](Match/check.py). The demonstration uses archived group sizes with invented answers.

**[Do you already have a way back?](https://thantiklermcirony.github.io/bounded-observer/ida-card.html)** A person with a plan may want to leave it alone. Try the temporary bookmark or choose quiet. [Two human studies](NextStep/Study/README.md) suggest why relief needs its own test. [A prediction about late reminders](NextStep/README.md) comes with a calculator for aggregate results.

**[Can I stay, too?](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#two-ways)** Two cues can help equally when someone wants to switch tasks. One can make it harder to stay when they want to. Try the invented examples, then [test both directions](TwoWays/README.md). The [offline calculator](TwoWays/check.py) keeps changed intentions, ease and harm separate.

**[Could a perfect sensor help?](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#choice-audit)** Two choices can each work half the time. Personalizing them could help nobody or as many as half the people. [See why](Choice/Ceiling.md) and [audit two proposed rules](Choice/README.md) before adding equipment. The examples are invented.

**Calibration warning.** The generic quality filter failed a [separate test on archived recordings](PLACEMENT.md). At AF7, none of 109 eyes-open runs supplied the 12 accepted windows needed to set a reference. The power calculation can work while the quality rule discards almost everything. Do not treat the defaults as calibrated for a person or a new device.

**Where the signal gets lost.** Only 23 of 109 eyes-open baselines passed on at least one of five leads. In a separate paired comparison, just 11 pairs had a common calibrated posterior lead. The simple alpha ranking got all 11 right. Even a perfect replacement cannot improve this particular score without changing the filter, reference requirement or fallback. The eye labels do not tell us whether someone feels better.

[Explore electrode choices](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#coverage) · [Coverage calculation](coverage/README.md) · [Paired test](coverage/Pairs.md) · [What to try before buying a sensor](coverage/Centre.md)

## What does it cost to put a task down?

[Explore the student data](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html#return-study) · [Reproduce the counts](Return/README.md) · [First experiment](Return/First.md) · [Repeated use](Timing/README.md) · [Equipment](Return/Equipment.md)

In a separate [study by Dupre and Ball](https://doi.org/10.3758/s13423-026-02985-6), two groups received the same cue and both got about 75% of later responses right. The group told to expect it with certainty mentioned the future task on 15.9% of earlier checks, versus 29.9% for the group told 50%. Our exploratory reanalysis asks how often both parts went well for the same person. A task can slip out of attention without being recoverable. Four intermittent reports cannot establish relief.

From this directory run **python -B Return/check.py** for aggregate counts, **python -B Return/check.py --fetch** for a hash-checked replay of two public OSF files, **python -B Return/first.py** for single-visit operating characteristics and **python -B Timing/check.py** for synthetic repeated visits. Neither design has been tested with people using IDA.

## What already works

| Check | Result |
|---|---|
| [June reference engine](original_check.txt) | Seven of 68 simulated advances occurred during rising residue. A missing slow window must remain unknown. |
| [Published EEG recordings](baseline.txt) | 107 of 109 paired baselines showed higher posterior alpha power with eyes closed. A reference check only. |
| [Prediction replay](demo.txt) | All three synthetic screens missed. Even when the target included residue, a competing representation scored better. |
| [Decision rule](CENTRE.md) | A bound on the price worth paying for a new observation under specified competing losses. |

## Run locally

Clone the repository and open **site/ida-lab.html** locally, or use the page above. No account or uploads. For offline analysis use Python 3.10+ with NumPy. From the repository root run the following in a fresh environment.

~~~sh
cd apps/ida-lab
python -m pip install numpy
python -B -m unittest discover
python -B original_check.py --demo
python -B engine.py --demo
~~~

To see the full pipeline with invented EEG, pulse and event logs, choose a **new** directory outside the checkout. These commands work with explicit paths on Windows and Unix.

~~~sh
python -B simulate.py ../../../ida-demo
python -B engine.py --pulse ../../../ida-demo/run01 --output ../../../ida-demo/one.json
python -B engine.py --pulse ../../../ida-demo/run01 ../../../ida-demo/run02 ../../../ida-demo/run03 ../../../ida-demo/run04 ../../../ida-demo/run05 ../../../ida-demo/run06 ../../../ida-demo/run07 ../../../ida-demo/run08 ../../../ida-demo/run09 ../../../ida-demo/run10 ../../../ida-demo/run11 ../../../ida-demo/run12 --output ../../../ida-demo/report.json
~~~

Open either analysis output in the lab's local inspector. Exclude **--pulse** for EEG alone. The reader never overwrites a result. All illustrated timings in the generated files are synthetic. The [reference benchmark](BASELINE.md) has a separate optional download and replay.

For the optional accelerated browser test install Python Playwright and Chromium. Run **python -B check_browser.py** with an optional path to a local Chromium executable. The test advances a simulated clock, exercises eight rounds, downloads the event log and checks that the offline pipeline can read it alongside synthetic sensor files. It cannot certify real display timing.

An [earlier analysis on 34 people](../../observatory/ida/Earlier-evidence.md) found that adding a different physiological residue measure increased mean absolute error from 185.75 to 188.16 in that task's units. It supports keeping behavior and simple history as serious comparators.

## A recorded session

Keep each session in a separate private directory outside Git. Include the full browser **events.json**, [eeg.csv](SIGNALS.md), optional **pulse.csv** and an **alignment.json** such as the schema below. The values are illustrative. The reader rejects unchecked alignment.

~~~json
{
  "session": 1, "channel": "EEG_TP9", "fs": 256, "units": "uV",
  "rate": 1.0, "offset_s": 0.0, "sync_error_s": 0.0, "checked": false
}
~~~

Map browser seconds to recorder seconds by adding **offset_s** after any rate correction. Establish the offset independently with shared time markers before and after the run. Check drift and residual error against independent markers. Use **checked** only after verifying this mapping, with a documented maximum error in seconds. Shared files or two unrelated wall clocks cannot establish synchrony. The device test needs verified units, latency and quality. The automatic browser-to-headset connection and calibration have not been built. The reader accepts one recording layout at a time. See the [earlier IDA Live acquisition software](../ida-live/README.md) and [historical scoring audit](../../observatory/ida/Instrument-audit.md).

Run the same reader on one folder for a data check or on twelve ordered sessions from one person for the fixed exploratory screen. One run cannot evaluate the hypothesis. Keep calibration files, timestamps, physiological traces, responses and output private. Human research requires appropriate review, consent and a data plan. There is no actuator in this lab.

## Development order

1. Reproduce the [signal](test_signals.py), [engine](test_engine.py) and reference checks when changing the reader. Keep [previous failures](../../observatory/ida/Earlier-evidence.md) visible.
2. Verify a synchronized physical acquisition against known timing markers and independently assessed artifacts. Determine how often the reader must abstain.
3. Freeze the [prediction test](PROTOCOL.md) and obtain independent later outcomes. Compare the declared EEG and pulse subsets without selecting the winner afterwards.
4. Test a voluntary cue against quiet in a separate study, then compare a locked adaptive rule with the person's own choice and matched replay. Evaluate carry-over without assistance.

This is a continuing branch. Earlier software, the synthetic headband and the [StateAtlas workbench](https://github.com/thantiklermcirony/ida-stateatlas) remain distinct projects.
