# A choice between an Einstein response and two hidden stress readings

**R593 · A conditional theorem on records of experiments**

[First principles](README.md) · [Exact tests and alternatives](fork.py) · [Transcript](fork.txt) · [Pressure theorem](../Draft-R592/Pressure.md) · [Bounded precision](Limits.md)

A geometry meter and a stress meter observe the same preparations. Could pressure be changed repeatedly without introducing a measurable ambiguity between their readings? We start with smooth readings as functions of experimental settings. **We assume no equation relating the two meters.** Even the existence and dimension of a smooth local relation will be part of the argument.

## 1. The test and the result

Use four-dimensional smooth Lorentzian geometry, signature $+---$, with Levi-Civita curvature. Read the twenty algebraic components $R$ in a local orthonormal frame, and the ten components of the symmetric contravariant **total** stress $T$. Include the apparatus. Write $S=T^\circ$ for its metric trace-free part, with nine components. Write $G(R)$ for the contravariant Einstein contraction. Use common units. The metric stage, conserved stress and access to these records are inputs. [Clock reconstruction](../Draft-R590/Radar.md) only supplies ideal limits for particular measurement models.

A **hidden pair** means a smooth two-parameter family of settings with precisely the same twenty $R$ numbers and two independently variable components of $S$, with derivative of rank two. No subtraction of the apparatus is allowed. Adding an arbitrary pure trace to stress cannot manufacture a pair.

The following hypotheses specify the experiment.

1. Use a space of states, including the comparison event and frame. Permitted finite parameter families, called scans, are maps into it from open subsets of finite-dimensional Euclidean spaces. Take a set to be open exactly when its preimage under every scan is open. All scan-smooth readings and response derivatives are then continuous. Include constant scans and smooth restrictions and reparametrizations. Readings are smooth on scans. One can append a small passive Lorentz frame change, a motion of the event through the same solution, or any pressure preparation below to a scan. This gives a joint smooth scan retaining the earlier parameters, with zero move the original scan. Local versions suffice. The selected controls and first responses vary continuously with the state and smoothly on scans, also for the derivatives used below. Ordinary finite smooth state spaces with smooth operations suffice. One finite scan alone gives no closure under these operations.
2. At every state use the fixed 38 timelike normal directions of [R592](../Draft-R592/ThirtyEight.md) in the current frame, or another locally fixed menu in frame components with its stated interpolation property. None of the chosen normals, including the flow and enhanced controls below, tracks a varying eigenvector. In each direction there are changes through actual solutions keeping energy and momentum densities and the Gauss and Codazzi initial data fixed to first order at the event. Their six total spatial stress derivatives span all pressures and shears. In symbols, writing $C(\xi,H)$ for the double-normal curvature change, the pairs satisfy

```math
 \delta R\in E_\xi=\{C(\xi,H):H=H^T\},\qquad
 (\delta T)\xi=0,\qquad
 \mathrm{span}\{\delta T\}=\{Y=Y^T:Y\xi=0\}.
```

Use the point conditions of [Constraints](../Draft-R592/Constraints.md) to obtain these identities. The space $E_\xi$ has dimension six. These are six independent **variations**. Their curvature response is unknown. The controls must remain possible for nearby trials. Neither a differentiable function of curvature for stress nor a maximum number of free matter variables is required.
3. For constancy along spacetime, also require covariant conservation of total stress and one further tangential derivative of the initial conditions in two nonparallel chosen orientations. In matched Gaussian coordinates the intrinsic metric is then fixed through spatial order three, extrinsic curvature through order two, and energy and momentum through order one, all to first variation at the centre. Variations are smooth on spacetime neighbourhoods. The pointwise conclusion precedes this condition.

4. To exclude complete gravitational decoupling even at singular states, assume that two designated independent pressure directions for the same normal can be followed for short intervals as flows, with both still available after either change. This holds for smooth pressure vector fields on a finite-dimensional state manifold, or for an adjustable pressure chart whose two coordinate motions themselves satisfy the designated control conditions at each step. Alternatively require a single nonzero curvature response to a designated pressure variation somewhere on each tested spacetime component. The inverse-coupling form below allows zero without these supplements.

**Result.** Under 1–4, if there is no hidden pair, then every tested solution on its connected tested spacetime region obeys

```math
 \boxed{\,T=kG+\lambda g^{-1},\qquad k\ne0,\quad dk=d\lambda=0.\,}
```

Equivalently, if the conclusion fails under the hypotheses, there is a hidden pair. At most 22 real scan coordinates suffice to exhibit the pair where it exists, with two left free after matching curvature. This is a dimension bound within an available local scan, not a number of samples, search complexity or a practical protocol. The constants need not agree across unrelated solutions.

The logical alternatives need not be exclusive across a collection of theories. A hidden pair witnesses missing information. Its existence would not determine the alternate dynamics.

## 2. Local relations emerge from the records

Work in **any** nonempty open neighbourhood of states. Among the scans in it, choose one attaining the largest differential rank $r$ of the joint record $(R,S)$. This is possible because the ranks are integers from zero to 29. Shrink the parameter patch to keep this rank. Within that patch take the largest rank $s$ of $R$ and shrink once more. The constant rank theorem now gives a local embedded image $N$ of dimension $r$ in record space with projection rank $s$. No assertion about the whole image of all experiments, or about its singularities, is needed.

A crucial detail is persistence under further operations. At any interior parameter, append one or more permitted moves to this scan. Locally the enlarged scan retains rank at least $r$ from the old parameters at zero move. By maximality it has rank exactly $r$ near that point. Its local embedded image contains the old image patch of the same dimension, which is relatively open by the inverse function theorem. After shrinking, the enlarged experiment therefore remains in $N$. This works at each interior point. In particular the pressure tangents, the frame curves and the nearby event comparisons are genuine variations in the local relation. Taking the rank from one arbitrarily chosen family without the maximality step would be invalid.

The fibres of $N\to R$ have dimension $r-s$. On such a fibre, the remaining coordinates $S$ are immersive. If $r-s\ge2$, choose $s$ independent output coordinates of curvature and two of $S$ giving rank $s+2$. Retain $s+2\le22$ original parameters with a nonsingular minor, holding the others fixed. Using these outputs as coordinates and keeping the $s$ curvature readings fixed keeps **all** of $R$ fixed by local constant rank. The two remaining outputs range over an open rectangle. This is the required hidden pair. Failure of a search over a finite list to find a pair cannot exclude one.

Henceforth suppose there is no pair. Enlarge $N$ by restoring an arbitrary metric trace,

```math
 M=\{(R,S+qg^{-1}):(R,S)\in N,\ q\in\mathbb R\}.
```

This is a mathematical envelope for the actual stress. We have not introduced a physical preparation. It contains the full local trials, and is locally invariant under small frame changes by the preceding argument. The stress directions $V$ tangent to $M$ at constant curvature include $g^{-1}$ and have dimension $d=1+r-s\le2$. If $d=2$ write $V=\mathrm{span}(g^{-1},A)$.

## 3. Resolution follows even if some orientations fail

Call a direction resolving if $Y\mapsto Y\xi$ is injective on $V$. For $d=1$ all directions resolve. For $d=2$ the minor vector $(g^{-1}\xi)\wedge(A\xi)$ is not identically zero. Otherwise the linear endomorphism $gA$ sends every argument into its own line and is scalar, a contradiction. Take any nonzero scalar component $m(\xi)$ of that quadratic, or put $m=1$ if $d=1$.

At each resolving member of the chosen menu, the six pressure changes must have independent curvature changes. Indeed a vanishing linear combination on curvature has its stress in $V$ and transverse, hence zero. Thus they cover $E_\xi$ there. To see that these subspaces span all curvature components, let $\ell$ be a functional killing them. The polynomial

```math
 \xi_0^{3-\deg m}\,m(\xi)\,\ell(C(\xi,H))
```

has degree five, is linear in $H$, and vanishes on every menu direction. At the unresolved ones the minor itself vanishes. The expression kills $\xi\odot v$ in the metric slot. Thus [the 38-orientation certificate](../Draft-R592/ThirtyEight.md) forces the polynomial identity. Cancel the nonzero factors. The simple bivector squares $C(\xi,vv^T)$ span all algebraic curvatures by sectional polarization. Hence $\ell=0$ and **$s=20$**. In particular $M$ has codimension nine or eight. The count of relations used in R592 has been recovered here from the bound on hidden records.

Choose a linear tangent section $J$ over curvature and a basis $A_i$ of $V$. The wedge of all $A_i\xi$ with $J(C(\xi,H))\xi$ vanishes at every resolving normal because transverse lifts exist there. It vanishes automatically at every other tested normal. Multiply by $\xi_0^{2-d}$ and apply the very same quintic test to each component. This gives the wedge identity for all normals, hence existence and uniqueness of a transverse lift for generic normals.

## 4. Why the law is Einstein on the patch

Use the simultaneous lift proof of [Relation, section 3](../Draft-R592/Relation.md). Its image-span condition holds because $g^{-1}\in V$. We get a unique linear tangent section
$$
 L(X)^{ab}=U(X)^{acbd}W_{cd}
$$
transverse on all symbols, with $U$ the double dual and $W$ symmetric. See the [analytic kernel proof](../Draft-R592/One.md). At each resolving orientation the actual pressure variations agree with this lift by uniqueness. Unlike the repeated experiment in R592, here $L$ exists on the entire local image patch just proved. This includes its trace translates. It is smooth by solving an invertible subsystem of its tangency equations.

For clarity, the [mixed derivative argument](../Draft-R592/Relation.md) now runs entirely inside $M$. The vector fields $(X,L(X))$ are tangent. Bracket two of them for constant curvature directions $X,Y$. The vertical difference $(\partial_X L)(Y)-(\partial_Y L)(X)$ belongs to $V$, where $\partial_X$ follows the lifted vector. For generic complementary simple squares, the two terms live on complementary two-planes. A generic such splitting has no nonzero block diagonal element of $V$, since two cross entries can detect the at most two vertical directions. Indeed put a resolving covector in the first dual plane and choose two covectors in the second pairing with the independent vertical images to full rank. This is an open nonzero minor test. Thus both blocks vanish. By continuity and spanning, $\partial_X L=0$ for all $X$.

Small Lorentz frame changes preserve the local relation and therefore act equivariantly on $L$. Their tangents split into a lifted part and a vertical part. As only the latter can change $L$, the Lorentz orbit of $W$ has dimension at most two. A symmetric tensor with so small an orbit must be a metric multiple by [Relation, section 5](../Draft-R592/Relation.md). Thus $L=kG$ as a linear map. Subtracting the lifted curvature change from any frame change gives the orbit tangent of $T-kG(R)$, again of dimension at most two. This gives $T=kG(R)+\lambda g^{-1}$. The six pressure changes in a resolving direction exclude zero $k$.

## 5. Constants, including on singular records

Because $R$ ranges over an open set in the patch, a dense open part has $G\xi$ and $g^{-1}\xi$ independent at every one of the finitely many chosen orientations. Indeed the Einstein contraction maps algebraic curvature onto symmetric tensors, and each dependence is a proper polynomial condition. On that part vary a pressure control. Both $\delta T$ and $\delta G$ are transverse. Therefore

```math
 (\delta k)G\xi+(\delta\lambda)g^{-1}\xi=0
 \quad\Longrightarrow\quad
 \delta k=\delta\lambda=0,\qquad \delta T=k\,\delta G .
```

This applies even to a menu member originally unresolved by the tangent test.

For the spacetime assertion use the two enhanced controls. Append an event displacement to the pressure experiment. These records remain in the patch by section 2. In matched Gaussian coordinates take $\delta$ at zero control, holding the background scalar fields $k,\lambda$ fixed in
$$
 D_s=T_s-kG_s-\lambda g_s^{-1}.
$$
Then $D_0=0$ and $\delta D=(\delta k)G+(\delta\lambda)g^{-1}$. At the centre $\delta D=0$. Its three tangential derivatives annihilate the normal by the additional initial conditions. Each is a linear combination of $G,g^{-1}$ because the coefficient variations vanish at the centre. Independence makes those three derivatives zero. The normal derivative also belongs to this span. Differentiate $`\mathrm{div}_{g_s}D_s=-G_s\,dk-g_s^{-1}d\lambda`$ at the centre, where $\delta g=0$. Hence

```math
 \delta G\,dk\in\mathrm{span}\{G\xi,g^{-1}\xi\}.
```

If $dk$ has any nonzero tangential component, the six pressure changes make the left side span three dimensions. The right side has only two. Thus $dk$ lies along $\xi$ and a second orientation gives $dk=0$. Background conservation gives $d\lambda=0$. The column argument is checked in [Patch.lean](../Draft-R592/Patch.lean).

It remains important to cover points where neither record rank nor a fitted ratio is regular. Locally choose one smooth pressure variation and a linear component $b$ with $b(\delta T)\ne0$. Define everywhere in this neighbourhood

```math
 \gamma=\frac{b(\delta G)}{b(\delta T)},\qquad
 \Lambda=\tfrac14\mathrm{tr}_g(\gamma T-G).
```

These use first responses of the experiment. There is no division by a small curvature contrast. On the regular patches just constructed they equal $1/k,\lambda/k$ at generic points. For derivatives this equality also holds along small appended scans there because their images stay in the same local relation, and their own pressure variations can be appended again.

Every open neighbourhood contains such points. Therefore continuity gives throughout the region

```math
 G+\Lambda g^{-1}=\gamma T,\qquad
 \delta G=\gamma\,\delta T
```

for every designated pressure variation, plus vanishing spacetime derivatives of both coefficients under condition 3. The local definitions agree on overlaps by density. If $\gamma=0$ at any state, then $\delta G=0$ on its pressure variations. For timelike $\xi$, the Einstein map on $E_\xi$ is invertible onto the transverse stresses by trace adjustment on the spatial three-plane. Thus those six variations have $\delta R=0$. This last observation alone is only a singular differential test. To exclude zero rigorously, use the known metric form on the dense set and continuity of the **control** derivatives of $\gamma$. They vanish there by the first equation of this section, hence everywhere. By condition 4, zero would persist along two successive flows with constant $R$ and independent changes of $S$, a hidden pair. Indeed the differential of the resulting two-parameter scan has rank two in $S$ at zero, since trace removal is injective on transverse matrices for a common normal. Choose both flows for the same normal. Under the alternative witness of condition 4, constancy along spacetime already excludes zero. This proves the asserted result with $k=1/\gamma$ and $\lambda=\Lambda/\gamma$.

## 6. What a bounded reader would have to store

For a particular comparison, give the decoder the common geometry record for free, with all twenty components matched in a common operational frame. A hidden pair means some two independent trace-free stress coordinates fill an open rectangle. One may instead use two of the nine null evaluations $T(\ell,\ell)$ in [Front](../Draft-R592/Front.md). Those nine separate every trace-free matrix, so some two rows have independent derivatives on the hidden pair. The null evaluations require independently calibrated stress information.

Take a closed rectangle inside the open one, with sides $a,b>0$. At absolute error at most $\epsilon$ in each coordinate, points spaced $3\epsilon$ in each axis cannot share the same decoder word. Thus any exact worst-case scheme needs at least
$$
 (1+\lfloor a/(3\epsilon)\rfloor)(1+\lfloor b/(3\epsilon)\rfloor)
$$
extra words, or $2\log_2(1/\epsilon)-O(1)$ extra bits, **beyond the common curvature input**. A smooth compact segment of one hidden parameter with bounded derivative has a linear upper bound in $1/\epsilon$ by uniform spacing. More generally an upper bound $o(\epsilon^{-2})$ on the number of words needed on every compact fixed-curvature scan rules out a hidden pair. Finitely many alternative branches or a finite union of smooth curves do not suffice to make one.

The count is conditional on what the reader is told. A model that also supplies the matter type, extrinsic initial data, a calibration field, history or other state has given it additional information. The twenty numbers refer to curvature at one event. They do not include its derivatives. A hidden pair could also come from an unaligned frame in a symmetric spacetime. One must control the frame or measure the reference system supplying it. The formal test counts frame changes among the scans. Finite resolution of curvature can confound nearby but distinct values. If the two null readings have errors at most $\eta$, and an independently justified bound limits the change attributable to geometry mismatch to $L\delta$ per step, use spacings greater than $2\eta+L\delta$ for a contrast. Such an error budget alone cannot prove equality of curvature or the existence of an open surface. The [finite precision calculation](Limits.md) supplies a different metric test conditional on its own rank and calibration.

## 7. Controls that can fail and how to challenge the result

* **A single hidden parameter.** The family $T=kG+\lambda g^{-1}$ with $k$ allowed to vary between experiments but constant on each connected spacetime gives at most one trace-free parameter at fixed curvature, even if the trace offset is free. The theorem does not assign a common value to $k$ across different universes. It is constant along the continuous pressure flows used in the proof.
* **A genuine hidden alternative.** Take the visible four-field Einstein example of [R592](../Draft-R592/Constraints.md) and add two test dust components whose stress is counted but is excluded from the gravitational source. On a local patch choose smooth future unit initial velocities in two distinct directions, continue by geodesics before crossing, and transport each density by the continuity equation. Each added stress $\rho u u$ is separately conserved. The two positive density amplitudes can vary independently at exactly the same metric. In a rest frame take $u=(1,0,0,0)$ and $v=(5,3,0,0)/4$. The evaluations on $(1,\pm1,0,0)$ separate the two amplitudes. The metric need not have any frame degeneracy. The visible sector supplies the pressure changes while the dust data are fixed on each initial slice. This is a consistent triangular system of local equations with a deliberate failure of universal gravitational sourcing. It is not a proposed physical sector. A physical mechanism for reading the dust without modifying the model is a separate question.
* **No repeatability.** If the control family is only specified around one specially prepared state, then appending another scan may leave the available set. The maximal-rank proof no longer works.
* **No tangential information.** The [analytic countermodel](../Draft-R592/Pressure.md) has only one free trace-free parameter at fixed $R$, and can still vary its coupling through spacetime if the last derivative test is omitted.
* **A finite set is insufficient.** A finite classical machine by itself has no open parameter family, however many settings it has. The [seven settings](Elastic.md) generate a simplex of mean pressures. Coupling to a realized stress rather than the mean is a substantive issue. Finite record capacity at one resolution cannot exclude a hidden pair in a smooth underlying theory.

The result turns the search for an alternate equation into a search for a physical freedom the geometry fails to register, or a specific failure of the experiment. It does not assume boundedness predicts which outcome occurs.
