[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Return/Equipment.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# What would a bounded observer need in order to find centre?

**IDA · Design recommendation · A hypothesis about ordinary unfinished tasks**

[Evidence from the archive](README.md) · [First test](First.md) · [Repeated test](../Timing/README.md) · [Existing visual and EEG lab](https://github.com/thantiklermcirony/bounded-observer/tree/fdbecdccfb5ade42b9b8d14a695d1d00c2c4fcd5/apps/ida-lab)

**Ask what the person wants to do next.** Staying absorbed, turning away, resting and returning are different goals. We propose a practical meaning for centre. The person can turn attention where they want, with effort they find acceptable, while retaining the things they still need. That value judgement comes from people. No equation selects it for them.

If a device sees identical histories in two situations, it must use the same distribution of actions in both. If one situation needs quiet and the other needs a cue, no such decision can be optimal in both when each has a strict opposite preference. A perfect willingness check could resolve this particular ambiguity. Extra EEG electrodes cannot do it if the histories remain identical. And even perfect knowledge of the preference would leave a second question. Does the proposed cue actually help? The [decision bound](https://github.com/thantiklermcirony/bounded-observer/blob/fdbecdccfb5ade42b9b8d14a695d1d00c2c4fcd5/apps/ida-lab/CENTRE.md) prices additional information under specified assumptions.

### A first prototype

* Let the person choose to continue undisturbed, take a quiet break or save the next step. Always support stopping. A pencil and card can be enough. To test a digital version use a private local note, a clock and a simple visible confirmation of what can actually be retrieved. Give the person control over whether, when and how to receive a cue. Do not promise delivery on an unreliable channel.
* Let them check the return path, mark it complete and dismiss it. Where retrieval matters, keep an independent fallback they control. A silent failure simply moves the burden elsewhere. A failed guarantee is a separate engineering incident.
* Ask about freedom of choice, effort, unwanted interruption and worsening. Measure these **before** returning. Then check actual recovery, unwanted duplicates and whether the person retains choice on a later unaided occasion. Compare against time in quiet and planning without a cue. A quiet graph earns no credit by itself.
* This hypothesis concerns the cost of keeping an intention available. Grief, trauma, pain and distress may have very different causes. IDA has no validated treatment or history-rewriting mechanism. People may prefer company, quiet or professional care. No cue is obligatory.

### What extra technology would have to earn

| Candidate | Question | Evidence or limit |
|---|---|---|
| Static text, an image, optional ordinary audio | At the same content, frequency and timing, which format is acceptable and useful? | Compare with quiet, including disruption. Preference matters. No particular frequency or image follows from the framework. |
| Bone conduction | Would another route for delivering sound improve access? | Vibration can transmit sound to the cochlea. [FDA device example](https://www.accessdata.fda.gov/cdrh_docs/pdf8/k082108.pdf). No special IDA mechanism is established. |
| EEG | Does a verified signal change the choice of a useful prompt? | Check synchronization, electrode contact, eye activity and movement. In a [randomized study of 48 people](https://pubmed.ncbi.nlm.nih.gov/34531416/), alpha increased selectively under real neurofeedback. Reported relaxation, control and anxiety did not significantly separate from replay. |
| Cardiac timing | Do verified beats add useful information beyond preference and recent behavior? | Record quality flags, movement, posture and respiration where relevant. Mean heart rate loses beat intervals. [Measurement guidance](https://pubmed.ncbi.nlm.nih.gov/42495990/). A change in variability has no unique interpretation as centre. |
| Infrared | Is this an optical sensor or intentional exposure? | Sensing pulse and stimulating tissue are separate questions. One [sham-controlled depression trial](https://pubmed.ncbi.nlm.nih.gov/35950904/) found no significant advantage under its conditions. It did not test this goal. |
| TMS | Is there a clinical indication requiring professional assessment? | [NIMH guidance](https://www.nimh.nih.gov/health/topics/brain-stimulation-therapies/brain-stimulation-therapies) places brain stimulation under trained clinical care. IDA does not select or deliver a brain stimulation intervention. |

For a later sensor study, compare a frozen choice rule based on preference, task and past outcomes with one that also uses a sensor. Count failures to obtain readings and use the same fallback. Match prompt frequency and wear burden to isolate information, then compare the whole device with no device to count the burden itself. Use future outcomes from an appropriate randomized comparison with consent. If readings predict a person is busy but do not improve the choices available to them, remove that sensor. If there is no benefit to the cue itself, investigate the premise before adding hardware.
