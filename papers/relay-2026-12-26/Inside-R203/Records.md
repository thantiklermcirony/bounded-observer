# From short local records to the two comparison tests

**Daniel John Murray · The Bounded Observer · R203 · 26 December 2026**

[Guide](README.md) · [Comparison theorem](Step.md) · [Geometry](Cone.md) · [Failure at finite precision](weak.py) · [Replay](weak.txt)

Can the two cone tests in [Step](Step.md) be consequences of an agreement between actual observables? Here is a sufficient condition involving **ordered vacuum correlations of at most four bounded observables**. The number four is the order of each correlation. The argument requires exact functions on an open set and a family of probes with explicit coverage. It could never be justified by four individual observations.

There is a sharp caution. An extra field can change the fastest speed by a factor of two while all of these raw correlations in a specified family change by arbitrarily little. Thus the exact mathematical statement has no universal finite-precision version under the same coverage assumptions.

## 1 · What counts as a complete set of records

Use the setting of [Clocks](Clocks.md), including $P\subseteq C$ and an interior clock $e$. Take a set of bounded Hermitian local observables in the laboratory to be compared, called the target. Use either or both of these kinds of coverage as specified below.

* **Energy coverage.** A direction $v$ lies in $P$ exactly when every selected vector $A\Omega$ has its $H_v$ spectral measure supported on $[0,\infty)$. A total complex span suffices by applying each negative spectral projection to this span. We only require coverage of signs. A family can lose other information.
* **Front coverage.** Take future rays $d$ generating $C$ by closed conic hull. For each require some fixed pair $A,B$ from the family and displacements $x_j$ with $x_j/t_j\to d$, $t_j\to+\infty$, for which

```math
 \|[A,\alpha_{x_j}(B)]\Omega\|>0.
```

Here $\alpha_x$ translates the observable. The pair can depend on $d$. This is a tightness assumption on the propagation bound. It requires no positive lower bound on the strength of the detected front. Nor does it assert the stability of any observer moving along $d$.

The second requirement can be relaxed to vary the pairs if all target and comparison supports grow sublinearly relative to $t_j$, with origins fixed up to sublinear offsets and with the correlation identities below for each pair. A norm on the finite-dimensional displacement space can be chosen for this limit. Its choice makes no difference.

## 2 · What must agree near the original clock

For every sufficiently small $u$ in the interval $0\preceq_C u\preceq_C re$, suppose there is an invertible linear $g$ with $ge=e+u$, tending to the identity as $u$ tends to zero. Continuity of comparison of the displacement labels and preservation of addition locally suffice for linearity by [Step §1](Step.md). Choose $r$ small enough that $ge$ is interior to $P$.

For an ordered list $A_1,\ldots,A_k$ define the complex reading at successive increments $x_1,\ldots,x_{k-1}$ by

$$
 F_A(x_1,\ldots,x_{k-1})=
 \langle\Omega,A_1 U(x_1) A_2 \cdots U(x_{k-1})A_k\Omega\rangle .
$$

It is the vacuum correlation at positions $0,x_1,x_1+x_2,\ldots$ by invariance. Assume there are bounded local comparison probes $\widetilde A$ in the original description with

$$
 F_A(gx_1,\ldots,gx_{k-1})=F_{\widetilde A}(x_1,\ldots,x_{k-1})
$$

on an open neighborhood of zero for the following lists.

1. For the energy probes use $AA$.
2. For a front pair use $BAAB$, $ABBA$, $ABAB$ and $BABA$ with the **same** Hermitian comparison pair. In the identity the three increments vary independently on a neighborhood. Agreement merely on coincident insertions would be insufficient for the proof.

A comparison is allowed to depend on $g$ and on the tested pair. Neither a common unitary between the full laboratories nor an algebra isomorphism is assumed. These are complex correlations with the indicated operator ordering. A time-ordered rate or a classical histogram alone is inadequate.

## 3 · Why these local records suffice

**Continuation.** The interior of $P\cap g^{-1}P$ contains $e$. Draw a basis of four increments from that interior. Along each scalar basis coordinate in each slot both sides extend holomorphically into the upper half-plane and continuously to its real boundary. This follows from the spectral calculus for the single unitary factor in that slot, with every other displacement kept real. Subtract the two readings. A zero boundary interval gives a zero function by Schwarz reflection and uniqueness. Start with a real product box inside the neighborhood, enlarge one scalar coordinate to its entire real line, then the next. This proves equality for all real increments. It uses no continuation through a multiparticle threshold.

**Stable directions map forward.** For $v\in P$ set $x=t v$ in the two-point identity. The original comparison vector has a positive measure supported on nonnegative frequencies. Uniqueness of the Fourier transform of finite measures gives the identical frequency measure for the target vector along $gv$. Energy coverage gives $gv\in P$. Thus $gP\subseteq P$.

**Signal directions map backward.** Expand the squared norm of the commutator on the vacuum. For $D=\alpha_x(B)$ the four terms are the expectations of

$$
 DAAD+ADDA-DADA-ADAD .
$$

They are the four continued words, shifting all positions by the negative of their first position to evaluate each one. Therefore a nonzero witness at $x_j$ implies a nonzero comparison witness at $g^{-1}x_j$. If $g^{-1}d$ were outside $C\cup(-C)$, bounded supports and the limiting direction would force the latter commutator to vanish by locality. Moreover $g^{-1}d$ cannot be in $-C$ for sufficiently small changes. The unit directions in $C$ form a compact set disjoint from the closed opposite cone, and $g^{-1}$ approaches the identity uniformly there. One common reduction of $r$ suffices for every ray. Closed conic generation gives $g^{-1}C\subseteq C$.

If every generating ray has witnesses with nonzero **vacuum expectation** of the commutator itself, just the two mixed words $AB,BA$ suffice for this part with a common pair. A nonzero norm need not give such an expectation. This is why the general statement uses four.

**Conclusion.** Apply [Step.equal](Step.lean) to these two inclusions. The stable cone equals the propagation cone. [Clocks §5](Clocks.md) and [Cone](Cone.md) then give its Lorentz form and connected Lorentz symmetry of the translation spectrum. This is one conditional chain from observations to geometry. Its main comparison premise is now equality of a specified class of low-order functions under small changes of clock. Exact agreement and coverage remain to be explained. The proof is not an inference from finite memory alone.

## 4 · Why any fixed absolute precision can miss a second cone

Take two independent massless scalar fields in three spatial dimensions, with speeds one and two in all directions. The vacuum is a product. The stability bound has speed one and the propagation bound speed two. In the slower field, any interior clock can be sent to any other by a boost and an overall positive scaling $g$. Near a fixed clock these maps can be chosen close to identity by using the boost without spatial rotation and adjusting the scale. All sufficiently small changes in §2 are interior to the slow cone.

For clarity, the slow field comparison is exact. Its one-particle measure is proportional to $d^3p/(2|p|)$, obtained by restricting $d^4p$ with $\delta(p^2)$ and positive energy. This is Lorentz invariant and homogeneous of degree two. Pullback on the null shell by the label map $p\mapsto p\circ g$, with a constant square-root Jacobian, is unitary. In the orientation giving $V U(x)=U(gx)V$, the wave function at $p$ uses the old value at $p\circ g$. Smearing functions transform by the real linear coordinate change and a scalar, preserving bounded localization. Its Fock implementation $V$ fixes the vacuum. A target slow observable $A$ thus has the exact comparison $`V^* A V`$.

As raw probes take all slow Hermitian local contractions and also a family

$$
 L_B=(A_0\otimes I+\delta I\otimes B)/(1+\delta),\qquad 0<\delta\le1,
$$

with a fixed nonconstant slow Hermitian local contraction $A_0$ and fast Hermitian local contractions $B$. Each probe is bounded by one in norm. The slow probes alone test all stability signs since their whole cone is already the intersection. The mixed probes include witnesses at the fast front. On that front, for sufficiently large displacements the slow commutator is zero and the fast commutator is multiplied by $\delta^2/(1+\delta)^2$.

To see the fast witnesses explicitly, rescale space to speed one. The massless commutator is proportional to $\mathrm{sgn}(t)\delta(t^2-|x|^2)$, as obtained by the angular integral on the two null shells followed by the one-dimensional Fourier transform. See also [Hartman, Jain and Kundu, § on the free two-point function](https://doi.org/10.1007/JHEP05(2016)099). Two nonnegative smooth compact bumps positive near their centers have nonzero commutator pairing for large translations of the centers along any null ray. The delta surface cuts through the positive interiors and the time sign is fixed. The pairing tends to zero as inverse distance by integrating the delta over time. Bounded Weyl unitaries thus have nonzero commutator by the Weyl relations for all sufficiently large such displacements. Their commutator on the vacuum is a nonzero scalar times a unit vector. Taking real and imaginary parts supplies Hermitian contractions, choosing a fixed pair along a subsequence from the four possibilities. These rays generate the fast cone.

For each comparison transform the slow part exactly and carry along the same fast $B$ at the original coordinates. Expand any ordered word of $k\le4$ of the selected probes. Terms with no fast insertion agree exactly. Terms with one fast insertion also agree, since its vacuum mean is translation invariant and the state is a product. With two or more fast insertions the difference of any two component correlations is bounded by two. Dropping normalizing denominators only weakens the estimate, so uniformly over **all** displacements and orderings

$$
 |\Delta F|\le 2\sum_{j=2}^{k}\binom{k}{j}\delta^j
 \le 22\delta^2 .
$$

For $\delta=10^{-4}$ the discrepancy is at most $2.2\times10^{-7}$, while the speed ratio is still two. [The numerical replay](weak.txt) checks the coefficient and the scaling in finite product examples. The continuum argument supplies the speed discrepancy.

The qualification **selected raw probes** matters. With exact subtraction and amplification the experimenter could recover $I\otimes B$ from $L_B$ and $A_0$. Such recovery amplifies errors. Agreement for **all** normalized elements of the generated algebra, a lower bound on front visibility, or a bound on the cost of isolating independent responses would be stronger premises. This failure directly connects the geometry question to [the resource cost of local probes](Cost.md). It leaves a concrete target for a finite observer, to obtain certified sensitivity to every relevant direction while controlling the cost of the separating measurements.
