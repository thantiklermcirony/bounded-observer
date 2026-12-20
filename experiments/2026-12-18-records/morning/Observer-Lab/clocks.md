# When three clocks select a light cone

*Mathematical lab note · independent derivation and synthetic checks · 18 December 2026*

**Two clocks can always be adjusted to agree. Three can expose a discrepancy that no local choice of units removes.** Under a precise order model, agreement on every triangle in even a small open set of possible directions forces the boundary of the signal cone to be quadratic. The dimension remains free. This is a candidate mathematical result for independent review. The calculations below use simulated or constructed cases only.

## 1. What can be measured without choosing a distance

Three clocks depart from a common event. In fixed local units, let a signal sent by clock $i$ at reading $s>0$ first reach clock $j$ at reading $k_{ij}s$. This requires steady motion and a transfer with a constant positive slope through the origin. Test this relation at several send times before using it. The events need a shared origin, while the clocks need no shared rate. Fixed offsets, relay processing times, acceleration and path-dependent propagation require separate treatment.

Define the forward-to-reverse ratio

$$
H_{ijk}=\frac{k_{ij} k_{jk} k_{ki}}{k_{ji} k_{kj} k_{ik}}.
$$

Replacing each reading $s_i$ with $c_i s_i$ multiplies $k_{ij}$ by $c_j/c_i$. Every $c_i$ cancels in $H$. In the ideal model the two products are also the final readings divided by the starting reading, for signals sent around the loop in opposite directions and immediately relayed. Only the starting clock needs to record their returns.

**Calibration criterion.** On a connected network of bidirectional comparisons, a single set of local units makes each forward slope equal its reverse exactly when the products around every cycle agree in the two directions. The units are then unique up to one common factor. For a complete network, checking triangles containing one fixed reference $o$ suffices.

To see this, set $r_{ij}=k_{ij}/k_{ji}$. Reciprocity after changing units is equivalent to $r_{ij}=c_i^2/c_j^2$. These ratios telescope around each cycle. Conversely, define $q_i$ as the product of $r$ along any path from $i$ to $o$. The cycle condition makes it path independent, and $c_i=\sqrt{q_i}$ works. On a complete network $q_i=r_{io}$. A spanning tree sets the units, and each remaining edge supplies a test. One triangle predicts a sixth slope from the other five. It predicts no particular absolute clock rate.

In those calibrated units, an immediate round trip starting at $s$ and returning at $r$ reaches the other clock at $\sqrt{sr}$, since the two legs multiply by the same factor. This links the network test to [the project's two-clock argument](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L368-L395).

## 2. A local converse

**Assumptions.** Work in a real vector space of finite dimension $D\ge2$ with a closed, pointed, convex cone $C$ of nonempty interior. A signal from $x$ can first reach the steady ray $y$ at the order threshold

```math
k(x,y)=\min\{\lambda>0 : \lambda y-x\in C\},\qquad x,y\in\mathrm{int}\,C.
```

This models the same translation-invariant causal order for every comparison. We assume the full-dimensional patch of rays in the claim is available. These are substantial assumptions. There is no starting inner product, shape of light cone, spatial dimension, rotational symmetry, boundary regularity or clock calibration.

**Claim.** The following are equivalent.

1. For one fixed reference $o$ in a nonempty open patch of interior rays, $H_{oxy}=1$ for every $x,y$ in the patch.
2. An invertible linear change of coordinates takes $C$ to the Lorentz cone $t\ge\sqrt{z_1^2+\cdots+z_{D-1}^2}$.
3. All triples of interior rays have $H=1$.

**Proof.** Choose a linear functional positive on $C$ away from zero. Such a functional exists because the cone is closed, convex, pointed and finite dimensional. The section where the functional equals one is compact. Write $\Omega$ for its relative interior. Rescaling representatives multiplies $k(x,y)$ by the ratio of the two scale factors and leaves $H$ unchanged.

In this section, choose two points on a chord with boundary endpoints $a,b$. Write $x_t=(1-t)a+tb$ and $x_s=(1-s)a+sb$ with $`0<t<s<1`$. For $\lambda>1$, the section representative of $\lambda x_s-x_t$ has chord parameter $(\lambda s-t)/(\lambda-1)$. It first becomes feasible at the far endpoint $b$ as $\lambda$ increases. Reversing the points gives the other endpoint $a$. Hence

$$
k(x_t,x_s)=\frac{1-t}{1-s},\qquad k(x_s,x_t)=\frac{s}{t},\qquad
\frac{k(x_t,x_s)}{k(x_s,x_t)}=\frac{t(1-t)}{s(1-s)}.
$$

By condition 1, $q(x)=k(x,o)/k(o,x)$ obeys $k(x,y)/k(y,x)=q(x)/q(y)$ throughout the patch. On each chord, therefore, $q(x_t)=A_{ab}t(1-t)$ for points in the patch, with $A_{ab}>0$. The endpoints are the actual section boundary, even if the patch is tiny.

Take an open affine box inside the patch. On every coordinate line $q$ is quadratic. Successive one-dimensional interpolation at three nodes per coordinate gives one polynomial $P$ equal to $q$ on the box. If its total degree were greater than two, some direction would give a nonzero top-degree coefficient. The line through the box centre in that direction would contradict the chord formula. So $P$ has total degree two.

On every line through that centre, $P$ agrees on an open segment with the chord polynomial and therefore agrees on the whole line. Its leading coefficient is strictly negative in every direction and its two roots are the two section endpoints. Thus $`\Omega=\{P>0\}`$ in the section plane. Completing the square identifies an ellipsoid. Homogenising the affine change of section coordinates gives condition 2.

Conversely, on an ellipsoidal section its positive defining quadratic restricts to a positive multiple of $t(1-t)$ on every chord. The ratio identity makes every cycle telescope, proving 3. Condition 3 includes 1. $\square$

The conclusion is local in the *directions sampled*, with a single fixed cone applying to every comparison. It gives no statement about spacetime curvature. A finite collection of successful triangles cannot establish an open-set hypothesis.

## 3. What the project's matrices add

The project asks when $kY-X$ is positive semidefinite for two positive definite $2\times2$ Hermitian matrices. Its [two-weight proof](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L309-L341) gives the two directed thresholds as $m/u$ and $w/m$, where $m^2=\det X$ and $uw=\det Y$. Their ratio is $\det X/\det Y$. Hence every triangle closes. This is also the product of the two generalized eigenvalues. With three or more eigenvalues the two thresholds reveal only the largest and smallest. The record dimension is an extra choice.

**A second test on a finite, complete table.** Assume $k_{ii}=1$, $k_{ij}>0$, $k_{ij}k_{ji}\ge1$, and all triangles close. Form

$$
G_{ij}=\cosh\left(\tfrac12\log(k_{ij} k_{ji})\right).
$$

Such a table admits a common family of positive definite complex $2\times2$ Hermitian records with these exact thresholds if and only if $G$ has exactly one positive eigenvalue, at most three negative eigenvalues and all remaining eigenvalues zero.

To prove it, identify $(t,x,y,z)$ with the Hermitian matrix having diagonal $t+z,t-z$ and upper-right entry $x+iy$. Its determinant is $t^2-x^2-y^2-z^2$. Write each future vector as $a_i u_i$, with $u_i$ of Lorentz square one and $a_i>0$. The two roots of the null separation equation for $k u_j-u_i$ are $g\pm\sqrt{g^2-1}$, where $g$ is the Lorentz product of the two unit vectors. The larger root gives a future-directed separation, or zero for coincident rays. Thus $`k_{ij}=(a_i/a_j)\exp(\mathrm{arcosh}\,g)`$ and $G$ is the Lorentz Gram matrix. Its signature obeys the stated bound. In reverse, a spectral factorization with those signs gives vectors with Lorentz square one. They are on the same sheet because $G_{ij}\ge1$. Choose the future sheet and $a_i=\sqrt{q_i}$ as in section 1 to recover the original thresholds.

For five clocks with each off-diagonal $k_{ij}=2$, every triangle closes. But $G$ has diagonal one and off-diagonal $5/4$, with eigenvalues $6,-1/4,-1/4,-1/4,-1/4$. This rules out the two-level representation. Any four of these clocks fit it. This test can put a lower bound on the number of directions a Lorentz model needs.

**Independent count check.** If events also have uniform density per translation-invariant volume, the interval between $0$ and $X_i$ has expected count $V_i$ proportional to $a_i^D$. A determinant-one Lorentz transformation takes the unit vector to rest, then dilation scales volume by $a_i^D$. Thus $V_i/V_j=(k_{ij}/k_{ji})^{D/2}$. The [four-dimensional project model](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L376-L423) predicts the square of the threshold ratio. Counts must be independently obtained for the same unit intervals. A density change can mimic a dimension change. Ratios near one carry little information about the exponent.

## 4. Counterexamples and noise

**A commuting counterexample.** Take the diagonal records $(1,1,1)$, $(u,1,1)$ and $(u,u,1)$ for $u>1$. Here $k(x,y)=\max_a x_a/y_a$. The forward product is $u$ and the reverse product is $u^2$. At $u=2$ the discrepancy is a factor of two. As $u$ tends to one these records can be as close as desired while still failing exactly. These matrices are valid finite records under ordinary trace. This rules out deriving universal reciprocal clock calibration from the finite-record law alone, if arbitrary dimensions and this comparison rule are allowed.

**A limit on inference.** Every positive finite table with $k_{ii}=1$ and $k_{ih}\le k_{ij}k_{jh}$ is realized by commuting diagonal records $X_i=\mathrm{diag}(k_{i1},\ldots,k_{iN})$. Indeed, $\max_h k_{ih}/k_{jh}=k_{ij}$, with equality at $h=j$. The inequality itself follows from cone order by composing two comparisons. No finite threshold table in this model can by itself establish noncommutativity if the record size is unrestricted.

**Error bound.** If every measured log slope differs from its true value by at most $\epsilon$, a triangle with $\lvert\log H\rvert>6\epsilon$ rules out exact reciprocal calibration within those bounds. This uses no assumption of statistically independent errors. For a finite graph, the exact smallest uniform per-direction log correction for reciprocity alone is

```math
\epsilon_* = \max_{\text{simple cycles }L}\frac{|\sum_{(i,j)\in L} \log r_{ij}|}{2|L|},
```

with value zero on a forest. To see sufficiency, seek $b_i$ satisfying $b_i-b_j\le \log r_{ij}+2\epsilon$ on every directed comparison. These difference constraints are feasible exactly when no cycle has negative total cost, by shortest paths from an auxiliary source. The reverse comparisons supply the opposite bounds. Split the correction to each log ratio equally between its two directed log slopes with opposite signs. This tests the calibration relation alone. It cannot certify the Gram condition, motion model or a clock mechanism.

## 5. Reproduction and precedent

Run the accompanying [clocks.py](clocks.py) with Python 3.9 or newer. It uses exact fractions for the diagonal examples and bisection against a cone membership query for a separate stress test. The same eight synthetic rays are compared on each of four sections. The script changes all eight units and repeats the test. The 56 overlapping triangles per section are deterministic checks, with no statistical interpretation.

| Section of the cone in three coordinates | Triangles with $\lvert\log H\rvert>10^{-12}$ | Largest $\lvert\log H\rvert$ |
| --- | ---: | ---: |
| Sum of absolute coordinates at most one | 48 of 56 | 1.58185 |
| Sum of squares at most one | 0 of 56 | $4.44\times10^{-16}$ |
| Sum of fourth powers at most one | 55 of 56 | 0.436027 |
| Every absolute coordinate at most one | 47 of 56 | 0.762140 |

All rescalings changed log ratios by less than $3\times10^{-15}$ in the test run. The presence of a few exactly closing triangles on other sections illustrates why a finite pass is inconclusive.

The triangle condition for logarithmic comparisons also appears in [Sabau, Shibuya and Shimada, §2](https://arxiv.org/abs/1305.5880) for weighted quasi-metrics. The network step is the same algebra as the cycle criterion for detailed balance, discussed by [Müller and Joshi](https://arxiv.org/abs/2003.05779). On an affine section $\log k$ is the Funk metric and its symmetrization is the Hilbert metric, surveyed by [Papadopoulos and Troyanov](https://arxiv.org/abs/1406.6983). For the finite signature test see the hyperbolic embedding literature, including [Keller-Ressel and Nargang](https://arxiv.org/abs/1903.08977) and [Tabaghi and Dokmanić](https://arxiv.org/abs/2005.08672). The diagonal construction in logarithms is closely related to [Johnson and Kambites](https://arxiv.org/abs/1203.2480).

The project already contains pairwise reciprocity and loop arguments in other settings. I did not find the open-patch converse stated in the project material reviewed. The proof here is independent of a priority claim. No formal Lean check or experiment in nature has been performed for this note.
