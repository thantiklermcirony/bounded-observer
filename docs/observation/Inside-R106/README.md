[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R106/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# R106 · What part of a field can an observer actually read?

**Daniel John Murray · The Bounded Observer · 24 December 2026 · Local research draft**

[Interactive experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R106/index.html) · [Main argument](Diamond/README.md) · [One central reader](Line/README.md) · [Verification and scope](Checks.md) · [Lean](../../../papers/observation-2026-12-24/Inside-R106/Bridge.lean) · [Public research through R101](https://github.com/thantiklermcirony/bounded-observer/tree/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24)

A bit can be perfectly clear to someone given the whole system and effectively unreadable to anyone who has to live inside one small part of it. In the finite example here, a global flux measurement reads the bit with certainty. A reader with the specified local access has less than **50.00016%** success on one try, even with an optimal choice of equipment. Both statements describe the same pair of preparations.

The calculation starts from a physical field law and the region that can reach the observer by a deadline. It gives an answer to a narrower question than deriving that field law from the existence of observers. For the specified fields, we can put a number on the distinction an observer can access.

## The main result

Take three independent free Maxwell fields in conformal vacuum noise on prescribed spatially flat conformal spacetime. Change their uniform electric components by a common amount $\delta$ along the three corresponding axes. Limit the reader to the open causal region $`|\mathbf x|+|t|<a`$. In the continuum set
$$
C=\frac{9\pi^2}{32}a^4\delta^2.
$$

* **From outside**, $C$ is the least squared coherent amplitude of a global change reproducing the required interior field difference.
* **From inside**, $e^{-C/2}$ is the smallest root overlap of local measurement outcome distributions. The weighted electric field that achieves the limit has weight proportional to $\sqrt{a^2-r^2}$. The best regular Fisher information grows as the fourth power of the radius.
* **From a working probe**, a linear drive writing a phase difference $\Delta\Phi$ leaves a field displacement of squared norm at least $(\Delta\Phi)^2/(4C)$ for $C>0$. The same weight approaches equality. A parabolic weight instead minimizes radiated energy at fixed response in the pulse limit and retains **64/75 of the ideal Fisher information**.

[Diamond](Diamond/README.md) proves the equalities and bounds. [Patch](Patch/README.md) separates a self-generated phase from genuine sensitivity to an incoming field. The torus example in the opening uses bounds on its own constant, not the continuum formula. Guessing probability and root overlap are different measures. The exact optimal guessing probability is not known here.

The framework's useful distinction is between a description of the whole field and the part to which the observer has access. Ordinary spatial coordinates and distances remain useful in this example. The mistake would be to infer equal access to every coordinate or to all the information stored across a spatial slice.

## One central reader

[Line](Line/README.md) gives a second route to the optimal statistic. In this free-wave problem a time-weighted reading at the centre equals the simultaneous weighted reading across the ball. With a separate signed switch fixed in proper time, the two prescribed geometric histories give different mean readings. For the example window the earlier-minus-later contrast of the means is **13.57% for the expanding member and zero for the turning member**. The single-pass noise is unresolved as a practical constraint. A conservative many-copy construction is included.

## Why we asked this question

In R104 a change of the volume variable could make an expanding solution appear to turn around. In R105 a prepared pair of probes coupled to rest and electric energies could distinguish two specified physical volume laws using three pulses and two memory bits. The apparatus used a shared homogeneous control. It left open the effect of other quantum waves and the ability of a local reader to collect a record.

R106 finds a serious failure in one extension. Identical homogeneous electric energies allow two different responses of the surrounding waves. If those waves see the full switched kinetic coefficient, they can learn the probe path so well that the electric interference bit becomes almost random. In a sufficiently broad band the omitted energy would also overwhelm the prescribed background. A uniform displacement coupling avoids the wave problem in a restricted sector. Localizing it brings back the question of what it can learn and at what cost.

## Read by question

| Question | Finding and limits |
|---|---|
| [1 · What can a bounded reader learn?](Diamond/README.md) | Exact local overlap in the continuum, explicit periodic bounds and a finite-energy limiting profile. Assumes common vacuum covariance and no external information about the label. |
| [2 · Can a phase hide its origin?](Patch/README.md) | A compact linear control can return the field exactly and write a phase. In that case it loses sensitivity to every incoming free wave. An orthogonal series computes the outgoing record from projected moments. |
| [3 · Which wave carries the path?](Leak/README.md) | A long wave responds almost equally to both paths. Six other mode pairs allow a fixed global counting rule with error below 0.000789 before finite corrections. |
| [4 · Does the result survive a finite quantum clock?](Finite/README.md) | On one expanding history, path success exceeds 99.9% while the electric phase bit lies within 0.001 of an even split. In the free-mode control the two expected bits are recovered above 99.999%. Different experiments, integrated gravitational constraint only. |
| [5 · Can all the other waves be ignored?](Cost/README.md) | An explicit finite band already violates the small-feedback approximation for the stipulated kinetic switch. An alternative high-baseline scaling changes the physical preparation. |
| [6 · Are other couplings possible?](Shift/README.md) | A polarization action matches the homogeneous energy and its variation at sharp flux, leaving the nonzero oscillators free under uniform control. |
| [7 · Could every measured frequency agree?](Inverse/README.md) | Full ideal vacuum rays identify the fixed-speed quadratic history in the specified class. A finite set can miss it. Two histories agree for 80 directed vectors and differ sharply in the next occupied shell. |
| [8 · Can a local reader collect the whole experiment?](Reach/README.md) | A causal volume bound, localized classical field construction and quantum cost for distinguishing a prescribed packet from vacuum. |
| [9 · What do actual records tell us?](Lab/README.md) | A new binary classification task on 66 distributions from [Bienfait et al., Figure 4(d)](https://clelandlab.uchicago.edu/pdf/bienfait_eraser_PhysRevX_2020.pdf#page=6) improves from 50.20% with the better single output to 57.53% with both. The graph alone leaves the hidden path information ambiguous. No raw shots or cosmological inference. |
| [10 · Can one reader perform the measurement?](Line/README.md) | Exact free-wave identity and an ideal proper-time comparison on the two geometries. No finite self-powered instrument or reliable one-shot result. |

## What remains open

The field, geometry, state, symmetries and accessible observables were chosen. R106 does not establish their unique selection, a bounce, a complete theory of nature or a discovery about consciousness. No claim of priority or independent peer review is made.

The next decisive question is whether a **single local apparatus**, powered by its own degrees of freedom and confined to a causal region, can distinguish the two geometric histories when its incoming state, clock, switching energy and gravitational influence are all included. Line gives the ideal means and a variance bound. Next include a physical clock, battery and readout in the comparison and test the achievable single-pass error. The flux-sign example is a calibration test for that programme, not a comparison of the two geometries.
