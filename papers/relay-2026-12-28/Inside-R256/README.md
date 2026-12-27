# What can an embedded probe learn from two readings?

**Daniel John Murray · The Bounded Observer · R256 · 27 December 2026 · Research in progress**

[Try the interactive demonstration](index.html) · [Read the central result](Probe.md) · [Reproduce the calculations](Checks.md)

A detector is made from the same kind of physical material as the system it measures. When it responds, the combined system has new frequencies. How much can we learn about those frequencies without observing them separately?

We ask this of a two-state quantum probe in a finite environment with a particular interaction, a unique ground state and a centred observable. This is one tractable example of an embedded detector.

**Give two such probes identical static readings.** In the worked example their normalized responses are 2 and 0.8. One probe has no transition at twice its bare energy or higher. Another has 19% of its transition weight there. The sharp upper limit is 20%. Both examples are actual finite spin Hamiltonians, specified completely [here](chain.txt).

**Now change how long the observer listens.** Compare each response with that of an isolated spin, giving recent signals greater weight. Both differences must change sign exactly once. The static readings alone force the crossing to occur between 0.2 and 0.8 in squared dimensionless decay rate. The two calculated crossings are 0.270 and 0.301. Between them one system responds more than the isolated spin and the other less. Any crossing in the open interval can be realized with three nearest-neighbour spins.

| Read in order | What is established |
|---|---|
| [The coupled probe](Probe.md) | Sign, calibration, unique crossing, sharp interval and a finite-time check |
| [The hidden spectrum](Tail.md) | Exactly which fractions can hide above a cutoff, and why a required line can still be arbitrarily weak |
| [Two realizations](Build.md) | A smallest parity-symmetric environment and an explicit nearest-neighbour spin chain |
| [Formal and computational checks](Checks.md) | 23 selected Lean results, exact moment tests and direct diagonalization |

The calculations model the measurement device dynamically. They retain a weak external source for reading it. They do not prove any property of an arbitrary gauge field or select a fundamental interaction. Changing the coupling, losing the centering symmetry or leaving the ground state changes the problem. No physical measurements have been used.

**Connection to the programme.** R251 bounded unresolved spectral weight. R255 showed a relative pattern can hide a wrong energy scale. Here the probe itself supplies a calibration and two short chains demonstrate exactly how far it takes us. A bound derived from limited information becomes a prediction when the same physical apparatus must realize the rest of the signal.
