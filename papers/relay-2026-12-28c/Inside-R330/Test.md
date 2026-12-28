# A decision with one local readout

**R330 · Proposed protocol · No experimental data**

[Physical model](Four.md) · [Record mechanism](Marks.md) · [Full example](marks.txt)

The question is whether the specified endpoint changes leave a net ground-energy contrast. A common energy origin is irrelevant. A differential bias is critical.

## Two specified possibilities

* **Natural.** Use the two independent filled chains, matched local energy conventions and no extra switch bias. Include arbitrary scalar additions that are sums of separate endpoint prices, identical for the two copies. The ground difference survives.
* **Aligned.** Keep the two internal Hamiltonians and their ground states, changing one relative scalar to make the two ground energies equal. This can be engineered as a positive control if the difference is independently known. A particular theory of the vacuum would have to justify such alignment and the unchanged spectra before being tested this way.

Other alternatives exist. In particular a switch whose own energy changes with the setting can mimic the contrast. These two hypotheses alone cannot assign an observed shift uniquely to matter, geometry or the apparatus.

## A prospective test

Fix chain length and controls before any readings. Choose the coupling from [the length-dependent floor](Four.md), not from the observed transfer. The following decision counts one outcome per freshly prepared device. Timing is measured in the hopping units of the model.

1. Independently check the prepared sector, excitation gap, hopping scale, ground preparation, switch bias and uniform control over the two copies. Include the register's initial state. If a required check fails, report the run as inconclusive.
2. As diagnostic controls test identical left settings and test disconnected ends. The simpler single-switch calculation in [Full](Full.md) predicts near-complete and complete transfer respectively at its stated time. Check the memory separately in a deliberately aligned pair. A bias scan prepared before each run can test whether the response moves with the imposed offset. Treat these as controls, separate from the decision sample.
3. For the main test take three independent trials with the 32-bit device in [Marks](Marks.md). Launch in the ground of A with the register blank. During each evolution keep the Hamiltonian fixed. Inspect only bit eight once at a preselected time in the guaranteed window. Do not discard failed detections or select the best time retrospectively. A failed preparation or missed read invalidates this block.
4. Two or more on results favour alignment. Zero or one favours the natural contrast. This is a comparison of these two specified models under the calibration assumptions. It is not a general goodness-of-fit test.

Allow at most 0.01 additional error in each probability, including preparation, evolution, timing and readout uncertainty. Then the probability of a wrong single answer is at most 0.0135 under natural and 0.05 under aligned. For independent trials the majority error is at most $3p^2-2p^3$ at either corresponding cap by monotonicity of the event. The two bounds are below **0.055%** and **0.726%**, respectively. These are conditional mathematical bounds. Confidence costs of estimating the premises, shared faults, postselection and repeated attempts are outside the calculation.

## The hardest requirement

One sufficient error budget is $\epsilon_{\rm launch}+t_{\rm end}\eta+\epsilon_{\rm read}\le0.01$ with launch trace distance, operator-norm error $\eta$ of the Hamiltonian after removing common offsets, and effect-norm readout error. Delays must remain inside the guaranteed window. Even for two sites, if the Hamiltonian consumed the entire allowance this sufficient condition would require $\eta$ below about $1.56\times10^{-8}$ in the chosen units. This is an upper allowance for uncontrolled terms, not a claim about available hardware. Larger separations make it rapidly stricter.

No physical platform, coherence time, apparatus noise or cost of creating the states has been demonstrated here. A useful next physical result would be a protocol less sensitive to drift, or an independent implementation with measured errors. The connecting mathematical question is whether the proposed laws supply any such stable preparation and reference internally.
