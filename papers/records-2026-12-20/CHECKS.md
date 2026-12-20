# How to check the collection

[Reading order](README.md) · [Results](FINDINGS.md) · [Proof statements](PROOFS.md) · [Provenance](NOTICE.md)

Use a full checkout with Python 3.11 or later. Leave assertions enabled. The first command needs only the standard library and writes its trial output to a temporary folder.

~~~sh
python -B papers/records-2026-12-20/verify.py
~~~

The [checker](verify.py) verifies the inventory, relative links, paper hashes, original manifests and the exact match between 17 ZIPs and their 1,004 unpacked members. It checks the separate launch packet, the stored proof reports, the copied clock data, the five spectrum examples and the direction and size of the primary Kingston results. The [earlier study check](../../experiments/2026-12-18-records/CHECKS.md) covers A01–A03 and their original materials.

## Try the spectrum reader

In a fresh working copy of [T13](13-seven/source/README.md), run the following from its `source` folder. Choose an unused output path.

~~~sh
python spectra.py spectra.csv trial.csv
~~~

Compare with [readings.csv](13-seven/source/readings.csv). The five cases include two exact conditional matches, a resolved split, overlapping error intervals and uncertainty about the sign. A zero error bound asserts exact data. The program cannot tell whether a missing mode went unobserved.

## What was replayed for this edition

| Evidence | Result | Scope |
|---|---|---|
| [E01–E05 report](replay-early.txt) | 51 regenerated outputs matched their archived bytes. | Selected echo logs, Landsat examples, scores, paired tables and hardware reductions. The forest fits and full echo enumeration were outside this replay. |
| [T01–T13 report](replay-theory.txt) | 86 scripts with stored logs produced 204 exact matches. | 86 logs, 79 generated CSVs, 38 circuit files and one determinant on this installation. Two fixed input files remained unchanged. |
| [Original proof reports](PROOFS.md) | 566 entries, 554 distinct names. | The routine release check compares archived reports with source locations. A separate compilation replay is recorded below. |
| [18 December supplement](../../experiments/2026-12-18-records/CHECKS.md) | The earlier offline replay passed. | 380 files in the existing inventory. The tests reuse supplied material. |

Use a separate copy of each archive when regenerating outputs. Some original scripts overwrite tables. For the archive studies, start with [local echoes](../../experiments/2026-12-19-measurements/local-echo/source/README.md), [choosing the next experiment](../../experiments/2026-12-19-measurements/choice/source/README.md), [handover and compression](../../experiments/2026-12-19-measurements/handover/source/README.md) or [Kingston](../../experiments/2026-12-19-measurements/reset/source/README.md). Their commands distinguish replay from extracting new data. The original PDFs have been kept byte for byte. Regenerating them can change fonts, timestamps and layout.

## Check the mathematics separately

**[Compilation replay, 20 December](lean-replay.tsv).** All 71 module copies ran from their original archive sources in temporary directories on the preparation machine. Each exited successfully. The printed names and axiom lists matched the archived reports for all 566 entries. T11 and T12 share the same Ladder source. Dependencies used the installed One Law build and pinned Mathlib cache. This was a local Lean check using existing dependencies. It does not rebuild those dependencies or formalise the papers in full.

The [programme proof directory](../../proofs/records.md) indexes the supplementary files alongside the earlier libraries. The [per-study reports](PROOFS.md) show the exact subset with printed dependencies. Keep the model folders separate because module names repeat. A search entry is a pointer to a statement.

The kits use Lean 4.37.0-rc2 and Mathlib revision `6ab08a033f29692d52a38863426c26b85ddbd89e`. Consult each kit for local imports and build order. [T01](01-echo/source/README.md) uses the existing One Law build. [T05](05-return/source/README.md) supplies the needed dependency sources. Initial dependency setup may need the network. For the most recent three files run in a fresh copy of `13-seven/source` with elan installed.

~~~sh
lake update
lake exe cache get
lake env lean Coast.lean
lake env lean Streams.lean
lake env lean Flux.lean
~~~

Compare the printed names and axioms with the three reports. In particular, the six-query lower bound and the differential geometry still require review on paper. The [main repository checks](../../PUBLISH.md) cover the other libraries separately. These replays test reproducibility on the supplied examples. They do not establish unique explanations, independent experimental replication or a physical derivation of all the assumptions.

## Preservation

[MANIFEST.sha256](MANIFEST.sha256) gives repository-relative paths for every release file in the two new dated directories apart from the manifest itself. It also covers this checker. The earlier 18 December collection retains its own inventory. The signed files inside the originals keep their exact bytes. A substantive revision should get a new dated edition and a record of what changed.
