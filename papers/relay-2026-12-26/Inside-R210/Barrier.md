# When only the incoming energy is controlled

**Daniel John Murray · The Bounded Observer · R210 · Research draft**

[Guide](README.md) · [Logarithmic inequality](Locality.md) · [Finite spectral arithmetic in Lean](Barrier.lean)

The two-sided bandwidth assumption in [Locality](Locality.md) gives a strong bound on approximate localization. For **exact** locality one direction of an energy estimate suffices. We also separate a bounded amount of energy from a finite set of energy levels.

## 1 · One exponential moment suffices

Take the vacuum, translations and spacelike commutation assumptions of [Locality §1](Locality.md) with $|P|\le H$ and propagation speed one. Let $A$ be a bounded operation in one bounded room. Let $\mu$ and $\nu$ be the joint energy and momentum measures of $A\Omega$ and $`A^*\Omega`$. Assume only

```math
 \int e^{2cE}\,d\mu<\infty
```

for some $c>0$. Then both measures have all their weight at zero energy.

**Proof.** Write $t=u+w$, $x=u-w$ and $k_\pm=E\pm k$. The vacuum commutator is

```math
 F(u,w)=\int e^{i(uk_-+wk_+)}\,d\mu-\int e^{-i(uk_-+wk_+)}\,d\nu .
```

Both $k_\pm$ are nonnegative and their sum is $2E$. The first integral extends analytically into the strips $`-c<\mathrm{Im}\,u,\mathrm{Im}\,w<0`$ by the exponential moment. The reverse integral is already bounded there. With one variable real the same assertion holds in the other, and there is continuity up to the real boundary. Dominated convergence on smaller strips justifies these statements.

For $u>R$ and $w<-R$ the two copies commute. For each fixed real $w<-R$, $F$ vanishes on an open real interval in $u$. Schwarz reflection through that interval followed by uniqueness makes it zero throughout the lower strip. Now fix any such complex $u$ and apply the same argument in $w$. Thus for $`0<y<c`$,

```math
 0=F(-iy,-iy)=\int e^{2yE}\,d\mu-\int e^{-2yE}\,d\nu .
```

Increasing $y$ increases the first integral and decreases the subtracted integral. Any weight at positive energy on either side gives a strict increase, impossible. The [Lean file](Barrier.lean) checks positivity, the two-point difference and the atom consequences for finite sums. Analytic continuation is a written proof.

With a unique ground vector, $A\Omega$ is proportional to vacuum. If in addition the vacuum separates the room algebra, $A$ itself is scalar. For the latter it suffices that the exterior acting on vacuum span densely, since $A$ commutes with the exterior. For context on cyclicity see [Strohmaier, Verch and Wollenberg](https://arxiv.org/pdf/math-ph/0202003#page=2). The argument here requires no cyclicity theorem to rule out vacuum excitation.

## 2 · A one-sided finite test

Normalize $`\|A\|\le1`$ and relax exact locality. Suppose $|F|\le\eta$ on the same real spacelike quadrant, with $0<\eta\le2$. Put $`K=1+\int e^{2cE}\,d\mu`$. For $`0<y<c`$ define

$$
 h(y)=\frac{1}{\pi}\arctan
 \frac{\sin(\pi y/c)}{\exp(\pi R/c)-\cos(\pi y/c)},\qquad
 D(y)=K(\eta/K)^{h(y)^2}.
$$

Then $|F(-iy,-iy)|\le D(y)$. Indeed $\exp(\pi u/c)$ maps the strip to the lower half-plane. At $u=-iy$ the Poisson weight of the half-line $u>R$ on the upper edge is $h(y)$. By reflection in the vertical axis the half-line $w<-R$ has the same weight. Apply the logarithmic mean bound to $F/K$ first in $u$ with $w<-R$ real. Then use the resulting bound in $w$. The two weights multiply. For $`0<y_1<y_2<c`$ and $m>0$,

$$
 \mu(E\ge m)\le
 \frac{D(y_1)+D(y_2)}{e^{2y_2m}-e^{2y_1m}} .
$$

This estimate can be weak when $R/c$ is large. It allows the reverse distribution to have an unbounded tail. Truncating the forward spectrum at $B$ increases the boundary error by at most the omitted probability. The same argument then bounds the retained forward weight.

## 3 · Which form of energy conservation matters?

Let a device initially in a vector $f$ act on field vacuum by a unitary $S$ commuting with the spectral projections of $H+H_D$, with $H_D\ge0$. Include the controller, clock and every output. For an orthonormal device readout basis define $A_j=\langle j|S|f\rangle$. Then

```math
 \sum_j \|e^{cH}A_j\Omega\|^2
 =\|(e^{cH}\otimes I)S(\Omega\otimes f)\|^2
 \le\|e^{cH_D} f\|^2 .
```

Thus a finite exponential moment of the **initial** budget and strictly local field Kraus operators forbid vacuum excitation. If $S$ itself belongs to a fixed bounded field algebra tensored with all device operators, take a dense set of incident vectors of compact energy support. Every device matrix element on these inputs acts as a scalar on the field under the uniqueness and separation premises above. Continuity forces $S=I\otimes V$ for some unitary $V$. Choosing a different incident energy distribution cannot repair such an exactly localized unitary.

A time-dependent external switch can pay energy. An autonomous system may conserve its full Hamiltonian while its endpoint evolution fails to commute with a proposed **additive free** Hamiltonian. An initially excited field changes the input premise. An asymptotic scattering operation need not belong to any bounded field algebra. The [construction](Device.md) takes the last route and quantifies the localization that remains.

## 4 · Why finitely many battery levels are a different issue

In infinite Minkowski space the free massive and massless scalar fields used here have absolutely continuous energy distribution on the nonvacuum Fock space. In each nonempty sector one can change the radius of one momentum to its energy, with nonzero derivative except on a set of measure zero. Integration over the remaining variables and summation preserve absolute continuity.

On the subspace with any field excitation the sum of field and device energies therefore has absolutely continuous spectral type, for any independent device. For simple tensors its distribution is a convolution with an absolutely continuous measure. The zero spectral projection on every Lebesgue-null set passes to the dense span and its closure. Let $r$ be the absolutely continuous weight of the incoming device energy law. Starting in field vacuum, exact conservation gives

$$
 \Pr(\text{any field excitation})\le r .
$$

In particular a finite ladder or any purely discrete battery cannot make even a delocalized outgoing particle in this exact mapping between the same free endpoint systems. The conclusion concerns the **whole** apparatus spectrum. Centre-of-mass recoil alone can supply a continuous part. A finite-dimensional internal record and finite energy bandwidth are both compatible with such motion. An unstable source in an interacting theory should not be treated as an exact eigenstate of the conserved total Hamiltonian without proof.

In a finite cavity the field spectrum itself may be discrete. A resonant two-level swap then evades this argument. A continuum of device levels in a bounded interval also evades it, as the next construction shows.
