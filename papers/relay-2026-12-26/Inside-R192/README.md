# R192 · Can observers recover geometry from what they count?

**Daniel John Murray · The Bounded Observer · 26 December 2026 · Ongoing research**

[Try the models](index.html) · [Main theorem](Unknown.md) · [The simpler derivation](Frames.md) · [Tests and proof boundaries](Checks.md) · [Earlier public release](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R191)

Two observers meet at an event. Each counts how much of a wave is present and how much flows past. They can also combine beams and see interference. Can they infer the geometry relating their measurements without first agreeing how to measure a distance?

**Within a particular class, yes.** Let a change of observer mix the count with one directional flow and leave a complementary family of flows unchanged. Leave the numerical mixing rules and the angles between measured directions unknown. In a finite coherent record, if just one pair of the current matrices fails to commute, the comparisons determine a single spatial metric. The mixing rules become Lorentz boosts in the recovered units. If the same free wave equation carries phases in both descriptions, its matrices obey the Dirac anticommutation relations. The masses remain free.

The word *if* locates a test. There must be enough common coherent measurements, a finite positive local record, a bound on local flux and one suitable change of frame per direction in a basis. The transformations must act on the entire record at the event. Neither limited memory nor the original exchange law by itself supplies those physical assumptions. The calculated examples illustrate what the assumptions exclude. This release contains no new experimental confirmation of the frame rule.

## Read the argument in three steps

1. [A positive local record](Components.md) gives a Hermitian generator linear in momentum plus a rest term, from continuity and bounded currents. A five-momentum test in three spatial dimensions recovers the massive matrices if the positive branch occupies half the local rank and the full velocity is known. One rival fits the first four settings and the speed limit. Reverse one beam to distinguish it. [The resolution calculation](Resolution.md) treats a separate spectral test.
2. [Changing observer](Frames.md) removes the half-rank and mass assumptions. A rival with extra internal components matches all positive energies and velocities. It fails the moving observer's interference test. [An error bound](FrameErrors.md) quantifies the smallest possible discrepancy.
3. [Leaving the geometry open](Unknown.md) removes even the supplied numerical boost matrix. The argument also explains why the commuting alternative has only straight energy graphs. Nine suitable frequency settings can exclude that alternative for a certified rank-four record. This is a design criterion for one class of models.

## Where the original observation law enters

[The cancellation proof](Current.md) starts in the earlier Lean library. A smooth nonnegative reading that is exactly dark has zero first derivative. If a conserved scalar flow is read through that same derivative, the allowed energies and currents fit a unique quadratic form on the measured span. [Two readings on one detector](Together.md) connects signed flux to positive counts and demonstrates the limits of that inference. [A carbon monoxide spectrum](CO.md) excludes a naive application to rotational labels using NIST measurements.

The positive-current route above and the scalar cancellation route are **different sufficient conditions**. They share physical tests but neither is a logical consequence of the other without new premises.

## What happens to the gravitating clock?

[The two prescriptions](Gravity.md) can give different predictions at equal mean energy. [A finite matter model](Material.md) carries that distinction into one internal memory. It also exposes the calibration problem. A relative mismatch of about 5.16 parts per million can imitate the large contrast. [Hidden controllers](Alternatives.md) can copy the short-time curve. [The source study](Sources.md) links to the [integer-tick trap](Quiet.md), [signed controls](Signed.md) and [purity checks](Purity.md). Those calculations keep both supplied gravitational prescriptions under examination. The free-wave theorem does not choose between them.

## Scientific context and the next decision

[Dirac](https://mathweb.ucsd.edu/~nwallach/Dirac1928.pdf) obtained the free equation in 1928. [Sartor](https://arxiv.org/abs/0903.3828) derived the matrix relations using positive-energy plane waves at all momenta. [Höhn and Müller](https://arxiv.org/abs/1412.8462) recover Lorentz symmetry up to scale using comparisons of universal quantum measurements. The finite comparisons and explicit countermodels here should be evaluated against those precedents. There is no claim of historical priority.

The decisive remaining question is why a physically realized observer should have access to the directional comparisons in [the main theorem](Unknown.md), and why interacting sectors should share them. A finite common current may enforce a common geometry. Separate detectors with unrelated calibrations need not. Establishing a shared structure when sectors exchange energy would connect this result to interactions and gravity. The observed particle content, constants, cosmology, life and subjective experience remain outside this theorem.

[Verification instructions](Checks.md) distinguish the analytical proofs, Lean statements, simulations and external data. The full argument remains open to independent review.
