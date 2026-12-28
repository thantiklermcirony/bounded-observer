# Can we tell whether two readings share a history?

**R326 · Daniel John Murray · 28 December 2026 · Exploratory reanalysis**

[Derivation and results](Evidence.md) · [Data and analysis order](Sources.md) · [Run the checks](Checks.md)

A measurement can leave four possible labels for a single qubit. Pairing the labels in different ways changes what a purity estimate means. We asked whether the published values for five trapped ions and their smaller subsystems are consistent with a particular common list of records. [Stricker et al., experiment](https://doi.org/10.1103/PRXQuantum.3.040310) · [Figure data](https://zenodo.org/records/7054827)

**The simple prediction failed in all 400 comparisons.** An exploratory calculation with blocks of 100 fits the arithmetic of all 400 quadratic entries. After selecting candidate denominators, all 500 local pair checks pass. Requiring a common history across the two figure tables is much stricter. Only one of 46 eligible comparisons passes.

This rules out a specific way of combining the numbers under stated assumptions. It cannot establish how the figures were produced. The experiment need not have used identical records across panels. The conclusion for the programme is practical. Specify which records the observer can actually join before treating several summaries as one observation.

[Audit and residuals](audit.txt) · [Synthetic example](records.txt) · [Seven supporting algebra statements](Reference.lean)
