[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Sky/Quarter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When two clocks must agree on a quarter-turn

**Bounded Observer · 21 December 2026 · Local mathematical draft**  
[Guide](README.md) · [Preparation cost](Contact.md) · [Expanding model](Sky.md) · [Numerical comparison](../../collection/Clock-Sky/cross.txt) · [Lean selections](../../collection/Clock-Sky/Joint.lean)

Imagine two clocks that can be put under a small extra load. Each clock can say how much changing its own load changes a phase. Ask the question twice, once with the other load absent and once with it present. Subtract the answers. Now exchange the roles of the clocks. **Both accounts have measured the same interaction.** How can two instruments agree on it if each uses its own sense of rotation?

## 1. Which numbers?

Here 'vertical' is interpreted as the second coordinate of an oscillating amplitude. Rotating the drawing of an ordinary signed number line changes nothing. A second independent component makes a different algebra possible. For example, on a real plane use

$$J(x,y)=(-y,x),\quad J^2=-I,\quad R(t)=\cos(t)I+\sin(t)J.$$

Multiplication by $a+ib$ is now $aI+bJ$. Every number in the implementation can be real. The essential operation is a quarter-turn whose square reverses both signs. A two-axis model with $J^2=+I$ instead has hyperbolic evolution $\cosh(t)I+\sinh(t)J$ and cannot be a nonzero bounded, reversible free oscillator for all real $t$. That observation concerns this motion. It does not forbid indefinite geometry for spacetime.

There is a derivation of the plane **given a clock**. Assume a nonconstant real finite-dimensional continuous linear reversible evolution with compact closure. Average any positive quadratic form over that compact group. The resulting form is positive and invariant. For a differentiable flow its generator is skew in this form. Real orthogonal block decomposition gives fixed axes and rotation planes. Equivalently on a subspace of one nonzero frequency $\omega$, $K^2=-\omega^2 I$ and $J=K/\omega$. No Euclidean geometry of physical space was supplied. Finite dimension, linearity, a recurrent bounded evolution, and a choice of nonzero frequency are still substantial inputs. A classical oscillator has this structure too.

We ask what happens when such planes must account for a joint effect. Use ordinary real tensor factors, with independent turns $J_A$ and $J_B$ acting on their own factors. Thus $J_A^2=J_B^2=-I$, each is skew, and they commute. A retained sector is a set of possible inputs closed under the operations specified below. We use a real amplitude description with coherent comparisons, including a reference path. Probability statements add the ordinary real quantum trace rule.

## 2. [P] Two independent calibrations, one four-setting test

Let $Q_{ab}$ for $`a,b\in\{0,1\}`$ be the four response operators of the same apparatus. They may be infinitesimal generators, or additively unwrapped phase operators. They need not begin with a shared complex scalar. Require, on the same tested input space,

$$Q_{1b}-Q_{0b}=a_b J_A,\qquad Q_{a1}-Q_{a0}=b_a J_B.$$

This is the **local calibration assumption**. A change in one load acts through that clock's own quarter-turn, though the size of the change may depend on the other load. The four corners are single-valued. Different routes ending in different apparatus states would violate that premise.

Taking the difference of the first pair and then of the second gives

$$\boxed{(a_1-a_0)J_A=(b_1-b_0)J_B.}$$

Apply this to one nonzero input and compare norms. The two mixed increments have equal magnitudes. Either both vanish, or the two turns must coincide up to the sign of the ratio. In particular a nonzero mixed response with matching signs forces $J_A=J_B$ on the tested inputs. We did not assume the responses came from the same scalar potential. The [formal identities](../../collection/Clock-Sky/Joint.lean) check subtraction and the nonzero cancellation. Extending a test on a few inputs to an entire space requires a spanning set or an additional symmetry.

**What this can select.** On a connected collection of such nonzero comparisons the signs must multiply to +1 on every closed loop, since following the relations around a negative loop gives $Jx=-Jx$. This would force $x=0$. Thus consistent readings fix one common turn, up to overall conjugation and local convention changes. Zero mixed increments can disconnect the test. The [earlier twist argument](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/one-law-2026-12-17/COMPOSITES.md) allowed charts without one shared tensor space. This result specifies an additional condition under which a twist becomes incompatible with that shared description. It leaves possible twists between disconnected tests or charts without a common comparison.

**Which dynamics survive?** In a smooth connected load domain suppose all partial derivatives have the form $\partial_i Q=a_i J$ after orientation. Differences of the generator then lie on a single real line spanned by $J$, so $Q=Q_0+J F$ for a scalar $F$. If any redistribution leaving total load unchanged has no effect, on each connected fixed-total slice the response is constant. For a convex domain it is a function of total load alone. Neither step selects which function. For example $F(x)=x^2$ and $F(x)=\sqrt{x}$ for positive total load both satisfy the common-turn rule and have opposite signs of curvature. The sign of an observed mixed increment can distinguish them.

## 3. [P] Finite phases have a blind spot

Now take the four conditional evolutions $U_{ab}$ to be orthogonal. Increments act by left multiplication, for example $U_{1b}=R_A(a_b)U_{0b}$, and likewise for $B$. Rotations on distinct factors commute. Compare the two paths to $U_{11}$ on the image of the initial state. With equal mixed increment $D=a_1-a_0=b_1-b_0$ the paths differ, up to a common orthogonal factor, by

```math
R_A(D)-R_B(D)=\sin D\,(J_A-J_B).
```

Define $S=-J_AJ_B$, a symmetric involution, and $P_-=(I-S)/2$. Let $p$ be the mean weight of the input on $P_-$ after the common initial evolution. The squared root-mean-square discrepancy between the predicted path outputs is

$$\boxed{\mathcal E^2=4p\sin^2 D}.$$

Indeed $(J_A-J_B)^T(J_A-J_B)=4P_-$. A coherently controlled comparison of the two predicted paths, followed by a balanced recombination of its path flag, gives the antisymmetric output with probability $\mathcal E^2/4$. It needs a coherent path and no uncontrolled record of which path was taken. It is a stronger operation than two separate clock readings.

If the four edge predictions each differ from a consistent evolution by at most $\epsilon$ in vector norm on the relevant inputs, triangle inequality and norm preservation give $\mathcal E\le4\epsilon$. For $\sin D\ne0$ this bounds $p\le4\epsilon^2/\sin^2 D$. At $D=\pi$ even exactly opposite conventions yield identical finite rotations. At $D=\pi/2$ the comparison reads out $p$ directly. An unwrapped weak sweep can avoid the zeros.

The same action acting diagonally on two complex bits initially in equal superpositions gives, up to local phases, the coefficient matrix

```math
\tfrac12\begin{pmatrix}1&1\\1&e^{-iD}\end{pmatrix}.
```

For this pure state the concurrence, twice the absolute determinant, is $|\sin(D/2)|$. Its maximum occurs at a blind spot of the turn comparison. At the quarter-turn it equals $1/\sqrt2$. This gives different optimal settings for the two scientific questions. It does not claim that entanglement alone diagnoses a number system.

## 4. [P] What the tensor product becomes

After fixing signs, impose $J_i x=J_j x$ along a connected spanning tree on $n$ real spaces of dimension $2d_i$ with the indicated turns. The commuting projector onto compatible vectors is

$$P=\prod_{ij\ \mathrm{in\ tree}}\frac{I-J_iJ_j}{2}.$$

Expand the product. Every nonempty edge subset has a leaf. Its term has one factor of a traceless $J$ at that vertex, so its trace vanishes. Thus the real rank is $2^{1-n}\prod_i(2d_i)=2\prod_i d_i$. Each local turn coincides there and acts as a common multiplication by $i$. In fact the projected pure-tensor map $(v_i)\mapsto P(\bigotimes_i v_i)$ is multilinear over this common complex structure. It is onto after linear extension, since projected real pure tensors span the image. Dimensions agree. This gives an isomorphism with the usual complex tensor product as a complex vector space.

For normalized pure inputs the projection has squared norm $2^{1-n}$ by the same leaf argument with $\langle v,Jv\rangle=0$. Multiplying the map by $2^{(n-1)/2}$ restores unit norm. For a local complex orthonormal basis, different product basis elements and their turns are orthogonal in the projected real metric. This also identifies the standard metric. The complementary sectors still exist in the larger real implementation. A connected calibration does not prove all vectors of the compatible sector can be prepared. [Building the reference](Contact.md) has a cost.

## 5. Where the argument can fail

* **[F] Reliable classical records alone force a shared turn.** Use a reversible permutation that copies a bit to a blank register, moves it and reverses the copy. Append independently rotating planes. The bit works with no mixed phase and no alignment. Conditional reliability of a record does not guarantee the interaction tested here.
* **[F] Every nonzero interaction forces agreement.** On the full real product put $Q_{ab}=aJ_A+bJ_B+ab(J_A+J_B)/2$. It gives a nonzero mixed operator, yet the turns are independent. The load increment now changes both clocks' generators, violating local calibration. A load-dependent change of reference can also leave extra terms.
* **[H] Physical calibration.** Compare each increment with its predicted local turn on multiple preparations, including a coherent reference, before estimating $p$. A discrepancy above the stated bound rules out the joint assumptions of calibration, path independence and preparation. Agreement of ordinary probabilities alone need not test the controlled operation.
* A shared turn can be represented entirely with real matrices. Nothing here establishes an experimentally unique choice of scalar notation, Hilbert space from boundedness, a force law from positivity or the existence of a physically shared phase between arbitrary observers.
