# Checking the R78–R101 edition

[Reading order](README.md) · [Proof directory](../../proofs/return.md) · [Archive](../Bounded-Observer-R101.zip) · [SHA-256](../Bounded-Observer-R101.zip.sha256) · [R101 instructions](R101/Checks.md)

There are two copies for different uses. The reading edition gives each study its own short path and redirects links to earlier studies. The ZIP preserves the original relative paths, full manifests, code, saved outputs, figures and interactive pages. Use that version for the individual study verifiers. The live reading pages adapt equation markup for GitHub. The [original R78 supplement](Bounded-Observer-R78-follow-up.zip) preserves its original README and manifest. The After-R78 folder checks the same source files with a GitHub-formatted README and a matching local manifest.

## From a checkout

~~~text
python -B papers/return-2026-12-24/verify.py --portable
~~~

This offline Python 3.12 check reads the [catalogue manifest](SHA256SUMS.txt), verifies the R101 ZIP against its checksum, opens the nested R94 ZIP, walks the original manifests for all 24 numbered studies and compares the Lean and Python sources with the reading copies. It also checks [After-R78](After-R78/README.md) against its own manifest. The manifests inside individual numbered folders describe the original nested editions. The outer manifest covers this reading edition.

The check establishes integrity against the committed digests. It does not compile proofs, rerun numerical studies or certify physical claims.

## From the archive

Extract to a short path. In Inside-R101 run the following with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --display
python -B verify.py --source --joined
~~~

The last three commands require additional tools. See the [versions and setup](R101/Checks.md). The default command compares all seven R101 computation transcripts. The display option also checks all 5,473 assignments embedded in the interactive page. Use the [raw measurement instructions](R101/Map/README.md) to repeat the extraction from the [Google Quantum AI dataset](https://zenodo.org/records/11403595). The release contains derived statistics and attribution, with hashes for the selected source members.

R101 includes 20 new Lean statements. Seven R100 statements also enter the joint compilation. The source option rebuilds 20 earlier project library modules. The joined check compiles the five study files as one body and checks the axiom reports. Substitute --lean for --joined to compile separately. Formal coverage is described [file by file](../../proofs/return.md). A successful build checks stated implications under their hypotheses. The continuum argument, clock construction and archive analysis also contain written or computational steps.

## Replaying earlier studies

Each step from R101 to R95 descends through Earlier and the previous study name. Open History/R94.zip inside R95. Inside-R94 is the next root. Each step back to R78 descends through Baseline. Use the verifier and instructions in the appropriate original root. A parent hash check does not execute all earlier analyses.

The two independent supplements are [the additional R78 tests](After-R78/README.md) and [the pressure calculation after R93](Pressure.md). From the repository root run

~~~text
python -B papers/return-2026-12-24/After-R78/verify.py
python -B papers/return-2026-12-24/R93-followup-check.py
~~~

The first uses the R78 Lean environment. The second checks rational examples of the pressure bounds. They remain separate from the original study archives.
