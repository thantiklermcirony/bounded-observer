# Working on The Bounded Observer

This repository is the canonical entrance and branch registry for a research programme. Read the current mathematics before changing a scientific claim.

## Start here

Read [the current assumptions](docs/assumptions.md), [edition guide](docs/edition.md) and [machine guide](llms.txt). Keep one public entrance in README.md and site/index.html, one [proof directory](proofs/README.md) and one [Observatory](observatory/README.md). The Observatory JSON locates extensions. Keep the dated scientific sources where their manifests and imports expect them. New releases go in their own dated directory. Keep historical links out of the primary menu.

## Sources of authority

| Task | Source |
| --- | --- |
| Current operational framework | `papers/library-2026-10-12/papers/capstone.md` |
| A mathematical result | The relevant paper in `papers/library-2026-10-12/papers/`, with its premises |
| The One Law, its bets and its failures | `papers/one-law-2026-12-17/README.md` first, then `papers/one-law-2026-12-17/THE_ONE_LAW.md`, with its premises |
| What followed from it, and which of its sentences are overtaken | `papers/from-inside-2026-12-17/THE_FOREST.md` first, then `CORRECTIONS.md` and `WHAT_IS_LEFT.md` beside it |
| The comparison with quantum theory, the Standard Model and Einstein | `compare/README.md`. `compare/THE_VIEW_FROM_NOWHERE.md` is satire: only the theorems it names are claims |
| Identity and branch relationships | `docs/project-structure.md` and `registry/branches.json` |
| A new extension | `docs/branch-contract.md` |
| Publication and correction status | `papers/PUBLICATION_STATUS_2026-10-13.md` |
| Earlier composition theorems | Frozen `papers/capstone/`, version 2.1 |
| A registered claim's mark, test and loss condition | `registry/claims.json` (rendered at `docs/claims.md`) |
| A machine-checked statement, or a verdict on a proposed law | `formal/` and `formal/BoundedObserver/README.md`; for names that begin with `InsideKernel.`, `papers/one-law-2026-12-17/formal/` or `papers/from-inside-2026-12-17/formal/` |
| Historical claims and failures | `registry/atlas.csv`, `registry/legacy/` and `experiments/` |
| A component's scientific outcome | Its authoritative dated result, not a stale README |

## Claims and evidence

Use **[P]** for a proof under explicit premises or a checked cited theorem, **[D]** for a derivation awaiting checking, **[H]** for a hypothesis with a test and loss condition, and **[F]** for a falsified extension: a candidate rule proposed here, tested, and ruled out. An **[F]** entry keeps its own name and stays visible; it is never deleted, reworded into a success, or folded back into the claim it failed. A reason why a failed test may have been the wrong test is a new **[H]** logged beside it, with its own loss condition, and it buys nothing until it is run. Record numerical verification, software behavior and empirical outcome separately. A test that ran is not a universal promotion rule.

A claim is scoped by its actual model and operation class. Boundedness alone does not select all physics. Classical or general predictive-state applications need not use complex record premises. A physical interpretation requires its own bridge.

Distinguish projective/rank boundaries, supplied boundary data and spacetime horizons. Boundary attainment must use the resource and clock conditions of the stated dynamics. Do not turn a post-hoc numerical observation into a derived precision prediction.

## Preserve the record

The October snapshot and its manifest are frozen. Reproduce checks or builds in a separate working copy; `run_checks.py` writes receipts. A mathematical revision needs a new dated release, checks, PDF inspection and a new manifest. The same holds for `papers/one-law-2026-12-17/`. Its manifest names every file, and its locked predictions (`patterns/YEAST.md`, `patterns/CYANO.md`, `patterns/PREDICTIONS.md`) stay byte for byte as they are. `papers/from-inside-2026-12-17/` has a manifest of its own, written by `python papers/from-inside-2026-12-17/make_manifest.py` and checked with `--check`.

Keep v2.1 sources, original identifiers, failed tests and dated corrections. SSRN completeness review is not peer review. Proposed author corrections are not journal-issued corrigenda. Keep private author/editor materials, raw physiological recordings, credentials and deployment configuration out of public files.

The old atlas classifies earlier composition work. New branch membership is tracked separately; outside the C1–C4 conditions does not mean refuted or outside the whole programme.

The [separate echo proof](proofs/echo/README.md) belongs to the proposed network example. It is outside the existing ledger. Changing its model requires reviewing the physical assumptions separately.

The [signal collection](docs/signal/README.md) covers R128–R140. Preserve the [source edition](papers/signal-2026-12-25/README.md), its original archives, the R133 name correction, and the [IDA exclusions](proofs/signal.md). Use the build sequence in [PUBLISH.md](PUBLISH.md).

The [25 December guide](docs/holding/README.md) indexes R117–R127. Its [formal sources](proofs/holding.md) link to saved compiler reports. Keep the [dated collection](papers/records-2026-12-25/README.md) byte-for-byte intact. Refresh formatted copies via **python site/build_observation.py**. Reproduce the original checks as described [in the inventory](papers/records-2026-12-25/CHECKS.md).

The [IDA research branch](branches/ida/README.md) keeps clinical hypotheses separate from illustrations and [conditional proofs](proofs/ida/README.md). Update branches/ida/questions.json first and use python branches/ida/verify.py --sync to refresh the browser copy. The IDA pages keep their own navigation. The IDA application, StateAtlas and this research simulation have distinct capabilities. Never treat a synthetic score as a medical observation.

## Checks

For the full maintenance order use [PUBLISH.md](PUBLISH.md). The current website is rendered by site/edition.py, invoked by site/build_programme.py. Rebuild proofs/build_index.py after Lean or ledger changes. Run python site/verify.py for read-only release checks. Rebuilds of dated releases require their own correction record. The following commands are useful separately.

```sh
pip install -e "toolkit[test]"
pytest toolkit/tests -q
python registry/validate_programme.py
python registry/validate_claims.py --check
python proofs/build_index.py
python site/build_evidence.py
python site/build_programme.py
python .github/scripts/formulas.py --check
python docs/link_theorems.py
python site/build_reading.py
python site/build_discovery.py
python registry/legacy/validate_inventory.py
python .github/scripts/one_law_audit.py check papers/one-law-2026-12-17/formal
python .github/scripts/one_law_audit.py check papers/from-inside-2026-12-17/formal
python papers/from-inside-2026-12-17/formal/list_theorems.py
python papers/from-inside-2026-12-17/make_manifest.py --check
python site/verify.py
```

`docs/link_theorems.py` points the links of the dictionary and of the questions at the lines where the theorems stand now. `site/build_reading.py` makes the reading pages in `site/read/` from the papers of the release. `site/build_discovery.py` runs after the other builders. From the pages, the registries, `llms.txt` and the key documents it makes the tags for search engines and link previews, `site/llms.txt`, `site/llms-full.txt` and `site/sitemap.xml`, and it checks the addresses in them and in the citation records. Commit what they write. With `--check` each of the three writes nothing and fails if something is out of date.

A new or changed claim goes in `registry/claims.json`; a [P] claim marked machine-checked must name Lean theorems that pass the Lean workflow, or, for names that begin with `InsideKernel.`, the workflow of the One Law or of From inside. Lean cannot be run without Mathlib's prebuilt files, so the workflow on GitHub is the checker.

Code changes need checks appropriate to their behavior. Documentation changes need accurate dependencies, functioning links and source-supported statements. Do not write mirrored tests for simple prose edits.

## Contribute

Use the common branch contract. State the problem, premises, result, verification and loss condition where appropriate. Plain words and precise claims are part of the work.
