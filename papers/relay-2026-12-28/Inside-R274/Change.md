# What the two rulers leave undecided

**Daniel John Murray · The Bounded Observer · R274 · Research draft · 27 December 2026 UTC**

[Guide](README.md) · [Formal proof](Record.lean) · [A model with changing mass](Flow.md) · [Scope and replay](Checks.md)

## 1 · The question from the gravity notes

If an empty, initially stationary, freely falling cloud has zero initial volume acceleration, a spherical infall calculation recovers the familiar inverse-square law after additional symmetry and boundary assumptions. Can the programme's agreement of its two rulers establish that cloud condition in a region of strong curvature, just by taking sufficiently small balls?

There are two different small parameters. One weakens what is put into a fixed ball. The other shrinks the ball around an actual event while leaving the physical state alone. An argument that interchanges them needs a reason.

## 2 · A result inside the released Lean library

Use the [actual definitions of edges](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L611-L650) and [TwoRulersAgree and ClocksRead](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L779-L790). The rims are named before the change. They stay named. The identities of the web, its steps, its movers, ball width and the shape prescription all stay fixed here. No minimization over new rims is allowed.

For each real $t$ set $f_t(x)=x+(t-1)x^2$. Change only the operation that brings content into the ball, replacing $B.\mathrm{bring}(x)$ by $B.\mathrm{bring}(f_t(x))$. The three facts

$$
f_t(0)=0,\qquad f_t'(0)=1,\qquad f_t(1)=t
$$

give an exact ambiguity. The full family of preparations remains legal. The clocks and edge readings compose with the polynomial because the reference stays fixed. Every first derivative used in the agreement and clock table is unchanged. At the nominal setting one, the readout is the previous answer at any chosen $t$. In particular $t=0$ returns the rest reading.

**Formal theorem.** For every positive rate the released library has a lawful example, with all its required movers and the same nonzero matter table, admitting two such choices whose readings at one differ. This is [same_web_different_finite_readings](Record.lean). It applies the library's own existence theorem, uses the first of its ten movers to obtain a nonzero derivative, and infers that some finite reading differs from the rest reading. The proof changes no direction or named rim. The [dependency report](Record-log.txt) is included.

The distinction is one of calibration. These are two admissible choices for how the same nominal command acts. Once an independently specified apparatus fixes the operation, the freedom to replace it is gone. This example does not put two different outcomes on a single fully specified preparation. It proves that the current laws leave the extension of that preparation away from rest unspecified.

The exact identity equating the sum of the clock reading and edge doubt to the log of the whole dimension survives every such substitution. It fixes how much the two readings must compensate each other. It never identifies their finite change with the area measured by a separate physical echo.

## 3 · Can a rare strong intervention repair this?

Consider a random flag external to the measured subsystem. With probability $t$ apply a fixed strong preparation, otherwise use the reference. Keep the rest reference and edge capacities fixed. Average the **conditional scalar readings** over trials. Both the mean edge reading and the mean clock reading are affine because they are expectations of fixed scores. The derivative at zero is exactly the finite difference. If an echo area is measured separately on every branch and *then averaged*, its derivative also equals its finite difference.

Therefore agreement of these derivatives for every such switch would imply agreement of the finite differences. Conversely agreement of those finite differences implies the derivative rule. [The scalar implication](Record.lean) is short. The physics of admitting all these switches is the missing assumption.

There are two problems with treating this as automatic.

* A probability at zero has a right derivative. The released rule is a two-sided derivative for perturbations of one prescribed family. A smooth two-sided nonnegative mixing probability vanishing at zero has derivative zero.
* An expectation of echo areas can differ even to first order from the area obtained after averaging the histories. For two quantities $a,b$ on the first branch and $c,d$ on the second, the difference between the mean product and product of means is $t(1-t)(a-c)(b-d)$. The discrepancy is already linear at zero. Tracing a flag before processing the data can therefore change the question.

This shortcut reformulates the desired calibration as a possible experiment. It does not prove it from the existing law.

## 4 · The precise small-ball bridge

Use signature $(-,+,+,+)$ and a smooth four-dimensional spacetime. At an event $p$ choose a unit future vector $u$. Use the exponential image of $u^\perp$ and a geodesic ball of small radius $\ell$ there. The slice has vanishing second fundamental form at the center. By the Gauss relation its scalar curvature there is $2G_{uu}$. A generic simultaneous slice can have an additional extrinsic curvature term. Compare the area with a flat ball of **the same volume**. The leading term is

$$
A_{\rm flat}(V)-A=\frac{4\pi}{15}\ell^4 G_{uu}+o(\ell^4).
$$

This is known geometry. For example $V=(4\pi\ell^3/3)(1-S\ell^2/30+o(\ell^2))$ and $A=4\pi\ell^2(1-S\ell^2/18+o(\ell^2))$ follow by integrating the normal-coordinate volume element. Expanding the flat comparator gives the formula. $S$ is the full scalar curvature of the slice. No weak-field approximation at the event is involved. See [Jacobson, equations 2–7](https://arxiv.org/pdf/1505.04753#page=2) and [Bueno and collaborators, equations 56–61](https://arxiv.org/pdf/1612.04374#page=9).

Here is a sufficient transfer test. Put $c=4\pi/15$, let $D$ be the decrease in edge doubt and $C$ the increase in the internal clock score compared with the matched reference. Suppose along one shrinking family in each of ten spanning timelike directions that

$$
C=D,\qquad D-\eta(A_{\rm flat}(V)-A)=o(\ell^4),\qquad
C-2\pi c\ell^4 T_{uu}=o(\ell^4).
$$

The first equality uses the same whole and fixed score across each comparison. The second calibrates area. The third identifies independently measured material energy. The rate $\eta>0$ must be common. Division and the limit give $G_{uu}=(2\pi/\eta)T_{uu}$. Ten independent evaluations on symmetric tensors give the entire equation. The offset has been fixed by the choice of vacuum reference. If only differences relative to an unknown vacuum are known, a vacuum term can remain. With positive cosmological constant an empty cloud can accelerate.

A useful finite version divides the sum of the absolute score discrepancy, the two calibration errors and $\eta$ times the geometric expansion error by $\eta c\ell^4$. This bounds the directional equation error. An error merely of order $\ell^4$ can leave a finite bias. In a finite apparatus the radius must still exceed the microscopic scale and be well below the curvature and state variation scales. A shrinking limit requires an appropriate refinement. An exact flat-area equality at every finite scale in Ricci-flat vacuum need not hold because tidal terms survive at higher orders. [Jacobson, Senovilla and Speranza](https://arxiv.org/pdf/1710.07379#page=8)

The cloud measures another contraction. For infinitesimal freely falling particles initially at relative rest, $\ddot V/V=-R_{uu}$ at release, by the trace of geodesic deviation. [Baez and Bunn, equation 7](https://arxiv.org/pdf/gr-qc/0103044#page=17) The equality $G_{uu}=0$ for only one observer does not imply $R_{uu}=0$. The full vacuum tensor equation with zero offset does. Nor does the volume of an already shearing infalling cloud remain constant.

## 5 · An independent check against overextension

A continuum alternative illustrates why first-order agreement plus conservation cannot pick the strong equation. Take metric gravity with $f(R)=R+L^4R^3$ for $L>0$. The metric field tensor is $f'R_{ab}-fg_{ab}/2+(g_{ab}\Box-\nabla_a\nabla_b)f'$. See [Sotiriou and Faraoni, metric field equations](https://arxiv.org/pdf/0805.1726#page=4). Its correction to the equations starts at quadratic order around flat space. In a maximally symmetric vacuum the trace equation reduces to $R(L^4R^2-1)=0$. Two nonzero branches survive. This illustrates formal nonuniqueness, with no claim of phenomenological viability or construction of a second lawful web solving these equations.

R234 and R235 separately constrain a smooth local energy response on a broad class of off-shell trial metrics by requiring stability under finite-resolution clock records. Those additional hypotheses go beyond the released first variation. The [new stability result](Window.md) instead studies what can be recovered from one operational time series in a particular strong-field model.

**Verdict.** The geometric step scales to strong curvature where the small-ball regime exists. The existing ruler law allows an explicit finite-control ambiguity. An independently fixed matter intervention and a common area and energy calibration across scales are still required. The flux example that follows uses a specified geometry to test what can be inferred within it.
