# How much of a clock survives in the sky?

**Daniel John Murray · Bounded Observer programme · R95 · 24 December 2026**  
Working research · Ongoing

[Try the detector](Demo/index.html) · [Reproduce the results](Checks.md) · [Read R57–R94](History/index.html) · [Four routes through earlier work](History/README.md)

A clock changes its internal state. Two photons leave and the clock recoils. Imagine missing both photons. Could several observers still recover the fraction of rest energy lost by exchanging their own clock readings?

**In a specified model of gravity there is enough information in the pattern of changes in light travel time.** Seven observation directions suffice in a calibrated model. Eight suffice for generic decays on a regular octagon with an unknown common gain and rotation of the two polarization axes. The idealized signal from a single microscopic event is far below practical reach in the example studied here.

## Two ways to read the calculation

| From the source out | What this step establishes | What it uses |
|---|---|---|
| [1 · Symmetry](Symmetry/README.md) | When one exchange strength suffices. Proper rotations alone allow a counterexample. | Specified generator interactions, full ambient symmetry and a separate restriction on each site. |
| [2 · Inertia](Inertia/README.md) | Two banks of twelve sites have exact energy gaps in a chosen sector. A slow single-register model also shows where a tempting argument fails. | Quantum registers and a chosen Hamiltonian with positive coupling. |
| [3 · Probes](Probes/README.md) | Two explicit comparison operators read the gaps in a four-state block. | Preparation, selective control and readout. Coupling to light is an additional proposal. |
| [4 · Signal](Signal/README.md) | A conserved parent and all three products give a finite round-trip clock response. | Prescribed trajectories, linearized Einstein gravity, weak fields and a distant receiver. |

| From the readings back | What this step establishes | What it uses |
|---|---|---|
| [5 · Power](Power/README.md) | Two sources have identical mean squared memory and distinguishable fourth moments. | Isotropic rotations, the same parent and daughter masses, the leading classical signal. |
| [6 · Ring](Ring/README.md) | The angular pattern reconstructs the two photon directions and energy ratio from a finite sample. | Two signed polarizations, known source center, parent rest frame, corrected ranges and generic geometry. |
| [7 · Bridge](Bridge/README.md) | Recoil supplies a velocity measurement. Two tagged transitions yield a gap ratio even at unknown distances. | A common daughter, known relative gains across stations and the specified decay law. |
| [8 · Noise](Noise/README.md) | A filter tested on public off-event strain gives a scale for resolving a step within a known time window. | Estimated noise, synthetic steps, an ideal receiver model. |
| [9 · Quantum](Quantum/README.md) | At one proposed microscopic mass the outgoing gravitational field carries exceptionally little accessible information per event. | A finite frequency band and a particular quantum model of radiation. |

## What can be lost in one average

Take the [R94 example](History/index.html#R94). Each source chooses one of three pairs with equal probability. The energies are in twenty-fifths of the parent rest energy.

| Source | Photon pairs | Sorted individual energies | Sorted totals |
|---|---|---|---|
| A | (6, 8), (7, 8), (7, 9) | 6, 7, 7, 8, 8, 9 | 14, 15, 16 |
| B | (7, 7), (6, 9), (8, 8) | 6, 7, 7, 8, 8, 9 | 14, 15, 16 |

The conserved recoil matters. The squared size $F$ of the dimensionless gravity signal, averaged over all viewing directions, separates into a function of each photon energy plus a function of their sum. Any two laws matching both lists therefore agree on this average. The next moment retains the pairing.

| Ensemble statistic | A | B |
|---|---:|---:|
| Mean $F$ | 0.146079082138 | 0.146079082138 |
| Mean $F^2$ | 0.034799134652 | 0.034757579630 |
| Quadrupole power | 0.088158723315 | 0.088270384302 |

See the [proof and numerical enclosures](Power/README.md). The example distinguishes an irretrievable loss in a **chosen summary** from the information present in the full classical angular pattern. The formulas use ordinary coordinates throughout. Their success depends on which comparisons the observers can make and preserve.

## An explicit consistency check

Let $A,B$ now denote the coefficients of the phase and spin terms in the microscopic model. The pair energies in the selected sector are

$$
E_{k,\ell}=m_0+J\left[k^2/A+\ell(\ell+2)/B\right].
$$

Take $(2,0)$ as the final state and $(4,0),(2,2)$ as the two initial states. If those energies are rest energies, each decay has a daughter-to-parent mass fraction $\rho$. The outward calculation and the inverse meet at

$$
\frac{1/\rho_a-1}{1/\rho_b-1}=\frac{a}{b}=\frac{3B}{2A}.
$$

The two choices of register give **1.5** and **4.5**. A different stiffness gives **3**, also recovered in the blind trials. A separate [reflection test](Symmetry/README.md) shows precisely how one can obtain **0.75** while retaining all proper rotations of the real ambient space. The ratios are conditional predictions of different models. None of the four numbers is reported here as a measured constant of nature.

The [demonstration](Demo/index.html) retains eleven stations to show the unconstrained fit. [Seven and nine](Ring/results.txt) use conservation. [Eight](Ring/eight.txt) uses an additional test for a massive particle. Our [simulated clock comparisons](Bridge/results.txt) recovered 600 out of 600 gap ratios with both the eleven- and eight-station algorithms at absolute tolerance $10^{-5}$ without noise. These counts give sufficient designs. The minimum number of directions is open.

## Where the argument stops

The source has a physical model, and the detector has a physical model. Connecting them still requires a choice of how the internal energy gravitates, how the transition emits its two photons, and why this particular exchange Hamiltonian applies. We have used quantum mechanics and weak-field gravity as inputs. Bounded observation alone has yet to select them. No claim about subjective experience follows from these clock comparisons.

The quantum estimates and the actual noise record make the distinction between **having a unique inverse** and **being able to measure its inputs** especially sharp. For the selected infrared scale even an idealized quantum receiver has little to work with. The [noise exercise](Noise/README.md) uses 24 seconds outside the merger in [public Hanford data](https://gwosc.org/eventapi/html/GWTC-1-confident/GW150914/v3/). It measures a sensitivity scale for model signals. It supplies no evidence of the proposed decays.

The next test should keep track of *both* information and signal size when many weak emissions arrive together. For example, aligning emitters may increase their common signal while erasing the variation that tells the two source laws apart. The microscopic priority is an independent reason for the exchange and restriction rules, with the rotation-preserving counterexample retained.

[Checks, assumptions and formal coverage](Checks.md) · [Search 38 earlier editions](History/index.html) · [Exact R94 archive](History/R94.zip)

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
