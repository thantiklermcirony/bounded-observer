# What the detector missed

**Daniel John Murray · The Bounded Observer · R269 · 27 December 2026 UTC · Local research edition**

[Interactive experiment](index.html) · [Main proof](Tomography.md) · [All-phase obstruction](Equal.md) · [Lean](Record.lean) · [Verification](Checks.md)

Send two signals toward one another. Stop the first time they meet or become neighbours. Record only **same site**, **adjacent** or **no hit**. Forget where they met, when they met and which way they were moving.

What is the strongest conclusion the observer can still draw?

## Two ticks

In a specified two-direction quantum walk, eight pairs of phase settings are enough to recover **all 15 real parameters of the joint two-qubit input state** from exact outcome probabilities. No seven ternary settings can do that for arbitrary mixed states. The phase controls require calibration. Many identically prepared trials are needed at each setting.

Change one physical detail. Give both carriers identical coins and the same fixed probability of staying put. Two perfectly distinguishable inputs now give **identical reports for every phase pair**, even with the tick available. A single extra site flag separates them. In the worked example, seven phase settings with that one extra flag in just one setting recover all 15 parameters. Try the [comparison](index.html) with either input.

* [How the recovery works](Tomography.md) gives the apparatus, phase choices, exact response and a prediction for an unused setting.
* [Why equal stays fail](Equal.md) constructs the hidden pair analytically and identifies the lost information.
* [Lean](Record.lean) verifies the scaled integer decoder, real injectivity and dimension bound. [Exact Python](tomography.py) calculates the physical model's response. [The witness](witness.py) checks the two calculations use identical tables.
* [Sampling noise](cross.txt) matters. In one synthetic test using 1,000 trials per setting, the median largest coordinate error was 0.373. At a million it was 0.0117. This is an identification result, with no claim of economical laboratory tomography.

## Long journeys

A different experiment puts the signals far apart and weakens the stays. The detector still transmits only a gap or a miss. Varying the two calibrated exposures probes the distribution of two clock durations. The long-distance law has fewer visible state coordinates than the finite experiment. These results have separate assumptions.

| Study | Result and boundary |
|---|---|
| [Reconstructing an encounter](Survey.md) | Independent scans recover the scaled meeting distribution under the clock law. An exact weight inequality characterizes the closure attainable by shaped preparations. A fixed finite list of scan directions cannot recover all such laws. |
| [Three settings](Drift.md) | Even signed drift and a lower bound on spatial spread can be measured. In one lifetime model, a sequence of three-setting comparisons distinguishes matched from different speed ceilings. |
| [What a finite table resolves](Resolution.md) | Sharp worst-case rates for the ideal scan problem. With independent trials, halving the worst-case distribution error can require about sixteen times as many launches in scaling order. |
| [Checking the sign of the interval](Triangle.md) | Deadline changes supply a separate constraint on possible clock laws. A finite test can reject a bounded family of positive quadratic alternatives. Exact tests on three slices force a shared quadratic under stronger analytic assumptions. |

The last test is prospective. Its simulated gate collects only about one launch in 6,150, at 12,769 settings per deadline. This is a substantial practical limitation.

## Scope

The model prescribes a line, common ticks, coherent propagation, tensor composition, controls, a calibrated basis, an ideal first-contact measurement and a probability rule. Discarding the site and tick from the **reported data** does not remove the physical apparatus that generates them. These results establish a boundary on inference within the model. They do not establish a universal dynamics or report a test in nature.
