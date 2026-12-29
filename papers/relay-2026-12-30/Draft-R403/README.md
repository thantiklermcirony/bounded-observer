# What an unread clock can remember

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Research draft**

[Six-page paper](Unread.pdf) · [Interactive demonstration](index.html) · [Programme overview](../Where-we-stand-R403.md) · [The two-clock theorem](../Draft-R402/Route.md)

## The central experiment

Read both binary signs each time on a four-tick cycle. A classical device with sixteen internal states can reproduce every adaptive record in the example. Now keep the same two qubits and the same tick but read only the first sign at certain steps. The predicted record can exceed the capacity of **every fixed finite classical state count**. Even the stopping instruction can come from the answers themselves.

This is an ideal comparison of resources. State counts include persistent information available to the device. A separate controller supplies the prescribed operations and does not feed its trial record back. A continuous classical direction is enough to reproduce the probabilities. An observed finite sample can only test a specified model with a stated tolerance.

## Reading order

| Question | Result and scope | Reproducible calculation |
|---|---|---|
| What can be learned by reading together? | [History](History.md) determines the complete transition law for arbitrary initial states after the first joint read. Independent clocks pass every isolated sign test in one example. | [Code](parity.py) · [Log](parity.txt) |
| How many classical states do complete records cost? | [Ticks](Ticks.md) gives the exact four-times-period rule for two representative signs in the three-frequency example. It also treats time-continuous Markov alternatives with a rate cap. | [Code](ticks.py) · [Log](ticks.txt) |
| Does the cost survive measurement error? | [Grid](Grid.md) gives eight finite scores and a sufficient noise allowance uniform in the period, with long waiting windows. | [Code](grid.py) · [Log](grid.txt) |
| What survives between incomplete reads? | [Partial](Partial.md) derives a two-vector description, a finite setting test and the closure of attainable directions. | [Code](partial.py) · [Log](partial.txt) |
| Can two schedules suffice? | [Spin](Spin.md) uses a four-tick cycle, retries and an independent stopping coin. Failed attempts appear in the cost. | [Code](spin.py) · [Log](spin.txt) |
| Can the answers decide when to stop? | [Stop](Stop.md) gives a finite weighted test, with a bound even if a classical rival controls stopping. It requires long coherent sequences. | [Code](stop.py) · [Log](stop.txt) |
| Is the example an accident of one spectrum? | [Whole](Whole.md) derives a finite periodic grid and two incomplete instructions for every pair in the minimal family of order at least two. Its short mean protocol relies on rare tail probabilities. | [Code](whole.py) · [Log](whole.txt) |
| What is forced if the instrument is unknown? | [Mode](Mode.md) extracts a rotating two-level algebra in a normalized continuation channel from exact terminal probabilities. A pair of filters shows which survival information the two sequences omit. | [Code](mode.py) · [Log](mode.txt) |
| When can joint records recover the generator? | [Inverse](Inverse.md) relates conditional covariance to the first influence and shows how resetting a hidden switch can reproduce the joint probabilities. | [Code](inverse.py) · [Log](inverse.txt) |
| How far can such clocks extend? | [Loops](Loops.md) proves the two-group law, station caps and hidden dimension bounds. | [Code](loops.py) · [Log](loops.txt) |
| Can those clocks agree around odd cycles? | [Tests](Tests.md) bounds a four-reading score with a second two-pulse protocol. [Parity](Parity.md) gives a sharper maximum for the specified Clifford family. | [Protocol](tests.py) · [Log](tests.txt) · [Graphs](cuts.py) · [Log](cuts.txt) |

## Assumptions and failure cases

The forward construction uses finite quantum mechanics, a common generator, a fixed time unit and specified measurement operations. The graph theorem additionally requires full influence on each selected link and the fewest receiving frequencies compatible with onset. The terminal reconstruction starts separately with repeated use of an unknown finite quantum instrument. Neither argument selects the dynamics of the universe. The examples in Inverse and Mode show limits of the conclusions.

## Machine checks

| Lean source | Coverage | Reports |
|---|---|---|
| [Loops.lean](Loops.lean) | Path and parity identities, four-time expansion and finite-coordinate triangle bound | [9](Loops-log.txt) |
| [History.lean](History.lean) | Projecting by two commuting conjugations and deriving the transition coefficient | [4](History-log.txt) |
| [Spin.lean](Spin.lean) | Projection collision, geometric bound, arithmetic and nonreturn | [5](Spin-log.txt) |
| [Stop.lean](Stop.lean) | Two telescoping identities, additive projection argument and 16-state constant | [4](Stop-log.txt) |

The remaining operator, spectral, probabilistic and physical arguments are written mathematics. The calculations are synthetic. No laboratory trials or independent review have been performed.

## Replay

Extract the whole edition to preserve sibling links. In a trusted directory with Python assertions enabled, use

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

The [verifier](verify.py) checks [file hashes](SHA256SUMS.txt), links and 22 saved Lean reports. The numerical option compares all twelve calculation logs. The Lean option recompiles all four sources. The reference system used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, Lean 4.37.0-rc2 and Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e. Use an existing built copy of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal). Text logs can be sensitive to library versions.

The [paper source](paper_source.py) uses Python 3.12 and ReportLab with the Cambria and Calibri files named in the source. Supply the font folder as its argument in a separate working copy. The PDF is included in the hash checks. The interactive demonstration runs offline with no network requests.
