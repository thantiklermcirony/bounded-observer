[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R112/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# When two laws give the same length

**Daniel John Murray · Bounded Observer programme · R112 · 24 December 2026 · Working paper**

[Try the two ruler readings](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R112/Meter/index.html) · [Try the wave test](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R112/index.html) · [Main derivation](Meter/README.md) · [Reproduce the checks](Checks.md)

## The question

Suppose we live inside an expanding space. We watch two freely moving marks separate. Their final distance agrees exactly with the prediction of a proposed law. Could a different law give the same distance if the expansion started slightly faster?

**Yes, even for the two most widely separated laws in the family below. Measure the same separation once earlier and the ambiguity disappears.** The early reading is useful because a changed launch and a changed interaction affect the history at different rates. Taking a more precise final reading alone cannot resolve an exact match.

## Main result

The experiment starts with a spatially varying wave in an anisotropic expanding space. The wave, gravity and the material carrying the receiver are evolved together in a classical continuum model. The coupling $\eta$ changes the propagation across a winding and the pressure that drives expansion in a third direction. The unwanted parameter $\xi$ changes the initial expansion rate in that third direction. The Hamiltonian constraint is respected at every launch.

The observable is the logarithm of the ratio of the separation now to its launch value. The marks follow comoving geodesics in the third direction. This ratio cancels the arbitrary choice of coordinate units.

| Given information | What follows in this model |
|---|---|
| One exact reading at time 0.24, initial rate unknown | A universe at $\eta=12$ has a match at $\eta=0$ with the rate shifted by about 0.00003428. |
| Readings at times 0.10 and 0.24 | They identify both parameters throughout $0\le\eta\le12$ and $|\xi|\le0.00005$. |
| Both log readings have absolute error at most $10^{-8}$ | The range of all compatible couplings has width less than 0.174. |
| Initial rate known, late reading has the same tolerance | The compatible range has width at most 0.04. |

The [proof](Meter/README.md) uses interval bounds on the response to each parameter throughout the rectangle and a global inequality. It supplies a case where one observation fails and a second one suffices. It is conditional on the remaining physical inputs, especially the matter law, prepared wave spectrum, dust density, and timing. There are no measurements of our universe in this table.

## How this extends R111

[R111](../Inside-R111/README.md) exhibits a family of interactions that vanishes on an entire class of planar histories. A three-form made from three field gradients is zero if all three gradients lie in the same two-dimensional span. More measurements confined to that span cannot detect its coefficient. A wave across the original plane activates it. The earlier nonlinear existence argument did not specify how large a pulse a noisy detector could use.

This paper follows two paths with different experimental assumptions.

### A finite signal and a gravitating receiver

In the [paired-wave construction](Equations/README.md) seven pairs of real components have a spatially uniform *total* stress at each time. One component in a rotated field basis has a strongly varying local wave. The symmetry makes the fully coupled gravitational evolution tractable. The launch is extended and contains tails. It does not demonstrate a compact signal front.

In the nominal launch the [field calculation](Meter/README.md) separates $\eta=0$ from $\eta=12$ everywhere in a small position and time window. Even with an absolute offset of 0.0004 the readings lie on opposite sides of 0.0103. A [finite internal quantum clock](Receiver/README.md) gates the contact. With 145 independent linear readouts and their conjugate partners the conditional probability of a wrong majority decision is below $8.4\cdot10^{-10}$. A different response with the comparison programmed into the coupling needs only one pair. The quantum storage guarantee runs from the end of the contact at 0.565 through time 0.60.

The model pays for positive rest energy with comoving dust. Its exact cancellation is in the **mean** force using matched pairs. Individual quantum fluctuations and the gravity of localized massive detectors remain outside this approximation. The device reads the **wave**. The two-mark inference above assumes a separate ability to read the material stretches accurately.

### A single field and a localized transverse pulse

[Single](Single/README.md) keeps one real field, compact support in the transverse direction and uniformity in the other two directions. A conserved current bounds the nonlinear error including gravitational response and motion of a freely falling test reader. A launch of $10^{-10}$ separates $[0,1]$ from $[10,12]$ at proper time $0.541\pm0.009$ with absolute field error up to $1.5\cdot10^{-11}$. A more accurate crossing measurement estimates the coupling within 0.78. This sufficient amplitude is very small. The ideal reader contributes no stress here. The error guarantee for the paired quantum receiver cannot be transferred to this experiment.

## What is established

The starting point is general relativity coupled to a family of specified scalar actions and, in the paired model, dust. The result concerns which of those laws an observer with stated resources can distinguish. It leaves the selection of the action itself open. The [Lean source](../../../papers/observation-2026-12-24/Inside-R112/Bridge.lean) verifies conditional calculus, algebra and error implications. The field reduction, directed numerical enclosures and apparatus arguments are separately checkable. A formal derivation of all physics and experimental validation remain open.

The most direct next test is to put a physical device on the **two ruler readings** and allow its forces to perturb them. The bound above gives the device a quantitative target.
