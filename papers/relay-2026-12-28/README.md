# What can an observer still miss?

**Daniel John Murray · The Bounded Observer · R252–R308 · 28 December 2026 · Research in progress**

[Interactive studies](https://thantiklermcirony.github.io/bounded-observer/records.html#records252) · [Research narrative](R252-R308.md) · [Verification](CHECKS.md) · [Formal coverage](https://github.com/thantiklermcirony/bounded-observer/blob/main/proofs/relay252.md) · [Previous edition](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-27/README.md)

Two experiments can agree until an observer changes one thing. Here the change can be a second direction of motion, a different preparation, a longer record or a pause between readings. These 57 studies ask which changes distinguish the alternatives and what they cost.

## Four ways in

| Question | Result under the stated assumptions |
|---|---|
| [Should a detector read every tick?](Inside-R308/Timing.md) | In a tuned 32-site model a detector operating in three bursts reaches 92.79% recovery by a deadline. The same detector operating every tick reaches 62.20%. [Change the schedule](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html). |
| [How much can a crowd see?](Inside-R308/Crowd.md) | An explicit state looks uniform on every tested pair. Ten shared parity checks distinguish it from uniform data with a probability gap of 1023/1024. |
| [How does motion calibrate geometry?](Inside-R254/README.md) | A triangle and a clock test the propagation cone under assumptions about translations, relays and laboratory velocities. [Try the triangle](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R254/index.html). |
| [Can a finite record expose a hidden history?](Inside-R287/README.md) | Under the model’s stationarity and support conditions a short local test constrains the entire emission law. [Compare the sources](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R287/index.html). |

The examples are mathematical models and simulations. The Lean files check selected statements. Which dynamics describe nature, what fixes matter and its constants, and how the physical premises of the gravity argument arise remain open.

## Read in order

### Can a few comparisons fix a scale or a shape?

- [R252 · Which measurements can an observer leave out?](R252.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R252/index.html) · [Lean](Inside-R252/Record.lean) · [Checks](Inside-R252/Checks.md)

  For ten settings, nine carefully chosen comparisons suffice in the worst case under this source model. Eight can leave the scale undetermined.

- [R253 · One change, nine sites](R253.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R253/index.html) · [Lean](Inside-R253/Record.lean) · [Checks](Inside-R253/Checks.md)

  Two dynamics can share the same resting state. In the ring family studied here, changing one site and measuring five averages separates them.

- [R254 · A triangle and one clock](R254.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R254/index.html) · [Lean](Inside-R254/Record.lean) · [Checks](Inside-R254/Checks.md)

  Reverse a triangular route in three moving laboratories. The test constrains the shape of a propagation cone under assumptions about space and relays.

### Which observations distinguish models of matter?

- [R255 · Which way does charge move?](R255.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R255/index.html) · [Lean](Inside-R255/Record.lean) · [Checks](Inside-R255/Checks.md)

  Two designed charged rings differ by a factor of thirteen in their responses after allowing for the energy of the intervention.

- [R256 · When the probe answers back](R256.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R256/index.html) · [Lean](Inside-R256/Record.lean) · [Checks](Inside-R256/Checks.md)

  Two probes can agree on a static reading. Changing how long the detector listens can distinguish the responses.

- [R257 · What carries the winding?](R257.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R257/index.html) · [Lean](Inside-R257/Record.lean) · [Checks](Inside-R257/Checks.md)

  Networks with three loops can agree on a signed projector and disagree on the energy needed to add a particle.

- [R258 · One missing level](R258.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R258/index.html) · [Lean](Inside-R258/Record.lean) · [Checks](Inside-R258/Checks.md)

  One calibrated reference level distinguishes a gapless model from two rivals that pass an earlier test.

### How many records can a physical boundary conceal?

- [R259 · What must escape?](R259.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R259/index.html) · [Lean](Inside-R259/Record.lean) · [Checks](Inside-R259/Checks.md)

  Counting arrivals, recording their order and testing their relative phases give different limits on what a detector can exclude.

- [R260 · What can a small boundary hide?](R260.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R260/index.html) · [Lean](Inside-R260/Record.lean) · [Checks](Inside-R260/Checks.md)

  A load allowed as initial data may be impossible to hold with a specified support. A four-clock comparison tests the radial model.

### Which signals can reach a moving reader?

- [R261 · Does waiting let the message out?](R261.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R261/index.html) · [Lean](Inside-R261/Record.lean) · [Checks](Inside-R261/Checks.md)

  The fastest path can catch a moving receiver even while the probability of ever reaching it becomes very small.

- [R262 · What can a receiver learn in time?](R262.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R262/index.html) · [Lean](Inside-R262/Record.lean) · [Checks](Inside-R262/Checks.md)

  For a two-direction walk, four arrival amplitudes must obey a relation independent of the speed parameter.

- [R263 · What survives a meeting?](R263.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R263/index.html) · [Lean](Inside-R263/Record.lean) · [Checks](Inside-R263/Checks.md)

  Two freely moving waves replace a prescribed detector trajectory. The distribution of their recorded meetings depends on relative rapidity.

- [R264 · What can seven records recover?](R264.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R264/index.html) · [Lean](Inside-R264/Record.lean) · [Checks](Inside-R264/Checks.md)

  In a ten-qubit model the best way to deliver seven labels changes with the reliability of the individual transfers.

- [R265 · Which clock does a record keep?](R265.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R265/index.html) · [Lean](Inside-R265/Record.lean) · [Checks](Inside-R265/Checks.md)

  Two paths around a small loop test whether a travelling label can remain intact when the paths interfere.

### What can moving clocks agree on?

- [R266 · What can moving clocks agree on?](R266.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R266/index.html) · [Lean](Inside-R266/Record.lean) · [Checks](Inside-R266/Checks.md)

  Under stated calibration assumptions, comparing three carriers selects a common linear clock response in the nonconstant case.

- [R267 · A clock made of positions](R267.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R267/index.html) · [Lean](Inside-R267/Record.lean) · [Checks](Inside-R267/Checks.md)

  Position records can reveal a clock. Separate calibrations and pair comparisons test whether its readings agree across carriers.

- [R268 · A clock that looks random](R268.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R268/index.html) · [Lean](Inside-R268/Record.lean) · [Checks](Inside-R268/Checks.md)

  A single recorded bit can require increasing calibration precision. An exact phase in a position measurement explains why.

- [R269 · What the detector missed](R269.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R269/index.html) · [Lean](Inside-R269/Record.lean) · [Checks](Inside-R269/Checks.md)

  For one calibrated apparatus, two ticks and eight phase settings suffice to reconstruct a joint two-qubit state.

- [R270 · A clock changes sides](R270.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R270/index.html) · [Lean](Inside-R270/Record.lean) · [Checks](Inside-R270/Checks.md)

  Four measured durations can rule out every ordinary norm in a specified straight-motion test, even with no source coordinates.

### How much hidden motion can a local experiment recover?

- [R271 · What the observer brings](R271.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R271/index.html) · [Lean](Inside-R271/Record.lean) · [Checks](Inside-R271/Checks.md)

  A measurement can depend on the initial entropy of the apparatus as well as its dimension. Four pure levels cross a threshold that two cannot.

- [R272 · One endpoint, no interior labels](R272.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R272/index.html) · [Lean](Inside-R272/Record.lean) · [Checks](Inside-R272/Checks.md)

  With access to just one endpoint, two forward pulse scans can constrain hidden motion under a free path law.

- [R273 · The same echo, a different answer](R273.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R273/index.html) · [Lean](Inside-R273/Record.lean) · [Checks](Inside-R273/Checks.md)

  A chain can predict the ordinary echo indefinitely and still fail a different measurement at the same endpoint.

- [R274 · What falling clocks remember](R274.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R274/index.html) · [Lean](Inside-R274/Record.lean) · [Checks](Inside-R274/Checks.md)

  In a prescribed spherical spacetime, the late spacing of optical records can retain evidence of a change in mass.

- [R275 · One slope, two futures](R275.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R275/index.html) · [Lean](Inside-R275/Record.lean) · [Checks](Inside-R275/Checks.md)

  Two repeated operations agree in their initial response and diverge later. Testing other inputs gives a finite forecast with an error bound.

### Can two observers keep the same record?

- [R276 · What left, and when?](R276.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R276/index.html) · [Lean](Inside-R276/Record.lean) · [Checks](Inside-R276/Checks.md)

  The emission model separates errors in what leaves from errors in when it leaves. The distinction matters when comparing two descriptions.

- [R277 · When do short records fix the whole rule?](R277.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R277/index.html) · [Lean](Inside-R277/Record.lean) · [Checks](Inside-R277/Checks.md)

  Matching a finite list of history relations can leave an error in return rates. Extra weights determine whether the rule extends.

- [R278 · Can the same qubit answer both observers?](R278.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R278/index.html) · [Lean](Inside-R278/Record.lean) · [Checks](Inside-R278/Checks.md)

  A decoder that reuses a partner faces a limit when an earlier reader can keep a Bell record. Fifteen settings attain the stated minimax test.

- [R279 · What can two observers agree on?](R279.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R279/index.html) · [Lean](Inside-R279/Record.lean) · [Checks](Inside-R279/Checks.md)

  A five-level energy store preserves the specified stationary comparisons. Two readings can test whether the same store survived.

### Can one device explain every preparation?

- [R280 · How a missing outcome can rule out an entire class of models](R280.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R280/index.html) · [Lean](Inside-R280/Record.lean) · [Checks](Inside-R280/Checks.md)

  A missing outcome and a measured intermediate state can exclude a family of passive fermion models.

- [R281 · One device, many tests](R281.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R281/index.html) · [Lean](Inside-R281/Record.lean) · [Checks](Inside-R281/Checks.md)

  Each preparation separately can admit a Gaussian explanation at the observed rate. Four preparations can rule out a single common device.

- [R282 · What can the outside world rule out?](R282.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R282/index.html) · [Lean](Inside-R282/Record.lean) · [Checks](Inside-R282/Checks.md)

  An unread marker can change which Gaussian explanations fit all the observed outcomes at their actual rates.

### When does a finite source reveal its limits?

- [R283 · What the next observation reveals](R283.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R283/index.html) · [Lean](Inside-R283/Record.lean) · [Checks](Inside-R283/Checks.md)

  A finite apparatus can return to its starting marginal while retaining correlations across successive observations.

- [R284 · When a finite source gives itself away](R284.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R284/index.html) · [Lean](Inside-R284/Record.lean) · [Checks](Inside-R284/Checks.md)

  The discrepancy at adjacent boundaries can be tiny. A longer record can still expose the finite source with zero false alarms.

- [R285 · How much must the observer remember?](R285.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R285/index.html) · [Lean](Inside-R285/Record.lean) · [Checks](Inside-R285/Checks.md)

  Restricting the reader changes the time cost of distinguishing a finite source. A one-unit reader faces cubic scaling in the specified test.

- [R286 · When the source and the observer use the same rule](R286.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R286/index.html) · [Lean](Inside-R286/Record.lean) · [Checks](Inside-R286/Checks.md)

  A device can match every blank emission and still fail when a signal is returned through the same local interaction.

### Can a short calibration expose a hidden memory?

- [R287 · What can five cells tell us?](R287.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R287/index.html) · [Lean](Inside-R287/Record.lean) · [Checks](Inside-R287/Checks.md)

  In the stationary model a local support test can determine an entire emission law. The study also bounds errors with imperfect data.

- [R288 · What one qubit can remember](R288.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R288/index.html) · [Lean](Inside-R288/Record.lean) · [Checks](Inside-R288/Checks.md)

  A binary calibration experiment measures how much hidden memory can interfere with distinguishing two devices.

- [R289 · When two questions supply their own test](R289.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R289/index.html) · [Lean](Inside-R289/Record.lean) · [Checks](Inside-R289/Checks.md)

  Two reversible readers can supply a parity probe for testing a shared angle. Its calibration is part of the cost.

### What does a perfect test cost?

- [R290 · A precise boundary for perfect identification](R290.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R290/index.html) · [Lean](Inside-R290/Record.lean) · [Checks](Inside-R290/Checks.md)

  With a restricted control set, an arithmetic condition on the signal overlap decides whether finite perfect identification is possible.

- [R291 · How fast can a record arrive?](R291.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R291/index.html) · [Lean](Inside-R291/Record.lean) · [Checks](Inside-R291/Checks.md)

  A usable record must reach a reader. The model counts the clock, its hidden states and the time required for delivery.

- [R292 · What would have happened without the reader?](R292.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R292/index.html) · [Lean](Inside-R292/Record.lean) · [Checks](Inside-R292/Checks.md)

  When every trial must include an intervention, a signed statistic can recover what the reader would have seen without it.

- [R293 · Can an observer undo a measurement and keep a copy?](R293.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R293/index.html) · [Lean](Inside-R293/Record.lean) · [Checks](Inside-R293/Checks.md)

  A reversible clock holds the source, tape, lamp and copy. The model relates hidden disagreement to the resources needed for a reversal.

### Can observers compare time without a shared clock?

- [R294 · Where is the clock halfway through a tick?](R294.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R294/index.html) · [Lean](Inside-R294/Record.lean) · [Checks](Inside-R294/Checks.md)

  A four-position clock obeys an intermediate-time probability bound under the stated coupling and energy restrictions.

- [R295 · Four times, one detector](R295.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R295/index.html) · [Lean](Inside-R295/Record.lean) · [Checks](Inside-R295/Checks.md)

  Four delays and one detector impose a minimum spectral width when the return probabilities vanish.

- [R296 · From an order of waits to a quantum clock](R296.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R296/index.html) · [Lean](Inside-R296/Record.lean) · [Checks](Inside-R296/Checks.md)

  Ordered reversible waits can fix a shared time scale. A finite clock changes which delays can be represented exactly.

### Which part of the past can the device recall?

- [R297 · When the average hides memory](R297.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R297/index.html) · [Lean](Inside-R297/Record.lean) · [Checks](Inside-R297/Checks.md)

  One emission and two smaller emissions need not count the same states. Interactions can disguise the discrepancy.

- [R298 · What the third reading reveals](R298.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html) · [Lean](Inside-R298/Record.lean) · [Checks](Inside-R298/Checks.md)

  Without remixing between readings, coherent evolution can force a return when enough short observations match a product law.

- [R299 · Can the device remember what it measured?](R299.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html) · [Lean](Inside-R299/Record.lean) · [Checks](Inside-R299/Checks.md)

  A four-state apparatus can dephase four qubits while retaining much less information than a readable four-bit transcript.

- [R300 · When movement is the answer](R300.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html) · [Lean](Inside-R300/Record.lean) · [Checks](Inside-R300/Checks.md)

  In the specified router, the best response to an unpredictable question imposes an algebraic constraint on the possible velocities.

### When does a missing signal become evidence?

- [R301 · What does silence reveal?](R301.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R301/index.html) · [Lean](Inside-R301/Record.lean) · [Checks](Inside-R301/Checks.md)

  Several emission limits can hold separately and still be incompatible in a single finite body.

- [R302 · What can an observer recover by waiting?](R302.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R302/index.html) · [Lean](Inside-R302/Record.lean) · [Checks](Inside-R302/Checks.md)

  Two devices can agree on first-flash times for 141 ticks. Controlled launches can distinguish the same pair much sooner.

- [R303 · How much of a message can a finite reader recover?](R303.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html) · [Lean](Inside-R303/Record.lean) · [Checks](Inside-R303/Checks.md)

  A finite reader receives a stream from a known source. At 768 packets all 70 starting labels become distinguishable within the reported error.

- [R304 · When the light can return](R304.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html) · [Lean](Inside-R304/Record.lean) · [Checks](Inside-R304/Checks.md)

  When one lossless reversal is allowed, 16 packet slots suffice for the stated handoff protocol and 15 fail.

### How does the reader change the signal?

- [R305 · What the reader gives away](R305.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html) · [Lean](Inside-R305/Record.lean) · [Checks](Inside-R305/Checks.md)

  Naming a starting state and preserving its most fragile correlation are different tests. An independent private timing choice improves the second guarantee.

- [R306 · One site out of reach](R306.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html) · [Lean](Inside-R306/Record.lean) · [Checks](Inside-R306/Checks.md)

  With one of fourteen sites out of reach, changing phases alone can affect the best guarantee of the charged clock experiment.

- [R307 · Seven of eleven](R307.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html) · [Lean](Inside-R307/Record.lean) · [Checks](Inside-R307/Checks.md)

  Seven of eleven qubits can suffice where six fail. In a second model the packet occupation itself limits Bell recovery.

- [R308 · When waiting beats reading every tick](R308.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html) · [Lean](Inside-R308/Record.lean) · [Checks](Inside-R308/Checks.md)

  In a tuned finite ring, three bursts of visits recover a Bell partner with 92.79% probability by the deadline. Checking every tick reaches 62.20%.
