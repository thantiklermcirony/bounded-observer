# R561 · Can a record survive the world that carries it?

**Bounded Observer · 2 January 2027 · Local research edition · Open for review**

One crossing can keep a message perfectly while concealing every clue about the route. A message can survive going out and back indefinitely yet lose a letter on the eighth step forward. These facts separate keeping a record, measuring motion and finding a destination.

## Start with the shortest argument

1. **[A cost in the proposed dynamics becomes a record test](Records.md).** Forget which door was used. The six-step cost of [R560](../Draft-R560/Microscopic.md) vanishes exactly when a full classical alphabet can cross in one use without error. [Earlier work](prior/TriplePrior.md) identifies the older invariant behind the formula.
2. **[How long is long enough?](Horizon.md)** For the same memoryless channel in series, perfect distinguishability of all $q$ letters at step $q$ implies a basis of letters permuted forever. At $q-1$ the conclusion can fail. [Error bounds](Stability.md) quantify what a small defect actually tells us.
3. **[How a wave reads the lifetime of a record](Lifetime.md).** For independent choices of doors out and back, survival is a binomial average of signed coherent return amplitudes. There is a conditional range of times when the wave sees motion while the record is almost intact. [Finite runs](Slow.md) show a different regime.

## What can the traveler do?

| Question | Result and price of the result |
|---|---|
| Can a closed traveler ignore the route? | [Fixed dimension fails](Closed.md) for generic weak noncommuting moves with vanishing worst-route variation at fixed scaled duration. Free fresh random controls change the answer. |
| How much extra memory suffices? | [A lossless reader](Carrier.md) with arbitrarily slowly increasing slot count preserves a coarse distinction given one interaction per move and an initial probe. [Prior methods](prior/Prior.md). |
| Can it recover every integer destination? | [Even unlimited memory](limits/Resolution.md) has worst-route success of order $R^{-4}$ at the specified horizon of $R$ moves. |
| Can it name the doors without a map? | [Calibration](symmetry/Calibration.md) and [orientation](Orientation.md) need replayable tokens. Generic incidence up to reversal uses order $1/\epsilon$ queries in the construction. Resolving direction takes order $1/\epsilon^2$. |
| Which walk produces the signal? | [Returning amplitudes](Walk.md) come from two reflections. [Selection](Selection.md) explains why a fixed identical symmetric scatterer must have the reflection phase for the specified nonvanishing transfer. |
| Did simulations find the predicted regime? | [The half-or-zero limit](Half.md) assumes the R560 equilibrium asymptotic and a traceless probe. [Four short simulations](Slow.md) did not establish it. One phase control stayed active. |
| Did hiding one end fix the earlier instability? | [The mirror check](Mirror.md) finds a negative tail in the simplified weight despite its good short tests. The interacting weight remains unresolved. |

## What was verified

Six Lean files report 29 declarations. [Contraction](ThreeCopies-log.txt), [exchange algebra](Alphabet-log.txt), [stopping induction](Horizon-log.txt), [reflection recurrence and powers](ReturnSignal-log.txt), [reader estimates](Circulation-log.txt) and [resolution estimates](limits/Prefix-log.txt) cover specific parts of the proofs. The spectral arguments, quantitative coding theorem, asymptotics and physical interpretations remain written arguments for independent review. No experiment on nature or external human review is claimed.

Keep Draft-R560 beside Draft-R561. The archive includes both. The earlier [verification instructions](../Draft-R560/Checks.md#replay-locally) still apply. From Draft-R561 run

~~~text
python -B verify.py --strict
~~~

This checks both file manifests when present and replays 16 Python programs including four finite chains. The [data note](states/README.md) explains the saved arrays. Local checks used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 on Windows with single-threaded BLAS. Omit --strict to see floating differences across platforms. The --exact option runs the two integer and rational checks. Do not use optimized Python, which skips assertions.

For the formal parts use Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that Lake directory run

~~~text
lake env python -B /absolute/path/to/Draft-R561/verify.py --strict --lean
~~~

The verifier invokes Lean with warnings treated as errors and compares axiom reports. The [replay log](../R561-replay.txt) is for this edition.

## Where the argument stops

Many dynamics preserve the same letters. The number and distribution of doors, quantum channels, scattering resources and equilibrium weight are inputs. No spatial metric was needed for the record criterion. Physical spacetime, gravity, observed matter and constants, cosmological history, life and subjective experience still require explanations.

The next test joins more than two sites. Can **one physical alphabet be used everywhere** without an external map? A rule preserving letters independently on every edge may still disagree around a circuit.
