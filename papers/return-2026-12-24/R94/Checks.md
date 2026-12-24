# Reproduce R94

[Research map](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [R93 checks](../R93/Checks.md)

Extract the archive to a short path and open the Inside-R94 directory. Keep assertions enabled and preserve file endings.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
python -B verify.py --lean --display --browser /path/to/chromium
~~~

Portable mode checks file hashes, local links, expected script and formal file coverage, the pinned 1,652-file R93 tree and the format of the saved Lean axiom logs. Default mode also replays eleven scripts and compares their console output. The Lean option recompiles seven new modules with warnings treated as errors. It compares 25 declaration reports, allowing only propext, Classical.choice and Quot.sound. The earlier edition is pinned and has its own verifier. The display option runs the six-photon demonstration checks. Supplying a browser adds two offline browser suites.

## Formal statements

| Lean source and recorded output | Checked scope |
|---|---|
| [Kinetic](Kinetic/Kinetic.lean) · [4](Kinetic/Lean-log.txt) | Event pressure identity, tangent and chord remainders, finite weighted ensemble bounds. |
| [History](History/History.lean) · [4](History/Lean-log.txt) | Transport derivative, pressure relations, derivative bound used for small spectral shifts and the endpoint energy difference. |
| [Witness](Witness/Witness.lean) · [5](Witness/Lean-log.txt) | Admissible energies, projection equality for arbitrary scalar test functions, mixed fourth moment, common homogeneous energy curves, no two-event ambiguity. |
| [Grid](Grid/Grid.lean) · [1](Grid/Lean-log.txt) | Reconstruction uniqueness from line sums and the indicated long pairs on an equally spaced finite grid. |
| [Blank](Blank/Blank.lean) · [5](Blank/Lean-log.txt) | Uniform response, matching levels, finite differences, empty-window comparison and sign for a common strictly increasing response. |
| [Band](Band/Band.lean) · [3](Band/Lean-log.txt) | Band inclusion bound, minimum energy fraction for the four specified cases and mass budget for a finite mixture given the supplied allowance. |
| [Stress](Stress/Stress.lean) · [3](Stress/Lean-log.txt) | Cross-product area, tensor contraction after specifying the scalar products, exact variance separation. |

The fluid and particle models, probabilistic assumptions, coupling to Einstein gravity and experimental interpretation are inputs to these formal calculations. The analytic inverse, rank lower bound, continuous ambiguity and quantum storage inequalities also use written proofs outside Lean. The formal statements are explicitly scoped. They do not establish the presence of the proposed emitters or a complete fundamental dynamics.

## Calculations and data

* [Kinetic](Kinetic/results.txt), [Transport](Transport/results.txt) and [History](History/results.txt) cover pressure extrema, moving emission, two background solvers, conditioning and small changes of level spacing.
* [Witness](Witness/results.txt), [Grid](Grid/results.txt), [Smooth](Smooth/results.txt) and [Stress](Stress/results.txt) check allowed events, finite ranks, continuous projections and direct tensor realizations.
* [Camera](Camera/results.txt) uses [one archived time-of-flight matrix](Camera/README.md). [Blank](Blank/results.txt) applies simulated detection models to synthetic pair laws and to a binned version of that empirical distribution. [Readout](Readout/results.txt) tests separate quantum writer models.
* [Sky](Sky/results.txt) uses [COBE and Planck measurement and instrument tables](Sky/README.md) with the stated energy scale and foreground assumptions. The source FITS archive is external. The response columns and FIRAS table required by the default check are local.
* [Six-photon display](Demo/index.html) · [calculation](Demo/results.txt) · [browser](Demo/layout.txt). [Recorded photons](Camera/index.html) · [browser and source matrix checks](Camera/layout.txt).

The replay environment uses Python 3.12.14, NumPy 2.3.5, SymPy 1.14.0, mpmath 1.3.0, Playwright and Chromium-based Edge. Fresh formal checks use Lean 4.37.0-rc2 and mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e with the library and its dependencies on LEAN_PATH. Runtimes are external. Exact console comparisons may flag last-place changes on other stacks. No network is required once dependencies are present.
