# The Bounded Observer · What does it take to keep a record?

**Daniel John Murray · Ongoing research · 22 December 2026**

[Open the interactive library](https://thantiklermcirony.github.io/bounded-observer/records.html) · [Reading order](ORDER.md) · [Proof sources](PROOFS.md) · [Checks](CHECKS.md) · [Earlier research](../../docs/reading-order.md)

Three machines copy the same bit and reset. Stop halfway. One produces the same signal as the cheapest machine even though it uses different interactions. **The control input exposes the difference.**

[Try the two inputs](https://thantiklermcirony.github.io/bounded-observer/records/00-RELAY.html) · [Eight-page paper](collection/Inside-Relay/Clock-writes.pdf) · [Exact assumptions](read/Inside-Relay/Proof.md) · [Error bounds and counterexample](read/Inside-Relay/Tests.md)

| Halfway through a tick | Input 1 | Input 0 | Difference |
|---|---:|---:|---:|
| Minimum preparation cost | 50% | 0% | 50 percentage points |
| First pairwise design | 25% | 0% | 25 percentage points |
| Second pairwise design | 50% | 25% | 25 percentage points |

Each column measures the probability that the source still holds its initial value and that the receiver and clock both read one. The finite model specifies a static generator, fixed ports and perfect scheduled readings. The pairwise comparison imposes a full return at its minimum spectral width. The cost is relative entropy to equilibrium. No physical experiment is claimed. A [wider counterexample](collection/Inside-Relay/halfway.txt) preserves both endpoints and breaks the intermediate prediction.

## Follow the argument in either direction

| Question | What follows and where it stops |
|---|---|
| What is the starting law? | [Exchange positivity](collection/One-Proof/InsideKernel/Law.lean#L107) constrains complex return weights on composable trips with reversal. A finite matrix trace representation is [equivalent](collection/One-Proof/InsideKernel/Law.lean#L257). The trace determines the size. A spacetime metric is absent from this theorem. |
| Can an observer identify the dynamics? | [Reconstruction](read/One-Proof/README.md) specifies when controlled path comparisons distinguish descriptions up to equivalences. [A counterexample](read/One-Proof/Counterexample.md) shows why fewer controls can fail. |
| Can a reader use its own clock? | [Matter](read/Inside-Matter/README.md), [return of resources](read/Inside-Cycles/README.md) and [shared timing](read/Inside-Reuse/README.md) test different physical demands. [Reach](read/Inside-Local/README.md) and [reverse influence](read/Inside-Atlas/README.md) require stated access and dynamics. |
| What does a blank cost? | [Clock memory](read/Inside-Odds/Proof.md) sets an exact floor under an equilibrium generator. [Unused space](read/Inside-Relay/Proof.md) raises it at fixed rank and width. Different interactions can tie at that price while one copies the source and the other ignores it. |
| Do the old dynamics survive? | [Historical inputs](read/Collective/Sources.md), [negentropy](read/Collective/Negentropy.md), [prediction](read/Locality/Peak.md) and [usable order](read/Selection-Clock/Work.md) distinguish a proposed rule, its assumptions and consequences. The choice of interaction remains open. |
| Where does geometry enter? | [Flat representations](read/Flat-Limit/README.md) are tested against specified comparisons. [Internal clocks](../internal-record-2026-12-21/README.md) require a coupling. [Gravity](read/Common-Cone/README.md) and [the sky](read/Forest/Survey.md) require additional physical models. [Range constraints](read/Precursor/README.md) apply to the supplied correlations. |
| Does the programme explain people? | [Learning](read/Learning/README.md) constructs a restricted correction problem. The [human studies](../inside-2026-12-20/02-emotion/README.md) need separate evidence. The origin of life, subjective experience and the role of emotion remain open. |

## The formal boundary

The [single-system theorem](collection/Inside-Relay/RelayLaw.lean#L100) includes the inherited reconstruction and conditional clock and writer results. The [joint theorem](collection/Inside-Relay/RelayLaw.lean#L112) treats two representations. Read the definitions of report and predictions in the same file. A representation alone does not supply a faithful equilibrium mark, accessible controls, independent preparations, the physical time generator or the required apparatus.

The [final clock study](read/Inside-Relay/Checks.md) has 90 locally checked theorem declarations in 23 files. The [multiple-reader extension](read/Inside-Relay/Proof.md) in sections 6–8 and the imperfect-device bounds in [Tests](read/Inside-Relay/Tests.md) are written arguments. The complete programme has yet to derive one universal dynamics, the particle inventory and constants, the actual cosmological history or conscious experience from its starting assumptions.

## How to read the edition

[Open the ordered table](ORDER.md). R01–R13 cover the latest sequence. C01–C52 preserve the earlier chapter labels. S01–S06 include the viability and geometry tests, responses to objections, the source-range supplement and the earlier ninth-tick paper. The [21 December note](../internal-record-2026-12-21/README.md) has its own files. The [original 39 studies](../../docs/reading-order.md) keep their public numbers.

The dated collection preserves successive working versions. Statements such as “local draft”, “previous edition” and “latest” inside a frozen chapter describe its preparation date. Use this page for publication status, [the register](../../docs/claims.md) for selected claims and [the correction](../inside-2026-12-20/CORRECTION.md) for the earlier area argument. The archive includes overlapping models and formal dependencies. Their counts do not measure independent discoveries. Independent review is open.
