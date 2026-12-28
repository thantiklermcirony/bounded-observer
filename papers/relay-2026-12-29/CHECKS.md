# Reproducing R334–R362

[Guide](README.md) · [Argument](R334-R362.md) · [Ledger](R334-R362-checks.txt) · [Collection inventory](COLLECTION-SHA256SUMS.txt) · [Verifier](verify.py)

## Check the download

Extract the whole collection, retaining the directory names and original line endings. Open this directory in a terminal. Use Python 3.11 or 3.12 with assertions enabled. The integrity check uses the standard library. The portable replay also needs NumPy for the [R356 two-spin calculation](Inside-R356/order.py#L44).

**Correction on 29 December 2026.** The [first guide](https://github.com/thantiklermcirony/bounded-observer/blob/8c3dd31a7cb39c9b97933a6bb804a907f257c34f/papers/relay-2026-12-29/CHECKS.md) omitted this dependency. This correction affects the instructions and collection digest only. The archived studies, their individual checks and their results are unchanged.

```sh
python -B verify.py
python -m pip install numpy==2.3.5
python -B verify.py --portable
```

The first command verifies the collection and original edition manifests, 36 directory manifests, linked files, 31 archive digests and every archived file against its unpacked counterpart. It checks the saved Lean axiom reports and theorem counts against their source files. It checks file destinations for local Markdown links and HTML references. It skips external addresses and anchors. The second command additionally runs the 27 study verifiers and two companion verifiers that offer portable checks. Allow several minutes. These commands inspect saved Lean results. Compilation, full numerical calculations, reproducing figures and checking the interfaces use the procedures in each study.

## What to count

| Coverage | Lean files | Named declarations with saved reports |
|---|---:|---:|
| R334–R360 and companions, counting each source once | 142 | 1,885 |
| R361 review draft | 4 | 28 |
| R362 review draft | 4 | 32 |
| Total, counting each source once | 150 | 1,945 |

The [original Local.lean](Six-comparisons-R334/Local.lean) and its six reports also appear in [R335](Inside-R335/Local.lean) so it can run on its own. The inventory preserves those files and counts their contents once. Historical archives include reference directories for replays. Their copies do not add to these figures. A Lean declaration can supply one step in a written argument. The status of a physical premise requires separate assessment.

## Follow an individual result

* [Study index and replay logs](README.md) · Read the matching Checks.md before installing numerical libraries or running a formal build. The [input comparison](Input-R344/README.md) and [retained bit](Tally-R349/Checks.md) have separate checks. The [two-copy calculation](Two-copies-R343/Pair.md) has three files covered directly by both higher-level manifests.
* [R361 methods](Draft-R361/README.md) · Reproduce the standalone script reports and compile the four Lean modules in the documented order.
* [R362 methods](Draft-R362/README.md) · Keep Draft-R361 alongside Draft-R362. Compare the output of the numerical and browser checks and the new build against the [saved replay](R362-replay.txt). The two trial designs use different settings and different records. The scorers include synthetic fixtures.
* [Source data and terms](Inside-R341/Sources.md) · [R345 figure extraction](Inside-R345/Experiment.md) · [R347 comparison](Inside-R347/Bethke.md). These are retrospective analyses of published results. No new physical trials are reported here.

## Provenance

[Local-edition.md](Local-edition.md) is the original README.md in the [edition manifest](EDITION-SHA256SUMS.txt). The verifier maps that single filename back for comparison. The dated research files, local status labels, historical overviews and original receipts retain their wording. The public guide, synthesis, verification instructions, inventory, ledger and collection verifier surround those originals. The two most recent contributions are checked review drafts. They do not yet have individual study archives.
