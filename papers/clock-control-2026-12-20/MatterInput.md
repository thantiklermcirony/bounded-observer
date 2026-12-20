# What makes the force balance hold?

[Joint theorem](JointLaw.md) · [Light from recoil tests](MatterLight.md) · [Arithmetic](MatterInput.py) · [Beam ranks](MatterInput.txt) · [Lean](FieldLaw.lean)

A single collection of particles does not fill an open set of stress and current values. Nor does observing a closed circuit imply that external work vanishes. Here are two different ways to supply the metric test of [JointLaw](JointLaw.md), with their costs. Both use the local source ansatz in that paper.

## 1. One mechanical test per strain pair

At an event hold the field components fixed. Call $A_k h=D_RP[Q(k,h)]$ the leading stress change inferred for a metric variation $h$ with normal $k$. It is a linear map, even for a nonlinear response, because it is a derivative about a specified preparation. With $B(x,y)=y:A_k x$, the work of the linear response $B(x,dx)$ round the parallelogram spanned by $u,v$ is $B(u,v)-B(v,u)$. Integrate on the four lines. The self terms cancel. Reversing the order changes the sign. A rule that allows no gain from either order of a reversible closed cycle, with this pairing and no extra contribution of the same order, forces $B(u,v)=B(v,u)$.

This is a condition on **calibrated conjugate controls**. It is the highest derivative part of a reciprocal mechanical response. For example, a twice differentiable local action whose metric variation pairs the material stress with the metric has a symmetric second variation on compactly supported variations. If the metric equation is of second order in the metric, integrating by parts twice in its linearization leaves the same sign in the highest part of the formal adjoint. Equality of those parts gives this symmetry. Volume factors and index conversion at the fixed background contribute only at lower order. This observation does not assume such an action exists for arbitrary equations. A driven meter with hysteresis, an inaccessible metric variation, a field carrying work away, or an uncounted term in the cycle prevents that interpretation.

Only the test where $v=k\otimes z+z\otimes k$ matters for the proof. Its leading curvature change vanishes identically, so $B(v,u)=0$. Vanishing $B(u,v)$ is precisely transversality of the response in the derivative index. This is a test of which local stresses are inferred, even if a pure coordinate change cannot be built as a laboratory control. An invariance of a coordinate description alone supplies only the first zero. A direct alternative follows.

## 2. A finite supply of sources

**[P] Seventeen cold streams can span the allowed stress and current derivatives at a point.** Use the signature and charge convention of [JointLaw](JointLaw.md). Take distinguishable populations of massive carriers of unit mass and either unit charge sign. Each population has a unit future four-velocity $u$ at the chosen event and strictly positive proper density $\rho$. It contributes

$$
 T^{ab}=\rho u^a u^b,\qquad j^a=q\rho u^a .
$$

Use local collisionless dust with $\nabla_u u=q F^\sharp u$ and $\nabla_a(\rho u^a)=0$. These imply both balances (1) by multiplication. In inertial components set all spatial velocity derivatives zero at the event and the time derivative equal to $qF^\sharp u/u^0$. It is tangent to the unit shell. The density time derivative can be chosen to satisfy continuity. Thus a forced reference derivative exists for each stream at fixed field. No long-time solution past a crossing or stability of a gas is asserted.

Use the following triples $s$ in order, alternating charges beginning with $+1$,

```text
 (0,1,-2) (0,2,-2) (-1,-2,2) (1,2,-1) (1,-2,-2) (2,2,1)
 (1,2,2) (1,0,-2) (2,0,0) (-2,1,1) (-2,-1,-2) (1,0,0)
 (2,-2,0) (0,1,-1) (-1,1,-1) (0,-2,1) (-1,-1,0)
```

Put $u=(16+s^2,8s)/(16-s^2)$ in the calibrated rest coordinates. Each is a unit timelike velocity. Varying the densities gives columns $(u^a u^b,q u^a)$ of rank 14, spanning an open set near any strictly positive choice. Now fix all values and velocity derivatives. Vary each density derivative by any covector $w$ satisfying $w(u)=0$. Use the three covectors with spatial entry $u^0$ on one axis $i$ and time entry $-u^i$. These give the columns

$$
 (u^a u^b w_c,\ q u^a w_c).
$$

All satisfy the homogeneous difference of the two balances. There are 40 stress derivative entries with four independent contractions and 16 current derivative entries with one. The [exact rational calculation](MatterInput.py) gives rank 36 on the stress coordinates and rank 51 jointly, equal to both upper bounds. Removing any one stream leaves joint rank 48. At least seventeen streams are necessary in this fixed-velocity, density-derivative-only test. The number is not a universal minimum for creating matter. Positivity can be maintained in a small enough neighbourhood of the event. The ability to vary these particular jets in a coupled theory is a separate question.

## 3. What joint access would have to mean

At fixed $g,R,F,H$ let $P_3$ send a change of metric third derivatives to the 40 components of the stress gradient. Let $D$ contract those components to the four force entries. The part fixed by the lower data is the field contribution. Here is a replacement for (3) of [JointLaw](JointLaw.md).

1. Suppose every small change of the stream gradients at fixed lower data can be matched by a metric extension satisfying the differentiated stress equation. For the current equation this condition only uses its undifferentiated value. The above rank gives $`\ker D\subseteq\mathrm{im}\,P_3`$ by taking differences. Allowing an open neighbourhood of zero suffices by linearity.
2. Suppose the image of $P_3$ has dimension **at most 36**. This is a restriction on how many gradients the metric law can write when the entire lower record is fixed. It does not specify which combinations are missing.

Then the image equals $\ker D$ by dimension. In particular $D P_3=0$. This gives (5) by taking the pure cube variations of the third derivative. With one compatible solution the field part must supply the entire force in (6). [FieldLaw.lean](FieldLaw.lean) checks the abstract implications. Conversely the selected Einstein equation with a nonzero curvature coefficient has rank 36 here. To see surjectivity one can use the transpose. A functional on stress gradients has four symmetric matrices $Z^a$. To annihilate the range requires $\sum k_a Z^a$ to annihilate every transverse symmetric tensor for every non-null $k$, since the linearized Einstein symbol maps onto those six components. In a frame with $k$ along one non-null axis, its action on the complementary three-dimensional block is a nonzero factor times trace reversal with full trace subtraction, invertible there. By polynomial continuation the condition on the complementary block extends to null normals by continuity of the kernel planes. In components this says that the quadratic vector with entries $Z^a(v,v)$ is parallel to $v$ for every $v$, by testing all covectors killing $v$. Each polynomial entry therefore has its own coordinate as a factor. The remaining linear factors agree wherever those coordinates are nonzero, hence everywhere. Thus there is just one common linear form with four entries, exactly the four contraction constraints. The rank can also be read by evaluating all twenty cubic normals in the [exact calculation](MatterInput.txt).

The rank cap is an independent premise. Gauge freedom of the metric alone only removes four inputs **per normal** from the second derivative symbol. It does not prove the third derivative rank cap. The arithmetic check below includes a trial higher-rank map at a point to distinguish the two claims. That map is a test of the linear algebra alone. A real theory would still have to satisfy frame covariance and dynamical consistency. In particular, an arbitrary stress assignment can force more compatibility equations than the four force balances.

Even a successful source rank calculation cannot make the jets of $R,F,H$ jointly accessible by itself. An actual solution has to satisfy the rest of the differential equations and constraints. For example, data from a single empty region can have $T=j=0$ and fail the open-domain condition. Neither the moment tests nor the field equation determines the size of a laboratory needed to make the variations.
