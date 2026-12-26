# A detector can manufacture a moving threshold

**Daniel John Murray · The Bounded Observer · R203 · 26 December 2026**

[Guide](README.md) · [Calculation](labels.py) · [Output](labels.txt)

An observer registers a pair only when the first particle travels toward one side of the laboratory. At some total momenta the pair needs extra energy to pass that test. The resulting edge can look like a direction-dependent particle law. The effect occurs in an exactly relativistic free field theory, even with access to a complete family of local sources.

Three properties have different consequences.

* A label can commute with every translation and still create a moving threshold.
* A bounded instrument confined to a bounded spacetime region has operator-norm error at least $1/2$ if asked to implement any nontrivial, translation-invariant yes-or-no label on an invariant subspace. A sequence of expanding instruments can nevertheless select the desired particles on individual wave packets.
* A label preserved by the modular groups of the relevant wedges, in addition to translations, has a boost-invariant energy-momentum support. Internal symmetries can supply this stronger property.

## 1 · A physical selection rule in an ordinary universe

Take two distinguishable free real scalar fields in three spatial dimensions, both with mass $m>0$. Write $P=(E,k)$ for total energy and momentum, $s=E^2-|k|^2$ and $p$ for the spatial momentum of the first particle. In the sector with one of each species let $Q$ multiply the wave function by $\mathbf 1_{p_z>0}$. Extend by zero on other sectors. Both $Q$ and all translations are multiplication operators in the particle momenta. This is a sharp outgoing velocity gate, since the first particle's velocity component is $p_z/\sqrt{m^2+|p|^2}$.

For $s>4m^2$ put $\beta=\sqrt{1-4m^2/s}$ and $`q=\sqrt{s}\,\beta/2`$. At fixed $P$ the angular variable $\omega$ of the pair in its center-of-momentum frame ranges over the unit sphere. The ordinary boost gives

$$
 p=\frac{k}{2}+q\left(\omega+
 \frac{k(k\cdot\omega)}{\sqrt{s}(E+\sqrt{s})}\right).
$$

The coefficient vector of $\omega$ in $p_z/q$ has length $\sqrt{1+k_z^2/s}$. For uniform angles its normalized projection $c$ is uniform on $[-1,1]$. Thus the accepted fraction of solid angle is

```math
 a(s,k_z)=\mathrm{clip}_{[0,1]}
 \left[\frac12\left(1+\frac{k_z}{\beta\sqrt{s+k_z^2}}\right)\right].
```

It is also the fraction of spectral weight for a constant angular amplitude. For general sources it gives the aperture, with the weight obtained by integrating their angular intensities over this cap.

At fixed $k$ the infimum of the accepted energy is $B(k)=\sqrt{|k|^2+g(k_z)}$, where solving for the first positive aperture gives

```math
 g(k_z)=\begin{cases}
 2m^2+2m\sqrt{m^2+k_z^2}, & k_z<0,\\
 4m^2,& k_z\ge0 .
 \end{cases}
```

The ungated threshold has $g=4m^2$ everywhere. The gated threshold varies even on an open patch where it is smooth. For $m=1$ and $k_z=-1$ the two squared masses are $4$ and $2+2\sqrt 2$. The gated value is a constrained minimum. It cannot be substituted for the minimum over all momenta of separated constituents in the R201–R202 argument.

**An intervention.** Set transverse momentum to zero and write $k_z=\sqrt{s}\sinh y$. Change the detector's gate to $p_z>\tanh(b)\sqrt{m^2+|p|^2}$, with the source and the material dynamics held fixed. The acceptance becomes $`\mathrm{clip}_{[0,1]}((1+\tanh(y-b)/\beta)/2)`$. Its onset in $y$ is

```math
 y_{\min}=b-\mathrm{atanh}\,\beta .
```

The onset follows the gate one for one. At $m=1$, $s=5$ and $y=0$, moving $b$ from $-0.4$ through zero to $0.4$ changes the aperture from $0.924796$ through $0.5$ to $0.075204$. This is a control for this mechanism. Invariance under a finite list of gate changes would not establish that a different mechanism is absent.

## 2 · Why measuring every source does not remove the ambiguity

There is an explicit choice of bounded local sources. Fix a small open spacetime region and real smooth test functions $f,h$ with compact support there. Use

$$
 A_{f,h}=\sin\phi_1(f)\sin\phi_2(h).
$$

Both sine operators are linear combinations of bounded Weyl operators. Acting on vacuum they produce odd particle numbers in each species. In the band $`4m^2<s<16m^2`$ only the one-plus-one term occurs. With $\phi(f)=a^\dagger(u_f)+a(u_f)$ and the standard one-particle measure, the one-particle term of the sine is $`e^{-\|u_f\|^2/2}u_f`$, by expanding the normally ordered displacement. In invariant momentum normalization $u_f$ is proportional to the restricted Fourier transform of $f$. Consequently the pair amplitude is proportional to $\widehat f(p_1)\widehat h(p_2)$ on the product of mass shells, where $p_i$ here denote four-momenta.

In the two-particle measure the angular element at fixed $P$ is proportional to $`\beta\,d\omega`$. Indeed the center-of-momentum integral contains $`q^2dq\,\delta(\sqrt{s}-2\sqrt{m^2+q^2})/(4(m^2+q^2))`$, whose radial integral is $\beta/8$. For any finite list of sources the full spectral matrix at fixed $s$ consists of integrals of products of these amplitudes over the whole sphere, analytic in $k$. Compact support makes each Fourier transform entire, and on compact angular sets the local analytic extensions have common bounds. Conjugated factors on real momenta use the reflected extensions. The accepted and rejected matrices sum to this total.

At fixed $P$ the complex span of local source amplitudes is dense in the angular Hilbert space. To see this, choose bumps narrow enough that both Fourier transforms have no zero on the compact set of contributing momenta. Vary the spatial derivatives of $f$. This generates all momentum polynomials times the same nonvanishing amplitude, up to nonzero scalar normalizations. The displayed boost is an invertible affine map on the relative spatial vector, so these polynomials include all spherical harmonics. Multiplication by the common amplitude is boundedly invertible on this sphere. The bumps may also be chosen uniformly on a compact range of $P$.

Whenever $`0<a<1`$, the accepted and rejected matrices each have the **full rank of the original Gram matrix**. A null vector for one cap would give an analytic angular amplitude vanishing almost everywhere on an open set. Continuity and analytic continuation force it to vanish everywhere. Yet the accepted matrix can go from zero on an open momentum range to full rank on an adjacent range, with no singularity of the sum. This is not a counterexample to R202's rank theorem. The angular gate sorts an existing continuum. It does not supply an independently opening bath with a regular old inverse across the gate or a finite bound on the number of angular directions.

**Precision matters.** Let $t=(1-c)/2$ so the accepted interval is $`0<t<a`$. In the $N$-dimensional polynomial space of degrees below $N$, let $G_a$ and $G_1$ denote the Gram matrices with uniform weight on those two intervals. Then

$$
 \frac{\det G_a}{\det G_1}=a^{N^2},\qquad
 \lambda_{\min}(G_a,G_1)\le a^{2N-1}.
$$

Indeed the entries in the monomial basis are $a^{i+j+1}/(i+j+1)$ starting at $i,j=0$. Factor the powers of $a$ out of the rows and columns. The last basis vector gives the eigenvalue bound by its Rayleigh quotient. With $N=6$ and $a=0.1$ the determinant ratio is $10^{-36}$ and a relative eigenvalue is at most $10^{-11}$. A bounded positive angular weight between $l$ and $h$ changes the determinant ratio by a factor between $(l/h)^N$ and $(h/l)^N$ and the eigenvalue upper bound by at most $h/l$. This also covers the common bump factor above. A count of exact nonzero eigenvalues can badly overstate the attainable precision.

## 3 · What can a finite instrument implement?

The following obstruction is independent of the free pair example. Assume a local net with invariant vacuum $\Omega$, irreducible global action, and spatial translations $U(x)$. For any bounded observable $A$ localized in a bounded region, translate the apparatus off to spatial infinity along a fixed ray. Then

$$
 U(x)A U(x)^\dagger\ \longrightarrow\ \alpha I
 \quad\text{weakly},\qquad \alpha=\langle\Omega,A\Omega\rangle .
$$

Every weak operator cluster point commutes with every bounded local operator by eventual spacelike separation. Irreducibility makes it a scalar. The vacuum expectation fixes that scalar. Weak compactness of the bounded operator ball proves the convergence. Norm approximation extends it to the quasilocal algebra.

Let $P_0$ project onto a spatial-translation invariant subspace and $Q$ be any nontrivial orthogonal projection on that subspace commuting with the translations there. Put $A_0=P_0 A P_0$ restricted to that subspace. Unitary invariance and weak lower semicontinuity give

```math
 \|A_0-Q\|\ \ge\ \|\alpha I-Q\|
 =\max(|\alpha|,|1-\alpha|)\ \ge\ 1/2.
```

The constant effect $I/2$ attains the last bound. For a yes-or-no measurement this norm is the worst absolute probability error over all input states in the subspace. The obstruction applies even to the compression, without requiring the local instrument to leave the subspace invariant. Restricting where the wave packets can arrive would remove one of the assumptions.

**A growing array can still detect the gate.** Here is a direct free-field calculation. For general asymptotic detectors see [Dybalski and Gérard, §2, equations 2.9–2.10](https://arxiv.org/pdf/1308.5187#page=8). For the first species switch to one-particle measure $d^3p$, so $u(p)$ includes the factor $1/\sqrt{2E_p}$ with $E_p=\sqrt{m^2+|p|^2}$. Use the translates $u_{T,x}=e^{iTE_p-ip\cdot x}u$ of the vector of a real local smearing $f$. The bounded, vacuum-subtracted observable

```math
 D_{T,x}=I-e^{\|u\|^2/2}\cos\phi_1(f_{T,x})
```

compresses on the first one-particle space to $|u_{T,x}\rangle\langle u_{T,x}|$. This follows from the constant and the one-creation, one-annihilation terms of the normally ordered cosine. The second particle is a spectator. Integrate $D_{T,x}$ against $h(x/T)d^3x/(2\pi)^3$ for $T>0$, with $`h(v)=\mathbf 1_{\{|v|<1,\ v_z>0\}}`$. At each finite $T$ this weak integral is a bounded operator localized in a bounded region. The region and the simple bound on the norm both grow with $T$.

On the pair sector the compression is

$$
 M_u e^{iTE_p}h(X/T)e^{-iTE_p}M_{\bar u}
 \ \longrightarrow\ M_{|u|^2 h(p/E_p)}
 \quad\text{strongly},
$$

where $M$ means multiplication in momentum and $X=i\nabla_p$. For a Fourier character $h(v)=e^{i\xi\cdot v}$, the middle operator translates the wave function from $p$ to $p-\xi/T$ and multiplies by $\exp(iT(E_p-E_{p-\xi/T}))$. Strong continuity of translations and dominated convergence give the limit. The induced position-over-time probability measures therefore converge weakly on every wave packet by the characteristic function theorem. The aperture boundary has zero limiting measure since $m>0$ and $p_z=0$ has zero volume. Polarization gives weak operator convergence of the middle projections, and convergence of their squared norms on every vector yields strong convergence. The limiting weight is the desired gate times a calibrated efficiency. For a smearing nonzero almost everywhere on the mass shell its support projection in this sector is $Q$.

This is a calculation of vacuum-subtracted expectations on a specified sector. The full signed array statistic need not be a probability effect. Neither its norm nor the number of repetitions is claimed to be uniformly bounded. The strong limit of the compressions and the norm obstruction concern different resources. [The numerical example](labels.txt) evolves a one-dimensional packet after the smearing factor. Its accepted weight varies little between times 256 and 2048 while the wave-function selection error still exceeds 0.09 at the latter time. The script checks a refined spatial grid in the same box. Those discretizations illustrate the mechanism without certifying a finite apparatus.

## 4 · A sufficient condition for a genuine sector edge

Consider a projection $P_\lambda$ commuting with translations. Also require it to commute with the vacuum modular unitaries of the wedges in three orthogonal coordinate directions. Assume these unitaries conjugate translations by the respective boosts, as in [Borchers' relation stated by Mund, equations 4–5](https://arxiv.org/pdf/0806.1940#page=3). Then the joint translation spectrum on $P_\lambda\mathcal H$ is boost invariant. Indeed the spectral measure transforms by those changes of coordinates and the subspace is preserved. No geometric action on every local algebra is needed.

On the positive timelike region the three boost families connect an entire mass shell. Thus any nonempty timelike lower edge formed by this sector with infimal mass $M>0$ has $B(k)=\sqrt{M^2+|k|^2}$, provided no lighter components contribute to the edge in question. The same result follows for an internal compact symmetry preserving the vacuum, translations and each wedge algebra. Its implementing unitaries commute with the Tomita map on the core $A\Omega\mapsto A^\dagger\Omega$ and hence commute with the modular groups. Projection onto the sum of copies of any one irreducible symmetry type inherits those commutations. Such a projection need not be a local detector.

**An operational sufficient condition.** Let $\Phi$ be an idempotent unital completely positive map on the observable algebra, preserving the vacuum state, covariant under translations, and taking each relevant wedge algebra into itself. Here assume a consistent action on the von Neumann algebras of the wedges, with each vacuum cyclic and separating. The operation may discard records. On the Hilbert space define $P A\Omega=\Phi(A)\Omega$. The inequality $\Phi(A)^\dagger\Phi(A)\le\Phi(A^\dagger A)$ follows by applying the two-by-two amplification to the positive block matrix with entries $(A^\dagger A,A^\dagger,A,I)$ and taking the Schur complement. Vacuum preservation makes $P$ well defined and contractive on the dense vectors. Its extension is idempotent and therefore an orthogonal projection. Indeed a range vector $u$ and a kernel vector $v$ obey $`\|u\|\le\|u+t v\|`$ for every complex $t$.

Translation covariance gives commutation with translations. On each Tomita core, $S P A\Omega=\Phi(A)^\dagger\Omega=P S A\Omega$. Since $P$ maps this core into itself, closedness extends commutation to the domain of $S$ by graph approximation. Both $P$ and $I-P$ therefore reduce $S$ and $\Delta=S^\dagger S$. This proves the modular condition for both outputs, including the discarded subspace, without assuming an internal group. It is a condition on a coarse graining preserving localization. The projection on states is not automatically an effect available inside a laboratory.

**What if the label is only approximately preserved?** In fact one can weaken commutation. For a wedge modular unitary $V$, suppose $`\|[P_\lambda,V]\|<1`$. Write $Q'=VP_\lambda V^\dagger$. Then $`\|Q'-P_\lambda\|<1`$ and both projections commute with the joint translation spectral measure. In any Borel momentum window, one restricted projection can vanish only if the other does. Otherwise a unit vector in the nonzero range within the window witnesses norm difference one. Since $V$ transforms the spectral measure, the two restricted supports are related by the corresponding boost. Equality follows. Even one nonzero step per axis and its integer powers preserve the support under the generated subgroup. A set of steps accumulating at zero on each axis suffices for all boosts by closedness. Conversely, any shift of support forces the maximal commutator norm one, however small the step. This bound is uniform over states. Continuity of each individual state's readings implies no such bound.

The outgoing velocity gate fails this test. A boost can change the sign of the first particle's longitudinal momentum. An internal charge shared by a pair and by lighter neutral radiation also fails to isolate the desired threshold. The decisive question for any proposed identification is which physically independent label, if any, picks out the channel while respecting these changes of frame. Translation invariance and arbitrarily many sources alone cannot do so.
