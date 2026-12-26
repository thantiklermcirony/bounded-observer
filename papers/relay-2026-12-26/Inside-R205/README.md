# What a particle count can miss

**Daniel John Murray · The Bounded Observer · R205 · 26 December 2026 · Research in progress**

[Interactive examples](index.html) · [Counting theorem](Modes.md) · [Finite operations](Finite.md) · [Collision test](Scattering.md) · [Verification](Checks.md)

A map of possible energies and momenta can miss a second field altogether. One free neutral scalar field and two independent copies have the same set of allowed frequencies. A coarse detector can also make the opposite mistake, counting two motions of one particle as two independent particles.

**What observations are enough to tell the difference?** In a massive sector with the assumed continuous spacetime symmetry, compare responses between moving laboratories. Select the same wave packet and the same spin component. An independent response left over after this comparison carries information that a list of allowed frequencies discards.

## 1 · Count what survives the comparison

[The main argument](Modes.md) constructs a filter directly from translations and frame changes. At an isolated mass and fixed spin the dimension of its range is the number of independent copies of that representation. In a wider mass band the same dimension can include different masses or a continuum.

[The free-field example](Resolution.md) gives a signal greater than 0.20 for each of two independent equal-mass fields. With simultaneous error at most 0.04 per entry the calibrated test distinguishes these examples from a single copy in the band. One must independently establish isolation before inferring exact coincidence. [The rank criterion](Rank.md) proves the lower bound under errors and covers a choice of rows adapted to the measured table.

## 2 · How a finite observer can approximate the filter

[Four sets of rotations](Finite.md) around different spacetime origins in different moving frames suffice for a uniform approximation theorem. A fixed list of twelve rotations and a central sign, together with inverses, generates finite sequences approximating any integrable average over the connected Poincaré cover in operator norm. The same approximation works across strongly continuous unitary representations, without an energy or spin cutoff. Each new accuracy target can require a much longer list of sequences.

This uses the [six-rotation spectral gap of Lubotzky, Phillips and Sarnak](https://www.ma.huji.ac.il/~alexlub/PAPERS/Hecke%20Operators%20and%20Distributing%20Points%20on%20S2%20II.pdf#page=3). [The rotation calculation](Rotations.md) gives error bounds and a faster signed option. [A nine-setting counterexample](Spin.md) shows why exact recovery from a fixed finite rotation list fails without further assumptions. Uniform approximation still requires the specified operations or independently controlled reading errors. No practical hardware cost is established.

## 3 · When all of that still misses the interaction

[The collision paper](Scattering.md) gives a test for nonidentity of two-particle scattering with explicit bounds on finite-time contamination in a massive local theory. In a known one-spatial-dimensional example the free and interacting models have equivalent spacetime symmetry representations and the same outgoing momentum probabilities. A coherent comparison of early and late packets can distinguish their phases.

[Four binary measurements](Phase.md) recover both parts of a chosen complex scattering amplitude up to the quantified errors. Varying the packet pair determines the two-particle block in the limit. This depends on physical access to coherent combinations of the local operations. This example does not establish the interactions of our universe.

## What remains to be derived

R204 asked how agreement on what laboratories can distinguish would identify a common quantum dynamics. Here we assume the symmetry action obtained there and ask what more the records can reveal. Neither step explains why every physical observer should have the necessary repertoire or why one particular particle spectrum and scattering law is realized.

The main unresolved issue is **selection**. Even complete symmetry information can be consistent with different interactions. A proposed universal law must say which alternatives are excluded and why. The next useful test is to keep the one-particle and symmetry structure fixed while varying the interaction and imposing specific physical requirements on the preparation, survival and exchange of records. If distinct interactions still work, those requirements are insufficient.

The [verification guide](Checks.md) identifies 30 Lean declarations, six calculations, the interactive checks and the portions of the reasoning that remain paper arguments. All examples in this edition are theoretical or synthetic.
