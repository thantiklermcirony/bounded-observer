# Reproduce R546–R553

[Reading order](R546-R553.md) · [Collection overview](README.md) · [File hashes](R546-R553-SHA256SUMS.txt)

## What the receipts cover

The study folders contain **412 named Lean reports for 204 distinct declarations**, including supporting lemmas. Each copy of a prerequisite keeps its own report for replay. R547 includes R546 as Base. The later reconstruction studies include R546 as Base and R547 as Relative. R549 has a written argument and an arithmetic transcript.

The files named R followed by the study number and **-replay.txt** record local runs. Several receipts show the numerical pass and the formal pass separately. A line saying the compiler was off in the numerical pass refers to that pass alone. The subsequent compilation section lists the reports and target comparisons. No receipt constitutes independent scientific review.

## Check the files

Keep the folder structure intact. The ZIP retains the original study bytes, including the individual manifests. The repository reading copy formats Markdown equations for GitHub and refreshes the corresponding file hashes. Use the manifest from the copy you are checking. To verify all entries, run the following from this directory using Python 3.11 with assertions enabled.

~~~python
from hashlib import sha256
from pathlib import Path

root = Path.cwd().resolve()
rows = Path("R546-R553-SHA256SUMS.txt").read_text(encoding="utf8").splitlines()
for row in rows:
    expected, name = row.split("  ", 1)
    file = (root / name).resolve()
    assert file.is_relative_to(root) and sha256(file.read_bytes()).hexdigest() == expected, name
print(len(rows), "file hashes matched")
~~~

## Replay the calculations

In a trusted disposable copy use Python 3.11 with assertions enabled and NumPy 2.3.3. From each study folder except R549 run the first command below. This checks file hashes and saved report names and repeats **28 numerical transcripts** across the collection. From [R549](Draft-R549/README.md) run the second command instead and compare with [the transcript](Draft-R549/reference.txt).

~~~text
python -B verify.py --numeric
python -B reference.py
~~~

Additional checks have their own inputs.

* From the collection root run **python -B R546-six.py** and compare with [R546-six.txt](R546-six.txt). The [sampling note](R546-readout.md) lists the physical assumptions.
* From [R552](Draft-R552/README.md) run **python -B anchor.py** and compare with [anchor.txt](Draft-R552/anchor.txt).
* For [R552 optical data](Draft-R552/Optical.md) put the three published CSV files in a separate directory. From the same study folder use **python -B optical.py --folder PATH_TO_PINNED_SCANS**. The script checks each file against its expected digest. Compare the result with [optical.txt](Draft-R552/optical.txt). The data are external and the core replay works offline.

## Rebuild the formal results

Use the [founding project](https://github.com/thantiklermcirony/bounded-observer/tree/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal) with its pinned Lean 4.37.0-rc2 and Mathlib. Build InsideKernel.Law there. Follow each study guide for its imports. From each folder with a verifier run

~~~text
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT --compare
~~~

The comparison option requires leanexport, con-leche and con-ron. Omit **--compare** to rebuild and match compiler output without the additional comparisons. The question files were extracted from the corresponding solutions. The controls change a statement deliberately to check that the tools detect it. The surrounding mathematical arguments, proposed apparatus and interpretation of public data need separate review.

### R553 has two distinct checks

The [flag theorem](Draft-R553/Flags.md) has [20 new formal targets](Draft-R553/Archive-log.txt) and 93 earlier prerequisite reports. The [separate joining argument](Draft-R553/Joint.md) has [six additional Lean lemmas](Draft-R553/Mix.lean) with their own [compiler output](Draft-R553/Mix-log.txt). These six are outside the 20 comparison targets. The joining argument as a whole is a written proof. See the [R553 guide](Draft-R553/README.md) and [receipt](R553-replay.txt) for the precise scope.
