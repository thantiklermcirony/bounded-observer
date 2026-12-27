# R286 · When the source and the observer use the same rule

**Local research edition · 27 December 2026 UTC**

[Interactive comparison](index.html) · [Return theorem](Return.md) · [Test design](Trial.md) · [Independent reader](Comparison.md) · [Controller](Controller.md) · [Lean](Record.lean) · [Replay](Checks.md)

A carrier starts in a known state, visits two finite stores in succession, and leaves. Both stores use the same charge-conserving operation. When can the carrier come back perfectly unchanged, over and over?

Under the stated two-contact amplitude condition, the sending amplitudes are fixed up to phase choices. The receiver still has a real freedom. For the matched reflection, one entangled state returns every blank. In this model a **guaranteed** perfect return at the first contact pair forces the joint state to return unchanged too. A single lucky observation does not establish that guarantee.

## Keep all initial charge readings the same

| Two five-level stores | Probability the first carrier returns unchanged |
|---|---:|
| Matched joint state | 100% |
| Same joint charge distribution with the relative phases removed | 41.881% |
| Only the central amplitude changes sign | 24.104% |
| Original matched state, different receiving behavior invisible in blank emission | 33.505% |

These are calculated probabilities. The [five-level proposal](Trial.md) specifies how to test them. It gives an exact decision rule under a stated calibration allowance.

## Separate the two experiments

* **Joint preparation.** A supplied correlation can restore an incoming carrier. At fixed width four, seven rounds suffice to reject all orthogonal states of the right total charge with 95% probability. A wrong total can take 50 rounds for this detector. Both integer thresholds are checked. The deadlines grow quadratically and cubically respectively.
* **Independent preparation.** The prior unlimited reference can be replaced by an explicit finite emitter for the exact zero-false-alarm problem. The best guarantee transfers when the reference half-width covers the rival width plus the reader width. Below that margin some tests fail to transfer. [See the counterexample](guard.txt).
* **Memory accounting.** A reversible design uses logarithmically many live bits or qubits including its clock, with no new scratch tape at every step. It transfers obsolete information into outgoing carriers. Its explicit time constants are large. [See the costs](oscillator.txt).

## Scope

The work assumes quantum amplitudes, charge conservation, a ladder of levels, a shared interface, ordered contacts and exact controls. The same-interaction result also assumes equality of short path amplitudes. These constitute a finite mathematical model. It has no laboratory confirmation and gives no derivation of the particle spectrum, spacetime, gravity or experience.

The next physical question is whether one can infer the short-path rule and the receiving operation from independent measurements with finite precision. A device can pass every blank-emission check and still give the wrong return. That failure is preserved here.
