# What the lowest excitation tells a clock

**Daniel John Murray · The Bounded Observer · R208 · 26 December 2026 · Research draft**

[Guide](README.md) · [Energy cone](Cone.md) · [Propagation](Signal.md) · [Algebra](Threshold.lean) · [Examples](threshold.py) · [Output](threshold.txt)

The cone tells us which way time can run. Its boundary alone leaves a freedom to enlarge or shrink every interval. If there is a positive gap above the vacuum, its lower edge supplies a common clock scale. We need not start with a particle of known mass.

## 1 · Result and assumptions

Retain [Signal](Signal.md), including actual comparisons on a common net of bounded rooms. Suppose the translation-invariant vectors are precisely the multiples of the vacuum. Work on a nontrivial space in which the span of bounded local operators acting on the vacuum is dense. Finite sums and products belong to some larger bounded room. Restriction to the generated space is sufficient if all earlier assumptions hold there.

Let $\Sigma$ be the closed joint spectral support of translations. It lies in the future dual cone $`P^*`$. Use coordinates of the recovered Lorentz form $Q$, with $p(v)=Et-k\cdot x$ and mass $\rho(p)=\sqrt{E^2-|k|^2}$ for $p=(E,k)$ in $`P^*`$. The normalization of $Q$ is arbitrary. Spatial inner products enter only after the cone has been derived.

Exactly one of these support patterns occurs.

* **Gapless.** The support is the whole future dual cone.
* **Gapped.** For some $m>0$ the support is the vacuum point, a collection of complete mass shells with masses from $m$ up to but excluding $2m$, including $m$, and **every** future point of mass at least $2m$. The set of masses is closed after including the upper continuum.

Here a shell describes points of spectral support. The spectral projection onto a single such surface can be zero. In particular no isolated particle, particle count, cross-section or scattering completeness is inferred.

For a future interior displacement $v$ define its first nonvacuum energy by

```math
 D(v)=\inf\{p(v):p\in\Sigma,\ p\ne0\}.
```

In the gapped case $D(v)^2=m^2Q(v)$. In the gapless case $D(v)=0$ everywhere in the interior. Spectral additivity is familiar in local quantum theory. See [Nachtergaele on consequences of locality](https://www2.yukawa.kyoto-u.ac.jp/ws/2013/mathstat/Presentation/Nachtergaele.pdf#page=28). Here is the argument using only the large-separation commutation statement obtained from the comparisons.

## 2 · Why joint spectral points add

Write $\omega(C)=\langle\Omega,C\Omega\rangle$, and let $\mu_C$ be the finite positive spectral measure of $C\Omega$. It has transform $`\omega(C^*\alpha_x(C))`$. For fixed bounded local $A,B$ consider $A\alpha_y(B)\Omega$. Its spectral transform at $x$ is

```math
 \omega\!\left(\alpha_y(B^*) A^*\alpha_x(A)\alpha_y(\alpha_x(B))\right).
```

Average over $y=Rz$ with $z$ uniform in a fixed small open ball whose compact closure consists of nonzero spacelike vectors. For each fixed $x$ and all sufficiently large $R$ this expression becomes

```math
 \omega\!\left(C_x\alpha_y(F_x)\right),\qquad
 C_x=A^*\alpha_x(A),\quad F_x=B^*\alpha_x(B).
```

Indeed $`\alpha_y(B^*)`$ then commutes with $C_x$ by [Signal §3](Signal.md). Failure of uniformity on this ball would give a subsequence with a limiting spacelike signal direction. The required size can depend on $x$.

The average of $T(Rz)$ converges strongly to the vacuum projection. In the joint spectral representation the averaging multiplier equals one at zero, is bounded by one everywhere, and tends to zero at every nonzero covector by the Riemann–Lebesgue lemma on the full-dimensional ball. Use dominated convergence and uniqueness of the invariant vector. Thus the averaged transform converges to $\omega(C_x)\omega(F_x)$, the transform of $`\mu_A*\mu_B`$. No factorization at finite separation has been assumed.

Each averaged measure is supported on $\Sigma$. To pass this property to the limit integrate a smooth compactly supported test function off $\Sigma$. Fourier inversion expresses the integral using its integrable transform against the averaged transforms, uniformly bounded by $`\|A\|^2\|B\|^2`$. Dominated convergence gives zero for the convolution too. Thus $`\mathrm{supp}(\mu_A*\mu_B)\subseteq\Sigma`$.

For any $p,q\in\Sigma$ each neighborhood of $p$ and of $q$ has nonzero spectral projection. Density supplies local vacuum vectors giving these neighborhoods positive weights. Their convolution gives the sum neighborhood positive weight. Shrink the neighborhoods and use closedness. We have proved

$$
 \Sigma+\Sigma\subseteq\Sigma.
$$

This is a statement about the support of possible readings. It provides no method to inject a prescribed energy with a specified probability.

## 3 · What additivity forces

The support is invariant under the dual action of each comparison. By [Signal §2](Signal.md) actual determinant-one words are dense in the proper connected Lorentz group. Closedness of the support gives invariance under that entire group, without requiring convergence of their implementing unitaries.

Every positive mass that occurs thus comes with its whole future hyperboloid. One nonzero null point similarly supplies all nonzero future null vectors, since a boost along a null direction can rescale it arbitrarily. The sum of opposite null vectors of equal energy gives any positive rest energy. Transforming away from rest gives the full cone.

Otherwise take the infimum $m$ of positive masses. It is an infimum over a nonempty set by nontriviality and uniqueness of the invariant vector. If $m=0$, fix any nonzero spatial momentum and take shell energies there for masses tending to zero. Their limit is a nonzero null point, returning to the preceding case. If $m>0$, take the limit of the rest points to obtain the entire mass-$`m`$ shell. For any $M\ge2m$ the two points

```math
 \left(M/2,\ \pm\sqrt{M^2/4-m^2}\,n\right)
```

with $|n|=1$ lie on that shell. Adding them produces $(M,0)$. Lorentz invariance finishes the proof. This is a forced **inclusion** of all masses above the threshold in the support. The support may already be continuous below it.

## 4 · Reading the metric from an edge

For $v=(t,x)$ in the interior, take a rest frame for $v$. There $p(v)=\sqrt{Q(v)}E'$ and the minimum nonvacuum energy in the gapped case is $m$. Equivalently choose the spatial axis parallel to $x$, with any axis if $x=0$. Set $a=t+|x|$, $b=t-|x|$, $u=E+k_\parallel$, $w=E-k_\parallel$. Then $u w\ge m^2$ and

$$
 p(v)^2-m^2Q(v)=\tfrac14(aw-bu)^2+ab(uw-m^2).
$$

Both terms vanish at the momentum with zero transverse component and $(u,w)=m(a,b)/\sqrt{ab}$. [Lean](Threshold.lean) verifies the two-coordinate inequality, equality conditions, minimizing choice, polarization and opposite pair. The reduction to these coordinates, the orbit and spectral arguments are on paper.

Define $F(v)=D(v)^2$. In the gapped branch the common bilinear form in clock units is

$$
 G(v,w)=\tfrac12\left(F(v+w)-F(v)-F(w)\right).
$$

Choose any $d$ independent future interior directions. Their individual edges and the edges at their pairwise sums give all entries of $G$ using $d(d+1)/2$ directions. Ten suffice in four dimensions. This assumes the quadratic conclusion to infer the rest. The edges themselves are limits over the full accessible spectrum. Ten individual clicks cannot measure them. The one-dimensional energy edge is visible in the full spectral family because every neighborhood of a nonzero joint spectral point has positive weight on some local vacuum vector. Subtract the vacuum component before taking the infimum.

Every actual frame comparison preserving that spectrum obeys $D(gv)=D(v)$. Therefore **no comparison can have a residual dilation**. Only the common choice of units remains. In the gapless branch the same test gives zero. A gapless theory may carry other scales.

## 5 · A way to challenge the result

Given any three future interior directions $u,v,w$, a further comparison need not use a fitted mass, boost or speed. Form the seven readings

$$
 R=F(u+v+w)-F(u+v)-F(v+w)-F(w+u)+F(u)+F(v)+F(w).
$$

The quadratic law gives $R=0$. If each estimated edge $\widehat D_j$ has a certified absolute error at most $\epsilon_j$, a necessary condition is

$$
 |\widehat R|\le \sum_{j=1}^7 \epsilon_j(2|\widehat D_j|+\epsilon_j).
$$

This follows by taking the difference of squares term by term. A violation rejects the joint premises. The converse fails. Even a single linear clock has a squared reading that passes this identity, yet the resulting matrix has rank one. Test signature and rank separately. A detector blind to a lighter sector can misidentify the edge altogether. The examples in [the calculation](threshold.py) include these controls. No laboratory measurements of the seven edges are reported here.

## 6 · Where selection still fails

An observer who can excite only a prescribed collection of states may miss the bottom of the spectrum. The ideal inference uses density of local vacuum vectors and the recovered correlations of their translates. It also requires exact comparisons, including translations in named directions. A finite energy scan cannot certify the absence of a weaker lower line without additional sensitivity information.

Even perfect edge data fail to choose a second mass. Take independent massive real scalar fields of masses 1 and $3/2$, or 1 and $7/4$ as in R204. The first edge and metric coincide, while the supports below two differ. Adding a free field of mass three changes the available one-particle states without changing even the total support above two. This uses additivity of free Fock momenta. To distinguish those examples one must measure spectral weight and multiplicity or correlations beyond support. No counting rule for the species has been obtained.
