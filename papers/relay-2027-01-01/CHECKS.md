# Verification guide

[Study directory](R501-R545.md) · [Source archives](SOURCES.md)

Use a disposable, trusted copy. Keep the folders together and preserve file bytes. In each study directory except [R508](Draft-R508/Comparison.md), run **python -B verify.py** with assertions enabled to compare recorded digests and reports. Add **--numeric** for standard numerical checks. Add **--lean PATH_TO_PREPARED_FORMAL --compare** to rebuild the selected Lean files and perform the specified comparisons. Read the individual guides for software versions and dependencies. Comparison target counts can differ from axiom report counts.

* [R504](Draft-R504/README.md) includes derived tables and a [separate extraction receipt](Draft-R504/extraction.txt).
* [R508](Draft-R508/Comparison.md) is a standalone arithmetic check. Run **python -B comparison.py** in its directory and compare with [comparison.txt](Draft-R508/comparison.txt).
* [R516](Draft-R516/README.md) uses **--archive PATH_TO_QUANTUM_SPACE_MEMORY_ZIP** for a separate set of data checks. Only one copy of each distinct transcript is indexed.
* The [supplementary R517 file](Radius.lean) has [four separate reports](Radius-log.txt). They are outside the main study receipt. [R518 Settings](Draft-R518/Settings.lean) is a helper with no named report.
* The [R522](R522-replay.txt) and [R534](R534-replay.txt) receipts distinguish final numerical checks from compilation of unchanged proof sources. The R534 receipt repeats seven transcripts.
* [R533](Draft-R533/README.md) records six [separate checks](R533-data-replay.txt) of one dataset via **python -B observations.py PATH_TO_ExpDataYuOh.csv.zip**. Follow the study guide for the exact source and plans.

The receipts describe the recorded runs. Importing these files does not rerun the scientific calculations or establish independent replication. Supplements in the collection root may have their own commands outside the study checker.
