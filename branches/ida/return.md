# IDA · The return and the choice

[IDA programme](README.md) · [Everyday prompting](headband.md) · [Clinical proposal](clinical.md) · [Sound or quiet](https://thantiklermcirony.github.io/bounded-observer/ida-return.html)

**Scope.** This companion model asks which option to offer after someone wants a pause. The separate reminder study asks whether to interrupt in the first place. Neither model is a clinical algorithm.

**Research proposal · 18 December 2026 · The Bounded Observer, biology branch**

Can the course of a short recovery tell someone when an absorbing sound will help and when quiet is more useful? If a device can learn that distinction, can the person eventually learn it too?

**[H] The specific bet.** At comparable present tension, readiness and preference, the benefit of a short offer of familiar, self-selected sound over an equal quiet pause will increase with the amount of slow recovery still outstanding. The contrast will cross zero within the supported range. Some occasions will favour each choice. A frozen rule based on pre-choice information will improve later tension over a strong simple rule without impairing subsequent attention. This is a candidate for testing in consenting adults after ordinary mental work. Neither sign, a biomarker, a location in the brain nor a therapeutic effect follows from boundedness.

**[H] The additional device claim.** A clean record of recent physiology will improve the choice beyond what the person and phone already know by enough to justify the burden. The first claim can be true while this claim fails.

**[H] The awareness claim.** Seeing honest comparisons between a forecast and a later outcome will eventually improve unaided forecasts and decisions. Success during feedback alone does not establish this claim.

## 1 · What the framework contributes

The [state criterion](https://github.com/thantiklermcirony/bounded-observer/blob/1c350795c422bc8b0420c412655bf721eb0c04a5/docs/2-state.md#L12-L24) distinguishes records by their consequences under admissible actions. Here there are **two observers**. A wearer has access to comfort, thoughts, personal goals and past experience. A device has access to an incomplete, noisy time series. Each has distinctions the other can miss.

For a future score Y and an action a, histories h and h′ are predictively equivalent if their conditional distributions of Y(a) coincide for every allowed a. For one decision with a fixed objective we need less. A summary is sufficient for that choice if its histories admit a common optimal action almost surely. Two people can have different futures yet prefer the same option. Identical scores in quiet can hide opposite responses to sound. One test can refute a proposed summary for a declared future. Success cannot establish a complete state of the mind.

This distinction also changes the next experiment. The [older plan](https://github.com/thantiklermcirony/bounded-observer/blob/1c350795c422bc8b0420c412655bf721eb0c04a5/apps/ida-live/docs/IDA_EVOLUTION.md) makes success in predicting one common future a prerequisite to trying adaptation. Retain that requirement for a model which specifically predicts such a relationship. It is too strong for the general decision question. We can estimate both action-specific responses in a single randomised study.

## 2 · A biological hypothesis simple enough to lose

Consider subjective tension remaining above an explicitly chosen reference during an ordinary return from demand. One component might settle promptly as external demand disappears. A second could persist through continued mental engagement. An absorbing sound might interrupt the latter while consuming limited attention. These are possible functional roles. The labels do not identify neural populations, neurotransmitters or tissue processes. Both portions might be a modelling convenience.

**Additional assumptions** · On a fixed time grid, under quiet and for the short range being tested, assume two nonnegative components with distinct constant retention factors 0 < f < s < 1. Use the same reference and interval. Ignore new shocks and assume the measurement scale admits addition over this range. Let x be the current true excess and p the preceding true excess. Write F and S for the fast and slow portions now.

    x = F + S                         p = F/f + S/s
    S = s(x − f p)/(s − f)           F = f(s p − x)/(s − f)
    x₀(next) = fF + sS = (f + s)x − fs p

The last equation follows by substitution. Two observed values do not identify both rates. Equal rates make the decomposition singular. If x falls outside [f p, s p] in a noiseless example, this nonnegative model is false for that example. On noisy records, fit and freeze the observation model in separate development data and assess excess violations relative to predicted measurement error. Do not silently project every invalid history back into the model.

**Added causal assumption** · Let c denote the net demand of the sound and γ the fraction of current slow burden it removes relative to quiet by the next readout. Put 0 ≤ γ ≤ s and c ≥ 0. Use outcomes in the same units, away from floor and ceiling.

    x₁(next) = x₀(next) + c − γS
    τ = x₀(next) − x₁(next) = γS − c

A positive τ favours the sound. If γ > 0, the optimal action switches at S = c/γ. A switch exists in a population only if enough actual histories fall on both sides. If γ = 0, quiet weakly wins. If c = 0, sound weakly wins. The model could therefore correctly predict future tension while providing no useful personalised choice.

**A sharper prediction.** Holding the present fixed, the slope of τ against p is −γsf/(s−f). A large fall into the same current value means less slow burden in this model. The thing to test is an action-by-history interaction. A cluster plot of EEG readings cannot test it.

### A constraint that can disprove the mechanism

Eliminating S gives a restriction linking response under sound to the quiet forecast.

    τ = γ [x₀(next) − f x] / (s − f) − c

For constant parameters and known x it holds for conditional means given any pre-choice record. At a fixed present, two record groups that predict the same quiet future must have the same mean effect. **If the randomised support contrast differs while the quiet forecast is demonstrably equivalent within tight bounds, this mechanism can fail even as IDA succeeds.** More precisely, with a quiet difference bounded by ε, the absolute effect gap cannot exceed γε/(s−f). Add γfη/(s−f) if true current means can differ by η. Test the largest bound over a frozen credible parameter set. Failure to reject a zero quiet difference is insufficient. Without a credible bound on current measurement error or on s−f, this restriction can be uninformative. History-dependent c or γ would be a new hypothesis.

### The virtual instrument

All numbers are invented. Let f = 0.5, s = 0.9, x = 36, c = 12 and γ = 2/3. Use an illustrative zero reference. Lower tension is better.

| Case | Previous | Present | Slow now | Fast now | Future quiet | Future sound | Quiet minus sound |
|---|---:|---:|---:|---:|---:|---:|---:|
| A · slower return | 44 | 36 | 31.5 | 4.5 | 30.6 | 21.6 | +9 |
| B · faster return | 68 | 36 | 4.5 | 31.5 | 19.8 | 28.8 | −9 |

In equally common A and B cases the average fixed choice gives 25.2 with either option. A perfect distinction gives 20.7. With a symmetric label of accuracy q ≥ 0.5, the expected improvement over fixed is 9(q − 0.5). The extra gain of 90% over 60% is 2.7. Charge a hypothetical 1 point for wearing the device and 1.7 remains. A reversed rule loses 5.5 after that charge. A perfect additional sensor over the 60% baseline can add at most 3.6 before cost.

**An assumption this removes.** If the person or phone already knows p and x exactly, the label is unnecessary. The baseline is perfect under the model. The simulator makes the labels noisy on purpose and lets both observers become equally accurate. Their accuracies are hypothetical. It is possible to generate the weaker label by independently flipping the stronger label with probability (q₁−q₀)/(2q₁−1) for q₁ > 1/2. With q₁ = q₀ = 1/2 both are uninformative. No estimate of these accuracies is available for Muse.

### A reason to ask one more question before buying a sensor

In this example let q₀ be accuracy with a cheap record, q₁ with everything, k the burden and δ the target gain. Meeting a strict net target requires

    9(q₁ − q₀) − k > δ, so q₀ < 1 − (δ + k)/9.

For k = 1 and δ = 2, a phone already at two-thirds accuracy blocks the target even for perfect hardware. This is a bound for this fictional world. There are no known true A/B labels for a human.

Consider a cheaper alternative with the true prior equal to 44 or 68 plus independent, equally variable normal reporting error with standard deviation σ. With equal priors, using 56 as the boundary gives q₀ = Φ(12/σ), where Φ is the standard normal distribution function. If σ = 10, q₀ is about 0.885 and the best possible additional benefit before cost is only 1.04. The unbounded normal error is a stress test of the model. Use bounded observation models for real scales. If the prior report is sufficiently informative, start by improving when the question is asked.

Conversely, naively estimating the slow component from two noisy readings needlessly amplifies error when the rates are near one another. Decision accuracy can remain useful even if precise physiological estimation is impossible. Where the distinction is uncertain, preserve the ordinary choice and include the resulting occasions in any test.

## 3 · What remains if the two speeds are wrong?

Drop the decay law, the chart, a hidden mind state and every assumption about frequency bands. Let B be everything already known at choice time and Z an added measurement. Score the offers by later utility U(a), higher being better. Define τ(B,Z) = E[U(1)−U(0) | B,Z]. Assume measurement alone does not change timing, people or outcomes. Ignore cost initially.

    Δ = ½ E[ |τ| − |E(τ | B)| ]

This is the extra value of the **best possible** decision using both records over the best decision using B. It follows by writing max(u,v) = (u+v+|u−v|)/2 and using conditional expectation. It is strictly positive precisely when the two signs occur inside a set of baseline groups of positive probability. Variation in strength with no switch has zero decision value. A fitted rule can do worse. Subtract measurement burden and the cost of wrong choices separately. The [full derivation](decision.md) includes counterexamples and the sharp prediction bound. The [Lean proof](../../proofs/ida/IDAGain.lean) checks the finite integer form and regret identities. These are applications of existing decision theory, with [prior work on marker-guided choice](https://pmc.ncbi.nlm.nih.gov/articles/PMC3818438/).

**A second early stop.** If two fixed rules differ on a fraction d of occasions and the same offered action has the same expected consequences under either rule, their gross value difference on a 0–100 endpoint cannot exceed 100d. If a credible upper limit on d is 0.02, even the most extreme outcome change can add at most two points. A device whose prompts themselves change outcomes needs a separate whole-package test. This bound cannot certify benefit.

## 4 · Make the difficult comparison first

An EEG feature should have to predict something the wearer, a cheap history and a strong learner do not already capture. Use both directions. Compare band plus self-report against self-report, then against band alone. If the person's own report adds the value, the correct engineering result may be a better question. A clean trial may also favour no prompts at all.

The [protocol](sound-study.md) treats benefit, attention, cost and unaided learning as separate decisions. The [evidence review](evidence.md) explains the choice of modality. Existing [human data summaries](../../observatory/ida/Earlier-evidence.md) and [tests of the current instrument](../../observatory/ida/Instrument-audit.md) put sharp limits on what may be claimed today.

**Status** · The two-speed mechanism and benefit claims are hypotheses. Lean checks the named finite decision statements and the [rational algebra of the return model](../../proofs/ida/ReturnModel.lean), including both worked rows and examples of nonidentification. No model here establishes the physiology of relaxation, derives consciousness, confirms a treatment or tests a participant.
