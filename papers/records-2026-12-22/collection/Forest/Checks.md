# Reproduce chapter 37

[Guide](README.md) · [Verification script](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous checks](../Flow/Checks.md)

Keep the 37 directories together and run inside Forest. The interactive page works offline. The tested Windows environment used Python 3.12.14 with assertions enabled.

    python -m pip install numpy==2.3.5 scipy==1.17.0 numba==0.63.1 llvmlite==0.46.0
    python -B verify.py

The default checks hash all archived files except the current manifest, check local links, count formal dependencies, regenerate eight tables using the preserved transfer calculations, and check the 396 numbers embedded in the viewer. [The local comparison plan](Design.md) was recorded after inspecting the files and example measurements and before computing the diagnostic scores. Its checksum is fixed separately in the verifier. This does not constitute a public time stamp.

## Full computation and raw files

    python -B release.py
    python -B verify.py --desi --lean --full

* The first command obtains about 551 MB from the [public DESI release directory](https://data.desi.lbl.gov/public/dr1/vac/dr1/lya-correlations/v1.0/) and the small [Vega instrument template](https://github.com/andreicuceu/vega/blob/master/vega/models/instrumental_systematics/desi-instrument-syst-for-forest-auto-correlation.csv). The default location is two directories above Forest under work/forest-raw. Set FOREST_DATA to an explicit directory if preferred. It accepts existing inputs only with the specified SHA-256 hashes. The two FITS hashes come from [DESI's release manifest](https://data.desi.lbl.gov/public/dr1/vac/dr1/lya-correlations/v1.0/dr1_vac_dr1_lya-correlations_v1.0.sha256sum). The Vega file is pinned by content. Manual offsets are specific to these exact bytes.
* --desi regenerates the comparison, distance and cancellation scan, convex envelope and rapidly varying spectra test. This uses the local verified files, with no automatic downloads in the verifier. The main data and covariance are unmodified. We select rows and transform model predictions. Cite [DESI Collaboration, Data Release 1](https://arxiv.org/abs/2503.14745), [DESI 2024 IV](https://arxiv.org/abs/2404.03001), [DESI data license](https://data.desi.lbl.gov/doc/acknowledgments/) and the [DESI notice](DESI-NOTICE.txt). The data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* --full reruns the initial integrations, three basis columns, microwave projections and lensing inputs from the archived physics code. No DESI files are necessary for this option alone. Allow several minutes, five workers and ample memory. Use the numerical programs individually for a shorter check. To regenerate from the initial equations run sky.py, dense.py and bending.py without path arguments. Their optional path arguments are local development caches only. All text comparisons are strict on the tested environment. Tiny roundoff, particularly parallel reductions, can cause differences on another build. Inspect any mismatch.
* --lean recompiles the five sources in Forest using Lean 4.37.0-rc2, warnings as errors and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path. Check the resulting axiom reports against the text logs. The earlier chapters are available with --previous which invokes the earlier default checks recursively, forwarding the Lean flag. Older chapters have additional dependencies, see [their instructions](../Flow/Checks.md).

## Formal scope

| File | Count | Scope |
|---|---:|---|
| [Prepare](Prepare.lean) · [log](Prepare-log.txt) | 4 | Separation of input balls, covariance range and conditional bounds |
| [Domain](Domain.lean) · [log](Domain-log.txt) | 5 | Equality of restricted laws passes to records, common covariance implies common quadratic forms, a conditional positivity margin |
| [Forest](Forest.lean) · [log](Forest-log.txt) | 17 | Projected contrast, exact error threshold and score changes |
| [Trace](Trace.lean) · [log](Trace-log.txt) | 8 | Finite-dimensional compensation of perturbations with small measured response |
| [Wave](Wave.lean) · [log](Wave-log.txt) | 12 | Finite block cancellation and positive pairs with prescribed geometric loss |

Only these statements have been machine checked here. Neither floating-point forecasts nor the harmonic support proof nor a law of nature is certified by these compilations.

## Evidence map

| Reading | Source and results |
|---|---|
| [Causal preparation](Preparation.md) | [prepare](prepare.py) · [bound](prepare.txt) |
| [Exact causal construction](Domain.md) | [domain](domain.py) · [checks](domain.txt) |
| [Broad bands](Bands.md) | [wide](wide.py) · [fit](wide.txt) · [smooth](smooth.py) · [bounds](smooth.txt) |
| [Measurement](Survey.md) | [release](release.py) · [projection](project.py) · [comparison](score.py) · [rows](score.txt) · [polar integration](polar.py) · [comparison](polar.txt) |
| Sensitivity | [directions](cancel.py) · [scan](cancel.txt) · [convex sets](hull.py) · [bounds](hull.txt) |
| Dynamics | [integration](transfer.py) · [responses](transfer.txt) · [alternative solver](independent.py) · [check](independent.txt) · [basis](columns.py) · [columns](columns.txt) · [displacements](shifts.py) · [errors](shifts.txt) |
| [Resolution](Resolution.md) | [positive waves](waves.py) · [checks](waves.txt) · [survey](resolve.py) · [gaps](resolve.txt) |
| Independent probes | [sky](sky.py) · [results](sky.txt) · [denser sky](dense.py) · [results](dense.txt) · [lensing](bending.py) · [results](bending.txt) |
| Reader | [interactive comparison](index.html) · [data checks](view.py) |
