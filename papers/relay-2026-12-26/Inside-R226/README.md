# The matter carrying the record can distinguish two clocks

**Daniel John Murray · The Bounded Observer · R226 · 26 December 2026**

Ongoing mathematical research. The main theorems are analytical drafts for independent review. The calculations use constructed examples. Selected algebraic steps have Lean proofs.

[Try the experiment locally](index.html) · [Main argument](Carrier.md) · [A pair that survives gravity](Joint.md) · [Verification and limitations](Checks.md)

## The question

Imagine two proposed maps of the same events. Every light direction agrees. In a worked example even two complete wave equations agree after allowing for unknown masses, curvature couplings and detector gains. And yet the second clock runs at half the first clock's rate at one event and twice its rate at another.

Now ask both maps to explain how much material passed through the laboratory and how that material affected the geometry. A three-dimensional volume changes with the cube of a length. That fact becomes measurable when the same particle crossings must also account for gravity.

**The central result.** In the specified four-dimensional Einstein model, two independent wave records and one conserved massive stream select at most one metric up to a constant unit. The waves must supply rank-two local equations throughout a connected region. The material is pressureless, follows geodesics and carries the same particle current in each fit. An additional kinetic field can be present under the conditions in [Carrier §2](Carrier.md). The identity that a competing metric would need equates an odd-degree polynomial to an even-degree polynomial. The case of purely trace-free additional matter has an even shorter proof.

This is a conditional uniqueness theorem. It does not guarantee existence for arbitrary data. It does not derive the particle, its rest mass, the field content, a dimension, general relativity or the observer from boundedness. An otherwise identical stream of grains would be enough.

**The dimension matters.** [Dimension](Dimension.md) repeats the counted stream and kinetic field calculation in every spacetime dimension from three up. Five alone permits an exception. An exact expanding solution and a contracting one share the same counted current, background mass, gravitational constants and normalized probe equations. The probe masses and curvature couplings are refitted. This identifies an ambiguity in those records. It does not predict which dimension nature uses.

## How to try to break the result

1. **Remove the massive stream.** [Joint §§4–5](Joint.md) gives exact solutions of the coupled Einstein and wave map equations with identical matter fields, identical stress, positive energy and two different rulers. In this comparison even perfect knowledge of the background fields can leave an ambiguity. Probe parameters are refitted.
2. **Count the same particles instead of assuming the same density.** [Carrier §7](Carrier.md) gives an expanding model with two exact wave fits. At three selected events the second ruler must miss at least one scaled curvature reading by $1/3$ in the stated units, with the input columns fixed. Allow independent errors in all nine table entries and the sharp threshold is 0.1 in the given absolute units. Both bounds allow either sign of the coupling. It is a property of this example, not an observed discrepancy in nature.
3. **Relax the instruments.** Unknown smooth linear gains are allowed. Arbitrary additional wave potentials, changing particle creation rates or an unregistered matter component can invalidate the comparison. The full list of conditions matters.
4. **Ask where gravity entered.** [Gravity](Gravity.md) gives a separate sufficient condition for Einstein's equation using comparisons of nearby directions and instants. A distinction absent from the material loading must be absent from the leading area focusing. This is a strong physical assumption. The finite capacity of an observer does not imply it.

## A reading order from signals to matter

| Question | Result and conditions |
| --- | --- |
| Can a response determine a cone? | R225's [sign criterion](Signs.md), [analytic lemma](Wedge.md) and [cone proof](Shape.md) are included for reference. The universal test is an input. |
| Can local cones fit a curved world? | [Tangent](Tangent.md) treats changing coordinates, mixed probes, continuity, finite differential equations and failures of magnification. [Spectrum](Spectrum.md) gives an alternative with a positive spectrum and a strict growth bound. |
| What measures tides before a clock is calibrated? | [Tides](Tides.md) gives a three-shape test, reconstructs Weyl curvature from five directional readings and constructs hidden curvature between sample layers. |
| How many rulers can linear waves allow? | [Scale](Scale.md) gives a sharp bound of four outside an exceptional class. The exceptional class can give a continuum. This requires constant mass and curvature parameters and two independent observed rows. |
| Can another experiment choose a ruler? | [Amplitude](Amplitude.md) tests a parallel nonlinear force, including unknown internal mixing. [Paths](Paths.md) shows how two opposite launches select a candidate from rank-two wave data at one suitable event even with an unknown Lorentz force. |
| What would select the local gravitational response? | [Gravity](Gravity.md) uses three motions to test proportionality, then histories to test a constant coupling. Four independent histories can fail. The paper retains a counterexample with a vacuum gap. |
| Can different geometries agree on the entire source? | [Joint](Joint.md) proves a maximum of two metrics with shared covariant stress. At fixed coupling an alternative requires a parallel null differential and vanishing cosmological terms. An explicit solution attains the bound. |
| What if the source is also a counted carrier? | [Carrier](Carrier.md) allows the assigned mass density to change with the metric. The common particle record removes the second ruler in the stated models. |

These are linked propositions with different hypotheses. The sign test alone does not imply that the required probes, sources or measurement settings exist. In particular a rank-two test-field equation has yet to be derived for a controllable apparatus inside the same interacting model. The next physical question is whether the uniqueness survives finite, gravitating wave packets and a carrier with pressure, binding and record storage.

## Reproduce the work

* [Offline replay](verify.py), [instructions](Checks.md), [Lean source](Rulers.lean), [dependency reports](Rulers-log.txt) and [manifest](SHA256SUMS.txt).
* Exact calculations for [linear waves](scale.py), [two Einstein backgrounds](joint.py), [the counted carrier](carrier.py) and [the dimension exception](dimension.py).
* Further checks for [nonlinear forces](amplitude.py), [paths](paths.py), [tides](tides.py) and [focusing](gravity.py).

The browser comparison runs from the extracted folder without a network connection. On a source hosting site, download the folder and open the HTML locally. Independent review should start with the assumptions in Carrier and the normalization and counterexamples in Scale and Joint. No claim of experimental discovery or mathematical priority is made.
