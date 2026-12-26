# A clock scale in a world with no energy gap

**Daniel John Murray · The Bounded Observer · R209 · 26 December 2026 · Research draft**

[Guide](README.md)

A massless field can fill the entire allowed energy and momentum cone. Add another field with its own energy scale. The set of possible readings can stay exactly the same. What changes is **how many distinguishable responses a room can produce at a given energy resolution**.

Here are two ways to use that difference. The first compares whole rooms and can work with no particle labels, no internal symmetry and no spectral lines. The second finds an exact exponential rate under stronger hypotheses. Neither definition takes the value of a mass as input.

## 1 · What can be compared

Use the accessible vacuum representation and the region comparisons of R208. Translations fix the unique invariant unit vector $\Omega$ up to the choice of its phase, and $T(tv)=e^{itH_v}$. Their joint spectrum is in the dual future cone. The cone $P$ of positive generators has already been shown to have Lorentzian shape. Choose any corresponding quadratic form $Q$, positive inside the future cone, and write $\ell(v)=\sqrt{Q(v)}$ there. Its normalization is arbitrary.

A comparison $g$ is implemented by a unitary preserving $\Omega$, sending $T(x)$ to $T(gx)$ and the local algebra $\mathcal A(O)$ onto $\mathcal A(gO)$. Assume the determinant-one comparison words are dense in the connected Lorentz group of $Q$, as in R208. Other future-preserving comparisons can have the form $g=\lambda L$ with $\lambda>0$ and $L$ preserving $Q$. We ask when the records force $\lambda=1$.

For future interior $v$ let

```math
 D(v)=(-v+\mathrm{int}\,P)\cap(v-\mathrm{int}\,P).
```

Use the contractions in the smaller rooms $D(av)$ for all $`0<a<1`$. This leaves a margin for comparing rooms under convergent sequences of frame maps. Let $P_\Omega$ project onto the vacuum and define

```math
 K(v)=\overline{\{e^{-H_v}(I-P_\Omega)A\Omega:
  A\in\mathcal A(D(av)),\ \|A\|\le1,\ 0<a<1\}} .
```

This set fits in the unit ball. The exponential weights the spectral data. No imaginary-time operation is required of a laboratory. For instance the squared distance between the points from $A$ and $B$ is

```math
 \int_{(0,\infty)} e^{-2E}\,d\mu_{A-B,v}(E),
 \qquad \mu_{C,v}(S)=\|\mathbf1_S(H_v)C\Omega\|^2.
```

For interior $v$, zero energy is exactly the invariant subspace by the joint cone condition. These measures are determined by the real-time functions $\langle C\Omega,T(tv)C\Omega\rangle$. The local unit balls require reconstruction of the **algebras** and their operator norm in the accessible representation. A fixed short list of contacts need not cover them.

For $n\ge2$ define the largest attainable minimum separation and a single bounded profile by

```math
 d_n(K)=\sup_{x_1,\ldots,x_n\in K}\min_{i<j}\|x_i-x_j\|,
 \qquad
 F(v)=\sum_{n=2}^\infty 2^{-n}d_n(K(v)).
```

Thus $0\le F\le1$. Omitting $n>N$ costs at most $2^{1-N}$. If two sets have Hausdorff distance at most $\eta$ in a common Hilbert space, corresponding separations differ by at most $2\eta$, and the profiles differ by at most $\eta$. It suffices that the sets have such isometric embeddings. Both statements follow by approximating each finite configuration in both directions.

Compactness of the set implies $d_n\to0$, since a finite cover by small balls bounds the number of separated points. A sufficient physical condition is that the images of each local unit ball on vacuum under **bounded energy cutoffs** are relatively compact. An energy cutoff for interior $v$ bounds the joint momenta by the cone condition. The discarded tail above $E$ in $K(v)$ has norm at most $e^{-E}$. This is the [Haag–Swieca phase-space condition as formulated by Buchholz and Verch, Eq. 5.4](https://arxiv.org/pdf/hep-th/9501063#page=29). For the free massless scalar in three space dimensions see also [Dybalski, Theorem 3.7](https://arxiv.org/pdf/0803.1468#page=10). The profile itself is defined even if compactness fails.

## 2 · Scaling the entire room

**Claim.** $F(v)=f(\ell(v))$ for one function $f$. An actual comparison of scale $\lambda$ implies $f(\lambda r)=f(r)$ for every $r>0$.

Actual comparisons map the entire defining set isometrically by conjugation and functional calculus. For the density step, suppose $g_jv\to w$ along determinant-one words. A finite configuration before taking the closure uses one common $a<1$ by isotony. Fix $`a<b<1`$. Eventually $bw-a g_jv$ is future interior, hence $D(a g_jv)\subset D(bw)$. Moreover

```math
 \|e^{-H_{g_jv}}-e^{-H_w}\|\longrightarrow0 .
```

Indeed for any $0<\epsilon<1/2$ and late enough $j$, every joint spectral covector $p$ satisfies $|p(g_jv)-p(w)|\le\epsilon p(w)$ because $\epsilon w\pm(g_jv-w)\in P$. The exponential difference is bounded by $\epsilon p(w)e^{-(1-\epsilon)p(w)}$ uniformly in $p$. Replace the filter on the transformed configuration by the one at $w$. All point errors tend to zero. Taking suprema gives $d_n(K(v))\le d_n(K(w))$. For the reverse comparison approximate a Lorentz transformation carrying $w$ to $v$. This proves equality on each future hyperboloid. The implementing unitaries need never converge.

**A scale from a change of profile.** Suppose $f(r)$ has a limit $L_\infty$ as $r\to\infty$ and differs from it somewhere. A dilation with factor greater than one would force the value at every radius to equal that limit by iteration. The inverse deals with factors below one. This excludes even one exact discrete dilation.

There is also a direct prescription in displacement labels. Put

```math
 a_v=\sup_{s>0}|F(sv)-L_\infty|,\qquad
 b(v)=\sup\{s>0:|F(sv)-L_\infty|\ge a_v/2\}.
```

The supremum defining $b$ is strictly positive and finite. Changing variables from $s$ to $s\ell(v)$ gives

$$
 b(v)^{-2}=Q(v)/b(u)^2,\qquad \ell(u)=1.
$$

Polarization gives the metric in these units. The weights and fraction one half specify a reproducible rule for choosing a unit. A different rule can give a different constant. The exclusion of an exact dilation does not depend on using this fraction.

**Approximate comparisons.** Suppose $|f(\lambda r)-f(r)|\le\eta$ on the $N$ steps from $r_0$ to $\lambda^N r_0$, where $\lambda>1$. If $|f(r_0)-L_\infty|\ge a$ and $`|f(\lambda^N r_0)-L_\infty|\le b<a`$, then

$$
 N\eta\ge a-b.
$$

This follows by telescoping. If relative scale changes satisfy $\lambda\ge1+c$ and a tail estimate holds for all $r\ge R>r_0$, one may take $N=\lceil\log(R/r_0)/\log(1+c)\rceil$. A positive lower bound on the profile error also obstructs isometric matching of the filtered rooms to smaller Hausdorff error. These are conditional bounds. Finite point samples give lower bounds on packing radii, and do not by themselves give upper bounds.

## 3 · Why a hidden massive system changes the answer

Here is a sufficient class with a proof of the required profile change. Let a light theory be dilation covariant, with compact filtered local sets. Tensor it with an independent theory having a unique vacuum and a translation spectrum off the vacuum of invariant mass at least $m>0$. Take product vacua, summed generators and spatial tensor products of corresponding local von Neumann algebras. The second theory can have interactions internally. Require that some bounded local operation excites it. A massless free scalar in four spacetime dimensions illustrates the first factor. Its multiparticle support already fills the future dual cone by adding two null momenta. The second factor leaves that total support unchanged.

Use a unit future direction $u$ and let $r>0$. The light set $K_0(ru)$ embeds into $K(ru)$ by tensoring with the second vacuum. All its packing radii are independent of $r$ by dilation covariance. Projecting a full point onto that light subspace gives a point in $K_0(ru)$. Indeed taking a vacuum matrix element on the second factor sends any local contraction to a light local contraction. This follows on elementary tensors and extends by the normal vacuum slice map. The remainder is orthogonal and has norm at most $e^{-rm}$, since the energy there is at least $m$ in direction $u$. With $F_0$ the light profile,

$$
 0\le F(ru)-F_0\le e^{-rm}.
$$

The inequality is **strict on the left** whenever one of the smaller rooms contains a nontrivial second-factor excitation. In particular it is strict at some finite radius. Center such an operator by subtracting its expectation and renormalize to a contraction. It produces a point $z$ orthogonal to the entire light set, with $`\kappa=\|z\|>0`$ because the filter is injective.

For clarity let $a_n=d_n(K_0(ru))$ and put $a_1=+\infty$. Since $a_n\to0$, choose the first $n\ge2$ with $a_n<\kappa$. Then $a_{n-1}\ge\kappa$. Adjoin $z$ to an almost optimal configuration of $n-1$ light points. Every distance to $z$ is at least $\kappa$, including for a singleton. Thus

$$
 d_n(K(ru))\ge\kappa>a_n.
$$

No other term decreases. In particular one need not identify or count the massive species. Compactness is doing real work. For a noncompact infinite-dimensional unit ball the extra orthogonal dimension can leave every packing radius unchanged.

This gives the nonconstant profile and infrared limit of §2. The exponentially small upper bound alone would not give the rate of the profile difference. The index at which strictness first appears can increase with $r$.

## 4 · Beyond an independent tensor product

The proof has a useful extension. Assume the following properties of a light subtheory and its vacuum Hilbert space $\mathcal H_0$ inside the full one. Write $P_0$ for projection onto it.

1. The subspace contains $\Omega$ and reduces translations. Its local contractions are realized by full contractions in the same rooms acting on the vacuum with the indicated light vectors. Its filtered sets are compact and its profile is constant under rescaling.
2. For every full local contraction $A$ in a room, $P_0 A\Omega=B\Omega$ for a light contraction $B$ in the same room, with a full local realization as above.
3. The orthogonal complement $\mathcal H_1$ is nonzero and has joint spectrum of invariant mass at least $m>0$. The local vacuum vectors span densely in the full space.

The projection estimate in §3 holds verbatim. Some $A$ must have $(I-P_0)A\Omega\ne0$. In a room containing it, the contraction $(A-B)/2$ gives the required orthogonal point. These hypotheses suffice even when a visible operation creates both kinds of excitation together. They impose no condition on transitions among excited states beyond the spectral, inclusion and projection hypotheses.

For example take two parity-symmetric nets, one light and one gapped, with invariant vacua. Retain only the operators invariant under **simultaneous** parity and restrict to the corresponding even space of the product. Local vacuum vectors span there if they did in the product, by averaging each local operator with its simultaneous parity transform. The light space consists of even light states times the heavy vacuum. The vacuum slice of an invariant contraction is even on the light side and embeds back into the invariant algebra. The even light subnet inherits dilation covariance if its parity commutes with dilations, and inherits compactness by restriction. Here operators odd in both factors occur together, while either odd factor alone is excluded. The other hypotheses follow if there are nonzero accessible excitations containing heavy quanta. The invariant local contractions here mean the contractions of the invariant von Neumann algebra acting on the even space. A contraction in the restricted image lifts to a contraction by retaining the central support of that representation.

This example restricts the observable algebra. It does not introduce a dynamical force between the factors. General interactions may destroy the projection property or allow all excitations to mix down to arbitrarily small energies. The test in §2 still applies to a measured profile without a decomposition. For example if the profiles of a deformed theory and a reference theory differ by at most $\epsilon$ at one radius and in their infrared limits, a reference excursion greater than $2\epsilon$ survives. Existence of the new limit is required. Neither a small bare coupling nor perturbative similarity at one energy guarantees it.

## 5 · Reading an exponential rate without a particle label

A second observable has an **exact** exponent in a more restrictive class. It uses no packing weights. For each bounded local contraction $A$ inspect its positive-frequency measure $\mu_{A,v}$ on $(0,\infty)$. If on some interval $(0,\delta)$ it has a density agreeing with a function real analytic on the whole positive axis, that function is unique. Call it $h_{A,v}$. No common value of $\delta$ is supplied to the definition. Require that the continuations exist and that

```math
 \nu_{A,v}=\mu_{A,v}|_{(0,\infty)}-h_{A,v}(E)\,dE
```

are finite positive measures of mass at most one. If these tests fail, this version is unavailable. The subtraction extrapolates only the low-frequency part. It makes no assignment of individual operators to particle types.

Here is a sufficient condition for those tests. Keep the decomposition and local projection property of §4. For this part compactness and dilation symmetry of the light theory are unnecessary. Instead impose a Huygens property on the light algebra. For every light local $B$, the vacuum commutator

```math
 c_{B,v}(t)=\langle\Omega,[B^*,\alpha_{tv}(B)]\Omega\rangle
```

vanishes for sufficiently large $|t|$ along each interior $v$. This is much stronger than spacelike commutation. For a four-dimensional free massless scalar the commutator of smeared fields vanishes when their supports have no lightlike related points. The Weyl relations then give commutation of the generated bounded algebras when the rooms are strictly timelike separated in this way. See [Nikolov and Todorov, p. 4](https://arxiv.org/pdf/hep-th/0403191#page=4) on the Huygens property in even dimensions.

The function $c_{B,v}$ is continuous with compact support. It is the transform with sign $+itE$ of $\mu_{B,v}$ minus the reflection of $`\mu_{B^*,v}`$. Consequently on the positive axis the measure of $B$ has an entire density given there by

```math
 h(E)=\frac1{2\pi}\int_{\mathbb R}e^{-itE}c_{B,v}(t)\,dt .
```

Indeed this integral is entire by compact support and represents the signed measure by Fourier inversion on test functions. The reflected term vanishes on that axis.

Now $A\Omega=B\Omega+(I-P_0)A\Omega$ is an orthogonal decomposition into reducing subspaces. Below $m\ell(v)$ only the first component contributes at positive energies. The measured continuation therefore equals the density just computed, by uniqueness on any overlap with that interval. The residual is exactly the spectral measure of the second component. An operator exciting both components causes no cross term.

Use all bounded rooms and define, for $s>0$,

```math
 Z_v(s)=\sup_A\int_{(0,\infty)}e^{-sE}\,d\nu_{A,v}(E),\qquad
 M(v)=\lim_{s\to\infty}-s^{-1}\log Z_v(s).
```

If some residual is nonzero, the limit exists and equals the infimum of the supports of the nonzero residuals. In fact, writing $b$ for that infimum, $Z_v(s)\le e^{-sb}$. For every $\epsilon>0$ some fixed contraction has residual mass $c_\epsilon>0$ below $b+\epsilon$, so $Z_v(s)\ge c_\epsilon e^{-s(b+\epsilon)}$. This squeezes the logarithmic rate. Density in §4 shows that $b$ is the bottom of $H_v$ on $\mathcal H_1$. Every nonzero spectral projection there sees some local vacuum vector.

### The hidden subspace itself can be recovered

There is a direct characterization. Use **all** bounded local operators $C$, with no fixed room size, and set

```math
 \mathcal D=\overline{\mathrm{span}}\{C\Omega:
 \mu_{C,v}([0,\delta))=0\ \text{for some }\delta>0\}.
```

Zero frequency is included here, so these vectors have no vacuum part. The property is independent of the interior direction $v$. For any other interior $w$ there are constants $a,b>0$ with $av\le w\le bv$ in the cone order, so $a p(v)\le p(w)\le b p(v)$ for every spectral covector. The exact vanishing condition passes between directions with a changed cutoff. Translating the operator preserves the condition, so $\mathcal D$ reduces translations. Every comparison maps it onto itself. This construction makes sense even without a splitting hypothesis.

In the class of this section, **$\mathcal D=\mathcal H_1$**. Indeed, the light component of any such $C\Omega$ has analytic positive-frequency density vanishing on an interval, hence everywhere, and has no vacuum component. This proves one inclusion. For the converse, for every full local contraction the vector $(I-P_0)A\Omega=(A-B)\Omega$ has the required low-energy silence by the complementary gap. Their span is dense in $\mathcal H_1$. Equivalently, the total residual weight $\nu_{A,v}((0,\infty))$ is the squared norm of the projection onto this space. Polarization on local sums, after rescaling to contractions, recovers its matrix elements.

The joint support on this intrinsic subspace is invariant under determinant-one comparison words and hence under their Lorentz closure. With lowest invariant mass $`m_*>0`$, the rest-frame calculation gives

```math
 M(v)=m_*\ell(v).
```

This covers a continuous onset with no atom at its lower edge. The hypotheses needed for the rate do not require that the laboratory know the subspace, the factorization, a threshold or a matching list of fields. Even outside this class, if $\mathcal D$ is nonzero and its own spectral bottom is positive, its bottom gives the same quadratic clock law without analytic extrapolation. It could instead be zero as a space, or have spectral bottom zero when the individual cutoffs have no positive common lower bound.

There is an alternative intrinsic description of the same edge in this class. Take the infimum over local contractions of the first positive energy at which the measured positive-frequency measure fails to have a real-analytic density in a neighborhood. Use infinity for an empty set of failures. Each nonzero residual has a positive lower support point. Analyticity across that point would force the residual to vanish on a neighborhood, since it is zero immediately below, a contradiction. Below the point the full measure is analytic. Hence the infimum equals $M(v)$. This test can also be formulated when a positive analytic continuation to arbitrarily high energies is unavailable, though the spectral interpretation then needs separate proof.

## 6 · A sharp failure and the experimental limit

A dilation-covariant massless theory with compact local phase space is already a counterexample to deriving a scale from compactness alone. Dilation maps the room and the energy filter together. Every $d_n$ is unchanged. In the Huygens example every residual vanishes too. A nonconstant periodic function of $\log r$ could also admit a discrete dilation if the infrared-limit hypothesis were dropped. That observation concerns the logical test and supplies no example of such a local field theory.

The first method concerns distances and has an explicit tolerance bound for comparing them. The second can be extremely unstable. Tiny leakage at arbitrarily small energies can change the logarithmic rate, and analytic continuation from noisy data can be ill-conditioned. A finite experiment cannot certify all local contractions, an infinite range of room sizes, or exact spectral silence from a low count alone.

The conclusion is conditional but operationally distinct from reading a global gap. Two worlds can offer exactly the same possible total energy and momentum values, yet their local responses can fix different clock scales. No nonidentity internal symmetry was used by either inference. The existence and numerical size of such a scale in nature remain empirical questions.
