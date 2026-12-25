[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R135/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# R135 · Three observers and the geometry of kinetic energy

**Daniel John Murray · Bounded Observer · 25 December 2026 · Working paper and reproducible models**

[Interactive demonstration](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R135/index.html) · [Combined proof](Frame/Joined.md) · [Verification](Checks.md) · [Evidence](Evidence/README.md)

## The question

Can observers who keep accounts of the energy they exchange recover a geometry of motion without assuming a distance formula? In the specified finite model they can. The decisive observations are what happens when two observers trade places, and how a pair of identical energy transfers reads to a moving observer.

The previous approach asked three free tracers with zero total momentum to balance their displacements after equal times on their own clocks. That allowed an arbitrary relation between inertia and rest energy. Here we start from **energy differences in two directions**. The new assumptions concern how observers compare those differences. The earlier balance follows when the same gains also calibrate their clocks and displacements.

## One missing number

Let the middle observer assign kinetic cost $K$ to each of two opposite motions. Let $C$ be the cost assigned by one moving observer to matching the motion of the other.

| Model or premise | Implication |
|---|---|
| Cost is squared distance on a Euclidean map | $C\le 4K$ by the triangle inequality |
| Opposite motions under the Newtonian quadratic law | $C=4K$ |
| Matched reflections, linear transfer readings and reciprocal kinetic cost to rest | $C/K=2+d+l$, with $d,l$ the two directional energy gains |
| Also $dl=1$, unequal positive gains, and the specified three comparisons per additional state | $C=4K+2K^2/M$ and one relativistic energy relation for every checked motion |

In the last case the observers can infer $M=2K^2/(C-4K)$ without knowing the absolute rest energy. For small $K/M$, the fractional excess above four is only $K/(2M)$. This explains how a flat approximation can work well in a limited regime and where it breaks. It concerns **kinetic costs among states of motion**. It does not show that the spatial universe is hyperbolic or that Euclidean measurement is generally wrong.

[Four measured laser frequencies](https://arxiv.org/pdf/1409.7951#page=4) yield a target $C/K$ of approximately **4.12537** for a corresponding mirrored setup if frequency and transfer gains agree. The original experiment measured the resonance frequencies. A separate energy measurement would be required. This target is shared with special relativity.

## What the mathematics closes

1. [A finite set of comparisons](Frame/README.md) constrains all sampled motions to a common quadratic relation. A parabola and an ellipse survive if a directional calibration is omitted. The [calibrated result](../../../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean) also gives an invariant phase pairing and the three-tracer balance in clock coordinates.
2. [The table of kinetic costs](Ledger/README.md) can determine the mass scale and predict costs between pairs never compared, given a specified full rank and dimension. A solver recovered 216 deliberately hidden pair values on synthetic inputs. One formula identifies when different species would be forced to use one geometry.
3. [A second route](Beams/README.md) relates a connected graph of directional comparisons to the reciprocal-energy shift in Compton backscatter. This uses stronger transfer symmetry and gives a finite error audit.
4. [An internal quantum clock](Ticks/README.md) can fail the earlier balance test on the correct energy law because a finite difference replaces a derivative. A monitored exchange can instead measure a stationary energy match. The written argument gives a finite-level test without a continuous ladder.
5. [Reactions and gravity](Frame/Joined.md) join in one Lean theorem. Two-frame conservation constrains the remaining energy offsets to combinations conserved by the conversion. If the disputed rest energy couples to a common field, equal fall and a conversion with a nonzero mechanical binding contrast fix the remaining scale. [A competing coupling](Charge/README.md) leaves a conserved offset invisible even with a coherent reference.

## Which evidence carries what?

| Comparison | Finding | Limit |
|---|---|---|
| [Lithium resonances](Frame/README.md) | Reproduces the published optical comparison. Suggests an energy test with a 3.13% excess above four. | Separate energy comparison absent. |
| [Five cyclotron frequency ratios and binding inputs](Evidence/README.md) | A model with one offset per free object gives +0.0226 eV, with an input sensitivity interval of −0.0218 to +0.0670 eV. | Includes zero. Theory inputs and instrument corrections matter. No joint statistical level. |
| [External recoil scale](Evidence/Scale.md) | Predicts one omitted ionization energy to within the broad input range. | The two external calibrations give nonoverlapping carbon scale boxes at the widths used. They were kept separate. |
| [Relative free fall](Charge/README.md) | Strong sensitivity to some composition-dependent changes. | A common fractional change is invisible to that comparison. |

None of these studies performed the whole proposed experiment. The [synthetic world](../../../papers/signal-2026-12-25/Inside-R135/Frame/witness.py) demonstrates algebraic compatibility of the combined hypotheses. It does not derive any particular force or transition amplitude.

## The physical gap

The assumption that a moving lab values each of two transfer types by a fixed gain across exchanges does substantial work. A component that carries unobserved charge, a drifting reference, or a gain that changes with the input can break the reconstruction. A useful next test would derive or falsify the common gains in a finite apparatus that keeps its own clock, carries its own recoil, and also measures the kinetic cost without importing the inferred energy law.

Even a successful local test would still leave transport between different events, the origin of the sources of gravity, matter content and interactions to explain. The result is a conditional reconstruction and a set of ways to break it.
