# Can an observer detect a global handedness from inside?

**Daniel John Murray · The Bounded Observer · R468 · 31 December 2026 · Mathematical study for review**

[Worked pair](Pair.md) · [Interpolation](Jets.md) · [Threshold proof](Threshold.md) · [Tests](Tests.md) · [Checks](README.md)

## Question

A finite observer can learn the transfer matrix of a wave at selected settings. It can also look at how quickly the matrix changes nearby. What would justify extending that knowledge to the whole family?

Take three independent periodic controls $k\in\mathbb T^3=(\mathbb R/2\pi\mathbb Z)^3$. Our target is a smooth two-state unitary $U(k)$ with determinant one. Write
$$
 U(k)=a_0(k)I+i\sum_{j=1}^3 a_j(k)\sigma_j,\qquad
 a(k)\in S^3.
$$
Here the $\sigma_j$ are the Pauli matrices. The winding is the degree of $a$ using the indicated coordinate order. This integer counts signed coverings of the target sphere. The orientation convention fixes the sign. A point with only regular preimages gives the count by adding their local orientation signs. A continuous deformation preserves it.

Three independent phases can arise from cycles of a graph as in [R257](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-28/Inside-R257/Web.md). The extra **translation interpretation** used here takes the angles as dual to three integer shift labels on a cover. In a periodic room with side $N$ the boundary twist for prescribed momentum $k$ is $Nk$, with a matching spatial phase. A finite list of such experiments probes a finite union of mode grids. Neither the rank three nor a spatial meaning for a control angle follows from observation alone.

## The law and the price of observing it

Write $U(k)=\sum_{n\in\mathbb Z^3}U_n e^{in\cdot k}$ and let

```math
 p_n=\tfrac12\mathrm{tr}(U_n^*U_n),\quad
 B_w(U)=\sum_{n\ne0}w(|n|_\infty)p_n .
```

With the translation interpretation $p_n$ is the probability of a displacement label $n$ up to a common sign convention, on a localized launch mixed uniformly over the two states. The symmetric cost is actually identical for every pure input polarization. On a finite room with no crossing readout, displacements with the same endpoints can interfere. An observed folded moment does not by itself supply the bound on $B_w$.

Assume a known upper bound $B>0$ on this cost. The weight $w$ is positive, nondecreasing and doubling, meaning $w(2r)\le D w(r)$ for $r\ge1$ and some finite $D$. Use the maximum coordinate for bookkeeping. Changing to any equivalent norm of labels affects constants for these weights. The metric of physical space is not an input to the calculation.

**Threshold theorem.** The decisive condition is
$$
 \boxed{\displaystyle\sum_{j\ge0}\frac{2^{3j}}{w(2^j)}<\infty.}
$$

* When the series converges, a fixed finite grid with sufficiently accurate matrix readings determines the degree uniformly on the class. The bound or a computable estimate of the tail gives a grid size. For $w(r)=r^\alpha$ with $\alpha>3$, the optimal order of the number of ordinary settings at large $B$ is $B^{3/(\alpha-3)}$. This counts settings at fixed precision, with the full error and shot qualifications in [the proof](Threshold.md).
* When it diverges, **every finite list of values and finite mixed derivatives** at distinct points can be copied exactly by a globally degree-zero, finite product of the shift and mixing operations of [R467](../Draft-R467/First.md), on the same two states, with $B_w$ arbitrarily small. The data must be locally compatible with $SU(2)$. Local consistency imposes no global degree condition. The product can be very long. Thus if the admissible class contains a nonzero-degree target, no uniformly reliable observer using finite digital settings can guarantee stopping on that target to certify its nonzero degree. See [the lower bound](Concentration.md).

For a power weight, the cubic moment still fails. At the boundary, $w(r)=r^3(1+\log r)^\beta$ for $\beta\ge0$ succeeds exactly when $\beta>1$. This splitting point comes from the count of independent Fourier labels per scale. The same counting and interpolation argument in $d$ controls replaces $3$ by $d$ for uniform reconstruction. The degree considered here specifically uses three controls and $S^3$.

## Two explicit laws

The [worked comparison](Pair.md) has one target of degree one and a finite product of degree zero. They agree **along every coordinate axis at every wavelength**. They have the same linear two-state generator at the origin. A second finite product agrees also at all eight corners of the phase cube. Nevertheless such a product must give an orthogonal output somewhere for any one fixed pure input. Finding that setting is the hard part.

With extra information we can give finite tests. [The first](Tests.md) uses a local speed bound and checks a global sign consistency condition with no external phase reference. [The second](Tests.md) tests the frequency support of a single unconditioned detector reading. It stays meaningful with extra internal states. A [counterexample](Selection.md) shows the danger of discarding failed runs. The [eleven-setting bound](Ceiling.md) limits how often that can succeed, and [a depth theorem](Depth.md) gives the asymptotic cost of approaching certainty. [Explore the probabilities](Records.html).

## What this changes

The result connects a resource of the motion to the possibility of testing its global handedness. It clarifies which part of a conclusion about a whole wave law comes from a bound that the observer must justify independently. It also shows why matching more derivatives at the same finite list of settings cannot replace that bound. The threshold is a condition on a class of possible worlds. A particular device might supply other information that solves the inference problem.

We assume a smooth translation family, calibrated preparations and measurements, exact two-state closure for the degree result, and an ideal interface to finitely many phase settings. A microscopic law, the observed particle spectrum and a physical origin for these assumptions remain open. [Context and earlier work](Context.md) · [Scope of the checks](README.md)
