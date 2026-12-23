# Reproducing the 24 December edition

[Reading order](README.md) · [Proof directory](../../proofs/measure.md) · [File digests](SHA256SUMS.txt) · [R77 archive](../Bounded-Observer-R77.zip) · [Archive digest](../Bounded-Observer-R77.zip.sha256)

## What the checks establish

The public edition covers R41 through R77. It includes 41 interactive HTML files, two original PDF papers with source, 178 Lean files including dependencies and 1,947 additional named statements after source deduplication. The [index builder](../../proofs/build_index.py) compares the statements against saved compiler reports. Previously indexed sources retain their original entries. Counts include intermediate lemmas. A saved report is different from a fresh build.

From the repository root, with Python 3.12 and a complete checkout, run

```sh
python -B papers/measure-2026-12-24/verify.py --portable
python -B proofs/build_index.py --check
```

The first command checks the release manifest, local study links, file counts and pinned ZIP. It compares the original computational sources and results with their reading copies. The second checks the generated proof directory. The website additionally checks the copied PDFs and builds the interactive pages. None of these operations performs a laboratory test.

## Replaying the research

Run the commands below from the repository root. For the package requirements and the scope of each check, see the individual guides. In particular the R77 replay requires [these versions of Lean, Mathlib and scientific libraries](R77/Checks.md). Keep source line endings unchanged.

```sh
python -B papers/measure-2026-12-24/R42/verify.py --lean
python -B papers/measure-2026-12-24/R46/verify.py --lean
python -B papers/measure-2026-12-24/R76/verify.py --lean --display
python -B papers/measure-2026-12-24/R77/verify.py --lean --display
```

* **R41–R43** include local verification scripts. Read [the R42 checking guide](R42/Checks.md) for the distinction between channel calculations and formal algebra. R42 and R43 retain the original research-draft PDFs.
* **R44–R45** use individual scripts with their own instructions. Start with the [flag reader](R44/Reader/README.md), [prediction test](R45/Prediction.md) and [thermal contact audit](R45/Audit/README.md). These are mathematical and numerical studies.
* **R46–R56** retain their individual checks, dependencies and public file inventories. See [the R46 reproduction instructions](R46/README.md) and [R56](R56/Checks.md). The public R46 edition omits a separate manuscript-review supplement and its verifier calls. No results from that supplement are included in the new proof count.
* **R57–R77** originally grew by nesting the previous study inside each successor. To keep paths short, the reading copies use sibling directories. Each verifier in these copies calls [replay.py](replay.py), checks a pinned SHA-256, restores the original layout in a temporary directory and runs the matching original verifier with your arguments. The ZIP must stay beside the edition directory. On Windows a short temporary path may be needed. The scripts themselves remain available in their original form in the archive. For R67 use the [two documented commands](R67/README.md).

The latest archive is an unchanged 903-file research snapshot spanning R57–R77. It preserves the original dated status labels, including descriptions of the research as local before this publication. The website and reading copies update navigation, edition labels, GitHub formula formatting, manifests and replay paths. Their local hashes can differ from the originals for those reasons. The public archive has SHA-256 `b9886952dca397aad95598b3d3b59aa38485a42150753b9adb33bcf2b7905821`.

R56 pins an original copy of its R55 dependency in the Base directory. Read [R55](R55/README.md) for the same study with GitHub formula formatting. The original dependency retains its checksums.

## Scope of the evidence

R77 checks 120 new Lean statements and 73 imported ones. It compiles the three earlier foundation modules separately. Seven calculation suites cover algebra, matrix simulations, interval bounds and counterexamples. The display tests exercise 615 settings. [The inverse theorem](R77/Inverse/README.md) uses a written rank argument and a projection construction. [The finite clock comparison](R77/Refinement/README.md) combines formal algebra with written perturbation estimates and interval arithmetic. Model assumptions, physical realizability and experimental confirmation remain separate questions.
