# Sources and replay guide

[Research note](README.md) · [Replay driver](replay.py)

All scripts run with assertions enabled. This release was checked with Python 3.12, NumPy 2.3.5, pandas 2.2.3 and SciPy 1.17.0. Add h5py 3.16.0 for voltage. Optional population extraction needs rdata 1.1.0, and its standalone chart uses Matplotlib. Source-specific terms and acknowledgments follow the links below. The retained licences apply to their respective material.

## Replay with local files

Run the following from this directory. Flags can be used independently or combined. Omit any whose files you lack. The replay works in a disposable copy. A failed assertion stops the check. Numeric comparisons to saved tables use absolute and relative tolerance of 1e−8 unless a study has a separate exact check.

```sh
python -B replay.py --field /data/field --nwb /data/nwb --walk /data/insole --mat /data/DataTable.mat
```

Run any acquisition commands in a private scratch copy. Some scripts write intermediate files beside the code. Do not commit local recordings or individual results. Download routes depend on the original hosts and terms. The combined replay was tested with local inputs. It does not test current download availability.

- [Field](field/README.md) links the original Woburn ZIP and Hoosfield CSV, both CC BY 4.0. Keep the names `01-WH7618.zip` and `01-HB-YieldsJune2017.csv`. Add `broadbalk.wheat.txt` from the data directory of agridat 1.27 to the same folder. [MIT text](field/MIT.txt) and [notice](field/LICENSE) retained. Source hashes are embedded in the scripts.
- [Voltage](voltage/README.md) uses 121 CC0 assets in [DANDI 000293](https://doi.org/10.48324/dandi.000293/0.220708.1652). Run `python voltage/extract.py /data/nwb --download` for files 000.nwb through 120.nwb, about 225 MiB. The [manifest](voltage/manifest.csv) pins hashes. This option also runs channel transfer, including the 30 discordant headers separately.
- [Walking](walking/README.md) uses the CAPPIMU source archive. Copy each of the 30 data/subject_N/insole.csv files as subject_N.csv in the input folder. Alternatively run `python fetch.py` inside walking, with curl and Info-ZIP unzip supporting Deflate64, then use the resulting walking/raw folder. [Checksums](walking/sources.csv) identify the inputs. The original archive has no assumed redistribution permission here.
- [Eye](eye/README.md) and [pupil](pupil/README.md) share the Coutinho et al. [study archive](https://osf.io/vrch6/). Supply [DataTable.mat](https://osf.io/download/gxfmt/) and about 3 GB of scratch space. The decoder checks the pinned SHA-256. Using `--transitions /data/transitions.npz` instead skips extraction and source verification.

## Optional rebuild of distributed summaries

- [Channels](channels/README.md) includes current averages under the [Clerx](channels/LICENSE_Clerx.txt) and [Kemp](channels/external/LICENSE_Kemp.md) licences. Inside channels, use `python extract.py /data/clerx.zip` followed by `python matched.py /data/clerx.zip` with the [pinned ZIP](https://codeload.github.com/CardiacModelling/FourWaysOfFitting/zip/bb4cc2cde86eabeaeaf3ffea1b61a1b75cb3fc2c). Preserve and compare [36 hashes](channels/sources.csv) before replacing that file. Inside channels/external run `python extract_kemp.py --download` or use `--source-dir /data/Inactivation`, then `python bin_kemp.py`. The scripts check Git blob IDs and intermediate SHA-256 before producing 190 five-millisecond averages. The public scripts consume this smaller table directly.
- [Plants](plants/README.md) documents Xu et al. Figure 2 digitisation and Table 1 transcription under CC BY 4.0. For the archival yield means, use `python acquire.py /data/agridat_1.27.tar.gz` inside plants. The script checks the archive hash. See the [MIT notice](plants/NOTICE.txt).
- [Population](population/README.md) scripts and derived tables are GPL-3.0-only. [COPYING](population/COPYING) and the [Portal dedication](population/metadata/PortalData_LICENSE) are included. Run `python extract.py` inside population for the original Luquillo and Portal files. The [source list](population/sources.json) includes pinned addresses and digests. Only group counts and effort summaries are required for offline scoring.

For detailed intermediate outputs, run the individual scripts in a scratch copy in the order in [replay.py](replay.py). The public set retains summary tables, test scripts, local plans and selected numerical certificates. It excludes complete archives, individual human recordings and private correspondence.
