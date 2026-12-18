# How the sound-or-quiet hypothesis could fail

[IDA programme](README.md) · [Everyday prompting](headband.md) · [Clinical proposal](clinical.md) · [Sound or quiet](https://thantiklermcirony.github.io/bounded-observer/ida-return.html)

**Scope.** This companion model asks which option to offer after someone wants a pause. The separate reminder study asks whether to interrupt in the first place. Neither model is a clinical algorithm.

**Design for independent review · No participants, devices or stimulation were used.** This is a candidate analysis plan. It has not been registered or approved. Candidate times, margins and task definitions below are engineering examples that need independent acceptability and reliability work before a real study. They are unrelated to any treatment recommendation.

## One choice, one occasion

Start with adults who already want a short pause after ordinary seated mental work and find both alternatives acceptable. No distress induction. Exclude safety-critical contexts. Never override a refusal. Record eligibility and willingness before assignment. The question is the effect of **offering** the option. A person's refusal remains in the assigned group.

- **A = 0** offers a quiet pause. **A = 1** offers a previously selected, acceptable audio excerpt during a pause of the same duration. Match time, prompts, access to controls, equipment and attention. Include voluntary withdrawal and discomfort reporting. Participants hear the difference. They cannot be blind to content. Mask the scoring analyst and, where feasible, whether a sensor informed an identical-looking suggestion.
- **Clock.** For a concrete draft, use readings five minutes before the decision and at the decision, followed by equal two-minute pauses, then three minutes without sound or feedback. The next tension reading is five minutes after the decision. The model's equal intervals require a comparable quiet lead-in. If work continues across the lead-in, treat the decay restriction as untested on that occasion. Do not use any post-choice data to predict the choice.
- **Relief.** Primary outcome is the subsequent private 0–100 tension rating, lower better. Use the same wording and anchors, with current tension included in both models. Do not equate a score change with health. Check floor effects, ceiling effects and an ordinal sensitivity analysis. Treat the zero baseline in the demonstration as a toy simplification.
- **Readiness.** Immediately after the rating use a separate brief vigilance task. Freeze a scoring manual, response device, familiarisation, false-start penalties, lapse handling and timing tests in development. A candidate is participant mean reciprocal reaction time over fixed opportunities, with invalid or missed opportunities scored zero and higher better. Report omissions, false starts and accuracy separately. Establish reliability and ceiling effects for this setting. [PVT-B precedent](https://pubmed.ncbi.nlm.nih.gov/22025811/) comes from sleep loss.
- **Later function.** Repeat one no-aid check on the following day for persistence, with a comparable time of day and practice control. Do not infer long-term recovery from a short-term rating.

## The records must compete fairly

| Record available before assignment | Question |
|---|---|
| Person's own choice, confidence, expectancy and preference for the chosen content | Can IDA improve on asking? |
| B · Strong phone model with the above, latest tension and readiness, prior task performance, earlier ratings and their order, prior offers, sleep, time of day, workload and elapsed recovery time | Can a cheap history capture the improvement? |
| B plus optional pulse, respiration and movement history, including quality and missingness | Do non-EEG measures suffice? |
| B plus current EEG summary, then the same model with ordered EEG trajectories | Is there a contribution from time order beyond the latest sample and a clock? |
| All candidates with and without EEG, identical observation windows and model budgets | Is there a unique headband contribution? |
| Band only, then band with the wearer's own report restored | Which distinctions does the person supply? |

Report basic history versus snapshot separately from incremental sensor value. Include simple linear trends, lagged predictors, smoothing-only baselines, a one-rate model and a flexible regularised history model. Fix all transforms, imputation rules and tuning on development people only. Calibrate a personal reference only from information available prior to that occasion. Separate previously unseen people from later sessions of known people. Within a known person compare to their own historical default, with estimates valid for future occasions of that person only.

**Instrumentation before interpretation.** Pair the actual recorder with appropriate references as described in [the device review](evidence.md). Measure contact loss, saturation, timestamp jitter, packet gaps, jaw or eye artefacts, breathing and motion. Time since a gap is a feature, never proof of a sustained return. Fit clock-only, blink-only, motion-only and missingness-only alternatives. Repeat with identical availability and the same folds. Stress-test order by shuffling earlier observations within predeclared blocks that preserve the snapshot and feature distributions. This is a sensitivity check, not automatically a valid randomisation test. Check phase-shifted and wrong-session trajectories. Do not feed any signal affected by the chosen content back into the same decision.

## Phases and decisions

**0 · Measurement.** Reject an unreliable endpoint or recording setup before interpreting biology. Preserve the original IDA Live gate. Its separate comparison of maps can change because temporal aggregation and eligible rows differ. Specify a future version with the same pre-prompt time axis, per-tick transform, aggregation, training rows and scored probes for every map. Compare mean radius and radius of mean in separate matched pairs. Recheck sample minima after exclusions. Report assignment-level performance with the basic fallback for missing readings in addition to complete cases. The [counterexamples](../../observatory/ida/Instrument-audit.md) are executable.

**1 · Discovery.** In a reviewed study, randomise the offers with known probability one half after eligibility and pre-choice records. One choice per episode. Develop models on training people, select the comparator on validation people and lock all code, parameters, windows, time units, analysis contrasts and exception rules before opening the independent test sample. Randomisation of content does not randomise wearing a device. Use identical recording conditions here to isolate information.

For the specific mechanism estimate the rates from development quiet episodes only, enforce the order f < s, and compare against one-rate and unconstrained predictors. Record the joint uncertainty in the rates. For independent equal-variance reading errors σ², the derived slow estimate has error variance s²(1 + f²)σ²/(s−f)² even with known rates. Add the covariance term −2f Cov(error_now,error_prior) inside the scaled numerator for correlated errors. If rates are indistinguishable, the component interpretation is unidentified. Retain a direct action comparison. Never fit a new pair of rates to just two values.

**2 · Confirm the interaction.** Compare quiet minus sound tension within two predeclared groups of high and low predicted persistence. Set the cut using development data and an adequate supported range around the predicted crossing. Adjust or standardise over overlapping baseline tension, preference and context. For a simple test use conditional means of randomised offers in strata with simultaneous confidence bounds. Require a positive effect in the slow group, negative in the fast group and the predicted difference between them. A significant interaction without a change in preferred action fails the switch claim. A crossing in an extrapolated region is uninformative. Test the quantitative quiet-forecast restriction in [the model](return.md) independently. If it fails, report that failure even if another rule works.

**3 · Compare frozen rules.** One independent confirmation episode per new person gives the simplest interpretation. Predefine each contender including quiet, audio, preference, the best phone-only model, cheaper non-EEG input, the full rule and a rule with matched offer prevalence but irrelevant timing. The last can be a fixed random mixture with prevalence determined on development data. With equal randomisation and utility Y = 100 − later tension, for deterministic frozen rules r and b the paired contribution is

    D = 2 Y × [ 1{A = r(record)} − 1{A = b(record)} ]

Its mean is the expected difference in outcomes under the two rules. Subtract the same constant from Y in both terms if prespecified to improve precision. This follows by conditioning on pre-choice information and averaging over the random offer. For unequal assignment divide each matching term by its logged positive probability. For a stochastic comparator use the probability that the rule outputs A instead of an indicator. Estimate the same contrast for readiness. Prespecified regression augmentation can improve efficiency. Avoid optimising policies on the evaluation set. For repeated sessions use person-level aggregation, longitudinal validation and participant-cluster inference. A one-step estimator does not establish a sustained policy when carryover changes future states.

**4 · Confirm actual use.** Independently randomise a frozen full package versus the best basic package with equivalent instructions, access, outcome collection and controls. A masked use-versus-ignore comparison with the hardware worn in both groups isolates signal use. A separate no-band comparison tests practical net benefit including expectancy and wear burden. Record acceptance, comfort, prompts, costs and dropouts in both. Do not subtract the same burden twice. Include a time-matched replay rule to check whether current timing matters and a no-prompt reference if the usefulness of prompting itself is claimed. For repeated use randomise whole policies, with follow-up. Compare more elaborate modalities only in independent extensions.

**5 · Test whether awareness transfers.** Separately randomise personalised forecast feedback against equal practice, identical contact time, the same ordinary outcome feedback and no personalised history. After withdrawal, ask for the probability of reaching a predeclared performance target on unfamiliar comparable tasks. Score the user's forecasts with Brier loss (p − event)². Report calibration, resolution, task success, a base-rate predictor, confidence and unaided choices. Test at a fixed delayed follow-up, for example one week. Require reduced loss without worse performance and evidence of improved unassisted choices before claiming improved navigation. A low score from an easier, near-certain outcome does not show awareness. This does not measure consciousness.

## What constitutes loss?

A proposed engineering screen uses a **two-point** minimum gain on the 100-point tension scale beyond any independently fixed burden allowance, with an attention loss margin of **3%** of reference mean reciprocal speed. These are deliberately contestable examples. They have no validated clinical meaning. Establish acceptable differences with independent pilot estimates and user input, then lock them prospectively. With the illustrated numbers the initial +1.7 net would miss a two-point target. The simulation is not evidence on either side.

Use simultaneous intervals with familywise error controlled at 5% across the predeclared confirmatory contrasts, for example Bonferroni-adjusted intervals. Require the lower bound to exceed the gain target versus each required comparator and the lower attention ratio bound to exceed 0.97. If the upper bound on any required gain is at or below the target, reject that version. If it is too imprecise, report unresolved. Apply an analogous guardrail to attention, and report any safety signal separately regardless of efficacy. Do not relax the threshold after looking. Use development-only simulation of the full procedure to set sample size for target precision and power, including disagreement rates, outcome variance, measurement error, clustering, multiplicity, attrition and expected group overlap. No fixed count of probes guarantees power.

Preserve the assigned analysis. For missing outcomes show arm-specific counts, reasons, declared imputation and worst-case 0–100 bounds. For paired D, substitute the missing endpoint that minimises or maximises the signed contribution. When the two policies agree D is zero. Include low-quality sensor occasions with an explicitly defined fallback to the user's basic choice. If conclusions rely on unverifiable assumptions, withhold the strong claim. Get consent and independent review before collecting any data. Keep raw biosignals and identity off public repositories.

## Interpretation matrix

| Finding | Decision |
|---|---|
| A history forecasts later tension but the same option wins | Keep the forecast only if people find it useful. Drop adaptation for this choice. |
| A crossover exists but the phone already finds it | Keep the phone. Drop the band. |
| A crossover exists without the quiet-forecast restriction | Reject the fixed two-rate mechanism. Replicate the decision result separately. |
| A band improves the score while attention worsens | The joint recovery claim fails if the guardrail is breached. |
| The active and replay policies perform equally well within the stated margin | Real-time adaptation lacks the required value. |
| Better assisted choices disappear during withdrawal | Describe assistance only. The learning claim remains unsupported. |
| No candidate meets the target with adequate precision | Retire this version, retain the negative record and state the exact population and alternatives tested. |
