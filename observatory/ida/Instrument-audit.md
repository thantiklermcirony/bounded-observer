# Three synthetic checks of IDA Live 0.10.0

[Virtual study](README.md) · [Audit script](audit_gate.py) · [IDA Live source](../../apps/ida-live/README.md) · [Earlier evidence](Earlier-evidence.md)

Tested [this snapshot](https://github.com/thantiklermcirony/bounded-observer/tree/1c350795c422bc8b0420c412655bf721eb0c04a5/apps/ida-live) on Python 3.11.9 with NumPy 2.3.3. The checks import the app's code, create all observations in memory and print results. Directory creation during configuration import is suppressed. Supply a trusted checkout. Both commands passed from separate working directories.

From the repository root, choose either invocation.

~~~sh
python -B observatory/ida/audit_gate.py apps/ida-live
python -B observatory/ida/audit_gate.py --app apps/ida-live
~~~

## One axis separates aggregation from geometry

With just one active axis the map and its tangent comparator agree in exact arithmetic and to numerical precision in the software. With signed rapidity alternating +1 and −1 across twenty clean ticks, each radius reads 1 and the mean disk coordinate is zero. The gate takes the mean of per-tick distances for M2 and the distance of mean coordinates for M3. The order of these operations alone separates them. See [gate.py lines 48–82](https://github.com/thantiklermcirony/bounded-observer/blob/1c350795c422bc8b0420c412655bf721eb0c04a5/apps/ida-live/ida_live/analysis/gate.py#L48-L82).

Each of four synthetic sessions has twenty non-overlapping five-second windows. Labels repeat 0,1,1,0. Class 0 has zero displacement and class 1 has the alternating input above on the second axis. The script calls the app's probe_rows and evaluate. These are constructed map inputs after smoothing. The test bypasses feature extraction.

| Pooled leave-one-session-out AUC | Time | Index | Map | Flat |
|---|---:|---:|---:|---:|
| Original aggregation | .50 | .50 | 1.00 | .50 |
| Per-tick distances for both | .50 | .50 | 1.00 | 1.00 |

The gate's pass rule compares M2 against time and the index only. It separately reports the M2–M3 gap. Preserve v1 for replication.

## Different rows can create a gap

In four sessions of forty balanced labels each, the complete score equals the label in the first half and its complement in the second. The partial score equals the complete score on the first half and is absent thereafter. [The evaluator](https://github.com/thantiklermcirony/bounded-observer/blob/1c350795c422bc8b0420c412655bf721eb0c04a5/apps/ida-live/ida_live/analysis/gate.py#L85-L131) scores 160 and 80 rows respectively. AUC is .50 against 1.00. Refitting and scoring on the shared 80 yields 1.00 for both. A common mask gives a paired comparison on observed rows. It leaves performance on missing rows unidentified. Report coverage and recalculate sample minima for the actual comparison.

**Proposed paired gate.** Use a common time axis and clean tick mask. Compare both maps using the mean of per-tick distances. If comparing the distance of mean coordinates, apply it to both maps in a separate analysis. Freeze the primary choice in advance. Use the same folds, training rows and scored rows. Recheck minimum counts after exclusions and report coverage. Separately keep every assigned occasion with a declared fallback when information is missing.

## A displayed point can hide retained features

Use the [default axis order](https://github.com/thantiklermcirony/bounded-observer/blob/1c350795c422bc8b0420c412655bf721eb0c04a5/apps/ida-live/maps/default.json#L4-L10), zero reference and unit scale. Initial feature vectors A = (0,0,0,0) and B = (0,2,2,0) project to the origin and have zero residue in exact arithmetic. The software may retain roundoff at machine precision. Give both the same sequence of clean (2.2,0,0,0) updates at 0.25-second intervals. [The engine](https://github.com/thantiklermcirony/bounded-observer/blob/1c350795c422bc8b0420c412655bf721eb0c04a5/apps/ida-live/ida_live/state.py#L253-L289) retains the smoothed features and composes left to right.

After k positive ticks put q = exp(−k/8), a = tanh(.55(1−q)) and b = tanh(.5q). In exact arithmetic the two disk points are ia and (ia ⊕ b) ⊕ (−b), where u ⊕ v = (u+v)/(1+conj(u)v). Direct substitution gives

~~~text
|A| = a
|B| = a(1+b²) / sqrt((1−b²)² + 4a²b²).
~~~

The second radius is larger for every positive finite k since (1+b²)² − ((1−b²)² + 4a²b²) = 4b²(1−a²) > 0. Applying d = 2 atanh(radius) at k = 6 yields .580396791985 and .644271533446. Residues are 0 and .000549949820902. The displayed point plus residue is insufficient to predict the engine's future. A full comparison must account for the retained feature vector. All three results concern software. No human outcomes were measured.

## SHA-256 of tested files

Paths after the audit script are relative to apps/ida-live. The JSON file documents the axis constants mirrored in the test.

~~~text
693e5ee4fe265843cacb2a39ad03b8930d537d80b1508bf00607d255dab9cad3  audit_gate.py
cbf717faf9cebba975e122f63902fb02dc86cafd7f8f7b6f1a5bbfa22fc3a238  ida_live/analysis/gate.py
3148d4b17486e6f2c79c74a9767e8b5d01a70736e44fb3d0d11f277b78bb1596  ida_live/analysis/common.py
ca06e79716a7c7faf8aea5911609cda683c405e9d0b59693fd402db651b5c980  ida_live/geometry.py
fabd7281fd3549674e865993c4bc123b62544413f6b573054d4f0aeb5a95a37f  ida_live/state.py
3e73bf964f2281cedf08bf5ad2f397cfb87d1ab99d325da9a17068a84c55b3c1  ida_live/config.py
3ed1ee944fb83843126461914bda3f463786464c0db3701a1cec8caef4253ec1  maps/default.json
d06c1475fdcb76c56cdf235a7b13a00c466939ed123fc0aa40ea42f78b234349  ida_live/__init__.py
4d914be1d3bb9828947d9a3268b7923b4e102fc6f625c460fc1e8ee6f73e34c0  ida_live/analysis/__init__.py
~~~
