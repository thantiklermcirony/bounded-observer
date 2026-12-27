[Reading edition](../README.md) · [R298 overview](../R298.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R298/README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html)

# R298 · What the third reading reveals

Daniel John Murray · Bounded Observer · 27 December 2026 UTC · Research in progress

[Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html) · [Lean proof](../../../papers/relay-2026-12-28/Inside-R298/Record.lean) · [Dependency report](../../../papers/relay-2026-12-28/Inside-R298/Record-log.txt) · [Replay instructions](Checks.md)

**Do the odds of losing energy in one packet equal the product of the odds for two smaller packets?** We can test the rule without imposing the mixing between contacts used in R297. The result depends on how the device evolves and what the observer can read.

## Start with a number

In one finite example, both split legs give emission probabilities $`22.5\%,33.75\%,5.625\%`$ at one, two and three contacts. Multiplying their odds predicts a direct probability of **0.354%** at the third contact. A coherent direct device fitting the first two values exactly must give **at least 21.180%** at the third.

Let the device adjust all three readings. It must still miss one by at least **3.25895 percentage points**. An explicit device attains the optimum. [Move between the fits](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html) or [read the bound](Robust.md). These are mathematical predictions for specified inputs.

## The route through the results

| What can the observer check? | Conditional result |
|---|---|
| [Two early readings](Early.md) | A generator width of at most $\pi/2$ per step on all three coherent devices rules out two passes with positive direct emission. The paper gives the exact threshold at each positive direct odds value. |
| [A finite series of readings](Cycle.md) | After enough exact passes, the direct device must have a perfect return. With all active split gaps strictly below $2\pi/3$, only zero direct emission can pass indefinitely. A three-cycle at equality can fool every whole-tick comparison. |
| [Finite discrepancies](Robust.md) | Three readings can suffice with unresolved phases. A longer test covers any two active split signals strictly inside the stated arc. |
| [One fixed channel with hidden components](Modes.md) | Even every forward reading can agree with a different set of dimensions. A matched reverse preparation distinguishes the two devices. |

The core issue is which information survives the measurement protocol. An accurate clock need not sample the right times. An unobserved sector can change the number of states inferred from otherwise exact data.

The 17 Lean statements cover selected steps in the phase and discrepancy proofs. The remaining arguments and numerical checks are itemized in [Checks](Checks.md). Whether the gravitational problem supplies these preparations and measurements is open. No experiment on a physical body is claimed.
