[All studies](../../ORDER.md) · [Original source](../../collection/Flat-Limit/REPLAY.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the Flat Limit study

[Guide](README.md) · [Study plan](Plan.md) · [Input digests](../../collection/Flat-Limit/inputs.txt) · [Archive digests](../../collection/Flat-Limit/SHA256SUMS.txt)

Extract the full archive and open Flat-Limit/index.html for an offline view. Its curve contains 501 thresholds from the corresponding counts.json. To recompute the numbers, work in the Flat-Limit directory with assertions enabled. The external numerical tables are not bundled. The working folder for them should be new or contain only the files named by the input list.

## Get the data and run the ten checks

The reference run used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, uproot 5.7.9 and awkward 2.15.1. Install these into an isolated Python environment. Allow several GB of free memory for dense matrices. The downloader needs curl with HTTPS and byte range support. Input downloads total roughly 60 MB.

    python -m pip install numpy==2.3.5 scipy==1.17.0 uproot==5.7.9 awkward==2.15.1
    python -B fetch_inputs.py ../numeric-inputs
    python -B verify.py ../numeric-inputs

The [downloader](../../collection/Flat-Limit/fetch_inputs.py) verifies each item against inputs.txt and does not overwrite existing files. The [checker](../../collection/Flat-Limit/verify.py) launches separate calculations and sets OpenBLAS to two threads. It compares text including printed rounding against the archived results. Different libraries and hardware can change final digits and eigenvector conventions. Inspect differences before accepting a replay. Never use Python's optimization flags for these tests.

| Program | Purpose |
|---|---|
| [four.py](../../collection/Flat-Limit/four.py) | Four-point optimum, constructed controls, 2,500 random metrics |
| [five.py](../../collection/Flat-Limit/five.py) | Graph transition by rational arithmetic and numerical examples |
| [receiver.py](../../collection/Flat-Limit/receiver.py) | Reusable matrix scaling, recovery controls and symmetric-loss counterexample |
| [before.py](../../collection/Flat-Limit/before.py) | Coordinate-only Paul prediction, repeated from the saved coordinates |
| [lhcb.py](../../collection/Flat-Limit/lhcb.py) and [series.py](../../collection/Flat-Limit/series.py) | Candidate analysis, frame checks, interactive count series |
| [cell_maps.py](../../collection/Flat-Limit/cell_maps.py) | Full graph reconstruction and fixed-coordinate comparisons |
| [spectrum.py](../../collection/Flat-Limit/spectrum.py) and [inertia.py](../../collection/Flat-Limit/inertia.py) | Search for small contradictions, full spectrum and separate factorization check |
| [two_windows.py](../../collection/Flat-Limit/two_windows.py) | Category coupling and reconstruction from self-normalized readings |

The first three run without an input folder. For every remaining program pass the same folder as the first argument. Reference output has the matching basename and .txt suffix except for series.py, which produces [counts.json](../../collection/Flat-Limit/counts.json).

## Use the correction independently

For a positive symmetric affinity K, such as the elementwise exponential of negative distance times a positive scale, import the function from this directory.

    from receiver import balance
    a, Q, predicted_nats = balance(K)

Q is the balanced probability table. Equivalently add log(a[j]) to the original logit for destination j before row normalization. The returned gain concerns forward KL per row relative to the row-normalized K when the target has unit row and column sums. A gain in combined forward and reverse KL is not guaranteed. See [assumptions and proof](Correction.md).

## Source boundaries

The cell inputs are numerical tables and saved coordinates from [Poincaré Maps at commit 7ffa518](https://github.com/facebookresearch/PoincareMaps/tree/7ffa518cabe6e6424a875d480c4298bda3bd9678), associated with [Klimovskaia and colleagues](https://www.nature.com/articles/s41467-020-16822-4). Respect the repository's CC BY-NC 4.0 licence and the original data terms. The graphs were reconstructed locally without retraining. The [plan](Plan.md) followed initial inspection of the code, filenames and input formats. Paul was added after the first two results. The [local prediction](../../collection/Flat-Limit/before.txt) was calculated from the pretrained Paul coordinates before downloading the Paul feature table. There was no outside registration, independent validation cohort or test of biological outcomes.

The [2011 LHCb open data](https://doi.org/10.7483/OPENDATA.LHCB.AOF7.JH09) supply the first 3,000 entries out of 3,420,295 candidates in B2HHH_MagnetUp.root. The reading adapter uses the inclusive byte ranges 0–2097151, 444198946–444723233 and 421219332–444718639. Only those ranges were hashed. The reader refuses access outside them. Each entry uses nine momentum components at 7 TeV collision energy. Both mass assignments are hypothetical. See [motion](Motion.md) for the reference masses and the limitations.

## Lean and integrity checks

Use Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e as in the [companion replay](../Rescue-Window/REPLAY.md). Copy the four sources into a Lake working directory with those dependencies prepared. These four use only Mathlib.

    lake env lean -DwarningAsError=true FlatLimit.lean
    lake env lean -DwarningAsError=true Receiver.lean
    lake env lean -DwarningAsError=true FiveReturns.lean
    lake env lean -DwarningAsError=true PlaneCheck.lean

Compare the printed axiom reports to [FlatLimit](../../collection/Flat-Limit/FlatLimit-log.txt), [Receiver](../../collection/Flat-Limit/Receiver-log.txt), [FiveReturns](../../collection/Flat-Limit/FiveReturns-log.txt) and [PlaneCheck](../../collection/Flat-Limit/PlaneCheck-log.txt). The respective counts are 6, 6, 8 and 6. Only the standard three axioms appear. These formal checks cover selected identities and implications. Read the hypotheses in each source. The full geometric construction, spectral arguments, continuum interpretation, data and numerical tests are separate.

The SHA256SUMS.txt in Flat-Limit lists the files under all three sibling directories relative to the extraction root except itself. The two older directories retain their original smaller manifest in Rescue-Window. Their numerical inputs and instructions are separate.
