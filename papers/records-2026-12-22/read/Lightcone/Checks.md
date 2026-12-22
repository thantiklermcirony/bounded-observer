[All studies](../../ORDER.md) · [Original source](../../collection/Lightcone/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 31

[Guide](README.md) · [Verifier](../../collection/Lightcone/verify.py) · [Manifest](../../collection/Lightcone/SHA256SUMS.txt) · [Prior checks](../Population/Checks.md)

Extract all 31 directories together. Run in Lightcone with assertions enabled. Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0 were used here. The interactive chart and computations use local data. Exact text replay of floating-point results can vary across operating systems and numerical libraries.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For Lean use 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

The optional flag --previous invokes the earlier verifiers recursively. Each earlier manifest covers only the editions already present at its creation. The latest manifest covers all included files except itself. Packaging checks all thirty earlier chapters byte for byte against the preceding edition. The default chapter checks comprise the following.

| Inputs and results | What is checked |
|---|---|
| [criterion.py](../../collection/Lightcone/criterion.py) · [output](../../collection/Lightcone/criterion.txt) | Exact angular derivative synthesis, polynomial inversion and squared residuals for individual jets and mixtures. |
| [shear.py](../../collection/Lightcone/shear.py) · [output](../../collection/Lightcone/shear.txt) | Independent sky projections, necessary variance relation and upper bounds. |
| [ray.py](../../collection/Lightcone/ray.py) · [output](../../collection/Lightcone/ray.txt) | Two descriptions of redshift, two calculations of distance, numerical refinement and inversion. |
| [ceiling.py](../../collection/Lightcone/ceiling.py) · [output](../../collection/Lightcone/ceiling.txt) | Rational margins for direct counts, previous [BOSS sample](../Population/Survey.md) and a Gaussian benchmark. |
| [carriers.py](../../collection/Lightcone/carriers.py) · [output](../../collection/Lightcone/carriers.txt) | Difference between populations, finite-bin estimate and pushforward tests. |
| [fossil.py](../../collection/Lightcone/fossil.py) · [output](../../collection/Lightcone/fossil.txt) | Rational variance bound, three-sample numerical fit, omitted waves and quadrature changes. |
| [anisotropy.py](../../collection/Lightcone/anisotropy.py) · [output](../../collection/Lightcone/anisotropy.txt) | [Pre-reconstruction tables](../../collection/Lightcone/anisotropy_sdss.txt), directional test, geometry and bin sensitivity. |
| [flow.py](../../collection/Lightcone/flow.py) · [output](../../collection/Lightcone/flow.txt) | Independent growing preparation, passive bias, inner integral sensitivity and fixed-template transfer. |
| [screen.py](../../collection/Lightcone/screen.py) · [output](../../collection/Lightcone/screen.txt) | [Planck rows](../../collection/Lightcone/screen_planck.txt), uniform emission screen, optimized mixtures, degree tail and background allowance. |

The [visual comparison](../../collection/Lightcone/index.html) embeds its own numbers. The verifier recalculates them. The interface was checked on wide and narrow screens and across all 72 combinations of controls.

The 34 new [Lean reports](../../collection/Lightcone/Lightcone-log.txt) supplement 898 previous ones. They cover algebraic reductions, energy identities, the positive sum and its zero criterion, and parts of the motion test. The geometry, integral estimates, covariance reconstruction and physical interpretations still require mathematical and empirical review. No count of statements measures how close the programme is to a verified theory of nature.
