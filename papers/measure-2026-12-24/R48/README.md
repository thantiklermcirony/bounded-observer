# One clock, three signals

**Bounded Observer · R48 · Daniel John Murray’s research programme**  
**Working research · 23 December 2026**  
[Interactive experiment](index.html) · [Main theorem](Convex/Response.md) · [Sharp bound](Convex/README.md) · [Finite test](Convex/Finite.md) · [Replay](verify.py)

Three materials can give an observer exactly the same expansion history and the same classical clock reading. Their quantum fluctuations disagree. One group of sensors tilts to the left, one has no tilt, and one tilts to the right. What could force a choice among those possibilities?

The extra condition in this calculation is **stability when matter can redistribute**. Imagine two equal containers. Move a little material from one to the other, changing both how much each holds and the proportions of its two internal states. If this lowers their combined bulk energy, the original uniform arrangement fails a stability test. The comparison matters only if those transfers are physically allowed. Keeping the proportions frozen gives a different answer.

## What the observer can see

Set the initial density to one and let it fall to one half. Start 64 logical spins in the same balanced state. The common classical clock advances by $4\log(4/3)$ radians. Read the mixed moment of fluctuations around that direction. In the [display](index.html), change the number of spins in reach to see which part of the result is available.

| Law | Classical angle | Cross term with all 64 spins | Bulk redistribution test |
|---|---:|---:|---|
| Energy linear in the population at fixed density | 1.150728 | −0.101630 | Fails |
| Expansion rate linear in the population | 1.150728 | 0 exactly | Fails |
| Least curvature allowed by the stability bound | 1.150728 | +0.464020 | Passes |

The cross term is $(m-1)T_{yz}$ with $m$ accessible spins. It is zero for a single accessible spin by construction. It can be read through the difference of the second moments of two diagonal spin sums on repeat preparations. With $S_\pm=\sum_{i=1}^m(Y_{\theta,i}\pm Z_i)/\sqrt2$ the difference $(\langle S_+^2\rangle-\langle S_-^2\rangle)/(2m)$ gives the stated term. The signed axes must agree. The graphic represents second moments, with no assumption of a joint distribution of noncommuting measurements.

These numbers are calculated for a model. They have no status as measurements of the universe. A different effect is accessible from the small shift of the single-spin mean at finite size. [The access calculation](Access.md) bounds its cost for a specified comparison. At half density the one-axis detection rule needs 16,894 preparations for one accessible spin or 529 for 64 to achieve at most 25% average error between the first two laws with equal priors, perfect alignment and no detector errors.

## What the equations force

[The local current action](Current.md) makes the internal rate respond continuously to nearby density and counts its energy in the stress tensor. Without scheduled switches, a classical phase can retain a difference between two histories with the same elapsed time and endpoint expansion rates. In a separate step [the homogeneous quantum reduction](Pairs.md) gives the same balanced motion for a whole family of energy laws. Changing the curvature of the law changes the correlations. Completely independent rotations at all endpoints and sizes require the positive expansion rate to be affine in the population.

[The general theorem](Convex/Response.md) uses two measured functions along a composition line, the expansion rate and the signed clock rate. It bounds the integrated response to a change in composition. It also constructs an energy that attains the stronger bound locally. For the explicit balanced records in this edition, the large-ensemble signed correlation at infinite dilution satisfies
$$
 \lim_{N\to\infty}N T_{yz}\ \ge\ 5/4
$$
under the redistribution and regularity premises. The bound is sharp. [The stability proof](Convex/README.md) explains why even strict convexity of the energy need not improve it. The [finite result](Convex/Finite.md) separates the specific minimizing material from the first two laws at every size $N\ge2$ and every positive amount of dilution. Other stable materials can wrap a phase through $2\pi$ and look independent at a particular endpoint. The [calculation](Convex/results.txt) contains such a case at two spins.

The apparent choice between positive and negative correlations cannot be settled by declaring all real materials free to redistribute. The current action conserves composition along each worldline. A theory that lets the components exchange must also explain why the clock remains coherent. That is an open physical requirement.

## What happened to the older detector?

The R47 instrument used four externally specified switches and global electric fluxes. The new material is a different model. The following tests keep the distinction between local timing, local operations and a local record.

| Question | Result and limits |
|---|---|
| [Can the old field set the timing?](Geometry/README.md) | Its energy density supplies a very accurate signal in the homogeneous model. Small calibration offsets can erase a pulse at an endpoint. Moving the outer switches inward restores the calculated contrast. |
| [Can an operator change a flux and read its phase locally?](Flux/README.md) | Charged auxiliaries can coordinate a ring shift in two layers. Extracting an unknown relative phase at one site takes at least half the circumference at the information speed. The ring construction approaches that time. |
| [Can a local probe distinguish the order of expansion changes?](Signal/README.md) | A prepared entangled pair on one worldline can exceed 99.9977% success in a designed example with a prescribed classical metric. The stationary separable ceiling with the same readout is 75%. The curvature coupling and supplied background carry significant assumptions. |
| [How much information persists in large ensembles?](Collective/README.md) | For the original one-parameter family two collective settings witness entanglement. One second moment separates parameters within that family, with an explicit inverse bound. |
| [Can separate laboratories use the reduced evolution directly?](Access.md) | Giving distant sites arbitrary local control of the full diagonal gate would allow a choice to be detected too early. A homogeneous mode has no such spatial interpretation by default. |

## Where this leaves the programme

The result joins material energy, expansion, the clock, collective quantum fluctuations and restricted access **inside an assumed model**. Positive-root quantization after a flat homogeneous restriction, the spin representation and ordering, an internal phase reference and a specified stability test are inputs. This is a conditional reduction of the number of free response functions. Many microscopic laws still share the same records. No particular particle spectrum, actual cosmological medium, origin of life or subjective experience has been derived.

The next experiment to design is a small local system whose two populations really can exchange. It should give both the equilibration time and the coherence time from one dynamics, and predict the signed collective moment before looking at the simulated outcomes. Loss of the signal before redistribution or the need for an instantaneous common gate would expose a missing assumption. An ordinary nonlinear interaction can generate correlations, so identifying a gravitational cause needs further controls.

## Reproduction

From this folder, using Python 3.12 and NumPy 2.3.5, run the first command. The second also uses Node.js and Lean 4.37.0-rc2 with Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e on the Lean search path.

~~~text
python -B verify.py
python -B verify.py --lean --display
~~~

The verifier checks [file hashes](SHA256SUMS.txt), local links and eight Python calculations. Keep original line endings. The [display checks](demo-check.js) run offline. Exact rational certificates, analytic inequalities and floating-point simulations have different scopes. The latter compare selected cases only.

| Lean file | Checked scope |
|---|---|
| [Pair.lean](Pair.lean) · [Log](Lean-log.txt) | 26 statements on the rate, spin witness, mixture bound, spectral controls, access costs and causal restrictions |
| [Balance.lean](Convex/Balance.lean) · [Log](Convex/Lean-log.txt) | 11 statements including the differentiated boundary quantity, the integral inequality, and the calibrated $5/4$ lower bound |

The 37 statements use only standard Lean axioms. The assumptions are explicit in the source. The physical action, continuum-to-quantum reduction, limiting statistics and several finite probability arguments are written derivations. This edition is a Working research. The separate article review is outside the archive.
