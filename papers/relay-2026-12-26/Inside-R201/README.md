# R201 · Why should different particles obey the same energy law?

**Daniel John Murray · The Bounded Observer · 26 December 2026 · Ongoing research**

[Open the interactive example](index.html) · [Main paper](Return.md) · [Joined Lean proof](Network.lean) · [Reproduction and scope](Checks.md)

Two observers can agree on how much their records differ, agree on which collisions are possible, and still disagree with the usual law for a particle's energy. R200 found a family with a hidden preferred direction. The question here is whether those alternative laws can be carried by an actual wave.

**One answer uses a single tick of a wave.** Suppose a wave preserves probability, travels a finite distance per tick and has finitely many coherent components in a homogeneous continuum. If it carries one of the candidate energy laws over an open range of velocities, the preferred direction drops out of that law. A second frequency with the opposite sign around the energy origin is required as well.

**Another answer uses the energy needed to create several particles together.** For particles accompanied by radiation there may be no sharp frequency to follow. If a local measurement has an ordinary massive threshold formed by those particles, one cannot hide a directional bias in one particle by an opposite bias in another. Inside the candidate family a particular average adds their deviations with the same sign. Even when lighter radiation fills the gap, a visible kink can suffice. We need evidence that other channels do not cancel it.

Both answers constrain the same coefficient. A reaction can carry the result from one kind of matter to another. Neither assumption follows from an observer having finite memory.

## Read in order

| Question | Result | Where to inspect it |
|---|---|---|
| What alternatives survived the observer comparisons? | A power of the Doppler factor along a preferred ray, plus a logarithmic endpoint. The family is stated explicitly as input. | [Return §1](Return.md) |
| Can any of those alternatives be an exact finite local wave? | Only the ordinary law survives. The proof uses no assigned spin and no single-particle transfer channel. | [Return §§2–3](Return.md) · [Experiment with the path](index.html) |
| What is forced about the rest of the wave? | A second frequency follows. Free Dirac matrices follow with a complete spectrum and common origins. An extra flat mode gives a counterexample. | [Return §§4–5](Return.md) |
| Could finite readings suffice? | Fourteen specified readings separate one rival from all speed-bounded Hermitian pencils of size at most four at the stated precision. Fourteen modes suffice to evade the test. | [Finite precision](Finite.md) |
| What survives without a sharp frequency? | Positive angular contributions separate the constituents of an ordinary threshold. An unrestricted pair can conceal an exact cancellation. | [Joint threshold](Threshold.md) |
| Can we work inside a continuum of lighter signals? | An analytic slice argument can locate a visible onset. Four readings test a specified moving signal with a degree bound. | [Buried threshold](Buried.md) |
| How does the result reach other species? | Two measured changes of scale give a variance test. Conserved counts can still hide offsets. | [Reaction network](Offsets.md) |
| Can actual radiation test the R200 record comparison? | Three angular circles recover the squared discrepancy in a limiting profile. Four signed comparisons work at finite separation with opposite charges and matched laws. | [Interference](Interference.md) |
| Which deductions are machine checked? | The two analytic returns, angular algebra and propagation through a network. | [Checks](Checks.md) · [Formal endpoint](Network.lean) |

## The combined result

Use units with signal speed one. For each massive species in the candidate family let $b_i$ denote its preferred-direction exponent. Start with the species fixed by either of the first two arguments. Include partners whose exponents have been proved equal, for example using [the generic two-photon comparison](Offsets.md). For a reaction with all incoming exponents zero, compare the outgoing null projections at the original scale, at a scale $s\ne1$ and at $s^2$ in the common ray coordinates. Each outgoing weight $w_j$ is positive. The three conservation equations imply

$$
 \sum_j w_j(s^{b_j}-1)^2=0 .
$$

Every outgoing exponent vanishes. Repeat this step wherever those equations are available. The induction in [Network.select](Network.lean) is over finite chains of such deductions. A connected diagram of reactions by itself is insufficient. One needs a starting constraint and the required comparisons for every step. Every species reached in this sense obeys

$$
 E_i(p)=A_i^0+\sqrt{c_i^2+|p-\mathbf A_i|^2}.
$$

The reaction argument needs a shared choice of the ray for the relevant changes of frame. The threshold calculation alone permits unrelated rays. Under the additional coverage assumptions of [Offsets §4](Offsets.md), signed particle counts describe precisely what the reaction tests can miss about the offsets. The scales $c_i$ remain free. This reasoning makes no choice of particle content, force law or gravitational dynamics.

## The physical question that remains

For an electron coupled to low-energy light, can a local observable isolate the relevant spectral boundary while keeping the assumptions that make the boundary informative? A detector that records a few numbers can still be looking at an infinite physical field. A neutral probe may also see photons throughout the would-be gap. The continuum proof needs an exposed boundary or a feature in the total spectrum, such as an onset with a smooth background. This requires independent evidence about how the lighter channels respond. The finite-wave proof cannot be applied merely because the detector is finite.

All computational examples here are synthetic or exact arithmetic. Published reactions establish that the channels exist. No experiment in this package shows that nature meets the comparison hypotheses. The proof identifies what to check, where the alternatives fail and where they survive.
