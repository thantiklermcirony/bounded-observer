# Can a short observation test what will happen later?

**Daniel John Murray · Bounded Observer through R432 · 30 December 2026 · Local research after the R431 preview**

[Main proof](Draft-R432/Filter.md) · [Calculations and formal scope](Draft-R432/README.md) · [Earlier derivative test](Where-we-stand-R431.md) · [Replay](R432-replay.txt)

A camera that takes pictures at fixed intervals can make a fast wheel look stationary. The same problem affects experiments on spins. Even a carefully chosen finite list of delays can be fooled to any fixed precision if the rival can run arbitrarily fast.

[R431](Draft-R431/README.md) compared exact rates of change. R432 replaces them with timed observations. Choose a proposed law in advance. Prepare the system, wait a randomly selected time in a short interval and record one signed result. Repeat with the specified distribution of settings. One average then bounds how much any later observation in the stated class can disagree with the proposal.

**What makes this possible?** The proposed law tells us which questions to ask. The time weights let us compare the motion of a spin with the change its proposed neighbours should produce. The combined average is a sum of squared errors. Even when a hidden system is present, the errors cannot cancel one another in the exact mean. The proof uses a mathematical copy of the observed system to extend the bound from single spins to all its observables.

## The important distinction

[Exact reproduction](Draft-R432/Cost.md) can require exponentially large weights even for a simple network with a central spin and a group of neighbours. [Finite prediction accuracy](Draft-R432/Pulse.md) avoids this requirement. The observer can match a small number of time moments and pay a known error. The resulting conservative trial bound grows polynomially with the system size for bounded local proposal strength and a fixed prediction horizon. It can still be enormous. The ten-spin example gives about 1.84 × 10²² trials for a particular score threshold under the conservative range estimate. That is a sufficient bound for the chosen design. It does not establish a necessary cost.

The lesson for computing is the same one behind keeping only what a future query needs. Reproducing every intermediate frequency is a stronger demand than controlling the answer to a prediction question. A correct test needs an explicit tolerance and an independent way to expose failure.

## What remains

The test concerns normalized trace records of identified qubits in a finite, static, unitary world. It assumes a clock capable of supplying calibrated distributions of delays, repeatable preparations and access to specified measurements. It cannot rule out an enormous generator change in a rare hidden sector from a small observed score. [An alternative](Draft-R432/Average.md) uses just two distributions and describes that obstruction.

The next physical question is whether an internal clock with finite records can supply the required distribution or a justified substitute. The work so far defines what a clock would need to achieve. It does not establish that nature supplies such a clock, choose the law of the universe or explain subjective experience.
