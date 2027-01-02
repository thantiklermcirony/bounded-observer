# When pressure can be changed without moving the initial slice

**R592 · Combined selection theorem for implicit gravitational laws**

[Physical construction of the preparations](Constraints.md) · [Simultaneous lift and its derivative](Relation.md) · [Analytic kernel proof](One.md) · [Finite tests](pressure.py) · [Transcript](pressure.txt)

Can geometry leave two components of total stress unexplained, with no prescribed formula even for its trace-free part? Can we test such a law without prescribing very high derivatives of an incoming wave? Combining two arguments gives a conditional **yes**. The trade is stronger control of what the rest of the laboratory does.

[A shorter 38-orientation certificate](ThirtyEight.md) · [Selected pressure steps in Lean](Patch.lean)

## The theorem

On a connected open spacetime region assume the following.

1. A smooth four-dimensional Lorentzian metric, Levi-Civita connection and conserved total stress. Each local pair $p=(R,T)$ of algebraic curvature and symmetric contravariant stress belongs to a common smooth Lorentz-invariant submanifold $M$ of codimension $c\ge8$ in the space of $20+10$ components. Its equations use no derivatives, memory, other fields or preferred direction. Let $V_p$ be the stress changes allowed in its tangent space at fixed curvature. If $V_p$ is two-dimensional, the images of its matrices together must span at least three dimensions.
2. At each event choose 56 distinct spacelike slice orientations with timelike normal covectors $\xi$. Require that values there determine every homogeneous degree-five polynomial in four variables. Require that for each chosen normal, $A\mapsto A\xi$ is injective on $V_p$. This is a condition on local ambiguity of the constitutive law. One can equivalently use an open set of resolving normals.
3. On each such slice there are differentiable families of solutions that to first order preserve **on a patch** the intrinsic metric, second fundamental form, energy density and the three momentum densities. At the centre, the variations of total spatial stress span all six symmetric components. The preparations may differ between orientations. Work in matched Gaussian coordinates, with variations differentiable in the derivatives used below.
4. At the centre of each sufficiently small first trial the same algebraic and preparation tests 1–3 can be applied once again. At this second step retain the full set of resolving orientations. The preservation requirements reduce to those of [Constraints, section 1](Constraints.md), namely fixed intrinsic metric through spatial order two, extrinsic curvature through order one and energy and momentum through order zero at the centre. All trial solutions obey the same relation and total conservation throughout spacetime neighbourhoods. The choices of normals may depend on the trial. This is a two-stage family of infinitesimal tests. No particular number of individual finite measurements is implied.

Then the tested background satisfies
$$
 \boxed{\quad T^{ab}=kG^{ab}+\lambda g^{ab},\qquad k\ne0,\quad dk=d\lambda=0 .\quad}
$$
Neither the sign nor the values of these constants follow. The algebraic law outside the tested region remains free. The hypotheses include far more than the existence of observers.

## 1. The finite directional test

Choose covectors proportional in a local frame to $(10,i,j,l)$ where $i,j,l$ are nonnegative integers of sum at most five. All are timelike. After fixing the first coordinate, homogeneous quintics become polynomials of degree at most five in three variables. The 56 products of binomial polynomials $\binom{x}{a}\binom{y}{b}\binom{z}{c}$ with $a+b+c\le5$ form a basis. On the 56 triples their matrix ordered by total degree is triangular with diagonal one. This proves sufficiency over the reals. Smaller tilts are obtained by increasing 10. Independent small changes preserve interpolation and can avoid exceptional unresolved normals if resolving directions exist. Scaling the covectors to unit length makes no difference.

At the event, fixing the initial geometry leaves only the six double-normal curvature entries available by Gauss and Codazzi. These are the curvature symbols $C(\xi,H)$, with $H$ any symmetric matrix. Fixing energy and momentum makes the stress variations $Y$ transverse, $Y\xi=0$. A tangent pair with zero curvature and transverse stress then has $Y=0$ by resolution. Therefore six independent pressure changes force all six curvature variations and a unique transverse lift at each selected normal. This lift has rank six on that subspace.

These subspaces together span the twenty-dimensional curvature space. A functional vanishing on them gives a quadratic polynomial in $\xi$ for each $H$. Multiply by a fixed nonzero cubic to use interpolation. It vanishes identically, so all simple bivector squares are killed and the functional vanishes. Thus projection from $T_p M$ to curvature is onto and $d=\dim V_p=10-c\le2$. A codimension above ten is incompatible.

Choose a linear tangent section $J$ over curvature and a basis $A_i$ of $V_p$. At every selected normal,

```math
 (A_1\xi)\wedge\cdots\wedge(A_d\xi)\wedge
     [J(C(\xi,H))\,\xi]=0.
```

For $d=0$ use just the last vector. The degree is $d+3\le5$. Again interpolation extends the equation to every normal. The first $d$ vectors are independent generically. Hence the unique transverse lift exists for generic normals.

## 2. Why this determines the gravitational response

Apply [Relation, section 3](Relation.md). There is a unique simultaneous linear lift $L$ of the double-dual form sending all curvature symbols to transverse stresses. Use the analytic proof of its parametrization in [One](One.md). At each selected normal $L$ agrees with the actual variations by uniqueness. The tangent vectors of the first trials therefore span the whole graph of $L$.

To see exactly where repetition enters, solve for the ten parameters of $L$ using an invertible subsystem of the tangency equations. This gives a smooth extension near $p$. Its remaining residuals vanish throughout each first family, since each member passes the test again. Their differentials thus vanish in every direction $(X,L(X))$ by the spanning just proved. This replaces the second count of [Relation, section 4](Relation.md). That section's mixed derivative argument now applies. The difference of the two derivatives lies in $V_p$ and has complementary diagonal blocks for generic complementary simple squares. The cross-block test detects the entire at most two-dimensional vertical space, so both blocks vanish. The derivative of $L$ along every lifted direction is zero.

By [Relation, section 5](Relation.md), the orbit of the symmetric parameter of $L$ has tangent dimension at most two, because only vertical directions can change it. Lorentz covariance then forces $L=kG$ as a linear map and $T=kG+\lambda g^{-1}$ on the background. The six pressure variations exclude $k=0$. The fields $k,\lambda$ are smooth by local uniqueness. At this step they could still vary in space and time.

## 3. The patch forces the constants

Hold the two background fields fixed. Along any first trial, define
$$
 D_s=T_s-kG_s-\lambda g_s^{-1},\qquad D_0=0 .
$$
Its derivative $\dot D$ is vertical at each nearby event of the background because the actual variation and the lifted variation are tangent and have the same curvature part. Frame changes of a zero residual contribute nothing. Resolution for the chosen normal persists on a small patch by continuity, since the vertical spaces have constant dimension. On the initial patch the variation of $G_s$ contracted with the normal vanishes by the geometric constraint identities. Energy and momentum are fixed there. In matched Gaussian coordinates $\dot g=0$ there as well. Therefore $`\dot D\,\xi=0`$ and resolution gives $\dot D=0$ everywhere on the patch.

Differentiate the exact identity $`\mathrm{div}_{g_s}D_s=-G_s\,dk-g_s^{-1}d\lambda`$ at the centre. Terms from varying the divergence on $D_0$ vanish. Tangential derivatives of $\dot D$ vanish. Its normal derivative belongs to $V_p$ since it is a section of that bundle vanishing at the point. Consequently

```math
 \dot G\,dk\ \in\ \{A\xi:A\in V_p\}.
```

The right side has dimension at most two. On the left, the six variations of $\dot G$ span **all** transverse symmetric matrices since $\dot T=k\dot G$ on the patch. If $dk$ had any nonzero tangential component, their contractions would span all three spatial directions. Indeed a symmetric matrix can have an arbitrary column in a basis aligned with that component. This contradicts the inclusion. Thus $dk$ is proportional to the normal. Two distinct orientations give $dk=0$. Background conservation then gives $d\lambda=0$.

The patch requirement is used only for this last argument. It suffices at two nonparallel resolving orientations, with point tests at the others. Approximating the preparations by small finite changes would require separate error bounds.

## What this saves and what it costs

* The argument avoids a constitutive graph, arbitrarily high wave derivatives, a metric action and assuming a common propagation speed. It still assumes the metric stage, an algebraic relation of sufficient codimension and strong physical controls.
* The four compensating fields of [Constraints, section 2](Constraints.md) realize the patch operations in an Einstein model. They do not establish that this freedom is mandatory for observers or available in our universe. The relation $T=aG+b g^{-1}$ with adjustable $a,b$ illustrates why the constancy step matters where $G$ and $g^{-1}$ are independent. Generic normals resolve this ambiguity. The hypothesis at each nearby trial must still be checked.
* Fifty-six is a sufficient interpolation count for the general wedge test. Ten directions suffice for the more restrictive trace-free graph in [Constraints](Constraints.md). The number of independent variations, ability to reset, slice control and conditioning matter beyond this count. A test on one slice can leave the time component of a varying coefficient undetected.

## 4. A finite local version and why the last derivative matters

**The patch can be replaced by one extra spatial derivative in two directions.** Keep the ordinary point conditions in every direction at both stages. For two nonparallel first-stage normals also fix the intrinsic metric through third spatial order, second fundamental form through second spatial order and energy and momentum through first spatial order. Then $`\dot D\,\xi`$ and its first tangential derivatives vanish at the centre by the same geometric identities. Resolution gives $\dot D=0$ there. All first derivatives of $\dot D$ are now vertical. Each tangential derivative annihilates $\xi$, as terms differentiating $\xi$ multiply zero. Resolution kills all these derivatives. The rest of section 3 is unchanged. This argument assumes sufficiently smooth neighbours of all the solution families. [Lean](Patch.lean) checks the pressure inversion, the annihilating-row argument and the two-tilt scalar step.

**Removing the extra derivative entirely is unsafe.** Here is a local analytic countermodel if only point conditions are imposed, even for a continuum of resolving orientations. Take the smooth relation
$$
 T=aG+b g^{-1}
$$
on the open set where $G$ and $g^{-1}$ are linearly independent. It has codimension eight. Work on an analytic coordinate patch and choose the free scalar $a=t>0$ with timelike differential. This choice selects solutions, without entering the definition of the relation. Conservation is exactly

```math
 G\,dt+g^{-1}db=0.
```

We claim that any metric two-jet with these open properties and any value of $b$ can be attained locally. Set $`db=-gG\,dt`$ at the point. To prove there is an analytic solution through this data, choose a coordinate $x$ with spacelike covector $\zeta=dx$ independent of $dt$. The principal symbol of the Einstein tensor at $\zeta$ maps onto all symmetric matrices transverse to $\zeta$, by the invertible trace adjustment on the three-plane. Contracting with $dt$ covers the whole three-dimensional kernel of $\zeta$. Select three metric entries whose second $x$ derivatives provide a basis for that image. The column for $b_x$ is $g^{-1}\zeta$, transverse to this image since $\zeta$ is non-null. The four columns form an invertible system in a neighbourhood.

Prescribe the other seven metric components analytically. Solve for the three pure second derivatives and $b_x$. For each unknown metric component $f$ introduce $f_x$ and the tangential first derivatives $f_i$, evolving the latter by $\partial_x f_i=\partial_i f_x$. The system is first order in normal form with analytic coefficients and tangential derivatives on the right. Use the [analytic Cauchy theorem](https://math.stanford.edu/~lms/lecs-on-pde.pdf#page=15) with data on $x=0$. Choose the values and tangential derivatives there to realize the prescribed jets, including the mixed derivatives and the tangential part of $db$. The solved derivatives agree by construction. Families through an existing analytic solution are obtained by varying its free functions and Cauchy data by polynomials with analytic parameters. Parameters can be included as extra tangential variables. No stability of this spacelike-normal evolution for smooth data is asserted.

At the centre vary only the pure second derivatives of the metric along any chosen unit timelike normal. Keep the value of $b$ fixed, with its derivatives adjusted as above. This changes curvature by an arbitrary element of the corresponding six-dimensional symbol space, fixes the required initial geometry jets there, and gives $\dot T=t\dot G$. Thus energy and momentum stay fixed at the point and the six spatial changes are available. Generic normals resolve the pair $G,g^{-1}$. The construction repeats about each analytic trial. Yet the coefficient $a=t$ is varying and is unique there.

This countermodel has a freely defined stress with conservation and no independent matter equations. It shows that a logical inference from the weaker hypotheses fails. It does not show that the particular four-scalar realization has this ambiguity.
