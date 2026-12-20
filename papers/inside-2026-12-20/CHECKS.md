# Recheck papers 01–17

[Package guide](PACKAGES.md) · [Editions and credits](NOTICE.md) · [Catalogue](catalog.json) · [Inventory](PACKAGES.sha256)

Run these commands from this directory. The [checker](verify.py) keeps the distributed files intact and uses no network requests. Keep Python assertions enabled. The inventory covers these seventeen packages, their PDFs, guides and shared support files. Later additions and the overall research index are outside this inventory.

## Check the exact bytes

```sh
python -B verify.py
```

Only the Python standard library is needed. The check reads the SHA-256 list, opens every package, compares each file to its manifest, checks nested ZIPs, checks the NumPy archive checksums and matches each exposed PDF to its archive copy. In the three public derivatives it verifies the archived manifest, the declared changes and every remaining original digest. It does not execute code from the downloads.

If the original private editions are already available, run `python -B verify.py --originals SOURCE_DIRECTORY` with the directory of original ZIPs. This additionally verifies the original archives and their members by digest. No original is needed to check the public edition. A digest detects changed bytes relative to a trusted copy. It cannot prove a forecast was blind or independently registered.

## Run the offline calculations

Use a trusted copy of the source code. The replay runs Python from each ZIP in a fresh temporary directory. This isolates output files but provides no security sandbox. The checked environment used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Install the numerical libraries in advance. No downloads of source data, browser tests, PDF builds or Lean builds occur in the replay.

```sh
python -B verify.py --replay --only 1 17
python -B verify.py --replay
```

The first command selects two papers. Omit `--only` to check all 17. An existing writable temporary parent can be supplied with `--scratch DIRECTORY`. The calculations can take several minutes.

| Paper | What runs in the public copy | What remains outside |
|---|---|---|
| 01 | Synthetic controls in `bench_check.py` and the finite network in `walk.py`. Compare the reconstructed walk record with the archived one. | The six-file survey replay in `reproduce.py` needs network access. |
| 02 | `verify_public.py` checks the manifest. `joint.py` recalculates the shared-payoff identities and table. | The optional `verify_public.py --rerun` retrieves original data and compares retained fields only. |
| 03 | `verify_public.py` checks retained count tables, model controls, the failed transfer, sleep averages across lags and stated sign arithmetic. | Computing individual scores from recordings needs external inputs. Aggregate consistency cannot establish the individual sign counts. |
| 04–08 | Each archive’s `verify.py` runs its own finite or numerical checks, including selected or encoded observations already in the packet. | Refetching sources, unselected observations and new intervention tests. |
| 09–17 | Each archive’s `verify.py` runs its own calculations. The nested archives in 16–17 retain their original names and checksums. | Detector construction, new experiments and verification of the physical premises. |

The two regenerated JSON comparisons in 01 and 02 check the same keys and list lengths. Numeric comparisons of floating-point outputs use relative tolerance `1e-9` and absolute tolerance `1e-11`. The remaining tests keep their own declared precision. The 78 Lean source files in 04–17 are counted once, excluding nested copies. Existing compilation records and source hashes are evidence of earlier checks. A fresh proof replay requires the toolchain and dependencies specified in the relevant ZIP.

**Local check result.** All 17 original manifests matched. Offline checks on the 14 unchanged releases and the three reduced copies passed. The earlier versions of those three packages were also checked locally. This run did not refetch raw data, repeat full survey fits, rerun the studies involving people or compile the Lean files.
