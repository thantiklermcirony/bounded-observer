# R296 · From an order of waits to a quantum clock

Daniel John Murray · Bounded Observer · 27 December 2026 UTC · Research in progress

[Experiment page](index.html) · [Lean proof](Record.lean) · [Dependency report](Record-log.txt) · [Replay instructions](Checks.md)

**Can an observer recover time by comparing repeated operations?** For a reversible family ordered consistently under composition, one reference that brackets every word gives a unique additive scale. The words may still act differently at the same reading. An explicit bound on the trace of short waits removes that ambiguity. At the threshold a three-cycle can hide at zero elapsed time.

## Read in this order

| Question | Result | Where to check |
|---|---|---|
| When does a reading determine the quantum action? | The unnormalized real trace loss must stay uniformly below 3/2 for this universal guarantee. The constant is sharp. | [Time](Time.md) · [Examples](timing.txt) |
| How good must the preparation be? | With private delays, a static generator of width at most one turn and a common return detector, all four returns can vanish at about 3.991951073% preparation failure. Below it the optimal schedule guarantees a positive rate. | [Preparation](Ready.md) · [Schedule](ready.txt) |
| Can time be read inside a stationary system? | Yes. A finite equally spaced clock raises the sharp four-return minimum within the specified total-energy sector. | [Stationary clock](Grid.md) · [Checks](grid.txt) |
| What does a clock that accumulates answers cost? | For a sharp count at every half-tick, seven distinguishable stages force total occupied width at least $24\pi/7$. A known signal attains it. Two inspections can already obstruct exact retention for an unknown affine family. | [Moving clock](Clock.md) · [Checks](clock.txt) |

## Where the connections stop

The last two papers solve different measurement problems. A table of conditional answers alone cannot establish that the whole device moved. The four-delay test in R295 constrains the signal spectrum. Applying its width cap to an entire moving clock would change the experiment.

The 32 Lean statements cover the order and trace argument, including direct use of the one-law reconstruction. The generator extension, common-phase variant, sharp preparation curve, clock costs and examples have separate paper arguments and calculations. These results require additional physical premises. They neither select the actual interactions of nature nor report a laboratory observation.
