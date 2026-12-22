[All studies](../../ORDER.md) · [Original source](../../collection/Population/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 30

[Chapter guide](README.md) · [Verifier](../../collection/Population/verify.py) · [Manifest](../../collection/Population/SHA256SUMS.txt) · [Prior checks](../Structure/Checks.md)

Extract all 30 folders together. In Population use Python 3.12 with assertions enabled. The [interactive page](../../collection/Population/index.html) reads its data locally. The new tests need no network connection.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

To check the [Lean file](../../collection/Population/Population.lean), use Lean 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on its search path.

    python -B verify.py --lean

Optional recursive replay of the earlier chapters needs several gigabytes.

    python -B verify.py --lean --previous

## Calculation map

| Input and saved result | Scope |
|---|---|
| [spectrum.py](../../collection/Population/spectrum.py) · [output](../../collection/Population/spectrum.txt) | Exact rational spatial products in two small eigenspaces, reconstruction, all-pair response bound by outward integer estimates and Bernstein polynomials. |
| [observer.py](../../collection/Population/observer.py) · [output](../../collection/Population/observer.txt) | Prime-power counts, bit capacity and a pair of disjoint moment examples. The existence theorem is imported in the paper. |
| [pair.py](../../collection/Population/pair.py) · [output](../../collection/Population/pair.txt) | Parallel-frame derivative kernels versus spectral sums and a separate spacing-80 test. The last column lists indices in hundredths of one ruler. |
| [patterns.py](../../collection/Population/patterns.py) · [output](../../collection/Population/patterns.txt) | Ten finite populations, five epochs, peak search and fits with the reported covariance. Finer population, temporal and binning checks. |
| [shell.py](../../collection/Population/shell.py) · [output](../../collection/Population/shell.txt) | Two peak brackets using exact integer trigonometric enclosures and the prior analytical response estimate. |
| [survey.py](../../collection/Population/survey.py) · [output](../../collection/Population/survey.txt) | BOSS bin contrasts and distance comparisons. [Source extract](../../collection/Population/survey_sdss.txt) and [provenance](Survey.md) included. |
| [floor.py](../../collection/Population/floor.py) · [output](../../collection/Population/floor.txt) | Rational certificate on the entire frequency range. Separate numerical three-frequency spectra near that variance bound. |
| [cost.py](../../collection/Population/cost.py) · [output](../../collection/Population/cost.txt) | Variance, skewness and clock-gradient inequalities. The Gaussian tail illustration uses floating point. |
| [uniform.py](../../collection/Population/uniform.py) · [output](../../collection/Population/uniform.txt) | All-frequency energy and bin constants. Reuses the variance certificate at the three epochs. |

The [exploratory weight search](../../collection/Population/dualwork.py) and its [result](../../collection/Population/dualwork.txt) are included for provenance. The verifier uses the fixed integer weights in floor.py so the certified bound is independent of the optimizer. The archive includes the discovery step but does not require that other versions of an optimizer find identical weights. Exact text replay of numerical examples can depend on platform and package versions.

The verifier recomputes all embedded chart values and checks local link targets. Browser layout was checked at wide and narrow sizes. Interaction checks covered seven spectra, three sample choices and ten record sizes. Earlier files are compared byte for byte to the preceding verified archive before packaging.

There are 32 new [Lean dependency reports](../../collection/Population/Population-log.txt) in addition to 866 previous ones. These cover the spatial coupling algebra, the triangular inverse given the recurrence, positivity budgets, fourth differences, oscillator energy identities, finite sums and selected inequalities. They do not constitute a formalization of the geometric field equations, analytical estimates, topological theorem, observational assumptions or code. Neither the number of files nor the number of statements estimates progress toward a complete theory of nature.
