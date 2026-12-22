[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Context.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Research context and points to check

**Local ongoing research · 21 December 2026**  
[Guide](README.md) · [Replay](Replay.md) · [Earlier source notes](../Clock-Sky/Sources.md)

## Which parts have precedents?

* [Hojman, Kuchař and Teitelboim, Geometrodynamics regained](https://inspirehep.net/literature/113155) is a foundational precedent for deriving restrictions on gravitational dynamics from the representation of hypersurface deformations. This project asks a related question about what is necessary for one nonzero lapse near a given preparation.
* [Farkas and Martinec](https://arxiv.org/abs/1002.4449) study the extension of spatial diffeomorphisms with a quadratic kinetic term and potentially nonlocal metric potential. [Gomes and Shyam](https://arxiv.org/abs/1608.08236) study general quadratic momentum terms without fixing a particular Poisson bracket algebra. Our calculation trades that polynomial premise for other restrictions including ultralocal momentum dependence, second spatial derivatives of the metric and additive material references. The hypotheses are different. No general priority or superiority claim follows.
* [Devecioğlu and Park, equations 28–30](https://link.springer.com/article/10.1140/epjc/s10052-020-8139-8) give a related lapse equation in divergence form in a different gravity model. The pointwise zero and closed circuit arguments here depend on the specified test data.
* [Gielen and Mickel](https://arxiv.org/abs/2312.10016) use four massless scalars and conserved currents to extract effective geometry in group field theory. [Chen and Giacomini](https://arxiv.org/abs/2606.09344) discuss quantum transformations of four-field reference systems in linearized gravity. The tetrahedral construction here is classical. A genuine quantum comparison would need relational observables for the inferred rates and a treatment of quantum fluctuations of the marks.
* [Koh, Kouwn, Kwon and Oh](https://arxiv.org/abs/1304.7924) study a scalar plus three spatial gradients on a homogeneous background. With a free quadratic law an orthogonal transformation of the four marks in this folder gives one purely temporal scalar and three purely spatial scalars. That freedom to mix the fields does not generally preserve separate nonlinear energies. Isotropic background stress need not ensure rotationally invariant perturbations.
* The data come from [DESI DR2](https://arxiv.org/abs/2503.14738) via the [Cobaya BAO tables](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2). The [new comparison](Distances.md) is our own retrospective calculation on the same summaries as the [previous analysis](../Clock-Sky/Evidence.md). It is not an independent dataset or a DESI finding about observers.

## The most important challenges for review

1. Does making, exchanging and correcting real records require the specific local preparation freedom in [Curvature](Curvature.md)? The freedom to make one reading on one solution is much weaker. A counterexample to that implication would change the interpretation of the entire chain.
2. Can a discrete set of records justify a smooth canonical slice and exactly six configuration components? [Ruler](Ruler.md) exhibits an undetectable seventh field in the gap data. It gives a minimum, with saturation assumed separately.
3. Check the normal variation at a flux zero, the transverse curvature test, and the exclusion of the linear branch. In [checks.py](../../collection/Joint-Geometry/checks.py) take $`A=2\sqrt{\det Y}\,Y^{-1}`$ on positive $Y$, $F=A:X$. Then $A\times A=4Y$. Differentiation gives $C(A)A_Y=2I_E$, and $A_Y$ is self-adjoint. This passes the momentum condition at $\beta=1$. With $X=W$ supported in the 12 and 21 slots with entries one, $Y=I$, $n=e_3$, the transverse test gives $-8$ instead of zero. This is a genuine way the first half of the argument could mislead.
4. Derive or break the isolated-sector assumption. A clock material whose energy depends on another mark or the curvature can invalidate the separate residuals. A global lapse and a lapse on each small patch impose different demands.
5. Test whether a candidate field could be present across cosmological distances and explain its inferred response. Identifying a reference with a real particle requires independent evidence. Present distance data alone cannot determine that identity.

These notes were checked with calculations and other AI review passes. External specialist review, a full formal proof and physical validation remain outstanding.
