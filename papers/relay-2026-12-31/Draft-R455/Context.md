# Established ingredients and open comparisons

**Bounded Observer R455 · Primary references for review**

## Energy and directional dynamics

[Allahverdyan, Balian and Nieuwenhuizen](https://arxiv.org/abs/cond-mat/0401574) derive maximum unitary work extraction for a finite quantum system. [Main](Main.md) uses their ergotropy concept and the finite rearrangement argument. The joint energy witness uses only one port probability and conservation. It does not require reversible operation by the experimenter.

The thermodynamic risks of appending a fixed local dissipation law to a changing Hamiltonian are established. [Levy and Kosloff](https://arxiv.org/abs/1402.3825) analyze heat flow in a network. [De Chiara and coauthors](https://arxiv.org/abs/1808.10450) account for the work of maintaining repeated interactions. The question here is how much energy a single finite device would have to supply if the additive law remained accurate across the controls. A physical reservoir can change its response instead.

[Burgarth and coauthors](https://arxiv.org/abs/1807.02036) treat strong Hamiltonian oscillations and more general limits. The proof in Main needs only the diagonal part and supplies a finite bound by integrating the off-diagonal equation. It combines the limiting population generator with a choice of energy ordering and the unitary work inequality. This test is insensitive to unital noise on the uniform input.

## Information and work together

[Horodecki, Horodecki and Oppenheim](https://arxiv.org/abs/quant-ph/0212019) study reversible purity transformations under noisy operations. The entropy deficit relative to a uniform state is an established resource. [Sparaciari, Oppenheim and Fritz](https://arxiv.org/abs/1607.01302) study thermodynamics without a free background heat bath. The [extension to multiple charges](https://arxiv.org/abs/2011.08020) associates entropy and mean charges with asymptotic transformations. These prior results are central to the interpretation of [Stream](Stream.md).

Stream asks a particular implementation question. The outputs must leave one by one, with no later access. The same finite source and interaction return at each step, all internal dimensions count, and each step conserves the specified free energy exactly. The horizon is known. The proof uses block rounding and a clock inside the device. The source can start in a pure energy eigenstate. Input delivery and encounter durations are supplied, and no limit is placed on the complexity of synthesizing the energy-block unitaries. The estimates do not include the cost of building the device or resetting it for a second run.

The focus for independent review is the combination of these restrictions and the simultaneous upper construction. This comparison is selective. It does not establish priority, exclude equivalent constructions, or demonstrate that nature implements a particular reservoir.

## Clock and inspection

The gate-labelled path in [Clock](Clock.md) uses the Hamiltonian computation approach. [Caha, Landau and Nagaj](https://arxiv.org/abs/1712.07395) study clock designs and idling. [Christandl, Datta, Ekert and Landahl](https://arxiv.org/abs/quant-ph/0309131) give the engineered perfect-transfer chain. We use their type of transport with ordered interactions and intervals of identity gates. The comparison proof bounds the cumulative disturbance of copying the earlier outputs in specified windows. It does not make an implementation spatially local merely by using an ordered clock basis.
