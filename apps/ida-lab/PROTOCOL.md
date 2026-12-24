# IDA-READ · A test that can lose

[Run the lab](README.md) · [Reader](engine.py) · [Corrections](ORIGINAL.md) · [Controls](EVIDENCE.md) · [Question about relief](CENTRE.md)

**[H]** In one person, with a fixed apparatus and task, adding a recent record of displacement beyond tolerance will improve prediction of a later choice response by a useful amount on unseen sessions. This is an engineering screen proposed before any human IDA result. It is neither a power calculation nor a registered clinical trial. Decide on the sensor set and freeze the code before collecting outcomes. The protocol does not test a universal law of the mind.

## Assignment and independent outcome

Use 12 separate completed sessions, one person, fixed channel, reference, sample rate, display, posture and response device. Maintain chronological order. Record any aborted attempts and all exclusions, without replacing an unfavorable complete run. The reader rejects incomplete sessions. If a scheduled session is missing the declared 12-session screen remains incomplete. The small preview is ineligible.

Begin with a 60-second eyes-open reference. In each of eight rounds collect a 1–5 readiness rating. Display 30 static line segments. Identify the half containing the odd line. Easy and hard versions vary its angular separation. Keep the array in place for eight seconds even after a response. Display a centre mark for 20.25 seconds. Present a new left or right arrow for two seconds. The directions of the odd line's location, later arrow and difficulty form a randomly shuffled complete binary factorial within each session. Angle sign and grid location are randomized too. Anticipation near the end and residual differences in visual attention remain possible. Do not feed the arrow direction or the answer into the predictors.

Response cost $Y$ is seconds to a correct arrow choice. Wrong and absent responses cost two seconds. Record both separately in the raw events. Browser timestamps are monotonic callback times. A callback is not a measured photon onset. Measure timing independently before interpreting physiological lags. Preserve visibility or focus interruptions, the rendering schedule, onset callbacks, response device, actual timing error, sensor quality, exclusions and the full event file. A hidden tab or focus loss ends the task. Events after a stop cannot rescue an invalid run.

## The fixed representation

Use one declared channel's natural log 8–12 Hz alpha power. If specified in advance, add synchronized mean pulse BPM as a second feature. Use [nonoverlapping four-second windows](SIGNALS.md). Fix each feature's reference to its median over valid baseline windows and scale to 1.4826 times its median absolute deviation. Require 12 of 15 baseline windows and all seven scored windows usable, with scale above $10^{-8}$ in the chosen units. A single failed required reading removes that trial from **every** paired model. Check sensor clocks against the browser, correct drift upstream and reject if alignment remains uncertain by more than 50 ms. The last scored window ends at least 250 ms before the arrow. No subsequent samples, including later baseline adjustments, enter that trial.

For feature vector $z_i$ standardized against this fixed reference, $k$ channels and four-second steps define
$$
 d_i=\sqrt{\sum_j z_{ij}^2/k},\qquad a=e^{-4/20},\qquad r_i=a r_{i-1}+(1-a)\max(0,d_i-1).
$$
Index from 1. Begin every trial at $r_0=0$. Use two search windows and five recovery windows. This is the exact discrete solution for a piecewise constant excess in a normalized first-order leaky filter. It measures a chosen 28-second history. Resetting it omits any earlier load. The distance, decay time and threshold are engineering choices. No thermodynamic unit or neurological meaning follows. The slider in the illustration never changes the protocol.

## Competitors, leakage and decision

Fit ridge regressions with unpenalized intercept and penalty 10 on the sum of squared errors. Standardize columns on the eligible training rows only, replacing spread below $10^{-8}$ by one. Clip predictions to [0,2] seconds. Train on sessions 1–6. Freeze and evaluate once on sessions 7–12. Require at least 39 usable trials in each half and four in each session, otherwise report insufficient coverage. No hyperparameter search on the final six sessions.

| Model | Input before the arrow |
|---|---|
| context | Trial index, difficulty, self-rated readiness, prior visual search correctness and latency with eight seconds for omission |
| present | Context, last standardized features and last distance |
| history | Present plus all earlier signed standardized features |
| ordinary | History plus challenge endpoint distance, mean, maximum and spread of the five return distances and backward slopes over 4 and 20 seconds |
| ida | Ordinary plus $r_7$ and $r_7-r_2$ |
| shape | History plus all earlier distances and every thresholded excess |

On the common eligible rows compare absolute errors. Also keep all 48 later trials with a shared fallback on missing rows, using context alone trained on all 48 early trials. Compare against that unrestricted context fit on all later cases too. Report per-session differences, data loss, paired and all-trial means. Count the screen as met only if IDA reduces all-trial mean absolute error by at least 20 ms against **each** competitor and the unrestricted context fit, and beats each paired competitor in at least five of the six later sessions. The 20 ms is a proposed practical margin. No claim of statistical significance follows. Missingness can conceal an effect. Never discard a poor prediction after learning its outcome.

**What a loss means.** If the shape or ordinary model matches IDA, stop claiming that this summary is better for this task. If the context model matches the sensor models, a headset has not earned its place in this comparison. Check hardware timing and calibration separately. A failure does not authorize changing the outcome midway. A different task needs a different, prospective test.

**What a win means.** For a deterministic summary $r=g(Z)$ every decision based on $r$ can be reproduced from $Z$ by composition. For squared prediction error the ideal gain in retaining $Z$ over $r$ is the expectation of the squared difference between the two conditional means. This follows by expanding the square conditional on $Z$. For absolute error the inclusion of decision classes still applies. A finite learner may prefer the summary because it has fewer parameters or a useful inductive bias. A win over this list cannot establish new information beyond the same complete trace.

## Preserved stress test

In [the frozen demo](demo.txt), simulated targets depend on context alone, the endpoint, or the leaky load plus context and noise. All three miss the screen. In the last, the raw shape benchmark scores **55.24 ms** versus **83.88 ms** for IDA. This is a finite regression comparison under the stated seed. IDA's two load columns are linear combinations of the shape model's thresholded trace. The models also retain different distance summaries and the ridge penalty depends on representation. A failure even in this constructed example is a reason to demand a strong comparator. It supplies no estimate of a human effect.

A separate timing or geometry claim needs the same data, aggregation, folds, exclusions and outcome on both sides. Earlier [aggregation failures](../../observatory/ida/Instrument-audit.md) remain in the record. The present screen makes no claim of hyperbolic superiority.
