# Reproducing the 22 December edition

[Guide](README.md) · [Reading order](ORDER.md) · [Proof directory](PROOFS.md) · [Manifest](MANIFEST.sha256) · [File index](catalog.json)

Use a full checkout, preferably at a short path on Windows. Each study keeps its own imports and numerical inputs. Run the following from the repository root with Python 3.12 and assertions enabled.

    python -B papers/records-2026-12-22/catalogue.py --check

This verifies the catalogue, every file in this edition against the outer manifest, and local document paths. The combined Lean index checks the 17 duplicated prerequisites against the original files. It labels the additional Delayed.drift from Rescue-Window separately from the older declaration of the same name. The manifest excludes itself and Git attribute files. Nested historical manifests have their original roots. The site build checks the duplicated PDF bytes. The [interactive edition](https://thantiklermcirony.github.io/bounded-observer/records.html) uses published copies whose source links lead to GitHub. The collection originals retain offline navigation. For the entire project offline open [the repository library](../../docs/library.html).

## Results repeated for publication

- Verified the 2,418 files supplied by the final clock archive against the corresponding local originals before adding the companion studies. The original downloadable working archive had SHA-256 `bc28e5bbb9d7e0a3eaaba27843df2e0d02ac675baa0b08da0131646ac1a5f818`. The expanded public folder has its own manifest.
- From [Inside-Relay](read/Inside-Relay/Checks.md), ran the numerical checks and the previous-edition option back through the integrated sequence to Selection-Clock. The recursive numerical option does not run every optional external dataset or every earlier chapter. Ran the final 23 Lean files against the pinned toolchain with earlier compiled prerequisites. Each of 90 printed axiom reports matched the recorded text. This is a local check, separate from the main repository Lean workflows.
- Replayed all ten [Flat-Limit checks](read/Flat-Limit/REPLAY.md) using the pinned inputs. Rechecked [three source-range Lean files and four numerical outputs](read/Precursor/README.md). Compared the [triangle and volume calculations](../internal-record-2026-12-21/README.md) to their archived outputs.
- The [companion critique](read/Referee-Audit/README.md) preserves scientific objections and their tests. Editorial context and private rating tables are omitted. The public copy has an updated manifest. The [archived clock and correction plan](read/Selection-Clock/Release.md) refers to the preceding working package.
- External raw data, private assessments and private manuscript copies are outside this release. Consult [source attribution and manuscript locations](read/Collective/Sources.md), the study-specific input and licence notes and the [earlier notices](../inside-2026-12-20/NOTICE.md). The earlier ninth-tick paper is included as a companion to keep its original research links functional.

## Deeper checks

For the latest sequence, use the exact compiler and Mathlib revision in [the clock instructions](read/Inside-Relay/Checks.md). With the specified dependencies available and the working directory set to collection/Inside-Relay, run

    python -B verify.py
    python -B verify.py --previous
    python -B verify.py --rebuild

The final option recursively compiles the research chain. It is distinct from rebuilding only the last study with cached prerequisites. For C01–C52 see [the chapter audit](collection/Selection-Clock/audit.txt) and [instructions](read/Selection-Clock/Checks.md). Use the guide in each section for standalone checks. Many names repeat across studies and dependency snapshots. Keep the individual environments separate. A local proof receipt certifies a particular mathematical statement in its stated environment. It does not certify the physical assumptions, experimental implementation or the programme as a whole.

## Maintenance

Keep dated sources and original evidence intact. The catalogue covers all files under collection. The read directory contains a GitHub formula rendering of each Markdown source. It is generated and checked against the dated text. Relative source links are adjusted for this directory. Use the original collection folders to run calculations. The companion script builds the guide, proof list, machine-readable index and outer manifest. During preparation only, omit the check flag to regenerate those outputs. Corrections to the scientific release belong in a new dated directory.
