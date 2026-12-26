# Can an observer inside a collision experiment recover the law?

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026 · Research draft**

[Try the model](index.html) · [Setting carried by the particle](Setting.md) · [Continuous rule](OneBit.md) · [Simplest two-particle test](Fixed.md) · [Proof inventory and replay](Checks.md)

The direction of inference matters. Suppose two worlds obey different collision laws. Could people inside them keep exactly the same records no matter how they prepare the experiment?

For a massive spinless particle in a specified class of relativistic quantum theories, this draft gives a conditional answer. **One fixed yes-or-no measurement, repeated with different calibrated inputs, separates different scattering operators of the stated species.** Reconstructing a whole operator takes a family of probabilities. The input settings, repetition counts and precision are part of the resources. The answer is limited to the sectors for which the required coherent comparisons are possible.

## The clearest example

With just two identical particles, a phase can change while all the allowed direction-independent readings on an elastic pair stay the same. Add a third identical particle, arrange for it to pass clear of the pair, and the experiment has a direction of its own. Nothing needs a permanent label.

For one construction, identify the pair by a symmetric mass cut. In its rest frame ask whether the absolute cosine of the angle between a pair member and the third particle exceeds one half. Record failures as well. Keep that question fixed. Vary the incoming waves and compare four preparation phases. Under the specified conditions the answers determine every complex two-particle partial wave almost everywhere, even with loss to other channels. If one reference wave is blind, a neighboring one supplies a calculable response. [Fixed angular test](Fixed.md).

The reason this is possible is a competition between two small quantities. The reference wave increasingly misses the interaction. The useful signal also shrinks. For the packets in the proof, the first error falls faster than the second. A real experiment must still beat the remaining measurement error.

## How far the argument goes

| Question | Answer and source |
|---|---|
| Can the observer keep one rule across different particle counts? | [OneBit](OneBit.md) gives a continuously differentiable probability rule and a reconstruction formula. It uses a sequence of frequencies doubled at each step and permits arbitrary precision. |
| Can the same rule also retain strong contrast? | [Setting](Setting.md) uses the slow particle’s momentum to select a pattern inside the experiment. It gives the same half-norm separation guarantee as the adjustable rule below. The setting intervals become narrow and a discontinuous readout needs increasing precision. |
| What if the detector can change? | [Reconstruction](Reconstruction.md) changes the output pattern with the source. For a block difference of operator norm $\delta$, the supremum difference of bit probabilities is at least $\delta/2$ in this family. |
| Why does the comparison wave miss the interaction? | [Reference](Reference.md) derives the transverse separation from a scalar built out of the particles’ own momenta. The same construction fails for two alone. |
| How can an identical particle be removed from the answer? | [Spectator](Spectator.md) proves a matrix-element limit with no permanent labels. [Reconstruction §3](Reconstruction.md) uses its direction to access the angular information. |
| Who builds the instrument? | [Rooms](Rooms.md) gives finite local operations for specified tests under calibration and an energy gap. [Source](Source.md) gives a time-independent common controller in a separate class of channel models. Their assumptions have yet to be combined. |
| How could the inference fail? | [Tests](Tests.md) includes failed settings, omitted outcomes and the effects of losing resolution. [Resolution](Resolution.md) finds opposite responses compatible with the same published diagnostic. No experiment reported here confirms the proposed reconstruction. |

## A second way through the two-particle argument

Read [Angular](Angular.md) for the distinction between a tagged direction and a phase reference. [Cluster](Cluster.md) replaces the tag by a permitted mass window and proves rapid large-angular-momentum decoupling. [Readout](Readout.md) gives the gain for comparing adjacent or distant angular modes. [Mask](Mask.md) finds the minimum number of angular switches for perfect separation in a specified finite band. [Fixed](Fixed.md) trades that gain for a single threshold that works across the whole sequence.

## What is established and what is assumed

1. **Formal results.** [104 Lean declarations](Checks.md) cover parts of the geometry, conditional inference, frequency spacing, error bounds, angular readout and counter algebra. The continuum field estimates, the full scattering theorem and its physical implementation are paper arguments subject to review.
2. **Theory inputs.** Quantum superposition, the massive one-particle shell, the Poincaré group, local commutativity, positive energy, the vacuum and the scattering construction are supplied. The angular and spatial geometry belongs to that physical model. No external laboratory axis is used in the ideal internal statistics. The source needs a common phase convention.
3. **Evidence.** Nine reproducible numerical checks exercise examples and obstructions. An existing detector figure supplies a measurement scale and a caution about coarse data. These results do not select the interactions, masses or constants of our universe.
4. **Remaining question.** Can the same local, time-independent dynamics make the source, clocks, counters and durable records for more than one unknown interaction without installing the answers in their calibration? Even if it can, identifying a scattering operator still leaves the inverse problem of which local dynamics realize it.

The broad programme aims to explain why observers can recover physics under the laws they themselves obey. R207 advances the recovery part. The assumptions above remain inputs to that result. No factual claim about a completed theory of nature or priority is made.
