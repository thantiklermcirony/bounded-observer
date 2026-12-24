# What can IDA demonstrate?

**First test the measurement.** Can a signal recorded before feedback reliably distinguish two prespecified static displays or tasks in a later session? A second experiment asks whether making feedback depend on that signal changes subsequent performance. Success on the first question leaves the second open.

These are proposed checks. No human result, clinical benefit, emotion reading or theory of consciousness is claimed here.

## Checks possible without recruiting anyone

| Test | What would count as success |
| --- | --- |
| Replay known inputs | Recover a synthetic 10 Hz component in the declared EEG band and a regular 1,000 ms beat interval as 60 beats/minute. Compare with an independent calculation. Changing future samples must leave earlier decisions unchanged. |
| Inject faults | Test gaps, duplicate timestamps, stale values, clipping, flat signals and a missing channel. Suppress any score that requires a failed input. Log each reason. Never display the last valid value as current. |
| Check timing | Log stimulus ID, scheduled onset, render callback, sensor clock, receipt time and displayed feedback. Measure clock drift and delay. Verify actual screen onset with a photodiode before making precise event timing claims. [Bridges et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7512138/) |
| Test a known EEG contrast | PhysioNet provides paired eyes-open and eyes-closed baselines. Compare posterior alpha power within each recording pair. Report individual differences and uncertainty. This checks a familiar signal contrast. It cannot establish an effect of IDA imagery. [Dataset](https://archive.physionet.org/physiobank/database/eegmmidb/) · [Barry et al.](https://pubmed.ncbi.nlm.nih.gov/17911042/) |

## What could imitate a result?

**Visual input and movement.** Randomize and balance trial order. Match eyes-open baselines, brightness, contrast, viewing duration and motor demands. Keep feedback outside the scored window. Record electrode positions, reference, units, filters and sampling rate. Inspect contact, line noise, blinks, gaze shifts and muscle activity. Compare artifact rates across conditions. Without independent eye or muscle channels, residual contamination remains plausible. [Luminance and alpha](https://pubmed.ncbi.nlm.nih.gov/29205618/) · [Eye tracking and EEG](https://pubmed.ncbi.nlm.nih.gov/23087632/) · [Muscle contamination above 20 Hz](https://pubmed.ncbi.nlm.nih.gov/17574912/)

**Pulse and breathing.** Identify whether a value comes from electrocardiography, an optical pulse sensor or a device estimate. Record device smoothing, lag, motion, posture and respiration where available. Test missed and duplicate beats against a reference. An averaged BPM stream cannot recover beat-to-beat variability. Short trials need a justified cardiac window and treatment of beats crossing its edges. [Bent et al.](https://www.nature.com/articles/s41746-020-0226-6) · [Society for Psychophysiological Research guidance](https://onlinelibrary.wiley.com/doi/full/10.1111/psyp.14604)

## What would change the conclusion?

1. Freeze one primary outcome, timing window, quality rules and minimum meaningful effect before evaluation. Report every scheduled trial, usable fraction by condition, exclusions, effect size and uncertainty. A result driven by differential rejection remains unresolved.
2. Fit thresholds using training data alone. Hold out whole sessions, unseen images or entire people according to the claim. Keep overlapping windows together. Compare against trial order, motion and quality alone. Repeat with labels shuffled within the original randomization scheme. [Image-order confounding](https://arxiv.org/abs/2004.06046) · [EEG data leakage](https://pubmed.ncbi.nlm.nih.gov/38765672/)
3. For a feedback claim, compare randomized live feedback with matched, noncontingent replay. Keep appearance, timing and instructions comparable. Test later performance without feedback and compare conditions directly. Record expectations and blinding success. [CRED-nf consensus checklist](https://academic.oup.com/brain/article/143/6/1674/5807912)

## Safety and privacy

Keep displays static with no deliberate flashing or rapid contrast reversals. Provide an immediate stop control. Before human research, obtain applicable ethics review, voluntary informed consent and a data handling plan. Keep identifiable recordings out of public releases. This note covers bench validation and study design only. [W3C visual safety guidance](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold) · [Australian research ethics guidance](https://www.nhmrc.gov.au/research-policy/ethics/national-statement-ethical-conduct-human-research)
