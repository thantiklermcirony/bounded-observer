# Can an observer test a law without knowing what time it is?

**Daniel John Murray · Bounded Observer through R434 · 30 December 2026 · Local research after the R431 preview**

[Try it](Draft-R434/index.html) · [Proofs and calculations](Draft-R434/README.md) · [One instrument](Draft-R434/Selector.md) · [Replay](R434-replay.txt)

Suppose a spin is turning while the law you have written down says it stays still. You return at just the wrong moment. Your instrument reports nothing. Repeating that experiment at exactly the same interval may never help.

[R433](Draft-R433/Record.md) handled the problem by drawing waiting times from known distributions. It could discard the timestamps. Someone still had to supply those distributions.

**R434 moves the timing choices into the apparatus.** One mathematical construction uses a fixed set of 32 internal rates. The instrument can be inspected at any one time in a window extending from one to 65,535 time units. That time can be unknown and identical on every trial. The detector has one binary output. The launch and the added interactions are specified in advance.

[In a one-spin calculation](Draft-R434/index.html), the chance of seeing the mistake changes from zero at a blind time to about 32.65% with the internal choices. The general result is a bound on free prediction error, with the sensitivity depending on the proposed law and the prediction horizon. The example percentage is not the general bound.

## What made it work?

The proposed law tells us which part of the motion to cancel during the test. If the proposal is right, the two possible paths of a small detector agree. An unexpected interaction can separate them. A single path comparison can go blind. [A carefully chosen set of rates](Draft-R434/Menu.md) prevents them all from missing the same discrepancy throughout the stated window.

This is one place where the roles of observer and apparatus are mathematically visible. The question the observer wants answered determines the interaction to install. The interaction changes the system while the test runs. [The main proof](Draft-R434/Gate.md) and [local comparison](Draft-R434/Local.md) show how that changed experiment can bound what the system would do without the test. This last step is essential.

## The price

* The readout reports one bit. The direct 32-rate construction uses 384 auxiliary qubits per tested spin, restricted to a single excitation across the auxiliary register. Its cost is a design upper bound.
* In a one-spin example, a conservative 95% decision at prediction tolerance 0.1 takes at most 1,150,360 ideal fresh trials under the specified rule. A single quiet reading proves very little.
* A different design using two independent reference qubits can fail completely if their rates differ from the detector rate by just 12.5 parts per million over a sufficiently long wait. [The example and error budget](Draft-R434/Calibration.md) identify the hidden reliance on phase control.
* Any fixed finite list of rates admits arbitrarily late bad inspection times. Even in the ideal model the construction cannot promise a permanently reliable record.

The mathematical advance is to replace an externally sampled continuous waiting law with a finite, static test under explicit controls. We still assume a time scale, an opportunity to inspect, the ability to add known couplings without altering the unknown ones, launch correlations and a way to read or renew the apparatus. We have not derived those resources from the foundational law, selected nature's particular dynamics or established the theory experimentally.
