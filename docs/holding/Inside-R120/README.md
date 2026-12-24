[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R120/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Two ways to measure gravity from inside

**Daniel John Murray · Bounded Observer R120 · 25 December 2026 · Ongoing research**

[Interactive experiments](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R120/index.html) · [Central derivation](Bridge/README.md) · [Reproduction guide](Checks.md)

Suppose everything an observer uses to measure gravity also gravitates. What would give the observer a reason to trust a particular number? Try to recover it twice, with different physical preparations, and identify exactly which unobserved changes could fool both readings.

**R120 gives an agreement test between a directional gravity experiment and a quantum record in an expanding homogeneous model.** It also gives counterexamples to stronger claims. The calculations use synthetic data. Einstein gravity and a quantized scalar sector are inputs to the common example. A separate inverse argument restricts which classical kinetic laws can produce the directional response.

## 1. Two readings of one coupling

**Change the pressure.** Pay for a change in one spatial gradient from a moving scalar field so total density stays fixed at the event. Read the first change in several waves. With the homogeneous Einstein kinetic law the wave along the load has zero leading response. A wave at right angles responds most. For unit directions the fraction of maximum response is the squared sine of the angle as reconstructed by the waves. This test gives a gravitational coefficient $\kappa_{\rm area}$.

**Watch a pair of records form.** In a separate preparation a scalar moves through an angular interaction. Two records always agree. The probability they both turn on depends on how far the geometry has expanded. Use the logarithm of the volume ratio directly, leaving the gravitational coupling unknown. The motion inferred from these probabilities gives a second estimate.

For two calibrated preparations with distinct filtered inverse squared momentum moments $A_i$, let $Y_i$ be the inverse squared speed moments from the record scan. The common model requires
$$
 \boxed{\displaystyle \kappa_{\rm area}=
  \frac{2}{3}\frac{A_1Y_2-A_2Y_1}{A_1-A_2}.}
$$
The intercept removes an unknown independent kinetic background with a finite, common mean. A third preparation tests that restriction. The [full argument](Bridge/README.md) specifies the filtered distributions and the required clock and field calibrations.

| True input to the simulations | Wave estimate | Quantum flag estimate | Withheld moment error | Error after changing hidden energy |
|---:|---:|---:|---:|---:|
| 0.8 | 0.800427 | 0.800729 | 0.000307 | 0.918115 |
| 0.4 | 0.400417 | 0.400277 | 0.000128 | 0.458849 |

These experiments share an input coupling by construction. They use different preparations and separate inverse calculations. The table checks that information in the simulated readings is sufficient to recover the input within the tested model. It does not measure a constant of nature. [Wave transcript](../../../papers/records-2026-12-25/Inside-R120/Inverse/check.txt) · [Flag transcript](../../../papers/records-2026-12-25/Inside-R120/Bridge/dual.txt)

## 2. How much of the instrument has become physical?

R119 assumed two ideal switches. The [new apparatus](Meter/README.md) uses kinetic fields with a fixed interaction profile. There is no externally timed gate. The clock, two angular records and two reference angles contribute to the same constraint as the geometry. The exact response law changes from R119. This construction addresses the same calibration task using a different device.

In one free and one interacting channel, insist on zero reflected power for every positive incident momentum and a single probability that orders all those momenta. A standard inverse scattering theorem then leaves only a translated and rescaled reflectionless well. The flag probability is $\lambda^2/(p^2+\lambda^2)$. The apparatus has a localized mode and infinite tails. [Finite cutoffs and a scale test](Meter/Scale.md) show which predictions survive a finite range.

A second question is how the observer knows when to inspect the records. Three winding fields give a local density proportional to inverse volume in this geometry. Including their energy preserves a [finite test of two specified couplings](Bridge/Local.md). With the stipulated preparations, ten or more double flags in 140 trials favors 0.4 over 0.8. The larger of the two calculated error ceilings is below 0.000375. This separate decision assumes exact settings and repeated access to the prepared states. Each pair counts once. The model does not supply a complete autonomous laboratory.

## 3. Which conclusions can be reversed?

| Observation | What follows | What can defeat it |
|---|---|---|
| [Complete passive histories](Inverse/README.md) | Whole matter copies can be offset by a smaller coupling with identical classical histories. A load acting on one sector can distinguish them. | If every copy makes the same intervention, the ambiguity survives. |
| [Zero same-direction response](Inverse/README.md) | Across an open region, a restricted three-dimensional canonical kinetic law reduces to constant, linear, quadratic and cubic terms. Testing the area coefficient at one shearing state can eliminate the cubic. | A different kinetic law still permits observers. Spatial curvature terms remain invisible to this homogeneous test. |
| [A single ideal scan](Record/Sweep.md) | A setting affine in physical volume determines a compact-band incident state from exact probabilities under the calibration assumptions. | Even continuous records along finitely many polynomial tracks in log-volume can miss orthogonal mixed states. Any finite list of settings can miss orthogonal pure states in the unrestricted band. |
| [A reference that scales too](Meter/Scale.md) | Exact transparency recurs at harmonics 1, 6, 35, 204 and higher. The second harmonic separates the baseline from every joint integer enlargement in a specified band, including smooth finite cutoffs. | This number sequence depends on the interaction and the compact charge law. |
| [A separate oscillator detector](Finite/README.md) | On 4,096 possible placements two interaction areas guarantee at most 51.2078% sign success in the controlled exchange model. A 256-area design exceeds 72.57% at every placement. | Giving the terminal readout access to the energy sector greatly reduces the cost. That access itself needs physical accounting. |

## 4. Reading order and limits

1. [Directional loading and the classical inverse problem](Inverse/README.md)
2. [The action and the selected interaction](Meter/README.md) · [Scale and finite-range tests](Meter/Scale.md)
3. [Motion of a prepared packet](Record/README.md) · [State inversion](Record/Inverse.md) · [One scan and its limits](Record/Sweep.md)
4. [Recovering gravity without assuming its value](Bridge/README.md) · [Local volume marker](Bridge/Local.md)
5. [Finite detector](Finite/README.md) · [Resource lower bounds](Finite/Bound.md) · [Constructive readers and failure cases](Finite/Build.md)
6. [Verification boundaries and all transcripts](Checks.md)

The 46 Lean statements cover specified algebra, inequalities and the integer classification. The physical arguments and analytic results are written mathematics. The programme still needs to explain which preparations, inertias, matter content, quantization, spatial dynamics and readout operations follow from more basic assumptions. A decisive next construction would use a local density to latch a durable record, then return the result to a later observer with a bound on disturbance and a complete accounting of the energy. The current calculations still condition on an inspection of the fields.
