# Can a random clock calibrate itself against a memory?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/memory-2026-12-23/Memory-Timers/)

R19. Ten local checks of the calibration and the timer comparison. The waiting and preparation assumptions are specified in the note.

[Study and replay](../papers/memory-2026-12-23/Memory-Timers/README.md) · [Calculations](../papers/memory-2026-12-23/Memory-Timers/population.txt)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [FlipRatio](#flipratio) | FlipRatio | 10 |

## FlipRatio

[Open `papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean) · 123 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FlipRatio.odds`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean#L6) | — | — |
| [`FlipRatio.curvature`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean#L11) | — | — |
| [`FlipRatio.vertex`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean#L20) | — | — |
| [`FlipRatio.fourth`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean#L28) | — | — |
| [`FlipRatio.exposure`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean#L37) | A common positive rate of exponential readout changes the constant term of the inverse response. The cosine mean is an input here. | — |
| [`FlipRatio.timers`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean#L48) | Race one, two and three independent readout timers. | — |
| [`FlipRatio.units`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean#L55) | — | — |
| [`FlipRatio.single`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean#L64) | One-rate ambiguity with a symmetric two-state jump model. | — |
| [`FlipRatio.linear`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean#L73) | A fixed jump rate gives zero second difference. | — |
| [`FlipRatio.test`](../papers/memory-2026-12-23/Memory-Timers/FlipRatio.lean#L83) | The inputs are ideal mean ratios and three inverse transfer rates. The dynamics producing that quadratic and the timing mixture are separate. | — |
