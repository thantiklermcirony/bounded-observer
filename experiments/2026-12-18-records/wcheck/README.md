# Does the order of the list predict the witness?

**Brisbane, March 2024, qubit 81 · retrospective methods and checks · 18 December 2026**

The original experiment estimates a determinant called a dimension witness. A setting's average response can inherit a dependence on its neighbours when their relative frequencies vary by setting. The March lists let us ask three distinct questions. Each result below uses the same archive. The qubit had already stood out in earlier work.

| Question | Finding in this archive | How to inspect it |
|---|---|---|
| Does equalising predecessor frequencies move the pooled result? | The absolute witness falls 72.13% when every target gets a 50/50 mix of two predecessor classes. Only 17 of 41 collection–qubit cases improve. | [Estimates](main/README.md) · [independent arithmetic and whole-job uncertainty](precision/README.md) |
| Does the order carry information about differences between jobs? | A geometric score computed without response fitting correlates .948 with the 22 job witnesses. The corresponding score from the next position correlates .035. | [Derivation](main/README.md) · [each job](main/geometry_jobs.csv) · [independent calculation](crosscheck/README.md) |
| Can one forecast a job's witness from its list? | Training on the first 11 jobs and forecasting the last 11 lowers mean absolute error from 30.63 to 10.73 in units of 10⁻⁵. Always predicting zero gives 23.00. | [Forecasts, timing controls and selection](transfer/README.md) · [analysis plan](transfer/PLAN.md) |
| What could arise by chance? | Shuffling measured fractions within actual jobs and generating new lists under a fitted history effect answer different questions. | [Conditional tests and simulations](chance/README.md) |
| How could we challenge the explanation? | Two balanced loops and two opposite-order challenges preserve how often every target is used. The generated outcomes are synthetic. | [Proposed experiment and counterexample](design/README.md) |

## What can be inferred

The results describe **listed** neighbours in public count summaries. The historical backend order, intervening reset behaviour and preceding individual readouts are unverified. A label's ideal one probability supplies the history score. A simple classical detector that responds to this label can generate nonzero pooled witnesses even though each fixed-history table gives zero. This is one possible explanation. Timing, drift and other histories remain open.

The change in the pooled determinant is sensitive to the selected jobs and the way neighbour classes are defined. Resampling 22 whole jobs gives a central 95% range of −1.46 to +25.70 for the reduction in magnitude in reporting units. The interval includes zero. The second bootstrap implementation gives −1.57 to +25.62 with a different seed. Neither reweighting nor prediction establishes a fraction physically caused by memory. The formal claims of the wider framework retain their existing scope.

## Reproduce without altering the archive

From this directory, install dependencies in an isolated Python 3.12 environment. All checks after installation run offline. They make no calls to hardware.

```sh
python -m pip install -r requirements.txt
python -B reproduce.py --quick
python -B reproduce.py
```

The quick run verifies the input digests, source totals, reweighting, geometric calculations, independent bin checks and proposed schedules. It compares 12 tables. The full run adds resampling, held-out forecast tests, exact assignment counts, timing controls and chance calculations. It compares 35 tables. Use `--verbose` to see script output. The default runner copies only the three input files and scripts to temporary storage and computes fresh outputs. It checks the ordered fields of every generated CSV against the saved tables. The tolerances for floating-point differences are 10⁻⁸ absolute or 10⁻⁹ relative. It checks text and integer entries exactly. Running individual analysis scripts directly can replace their local CSV outputs.

The reference versions are in [requirements.txt](requirements.txt). Seeded generators, tied ranks, numerical libraries and the linear solver may differ on other installations. The [independent schedule verifier](design/verify_design.py) needs only the Python standard library and checks the saved lists without regenerating them.

## Inputs and credit

The aggregate counts are by T. Rybotycki, T. Białecki, J. Batle, J. Tworzydło and A. Bednorz, [earlier release](https://doi.org/10.5281/zenodo.17223687) and [v7](https://doi.org/10.5281/zenodo.21775462), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). These calculations use the two [previously grouped count files](../circuits/inputs/) and a [reference extract of earlier tables](sources/published_tables.json). See the [provenance check and earlier analyses](sources/README.md), [companion readout study](../circuits/README.md) and [execution caveats](../circuits/SCHEDULE.md). The new summaries and proposed designs are exploratory work by the Bounded Observer project.
