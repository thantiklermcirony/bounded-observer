# How long must the observer wait?

**Daniel John Murray · The Bounded Observer · R318 · 28 December 2026 · Working study for review**

[General theorem](Deadline.md) · [Spin models](Soft.md) · [Finite probe](Amplitude.md) · [Photon test](Photon.md) · [Reproduce](Checks.md)

Suppose a small material system adjusts to a signal and eventually gives the right reading. Now make the world being probed larger. Does the adjustment still come in time? And can the observer use a signal strong enough to register?

**In a specified class of local systems the right static answer can become inaccessible on every fixed deadline.** We find a construction where an infinitesimal test succeeds in all six directions being checked. It fails two further tests when the order of the measurements changes. This is a claim about which physical task a model can perform.

## The general result

Take light on a fixed cubic web and give every site a finite amount of local matter. The matter can interact, vary between sites and have excitations of vanishingly small energy. At the reference setting the matter and the light are independent. Let the coupling respond linearly to differences of the local clock rates. Keep the same energy convention in every comparison.

The [deadline theorem](Deadline.md) relates three quantities.

* The extra vacuum energy when clock rates vary but the spatial rulers stay fixed.
* The static change of energy needed to sustain externally imposed electric and magnetic fluxes.
* The time for the material to supply its share of that correction under a weak drive.

If the vacuum response has no leading two-derivative term and the material supplies the required static correction, its response must shift to lower and lower excitation energies. Every fixed-duration test with the specified drives loses that contribution. A material with an excitation gap bounded away from zero cannot even supply the static correction under these hypotheses. A direct quadratic coupling, as in R317, changes the problem.

## Where a calculation can give both answers

In the [worked construction](Soft.md) twelve qubits per vertex can move excitations to neighbouring sites. One marked site prevents a zero-energy degeneracy. For a clock profile of period $L$, put $g=\sin^2(\pi/L)$. The results refer to the first correction in $g$.

| What is held fixed | Outcome |
| --- | --- |
| First take the weak-source coefficient and allow full static adjustment | All six stiffness errors cancel through the specified order. The extra vacuum loss is about $0.40646g^2$ at large size. |
| Apply a weak step and read after a fixed time | The normalized correction goes to zero. The time needed for a substantial response grows as $L^2$ in this example. |
| Keep a nonzero clock contrast and a nonzero transverse magnetic flux | Even after full relaxation, the fraction of the error corrected goes to zero. [All-state energy bound](Amplitude.md) |
| Increase the photon wavelength first at fixed clock pattern | The desired quadratic speed coefficients return. |
| Increase both lengths together | A resonance of the marked site can suppress or double the leading wave correction. [Photon spectrum and limits](Photon.md) |

A static energy comparison, a timed readout and a travelling photon are different experiments. The calculation gives a reason to specify all three before deciding whether a microscopic rule succeeds.

## Limits of the conclusion

The construction uses an externally specified clock profile, finite matter on a supplied three-dimensional lattice and a free field whose oscillators have unbounded occupation. It does not explain the origin of those ingredients. The arithmetic starting rule, affine coupling, fixed mode count, initially independent sectors and energy subtraction are essential to the general argument. No assertion is made about actual vacuum gravity, human response times or biological observations.

[27 Lean statements](Checks.md) check supporting inequalities. The locality argument, spin and photon reductions, and limiting theorems are paper proofs. The four computational replays use synthetic systems. Independent review and experimental evidence remain separate requirements.
