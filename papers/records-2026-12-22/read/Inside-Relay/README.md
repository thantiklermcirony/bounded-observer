[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Relay/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What does it take for a clock to write a record?

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Ongoing research**

[Try the experiment](../../collection/00-RELAY.html) · [Eight-page paper](../../collection/Inside-Relay/Clock-writes.pdf) · [Derivation](Proof.md) · [Single Lean theorem](../../collection/Inside-Relay/RelayLaw.lean#L100) · [Two-system theorem](../../collection/Inside-Relay/RelayLaw.lean#L112) · [Reproduce](Checks.md) · [Programme map](../../collection/00-EXPLORE.html)

Give a machine a bit. It has one tick to copy the bit into a blank register and one more tick to return to the start. Three machines pass. **How could an observer inside this apparatus tell which mechanism did the work?**

Stop halfway on fresh trials. Measure the source, receiver and clock together. Count how often the source still holds its original value and the other two both read 1. Subtract the result for input 0 from the result for input 1.

| Device at half a tick | Input 1 | Input 0 | Difference |
|---|---:|---:|---:|
| Minimum preparation cost | 50% | 0% | **50 percentage points** |
| Pairwise design A | 25% | 0% | **25 percentage points** |
| Pairwise design B | 50% | 25% | **25 percentage points** |

At one full tick all three give 100% and 0%. The first and last machines match on input 1 even halfway through. That is why it takes a second input to see the distinction.

The [proof of both curves](../../collection/Inside-Relay/TwoRead.lean) covers a finite, closed, time-independent apparatus with fixed ports and perfect outputs. The pair class requires a complete return in two ticks at its least possible energy range. The comparison class minimizes relative entropy to the equilibrium state of the same generator under a specified range and dimension. Each cost refers to the initial mixture of equally likely source values. It stays constant during the tick.

## What the result settles

- **A blank has a price.** At finite energy range, unused directions in a device still carry equilibrium weight. With a fixed preparation rank there is an exact positive surcharge. [Bound and construction](Proof.md)
- **Price alone cannot specify a record.** One choice of energy levels and preparation cost can realize any finite table of outputs. Copying, systematically giving the wrong answer and ignoring the source can tie. In fixed physical coordinates, changing the table changes the interaction. The [numerical construction](../../collection/Inside-Relay/receiver.py) checks both source values on the same machine.
- **The interaction matters measurably.** Every sum of pair interactions has strictly higher preparation cost for this exact copying task. For two readings, a pairwise machine that also resets needs twice the minimum energy range of an unrestricted one at the same tick duration. It can attain that wider threshold. Even as an approximation, its generator must be at least π/4 away from the optimum in operator norm times the step. [Separation proof](../../collection/Inside-Relay/PairGap.lean)
- **Several readers make a stronger demand.** If every one must distinguish every time locally, count the fewest interaction terms that can reach all of them. The minimum occupied energy range times the tick grows by that factor, with equality for independent groups. The proof in [sections 6–8](Proof.md) and [numerical checks](../../collection/Inside-Relay/many.txt) extend beyond the current Lean theorem.

## How this bears on a single foundation

The [first law](../../collection/One-Proof/InsideKernel/Law.lean) constrains the signed exchange readings of arbitrarily many identical paths. The finite matrix representation follows. The [earlier clock paper](../Inside-Odds/Proof.md) asks which energy gaps are compatible with ordering populations on independent copies. The present paper uses that motion for the clock, source and memory together.

The [single-system theorem](../../collection/Inside-Relay/RelayLaw.lean#L100) now reaches the exact probability contrast and the minimum generator separation in one formal statement. Open the definitions of report and predictions to see the conditions. One theorem can contain an implication whose physical premise still needs explanation.

| What the mathematical chain needs | Status |
|---|---|
| Complex readings on composable, reversible-in-order operations and exchange positivity | Starting mathematical structure |
| Finite matrix trace description | Follows within that structure |
| Faithful equilibrium mark, aligned candidate energies, independent copies, ordered gap and no energy-lowering block swap | Additional conditions |
| Logarithmic relation between equilibrium and energy gaps | Deduced up to scale and offset |
| Use of this generator for physical evolution, specified ports, readability and preparation | Additional conditions |
| Lower bound, sharp writer, coupled changes, exact contrast and finite distance | Proved with the corresponding conditions |
| A rule selecting which labelled interaction the world realizes | Open. Equilibrium spectrum and preparation cost together are insufficient |
| Universal particle content and constants, continuum geometry and gravity, emergence of life and experience | Open in the unified derivation |

This is the point at which the early negentropy idea meets a counterexample. A scalar can say how far the starting state lies from equilibrium while leaving every possible message available. To constrain the dynamics further we need to know **which operations on one part leave records that other parts can actually use**.

A next test should keep the ports fixed and reuse the same generator for several observers. Compare candidate devices on independent interventions, including records used to correct later actions. A proposed additional rule earns its place if it rules out a rival that agrees on the old data, predicts a held-out reading and does not put the desired message into the premises. A requirement simply saying that the record be correct would assume the property at issue.

## Read or repeat

1. [Start with the comparison](../../collection/00-RELAY.html). Switch between the minimum and Pair B at halfway. Move the slider to the endpoint.
2. [Read the paper](../../collection/Inside-Relay/Clock-writes.pdf) for the mathematics. [Tests and failure cases](Tests.md) give the laboratory design, a test without perfect return and a bound for imperfect measurements.
3. [Inspect the 90 theorem declarations](Checks.md), simulated results and reproducibility instructions. The archive includes the preceding [clock](../../collection/00-ODDS.html), [two-way influence](../../collection/00-ATLAS.html), [reach](../../collection/00-LOCAL.html) and [reconstruction](../../collection/00-OPEN.html) editions.

No physical measurements or independent scientific review are claimed. The test discriminates specified devices within quantum mechanics. It does not decide between the entire programme and established physics.
