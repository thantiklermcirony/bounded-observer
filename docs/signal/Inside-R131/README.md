[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R131/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# R131 · What can an echo tell us about a hidden law?

**Daniel John Murray · Bounded Observer · 25 December 2026 · Ongoing mathematical research**

[Interactive experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R131/index.html) · [Verification and proof map](Checks.md)

Suppose an observer inside a physical system can send a wave along a route, but cannot map exactly where the added material lies. Can the observer still tell how propagation responds to that material?

**Yes, under a specific condition on the controls.** A second, independently repeatable bias must be uniform wherever the unknown profile acts. Then the shape of the added load can be left unknown. A finite reader can test a whole family of response laws. Lose that reference and two different laws can agree for every nominal setting.

## Start with the shortest test

Measure three pairs of round trips. In each pair apply a broad bias equally to both runs. Add the narrower profile to just one run. Use zero, one and two bias steps and one, two and three copies of the narrower profile. Call the three time savings $A,B,C$. Read $B/A+B/C$.

| Model or calculation | Result |
|---|---:|
| Matched square-root phase law | 1.931852, rounded |
| Logarithmic phase law with any uniform nonnegative bias gain | At least 2 |
| Same logarithmic family with half a percent relative bias variation | At least 1.96039 |
| Adaptive synthetic square-root experiment | 1.93012 to 1.93335 |

The [sign proof](Law/README.md) eliminates the unknown profile and common gain. The [six-run model](Law/Cell.md) supplies an explicit quantum equation for one gravitational scale coordinate. Its synthetic time intervals separate from the stated logarithmic rivals. If both controls can share an unobserved modulation, an exact [counterexample](Law/README.md#an-exact-imitation-when-the-reference-is-lost) reproduces the square-root curve at every load.

## Go further and identify the exponent

For a local time density proportional to $x^{-r}$, one triple of matched square-root observations excludes every $r>1/2$ in the uniform-bias family. Vary the profile multiple and include the unknown matching ratio in the scan. The [exponent theorem](Law/Power.md) identifies both the exponent and bias in the ideal continuous experiment. The profile itself can remain hidden.

In a second synthetic design, 65 profile settings and 134 timing configurations suffice for **$`10/21<r<10/19`$**. Coarser grids left the lower side unresolved by this test. The finite calculation uses the control range, interpolation bounds and the stated precision. [Replay](../../../papers/signal-2026-12-25/Inside-R131/Law/power.txt) · [Lean core](../../../papers/signal-2026-12-25/Inside-R131/Law/Power.lean)

## What the observer needs to build

1. **A coherent return comparison.** The [echo calculation](Echo/README.md) shows how two binary marker readings recover a travel time from the stationary history. The short version also calibrates R130's local load without counting spectral returns. The [spatial join](Echo/Join.md) places a relative delay in the equation and leaves the final marker measurement fixed.
2. **A clock.** A [continuous clock or finite approximation](Echo/Clock.md) avoids preloading the unknown spectrum. The finite construction has nonzero constraint error. The [eight-step search](Echo/Zoom.md) reduces the sufficient budget for the six-trip example from 306 trillion to 88.32 million binary trials by narrowing the packet. These are conservative design bounds.
3. **A way to check what might be missed.** The [four-state reader](Gate/README.md) tests one frequency band under a different measurement contract. A [random sweep](Flow/README.md) uses variation of the control to recover an average boundary phase. With an additional bound on hidden delay it counts four crossings in a synthetic scalar example. The [finite sweep clock](Flow/Clock.md) gives a 74-bit label design with long coherent paths and a small residual.
4. **A limit on the conclusion.** The [two-channel rival](Blind/README.md) returns to the same calibration mark but can change which line the observer follows. Arbitrarily weak mixing defeats uniform certification at fixed duration. A positive coupling floor and resonant observation give a finite discrimination test in that family.

## What this establishes

The results identify a law within a specified measurement model and characterize ways its identification can fail. The Einstein kinetic term, radiation clock, walls, matter law, coherent preparations, quantum rules and access to independent trials are substantive inputs. A change in the detection or propagation mechanism can change the measured quantity. No laboratory or astronomical data entered the replays. These mathematical results do not prove universal dynamics or a complete theory of nature.
