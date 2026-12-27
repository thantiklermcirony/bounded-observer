# R287 · What can five cells tell us?

27 December 2026 UTC · Bounded Observer research in progress

[Interactive comparison](index.html) · [Mathematical paper](Forecast.md) · [Proposed trial](Lab.md) · [Reproduce](Checks.md)

A finite observer sees what a device emits. Can a short observation ever determine what it will emit over an arbitrarily long interval?

For one family of stationary quantum sources, **a single kind of short test fixes every finite output state if its true rejection probability is zero**. Even a very small nonzero rejection rate changes the answer. This distinction holds with no bound on the actual device's hidden memory.

## The route through the result

1. [How short?](Forecast.md) On a target with five internal levels, five cells suffice. A cycling rival passes every shorter test that always accepts the target. For a target with three levels it takes four cells. The proof works for all widths.
2. [How accurate?](robust.txt) At fixed target width the worst discrepancy in an event on n consecutive cells scales as the square root of n times the local rejection probability, capped at one, up to width-dependent constants. An example agrees on every bit count and still becomes nearly perfectly distinguishable over time.
3. [What does a simpler reader see?](Records.md) A short list of interference comparisons and two forbidden runs picks out mixtures of entire stationary laws. The order in which the path first discovers levels is what survives on finite intervals. A hold rate at its lower endpoint selects one width.
4. [What follows inside?](Hidden.md) Under an additional conserving finite-store model with no hidden outputs, the comparisons give an internal decomposition even with many states at each charge. The preceding output result needs none of those implementation assumptions.
5. [What could be tested?](Lab.md) A proposed reader certifies the original central 100 cells in a specified experiment. The plan uses 2,000 independent preparations of 966 cells. The measurement is destructive. No laboratory trial has run.

## Why this matters to the programme

R286 required a rule about equal amplitudes on unseen paths. R287 replaces that premise for the stationary emitted state with tests on accessible cells. It identifies an exact boundary between what counts alone can tell us, what interference adds and what remains unknowable from this experiment.

The argument assumes quantum mechanics, an ordered stream, fixed measurement conventions and stationarity for extrapolation. It does not determine a device's response to a different input, guarantee predictions after rare histories, select the physical substrate or derive spacetime and gravity. The main results are paper proofs. [Lean](Record.lean) checks 37 selected statements. The [evidence map](Checks.md) separates these from the calculations and proposed measurements.

The next question is what extra intervention lets a finite observer predict a device's response when the observer sends something back.
