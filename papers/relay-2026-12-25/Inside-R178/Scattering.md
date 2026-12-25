# A classically quiet sector in a quantum scattering experiment

**R178 · Bounded Observer research programme · Flat spacetime quantum calculation**  
[Guide](README.md) · [Checks](scattering.py) · [Recorded output](scattering.txt)

In R177 every classical experiment restricted to the visible clock and metric can agree while an entire sector remains constant. In a quantum experiment two incoming visible particles can disappear into a pair of hidden quanta. The same probability appears in the elastic amplitude of the visible particles.

**Every energy and angle at the leading four-point cut gives just one spectral number.** A stronger ideal experiment uses interference between different arrangements of incoming visible momenta. In the specified model it gives a sequence determining every nonzero coupling, including multiplicity. No instrument distinguishing one hidden species from another is required.

These are predictions of a restricted quantum model. They supply no empirical evidence for extra particles.

## 1. Inputs

Decouple gravity, hold spacetime Minkowskian and expand about **constant** $T,U_i$ in four dimensions. The background clock rate is zero. The constant vacuum term drops out. Use real, canonically normalized massless asymptotic fields and a perturbatively unitary scattering description. In an eigenbasis of the positive semidefinite matrix $B$ the only tree interaction used initially is

```math
 {\cal L}_{\rm int}=\tfrac12\sum_i b_i(\partial T\cdot\partial U_i)^2,
 \qquad b_i\ge0,\qquad S_m=\mathrm{tr}(B^{2m})=\sum_i b_i^{2m}.
```

The index set is finite. Use $(+,-,-,-)$ for momentum products, so $s$ is positive in a timelike channel. The squared interaction is unchanged by this convention. The couplings have mass dimension $-4$. Use total energies well below the cutoff with $|b_i|s^2\ll1$ and small collective loop corrections.

Leading order means inserting a formal multiplier $\lambda$ in front of the interaction and retaining the specified perturbative coefficient. Physical extraction assumes a way of isolating this order and a specified matching of the effective action. Independent operators at the same energy order can change the inverse problem.

## 2. Two incoming particles

Use one-particle normalization $2E(2\pi)^3\delta^3$ and strip $i(2\pi)^4\delta^4$ from transition matrix elements. For incoming momenta $p_1,p_2$ and outgoing $k,l$ of species $i$, the tree amplitude is

```math
 {\cal M}_i=b_i[(p_1\cdot k)(p_2\cdot l)+(p_1\cdot l)(p_2\cdot k)]
 =\frac{b_i}{4}(t^2+u^2)=\frac{b_i s^2}{8}(1+z^2),
```

with $z$ the center-of-mass scattering cosine. Differentiation gives the two pairings, with the half canceled by exchange of the contracted pairs.

Integrating the momentum delta function and then $\delta(\sqrt{s}-2|\mathbf k|)$ gives $d\Phi_2=d\Omega/(32\pi^2)$ before identical-particle division. The flux is $2s$. The angular average of $(1+z^2)^2$ is $28/15$. Thus

```math
 \boxed{\sigma_{TT\to\text{hidden pair}}
 =\frac{1}{2s}\,\frac{1}{2!}\int d\Phi_2\sum_i|{\cal M}_i|^2
 =\frac{7s^3}{7680\pi}S_1 .}                                    \tag{1}
```

The rate vanishes rapidly at low energy despite the zero mass threshold.

Expanding $S^\dagger S=1$ for $S=1+i{\cal T}$ and inserting intermediate states gives the two-particle contribution to $`2\,\mathrm{Im}\,{\cal M}_{TT\to TT}`$ as the integral of the two trees with the same $1/2!$. For the loop discontinuity see [Cutkosky's theorem](https://doi.org/10.1063/1.1703676). For channel separation and polynomial ambiguities see [Bern, Dixon, Dunbar and Kosower, §§5–6](https://arxiv.org/pdf/hep-ph/9403226#page=17).

For elastic scattering let $a,d$ be the unit axes of the two visible pairs and $z=a\cdot d$. Average over the intermediate direction $n$. Rotational symmetry and contraction of indices give
$$
 \left\langle(1+(a\cdot n)^2)(1+(d\cdot n)^2)\right\rangle
 =1+\tfrac23+\tfrac{1+2z^2}{15}.
$$
Consequently

```math
 \mathrm{Im}\,{\cal M}_{TT\to TT}(s,z)\big|_{U U}
 =\frac{S_1s^4}{15360\pi}(13+z^2),\qquad
 \mathrm{Im}\,{\cal M}(s,1)\big|_{U U}=s\,\sigma_{TT\to U U}.         \tag{2}
```

A corresponding nonlocal term, with $s+t+u=0$, is
$$
 -\frac{S_1}{15360\pi^2}[13s^4+s^2(t-u)^2]\log\frac{-s-i0}{\mu^2}
$$
plus crossed terms from cyclic permutations. The nonlocal diagrams at this order are two-vertex bubbles. Only the displayed logarithm has an imaginary part for $s>0$, $t,u<0$. The crossed term at $t=0$ has a continuous zero limit because of its powers of $t$.

A real local counterterm can change the polynomial part. Changing $\mu$ also changes a polynomial. Neither changes the discontinuity. Other light channels can have their own cuts. An observed imaginary part alone would not identify this interaction uniquely.

One eigenvalue $5$ and two eigenvalues $3,4$ in common units give $S_1=25$. Their whole leading angular and energy dependence in (1) and (2) agrees.

## 3. A route to higher moments using visible probes

Let $I,J$ be orthogonal visible wave packets with $2m$ incoming particles each, hidden vacuum and overlapping total four-momentum distributions. Let $\Pi_0$ project onto no outgoing visible particles, tensored with the identity on the hidden space. Write
$$
 D(I,J)=\langle I|S^\dagger\Pi_0 S|J\rangle .
$$
The difference of the no-visible probabilities for $(I+J)/\sqrt2$ and $(I-J)/\sqrt2$ is $`2\mathrm{Re}\,D`$. Relative phases $\pm i$ recover the other quadrature up to sign. This is polarization. A related use of incident superpositions in scattering appears in [Devolder, Tscherbul and Brumer](https://arxiv.org/abs/2202.02198). The separation and inverse argument here follow below.

At least $m$ vertices are required to absorb $2m$ visible particles. At exactly $m$ every visible leg is incoming. Every vertex has two remaining hidden legs. The hidden graph is a collection of chains with two outgoing endpoints each, including a single vertex as a chain. A closed component with incoming positive energy and no outgoing legs violates conservation. Hence these leading amplitudes are trees or disconnected products of trees.

In a single chain all labels agree. With $P$ the total momentum and $k+l=P$, the amplitude is $b_i^m A_m(I;k,l)$ where $A_m$ sums the paths at unit coefficient. For fixed endpoints order the incoming particles in successive unordered pairs from $k$ to $l$. Use the vertex of §2 and a massless propagator for each internal link. Every path has the same overall phase convention.

A single-chain probability gives $S_m$. Yet disjoint collisions can consume all visible particles at exactly the same order. A single no-visible probability generally includes them. The following construction removes their interference between two preparations.

### Separating outcomes kinematically

Work first with sharp central momenta in the rest frame of a common $P=(E,\mathbf0)$. For $m\ge2$ choose $I$ with distinct directions. For every nonempty proper even subset of its momenta let $K$ be the sum. Choose $I$ generic so that all $\mathbf K$ are nonzero and a unit axis $e$ parallel to none of them. These are finitely many open conditions, attainable by generic variation. Put

```math
 \delta_*=\min_K(K^0-|\mathbf K|)/2>0,\qquad
 h_*=\min_K|\mathbf K_\perp|>0 ,
```

where $\perp$ is transverse to $e$. In a multiple-chain outcome of $I$, every particle has energy at least $`\delta_*`$, since the minimum energy of either null daughter of $K$ is $(K^0-|\mathbf K|)/2$.

Choose $J$ close to two hard incoming particles along $\pm e$, with all $2m-2$ other particles soft, positive and of total energy $\eta$. Give the soft particles zero total spatial momentum and the hard ones equal energies $(E-\eta)/2$. Choose distinct directions and

```math
 \eta<\delta_*,\qquad 4\sqrt{E\eta}<h_* .
```

* A chain of $J$ containing only soft input cannot match the energies from a multiple-chain collision of $I$.
* Hence any common multiple-chain outcome must have exactly two chains on the $J$ side with one hard particle in each. For the chain with axis $e$, the sum of the outgoing $q^0-\mathbf q\cdot e$ is at most $2\eta$. Every term is nonnegative. Each daughter therefore has $|\mathbf q_\perp|^2\le2E(q^0-\mathbf q\cdot e)\le4E\eta$. The other chain satisfies the same bound with $-e$.
* Any two of these daughters have transverse sum at most $4\sqrt{E\eta}$. No pair could be daughters of a proper even subset of $I$, by definition of $`h_*`$.

Therefore **only a single hidden pair can contribute to the leading interference**. The strict margins for the finitely many partitions persist in small neighborhoods of the configurations, allowing normalizable packets with common total-momentum support. For $m=1$ the single pair is automatic.

With four incoming particles take $E=4$. Let $I$ have spatial vectors $(\pm1,\pm2,\pm2)/3$ with an even number of minus signs and energy one each. With $e=(3,4,0)/5$ the bounds are $`\delta_*=1/3`$, $`h_*=8/15`$. For $J$ take two hard particles of energy $2-\eta/2$ and soft ones of energy $\eta/2$ along the third axis and its negative. The separation bounds hold for $\eta=1/400$.

### Why the surviving coefficient can be nonzero

For fixed equal total momentum, stripping the common conservation delta function, the selected term is

```math
 D(I,J)\big|_{\lambda^{2m}}=S_m\,{\cal K}_m(I,J),\qquad
 {\cal K}_m(I,J)=\frac{1}{2!}\int d\Phi_2\,
           A_m(I;k,l)^* A_m(J;k,l).                              \tag{3}
```

For packets one smears the full matrix element with the normalized profiles and conservation delta. There is no squared plane-wave delta. This is a selected part of a unitarity sum. The full imaginary part of a multiparticle forward amplitude can include other cuts and spectator processes.

Three facts ensure the selection need not kill the desired coefficient.

1. Every internal propagator has momentum $K-k=l-(P-K)$, where $K,P-K$ are future timelike for distinct incoming directions. If the internal momentum were future causal, $l$ would be timelike. If past causal, $k$ would be timelike. It is strictly spacelike throughout the compact outgoing sphere. Thus the trees are real analytic up to a common phase. The integral in (3) is real analytic too, since the denominators are locally uniformly bounded away from zero.
2. The rational tree $A_m$ does not vanish identically. The base is §2. At a pole separating a terminal incoming pair and one hidden endpoint from the rest, precisely the paths containing that link have the pole. Their residue is the product of the four-point vertex and the shorter summed chain. This is the tree factorization used in [on-shell effective field theory methods](https://arxiv.org/abs/1509.03309). To realize a nonzero residue in crossed kinematics start with a nonzero shorter physical chain. Let one outgoing hidden particle scatter on a visible quantum by the same vertex. Cross the outgoing visible quantum into the incoming list with negative energy. Choose generic directions to avoid further poles. The residue is nonzero. Each incoming null momentum can be parametrized by a signed energy and rational sphere coordinates. For an outgoing null direction $n=(1,\widehat n)$ take $k=P^2 n/(2P\cdot n)$ and $l=P-k$. Vanishing on an open physical set in these parameters would imply the zero rational identity, contradicting the residue. Overall energy can be rescaled. In particular the diagonal kernel is positive somewhere.
3. The space of labelled positive null configurations of fixed timelike total $P$ and pairwise distinct directions is connected. Start with unconstrained positive energies and distinct points on the two-sphere, a connected space. Boost their sum to rest and rescale to $E$. This continuous operation preserves distinct rays and is onto the required rest-frame space. The constraints are regular there since distinct null directions have different normal lines. The product space for $I,J$ is consequently connected. The analytic single-pair kernel, defined even outside the separation region, cannot vanish throughout the nonempty open region of the lemma. Choose small packets about a point with nonzero kernel and arrange their phases to preserve it under smearing.

This proves existence at each finite $m$ in the specified perturbative model. It gives no useful lower bound on experimental rates. The strict inequalities can require very soft particles, and the derivative interaction suppresses soft insertions. Incoherent intensities do not implement the polarization step.

## 4. Counting the coupled modes

The two examples after (2) now give $S_2=625$ and $337$ respectively. Without knowing the dimension, the first two moments alone imply, for rank $r>0$,
$$
 \frac{S_1^2}{S_2}\le r,\qquad
 \frac{S_2}{S_1}\le b_{\max}^2\le\sqrt{S_2}.
$$
The first inequality is Cauchy–Schwarz with equality precisely at equal positive couplings. The lower bound on the maximum is a weighted average and the upper bound follows by keeping one term. In particular $S_1^2=S_2>0$ singles out rank one. The equality $S_1=0$ means every coupling vanishes.

**Exact finite stopping test.** Let $x_j$ be the distinct positive values of $b_i^2$ and $n_j$ their multiplicities. Then

```math
 H_d=(S_{a+b+1})_{0\le a,b\le d}
   =\sum_j n_j x_j\,v_d(x_j)v_d(x_j)^T,\qquad
 v_d(x)=(1,x,\ldots,x^d)^T .
```

Every weight is positive. A vector in the kernel is exactly a polynomial of degree at most $d$ vanishing on all the $x_j$. Thus the first singular $H_d$ occurs when $d$ is the number of distinct positive values. Its monic kernel polynomial is $\prod_j(x-x_j)$. Solve the Vandermonde equations from $S_1,\ldots,S_d$ for $n_j x_j$. Divide by $x_j$ and take the positive square roots of the nodes. This needs at most $2d+1$ exact moments, without a prior count. Nonintegral inferred multiplicities would contradict this finite-species model for exact data.

There are two exact losses. Orthogonal rotations of the hidden labels preserve every visible amplitude. Extra zero eigenvalues factor as free decoupled spectators and cannot be counted by any such experiment. Rank tests and polynomial roots are sensitive to noise, particularly near zero and near coincident roots. The stopping rule is a mathematical identifiability result.

## 5. Can local operators imitate the signal?

A polynomial addition to a visible elastic amplitude cannot imitate (2). An independent vertex with hidden legs can change a tree on the cut. For example a shift-symmetric $T^4 U_iU_j$ contact with one derivative per field scales as six powers of energy, exactly like two four-derivative vertices joined by a propagator. Excluding such independent matching coefficients is substantive in (3).

There is a useful stronger result for $S_2$. Allow arbitrary new **six-field** contacts at this derivative order while retaining the same four-field interaction, separate scalar shifts and the reflection symmetries $T\mapsto-T$, $U\mapsto-U$ for the hidden vector. In the $4T$ to two-hidden tree each contact contributes a polynomial of degree at most two in the outgoing unit direction $n$, because each hidden momentum occurs once. At this leading order the four-hidden outcome from two separate quartic collisions is removed by the lemma. A connected four-hidden tree with four incoming $T$ needs at least eight external legs and enters at higher soft order for normalized packets.

The exchange tree has higher angular harmonics. For an explicit proof take four unit energies with spatial directions $+x,+y,-x,-y$. Put $k=2(1,n)$, $l=2(1,-n)$. The path beginning with the $+x,+y$ pair has denominator
$$
 (p_{+x}+p_{+y}-k)^2=-6+4(n_x+n_y).
$$
At $n_x=n_y=3/4$ on the complexified unit sphere this denominator vanishes. The two vertex factors are each $1/2$ with unit coupling. The five other initial pairs have nonzero denominators. The rational function is even in $n_z$ and independent of it after imposing the unit constraint. A finite spherical polynomial agreeing on the real sphere could be averaged under $n_z\mapsto-n_z$ and reduced to a polynomial in $n_x,n_y$ on the open unit disk. The genuine pole precludes this identity. The complex point only tests a rational identity. It is not a physical singular angle.

**Eight rotations suffice to cancel these contacts.** Fix an axis $e$ and rotate $J$ about it through angles $j\pi/4$ with $0\le j<8$. Denote the corresponding rotation by $R_j$. Form

```math
 {\cal D}_4(I,J)=\sum_{j=0}^7(-1)^j D(I,R_j J).
```

For sharp equal totals the angular kernel is an inner product of the outgoing functions with one function rotated by $R_j$. Every term with at least one contact has harmonics in the rotation angle of order at most two. Indeed the degree-two polynomial can always be put on the rotated side by changing the outgoing integration variable. The alternating sum kills those harmonics. This argument also works for packets by rotating their internal momenta in the rest frame at each common total momentum, with common packet weights. At the leading soft order only the exchange-exchange term remains. Its coefficient is $S_2$ times the alternating sum of the unit-coupling kernels.

To prove this last factor is available, first evaluate the mathematical single-pair kernel for equal square shapes with rotation axis perpendicular to their plane. The shape has period $\pi/2$. Therefore the alternating sum is four times the difference between the angular autocorrelations at $0$ and $\pi/4$. For the real tree up to a common phase this is twice the squared norm of the difference between the tree and its $\pi/4$ rotation, with the measure in (3). It is strictly positive. For instance at the complex point $n_x=n_y=3/4$ the original tree has the pole found above, while after rotation the possible diagonal sums are $\pm3\sqrt2/4$, away from both pole values $\pm3/2$. Hence the functions cannot agree on the real sphere.

The equal square shapes only establish a nonzero analytic identity. The separation lemma gives a nonempty open region where **all eight** comparisons are separated simultaneously. Indeed the hard axis and soft energy are unchanged by those rotations and the strict margins persist. Analyticity and connectedness from §3 now give separated shapes with nonzero alternating factor. Small enough packets preserve it. Thus the ideal measurement can use finite comparisons with a known nonzero calibration. Its size can be very small. The higher $S_m$ reconstruction in §4 assumes the restricted interaction of §1.

In the four-input example the script computes angular means with the common phase-space normalization removed. The unrotated mean is about $-1.114$ while the eight-angle contrast is only about $3.0\times10^{-11}$ at both tested resolutions. The negative number is an interference term. The tiny difference between much larger terms illustrates a severe precision cost. These are floating-point illustrations, with no certified error bound. The existence proof is independent of their values.

## 6. Energy, gravity and interpretation

For fixed-shape normalized packets scaled uniformly in energy by $E$, the single-chain amplitude with $2m$ visible inputs scales as $E^{2m+2}$ before conservation and external packet weights. Each normalized incoming smearing supplies one net power of $E$, conservation gives $E^{-4}$ and two outgoing phase-space measures together give $E^4$ after squaring. The leading probability thus scales as $E^{8m}S_m$. Resolving successively higher moments is a rapidly more demanding experiment. For comparison a local contact with eight differentiated fields, four incoming and four outgoing, gives $E^{2(8+4-4)+8}=E^{24}$.

The massless threshold is zero. If the model is changed to give each eigenmode a commuting mass $M_i$, the two-particle contribution of a mode vanishes below $s=4M_i^2$. Above it put $\beta_i=\sqrt{1-4M_i^2/s}$. The angular factor in the tree is $1+\beta_i^2 z^2$ and phase space gains $\beta_i$. Its contribution to (1) becomes

```math
 \frac{b_i^2s^3}{2048\pi}\,\beta_i
 (1+2\beta_i^2/3+\beta_i^4/5).
```

Distinct accessible masses give distinct onsets, while modes sharing a mass are summed at this order. A threshold above the effective cutoff cannot be pursued with this calculation. Below a massive threshold the contribution is analytic near zero and can be absorbed order by order into local coefficients.

Restoring dynamical gravity changes both the vacuum problem and the channels. Even a zero eigenvalue need not be invisible to a gravitating probe. Massless graviton exchange also brings a forward pole, discussed by [Alberte and collaborators](https://arxiv.org/abs/2007.12667). The flat forward formula cannot be used by simply dropping that pole. A rolling background changes the hidden kinetic terms and kinematics. Neither that background nor a universe with the R177 vacuum stress was used as a flat scattering vacuum here.

The result distinguishes two different information limits. In the classical constant sector the couplings can be invisible for a whole visible history. In this quantum model their positive spectrum leaves an imprint under much stronger preparations. The assumptions include coherent asymptotic preparation, detection of all outgoing visible quanta and control of competing channels. They remain physical assumptions.

[Exact algebra and numerical illustration](scattering.py) · [Replay output](scattering.txt)
