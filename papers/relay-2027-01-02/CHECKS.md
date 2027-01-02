# Reproducing R554–R570

[Study guide](R554-R570.md) · [Indexed statements](../../proofs/relay554.md) · [Study metadata](../../registry/studies-R554-R570.json) · [Download](../Bounded-Observer-R554-R570-review.zip) · [Archive digest](../Bounded-Observer-R554-R570-review.zip.sha256)

Run in a disposable copy with Python 3.11 or later and assertions enabled. The archive expands to a single directory. The proof directory and registry live in the full GitHub checkout.

~~~text
python -B verify.py
~~~

This standard-library check reads the edition manifest, every study manifest, the saved axiom statements and all 17 replay records. In a repository checkout it also compares the adjacent ZIP with this directory. It does not execute the research scripts.

## Replay a result

* **R554–R558** each have a verifier. In the study directory run `python -B verify.py --help` and `python -B verify.py --numeric`. Use `--lean PATH_TO_PREPARED_FORMAL` with the prepared project specified by that study. Consult the individual guide for additional comparisons, fixtures and longer calculations.
* **R559** is a short addendum to R558. Run `python -B mobile.py` and compare with [mobile.txt](Draft-R559/mobile.txt). Run Lean on [Mobile.lean](Draft-R559/Mobile.lean) in the matching Mathlib environment and compare with [Mobile-log.txt](Draft-R559/Mobile-log.txt). The [receipt](R559-replay.txt) and [overview](Where-we-stand-R559.md) were added during this edition.
* **R560–R570** include a verifier in each study folder. Start with `python -B verify.py` for that study. For the reference replay use `lake env python -B /absolute/path/to/Draft-R570/verify.py --strict --lean` in a prepared Mathlib project, changing the number as appropriate. Floating transcripts can depend on library, platform and thread settings. Follow each README for exact options, prerequisites, model limitations and the scope of the calculations.

The later replay environment uses Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The scripts include synthetic inputs and numerical approximations. The receipts document local checks. They do not constitute external peer review or experimental confirmation.

## What the index counts

The 33 Lean files include five copies needed for replay. The 28 additional distinct sources add 254 public declarations. There are 398 original axiom-report lines including 146 repeated entries. [Two supplemental reports](Helpers.txt) close the remaining inventory gap. For each, copy the indicated file, append the indicated command on a new line, and compile under the same pinned environment with warnings treated as errors. All earlier report lines were unchanged.

| Source | Appended line |
|---|---|
| [R562](Draft-R562/ThreeLetters.lean) | `#print axioms ThreeLetters.df` |
| [R565](Draft-R565/Stride.lean) | `#print axioms BulkSign.plus_two` |

A named identity can be machine-checked even when the argument using it is still under review. Consult [R570’s guide](Draft-R570/README.md) for an example of that distinction. Archived references to draft discussions identify where an idea arose. Only the evidence supplied here is part of this edition.
