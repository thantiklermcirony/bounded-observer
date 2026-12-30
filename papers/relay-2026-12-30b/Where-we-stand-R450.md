# R450 · What has to power a random phase flip?

Imagine a device that sometimes flips a quantum bit. Put an indicator beside the bit and start both at the lowest energy. A single flip lights the indicator. If a second flip immediately undoes the first, a simple indicator might miss both. A larger pointer can keep a trace of the time between them.

R449 used many precisely timed interventions. **Here the detector runs under one fixed interaction between preparation and readout.** The examiner still supplies the start, the final measurement and a choice of elapsed time. There is no intervening schedule.

In the model, a source that delivers one event on average per trial causes at least one event about 63.21% of the time. A sequence of increasingly capable detectors can make nearly every such trial visible. A closed device with a fixed bound on its whole generator cannot do that across the sequence, however much hidden memory it has. The smallest possible worst-case probability discrepancy is 63.21 percentage points in this example.

There is a more physical way to read the calculation. If the assumed noise continues unchanged while we make leaving the starting state more expensive, **where does the energy come from?** The required average gain can approach 63.21% of the detector's entire energy range in the example. A source with finite available energy and bounded change in interaction energy cannot supply that indefinitely as the range grows. For the simplest two-level detector there is already an explicit threshold.

1. [The detector, its return probability and its cost](Draft-R450/Main.md)
2. [Energy bound and finite test](Draft-R450/Energy.md)
3. [Numerical examples](Draft-R450/detector.txt) · [Seven Lean statements](Draft-R450/Detector.lean) · [Replay](R450-replay.txt)
4. [R449 and the earlier pulse test](Where-we-stand-R449.md)

The numerical examples are simulations. The full argument is a written proof for scrutiny. It assumes a particular phase law and ordinary quantum mechanics. An actual source can change when the detector changes. No physical experiment, universal dynamics or proof of a theory of everything is claimed.
