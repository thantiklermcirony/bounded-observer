# R203 · Can a stable clock follow every signal?

**Daniel John Murray · The Bounded Observer · Main physics · 26 December 2026 · Ongoing research**

[Interactive comparison](index.html) · [Start with the observer](Step.md) · [Proof of the geometry](Cone.md) · [Checks and source files](Checks.md)

Imagine two kinds of wave. One can move twice as fast as the other. A message could travel at the fast speed. A laboratory trying to keep up with it would assign negative energy to some slower waves. If those waves can be made repeatedly, its energy has no floor. The existence of a signal and the existence of a stable observer able to accompany it are different physical questions.

R203 starts the geometry argument earlier than R202. It asks which displacements can carry signals and which can serve as a stable direction of time. **No spatial ruler, time axis or quadratic interval is supplied in the main argument.** Four continuous translations, a local quantum vacuum and a precise comparison rule are supplied. The rule is a candidate physical principle which can fail.

## The shortest route

1. [A clock with an energy floor](Clocks.md). Separate copies of an excitation add their readings. A negative reading could be repeated without bound. In this vacuum model the stable directions are therefore exactly the directions with nonnegative energy. Locality and the modular theorem put them inside the future propagation bound.
2. [One laboratory and two tests](Step.md). Make small changes of a single reference clock. Suppose a comparison for every such change preserves stability going forward and the causal bound going backward. Repeated comparisons force the stable and propagation cones to coincide. [Step.equal](Step.lean) checks this inference. Testing both facts only forward fails.
3. [Two wedges](Cone.md). A wedge is the region between two boundary planes with opposite signs. Two suitable wedges sharing a boundary direction supply two reflections and a dilation. Their products force the Lorentz cone in four dimensions. [Wedge.shape](Wedge.lean) checks the shape argument from the coordinate symmetries. Under the first two steps there are enough wedges for full connected Lorentz symmetry of the translation spectrum.

**What can supply the two tests?** [Short local records](Records.md) gives a sufficient condition. Compare ordered vacuum correlations involving at most four bounded probes for independently varying, small displacements. Exact agreement forces both tests when the probes cover the stability signs and signal fronts. The four refers to the order of the correlations. The proof uses their complete values throughout an open neighborhood. A finite list of observations is insufficient.

**A limit on any real experiment.** A weakly coupled readout of an additional fast field can hide a factor of two in speed within an arbitrarily small absolute discrepancy in every selected raw correlation. The second field in the construction is independent of the first. Its weight in the instrument is adjustable. [The example and bound](Records.md) explain why the cost of isolating weak signals matters.

In units adapted to this cone, the resulting boundary is $T^2=X^2+Y^2+Z^2$ with $T\ge0$. Ordinary spatial distance is useful on a chosen time slice. The derivation explains how that spatial formula is compatible with a different invariant for spacetime. It gives no reason to discard Euclidean measurements of spatial sections.

## A way to disprove the comparison

[Open the two-field experiment](index.html) and select **Nested**. Turn the line to 90° at fast speed two. Stable motion ends at one while signals reach two. Even an exactly round stability boundary can miss physically available signals. [In this model](Step.md) one spectral reading makes a chain of small comparisons impossible by step 101 at the latest. The chosen step size and momentum determine this number. No measured constant is being reported.

Select **Crossed**. The two waves share the longitudinal limiting speed, but each also has its own fast direction. The stability boundary has corners. One wedge leaves this alternative open. **Matched** puts both waves on the same cone.

## What this buys for matter

| Question | Result and limitation |
|---|---|
| Can bounded local sources replace ideal point fields? | [Local](Local.md) derives analyticity along one boost direction and a finite-difference bound for total readings. It proves generic access to a specified finite rank under cyclicity. |
| Can one motion settle a whole particle family? | [Orbit](Orbit.md) shows that one exact global boost step eliminates every directional exponent from the separated threshold in the R200 family. It gives a counterexample outside it. |
| Does a reaction label identify a physical opening? | [Labels](Labels.md) constructs a moving threshold from a velocity filter in ordinary relativistic fields. It gives conditions that protect a true sector support. |
| What can a small source afford? | [Cost](Cost.md) bounds independent one-particle signals for neutral free fields. At fixed energy, halving a sufficiently small source radius and duration reduces the optimum by a factor approaching eight. |
| What if a charge is already present? | [Charge](Charge.md) uses a published theorem on the lower spectrum and gives a nine-velocity comparison for the candidate family. It requires the state in question to supply the sector floor. |

## Where closure stops

The results distinguish three things. A cone of stable translations can have the Lorentz shape. That cone can coincide with the propagation cone. A measured reaction can respect the same geometry. Each inference has its own conditions. In particular the argument makes use of Borchers' theorem, irreducibility, exact locality, continuous translations, repeatability at arbitrary separation and a vacuum. It does not derive those properties from bounded memory. The symmetry of the translation spectrum does not establish a symmetry of every field or scattering probability.

The most useful next target is the physical basis for exact agreement and coverage. Can cost-limited observers certify coverage of all signal directions from measurements in a finite room? A comparison that irreversibly compresses distinctions passes the two forward tests in a false model. That makes reversibility of the records a concrete place to look. A second target is identifying actual interacting reaction channels for the analytic test in [Local](Local.md).

There are **26 new Lean results and 12 carried over**. [Checks](Checks.md) distinguishes their scope from the proofs on paper. All calculations in this package use constructed models. There is no experimental confirmation here, no selection of masses or couplings and no derivation of gravity or a complete theory of nature.
