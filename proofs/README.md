# Lean proof directory

**76 source files · 1,824 public theorems and lemmas · 1 private helper**

Find a precise statement, see which programme claims cite it, and identify the workflow that checks it. Every declaration link opens its first line. Read the premises in the source before using the result.

[Verification receipts](receipts.md) · [Claims and their theorems](claims.md) · [Machine-readable directory](index.json) · [Link echo model](echo/README.md) · [Corrections](../papers/from-inside-2026-12-17/CORRECTIONS.md)

## Choose a question

| Question | Open the declaration |
| --- | --- |
| When does a composition law have an additive coordinate? | [`lawful`](../formal/BoundedObserver/Existence/Chart.lean#L166) |
| What assumptions fix passage time in the rescue model? | [`normal_form_passage_time`](../formal/RescueWindow.lean#L920) |
| How does the One Law constrain a web of records? | [`one_law_everywhere`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L321) |
| When does disturbance give the distance between notes? | [`how_far_you_are`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L632) |
| What does a single transition matrix reveal about time reversal? | [`the_arrow_shows_in_one_question`](../papers/from-inside-2026-12-17/formal/FromInside/Arrow.lean#L65) |
| When does a messenger count paths between two places? | [`the_pull_counts_the_ways`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L89) |
| What is equivalent to the gravity equation here? | [`gravity_in_a_lawful_web`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L840) |
| Can the gravity agreement also fail within the law? | [`the_law_does_not_decide`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1466) |
| Which extra premise lets us count links? | [`counting_links`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L954) |
| In the proposed model, how do record swaps change the overlap? | [`product_law`](../proofs/echo/LinkEcho.lean#L83) |

## Source libraries

| Directory | Files | Public | Private | Check |
| --- | ---: | ---: | ---: | --- |
| [Composition and rescue windows](formal.md) | 20 | 320 | 0 | [Workflow](../.github/workflows/lean.yml) |
| [The One Law](one-law.md) | 31 | 810 | 1 | [Workflow](../.github/workflows/one-law.yml) |
| [From inside](from-inside.md) | 23 | 682 | 0 | [Workflow](../.github/workflows/from-inside.yml) |
| [Living map extractor](living-map.md) | 1 | 0 | 0 | Analysis only |
| [Proposed link echo extension](echo.md) | 1 | 12 | 0 | [Workflow](../.github/workflows/echo-proof.yml) |

The [programme ledger](../docs/claims.md) has 107 claims. Of these, 51 refer explicitly to 163 distinct declarations. [The crosswalk](claims.md) retains the difference between full and partial coverage. Uncited lemmas can still support a cited result. The proposed link echo model has its own check and no new ledger entry.

## Find a name or topic

Search by a name fragment, module, claim identifier or words from a source comment. These commands run from the repository root with Python 3.10 or later and no extra packages.

```sh
python proofs/build_index.py --find gravity
python proofs/build_index.py --find inside-far
python proofs/build_index.py --check
```

Use `python proofs/build_index.py` to regenerate this directory after a source change. The read-only check compares the generated Markdown and JSON, resolves ledger references and checks public names against the existing print lists. Running it alone does not compile Lean. For the new standalone model, use `python proofs/build_index.py --check --verify-echo` with the [specified toolchain](echo/README.md).

## Reading the index

Each entry in `theorems` links by `path` and `library` to `files` and `libraries`. Join `theorems[].claims` to `claims[].id`. File hashes use UTF-8 with line endings normalized to LF. The URLs follow the main branch. For exact historical work use the source path, line and hash with the checkout under review.

This is a source inventory of explicit named `theorem` and `lemma` declarations. It includes Lean entry modules, audit scripts and the map extractor, even when they declare no theorems. It excludes build caches and vendored dependencies. The scanner follows the source conventions in this checkout. Compiler-generated declarations and individual proof steps are outside its scope. The [living map](../papers/from-inside-2026-12-17/living-map/README.md) is a separate, earlier dependency snapshot.

Descriptions help locate results. A linked statement gives the exact hypotheses, and its workflow records the checks to run. A successful Lean check establishes a formal implication. A physical application still needs its own evidence.
