# Would a headband know when to leave you alone?

[Try Sam’s day](https://thantiklermcirony.github.io/bounded-observer/ida.html#try) · [IDA programme](README.md) · [Decision mathematics](decision.md) · [Virtual study](../../observatory/ida/README.md)

Sam has read the paragraph six times. Yesterday that meant going round in circles. Today, on the sixth pass, an argument is coming together. A well-meant interruption could cost Sam the thread.

In the demonstration the band gives **exactly the same weak clue** both times. Sam’s own account changes the decision.

**[H] Can the band improve on Sam and a phone enough to justify wearing it?** The demonstration invents its signals and collects no readings. The proposed recording band would have no stimulation controls. [Sound or quiet](return.md) is a separate question once someone wants a pause.

## A day wearing it

**Before work.** Sam chooses a reading period, decides whether check-ins are welcome and sets a limit. The phone offers a quick way to say “stuck”, “making progress” or “leave me alone”. All are optional. Asking before every decision would itself interrupt the work. Start with information Sam has already volunteered and let it expire.

**During work.** The phone might ask “Still finding new ideas, or going over the same ground?” Sam can keep going, save a private note, take a quiet pause or mute reminders. Ignoring it ends the exchange. A tap on “Why now?” might reveal “You said you were stuck. The band lost contact, so I used your phone settings alone.” Never claim to have detected a thought.

**On the train home.** Sam wants to know whether the interruptions helped. The review shows how many arrived, which Sam marked unwelcome, and what Sam reported later. It leaves gaps visible. “You paused and later felt better” describes one day. Whether the pause caused the change needs a comparison.

[A review of daily-life reports](https://pubmed.ncbi.nlm.nih.gov/35716875/) found associations between repetitive negative thinking and negative feelings. Those associations cannot tell us which paragraph Sam should put down. [A review of short breaks](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0272460) found small average benefits for fatigue and vigour, with no clear overall performance gain. Even an ignored notification [can disrupt attention](https://pubmed.ncbi.nlm.nih.gov/26121498/), so count the cost of every offer.

## Build the off switch first

Separate permission to **record**, **offer reminders** and **share research data**. Start with all three off. Show sensing status on the band and phone. Provide a physical recording stop that works without the phone and a single control to stop everything. An ordinary timer and manual pause remain available without a band or account.

| What happens | Required behaviour |
| --- | --- |
| Sam mutes reminders | Cancel pending offers and check permission again immediately before display. Show whether recording continues. |
| Contact slips or packets arrive late | Discard the suspect interval. The phone may act on its own only if Sam allowed that fallback. A gap supplies no evidence about Sam. |
| Sam removes the band or the connection fails | The band stops itself on removal or loss of its permission signal. Clear transient samples and pending decisions. Reconnection requires a fresh start. |
| Permission expires, is withdrawn or cannot be verified | Stop the affected operations. Cancel queued transfers and block retries. If permission is ambiguous, stay off. |

Test the worst timing. Cut the link just as Sam presses stop. Restart the phone with yesterday’s reminder still queued. Change the clock. A stale message or an unauthorised recording blocks release. The band needs a local permission expiry so a lost connection cannot leave it recording indefinitely. Show when a remote stop remains unconfirmed.

Process short windows locally. Discard raw samples by default. Keep the minimum permitted record of timing, quality, rule version, offers and outcomes, encrypted with a defined deletion date. Keep private notes out of it. No microphone, screen contents, employer dashboard or advertising feed. Make export and deletion inspectable. Explain any limits on withdrawing already shared results before consent. Include backup, crash-log and lock-screen leaks in testing. [UNESCO’s neurotechnology recommendation](https://www.unesco.org/en/legal-affairs/recommendation-ethics-neurotechnology) provides an ethical starting point.

## What would the band measure?

Start with an adjustable, washable band, removable electronics and replaceable contacts. Test comfort, heat, pressure, fit with glasses and hearing aids, hair differences and access to the stop control. Count abandoned sessions and refitting time. If the people who find it uncomfortable disappear from the analysis, the design can look successful by losing its hardest cases.

Candidate inputs are scalp electrical activity (EEG), movement and contact quality. An optical pulse channel is a separate candidate. A [69-article review of low-cost EEG and stress measurement](https://pubmed.ncbi.nlm.nih.gov/40056845/) found limited independent validation and inconsistent sensor placement and processing. The [sensor evidence](evidence.md) explains why each channel needs its own test.

1. **Check the clock.** Track sample time, sequence gaps, clock drift and arrival time. Exclude every reading that arrived after the decision. Never fill a gap from the future.
2. **Challenge the signal.** Compare the actual unit against synchronised reference recordings across ordinary movement, blinks, jaw tension and refitting. Test whether movement and contact flags alone explain any apparent gain.
3. **Check what changed.** Freeze processing before evaluation. Test later sessions and new wearers separately. A weak but valid clue differs from an invalid recording. Count silent periods and report usable coverage across wearers.

## The comparison that could retire the band

The demonstration treats the band as an independent second clue. Both instruments might simply pick up the same fidget. In the [simulated copy case](../../observatory/ida/README.md#six-possible-worlds), the band repeats information the phone already has and still costs something to wear. In real life we never see both outcomes for the same moment.

Simulate failures first. Before any human study, obtain independent ethics approval and informed consent. Agree on safety monitoring, minimum benefit, burden limits and stopping rules with wearers. In an approved pilot, [randomising eligible moments](https://pmc.ncbi.nlm.nih.gov/articles/PMC4732571/) to one optional offer or silence could estimate the immediate effect of offering. Wearers always choose what to do.

For a longer study freeze the rules and randomly assign people to three strategies. Compare **self-led choice**, **phone alone** and **phone plus band**. Give both phone rules the same preferences, clock, progress history, reminder limits and wording. Match assessment schedules across groups. Two additional controls answer different questions.

- **Does the signal help?** Keep the band on in both groups and hide its signal from one rule. This holds the burden of wearing it constant.
- **Does the timing help?** Replay a schedule matched in frequency but unrelated to the current signal. Always honour the wearer’s current limits.

For a reading study, score comprehension on unseen questions at the end of the agreed period. Separately ask whether the person made the progress they wanted. Record unwanted interruptions, fatigue, discomfort, loss of autonomy and time spent managing the device. Count every assigned period, including refusals and signal failures. Agree how to value costs before scoring and show results under other plausible weights. Report missing outcomes and how far they could reverse the conclusion.

Keep the band only if the lower confidence bounds for net benefit clear the agreed margin over both simpler options and harms stay within limits. Account for repeated tasks per person and multiple comparisons. If silence wins, respect it. Better unaided decisions after reminders end require a [later test without the device](transfer.md). [Clinical recovery](clinical.md) needs a different study.
