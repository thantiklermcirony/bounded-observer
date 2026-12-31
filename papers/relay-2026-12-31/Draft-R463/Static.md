# What can a finite static coupling do when the unknown motion stays on?

**Bounded Observer R463 · Written proof for review**

[Matrix checks](static.py) · [Output](static.txt)

An ideal first step already uses the full speed of an unknown generator. A fixed, finite, undriven coupling that reproduces it for every generator has no freedom to slow that generator later. Allowing a small error and imposing a finite bound on the unknown spectral width changes the answer.

## 1 · The contract

One fixed finite apparatus starts independently of the system. It can include a purification of its preparation, so write the initial isometry as $Jv=\psi\otimes v$. A fixed Hermitian $K$ acts on apparatus and system together. The unknown system Hamiltonian $H$ contributes throughout the experiment, giving

$$
G(H)=K+P\otimes H,\qquad 0\le P\le I.
$$

This includes direct evolution $P=I$ and an active projection on the apparatus. No operation is applied between launch and inspection. Each inspection traces out the apparatus and reads the same system. Different inspection times refer to separate runs. A moving choice of output subsystem, an additional decoding gate, or an externally switched interaction changes this contract.

Write $U=\exp(-i\tau H)$ and $\mathcal U$ for its channel. The desired first two inspections, at $\tau$ and $2\tau$, are $\mathcal U$ and $(1-r)\mathcal U+r\mathcal U^2$, with $`0<r<1`$. Subsequently at $j\tau$ the target weights on powers $1,\ldots,j$ are $(1-r)r^{k-1}$ for $`k<j`$ and $r^{j-1}$ at $k=j$. Errors below are worst-case output trace distances, allowing an arbitrary untouched reference.

## 2 · Exact first inspection freezes the coupling

**Theorem.** Suppose the first channel at $H=0$ is identity and its first derivative in every Hermitian direction there equals the free derivative. Then for every $H$ and every time the system evolves freely. In particular exact agreement on an open neighbourhood of zero at the first inspection rules out the second target.

Put $J_s=e^{-isK}J$. An identity channel at $\tau$ gives $J_\tau v=\xi\otimes v$ for one unit vector $\xi$, by purity of each output and linearity on superpositions. Differentiating the isometry by Duhamel's formula and compressing against $J_\tau$ gives the channel derivative in direction $A$ as $`-i[M(A),\,\cdot\,]`$, where

```math
M(A)=\int_0^\tau J_s^\dagger(P\otimes A)J_s\,ds.
```

Indeed tracing a derivative cross term against the product isometry retains only its component along $\xi$. Thus $M(A)=\tau A+c(A)I$. For a rank-one projection $A$ on a system of dimension at least two, $0\le M(A)\le\tau I$ forces $c(A)=0$.

For $A=|v\rangle\langle v|$, the integrand's expectation at the unit vector $v$ equals its upper bound one at every $s\in[0,\tau]$, by continuity. Hence $J_s v$ lies in the product of the one-eigenspace of $P$ and the line of $v$. Testing superpositions gives $J_s v=\xi_s\otimes v$ with the same $\xi_s$ for all $v$, and $P\xi_s=\xi_s$. These are linear identities in entries of $J_s$, so finite-dimensional analyticity extends them to all $s$. Differentiation now verifies

$$
e^{-isG(H)}J=J_s e^{-isH}.
$$

Tracing out the apparatus proves the assertion. The second inspection's worst error over unrestricted $H$ is exactly $1-r$. Take a qubit with phase gap $\pi$ in one step and the equal superposition input. The one-step and two-step outputs are orthogonal. A decoupled apparatus attains this bound. The pointwise obstruction also applies on arbitrarily small open intervals of nonzero gaps, with a correspondingly smaller error.

**Extension.** Replace $P\otimes H$ by a fixed real-linear Hermitian embedding $\Gamma(H)$ with $0\le\Gamma(A)\le I$ for rank-one projections. The same saturation on the line and zero on its complement give $\Gamma(A)J_s=J_s A$. Linearity and analyticity again give the displayed evolution identity. Here $J_s$ need not factor. Exactness at $H=0$ at the second inspection then forces free motion at that inspection for every $H$. If only a single direction $H=\lambda A$ is tested, the intertwining conclusion for that direction alone still holds.

## 3 · Sharp two-inspection bound for a known axis

Take a qubit with unknown $H=\lambda |1\rangle\langle1|$ in a known basis. If the first inspection is exact on a neighbourhood of $\lambda=0$, the extension implies the actual second channel is the free doubled step followed by a fixed channel. The values $\lambda=0,\pi/\tau$ give the same actual second channel. The target outputs on $|+\rangle$ are at trace distance $1-r$. Consequently the worst second error over all gaps is at least $(1-r)/2$.

**Matching static coupling.** Use four apparatus states $|\sigma,b\rangle$ with $\sigma=\pm1$, $b=0,1$. Start in the equal superposition of $|\sigma,0\rangle$. On system basis value $j=0,1$, choose a Hermitian block of $K$ whose one-step exponential sends

$$
|\sigma,0\rangle\mapsto|\sigma,1\rangle,\qquad
|\sigma,1\rangle\mapsto e^{ij\sigma\theta}|\sigma,0\rangle,\qquad \cos\theta=r .
$$

Such a block exists by a unitary logarithm. Use direct evolution $P=I$. The coupling commutes with the entire unknown family. The first inspection is exact. The second preserves populations and multiplies the doubled-step coherence by $r$. The difference from the target is $1-r$ times the one-step channel on the off-diagonal part, up to sign. That part is $(X-ZXZ)/2$ for a matrix $X$ and Pauli $Z$. The trace norm of this part of any joint density is at most one, even with a reference. The equal superposition attains the bound. Thus the minimax error is exactly $(1-r)/2$.

**Robust direct-coupling obstruction.** For $P=I$ and unbounded gaps the same lower bound holds even without the first promise. Write $R=I\otimes |1\rangle\langle1|$, split $K$ into its two diagonal blocks $D$ and off-diagonal part $B$, and let $`\kappa=\|K\|`$. For $\lambda>0$ put $S=(RK(I-R)-(I-R)KR)/\lambda$. Then $[\lambda R,S]=B$ and $`\|S\|\le\kappa/\lambda`$. Integrating the derivative of

$$
e^{-i(t-s)(\lambda R+K)} S e^{-is(\lambda R+D)}
$$

and using Duhamel's formula bounds the operator distance between the true and block-diagonal propagators by $2\kappa(1+t\kappa)/\lambda$. This also bounds their output trace distance by purification. At time $2\tau$ the block-diagonal propagators agree for $\lambda_0=2n\pi/\tau$ and $\lambda_1=(2n+1)\pi/\tau$ with $n\ge1$. The larger error at these two gaps is therefore at least

$$
(1-r)/2-\kappa(1+2\tau\kappa)(1/\lambda_0+1/\lambda_1).
$$

Let $n$ tend to infinity. This is a uniform obstruction over unbounded gaps. A positive finite-band lower estimate requires that both test gaps are allowed.

## 4 · A finite static approximation when the gap is bounded

Assume $`\|H-cI\|\le h`$ for some scalar $c$. Its common phase drops out for direct evolution. The construction below uses $P=I$ and arbitrary fixed joint apparatus couplings. It charges a clock, an additional protected copy of the system space and large control energies. It gives no spatial locality or efficiency claim.

**Ideal pulses.** For horizon $L\ge2$ take a flag basis $e_0,\ldots,e_{L-1}$ starting at $e_0$. Rotate by $`V e_0=\sqrt r\,e_0+\sqrt{1-r}\,e_1`$, $`V e_{L-1}=\sqrt{1-r}\,e_0-\sqrt r\,e_1`$, and $V e_j=e_{j+1}$ for $`1\le j<L-1`$. Attach a dummy register $B$ of the system's dimension in any fixed pure state. Let $C$ swap $B$ and the system precisely on flags other than zero. The first pulse is $C$ and the last is $(V\otimes I)C$. Between them the unknown motion acts on the system alone. The ideal combined step is

$$
(V\otimes I)\big[|e_0\rangle\langle e_0|\otimes I_B\otimes U+
(I-|e_0\rangle\langle e_0|)\otimes U_B\otimes I\big].
$$

Until the last promised inspection, different stop times occupy orthogonal flag labels before the final rotation. Within each label the system has made the intended number of steps. The dummy takes the unused steps. Tracing it out changes none of the desired weights, including on an input entangled with a reference.

**Replace the pulses by a static Hamiltonian.** Use an intermediate rotor of circumference $\tau$, with momentum $D=-i\partial_x$ and unit translation speed. Choose $`0<a<\tau/4`$. Take Hermitian logarithms $G_1,G_2$ of the two known pulses, in the convention $e^{-iG_i}$ equals the pulse and $`\|G_i\|\le\pi`$. Define the fixed position-dependent coupling

```math
R(x)=a^{-1}G_1\,{\bf1}_{[a,2a]}(x)+a^{-1}G_2\,{\bf1}_{[\tau-2a,\tau-a]}(x).
```

The generator is $D+R(x)+H$ with identities suppressed. Start the rotor with normalized packet $\phi(x)=a^{-1/2}\cos(\pi x/(2a))$ for $|x|\le a$, zero elsewhere. Along each translating ray the internal evolution has generator $R(x+s)+H$. In one period the central free interval lasts $\tau-4a$. Ignoring $H$ outside it and extending that interval to $\tau$ costs at most $8ah$ in operator norm by Duhamel, uniformly on the packet. Thus after $j$ periods the joint vector differs from ideal by at most $8jah$.

**Truncate to a finite apparatus.** Keep Fourier modes $|n|\le M$, project the static generator onto those modes and normalize the projected packet. Write $P_M$ for this projection. For the exact rotor solution $u(t)$ conservation of the norm of the generator applied to the state gives

```math
\|D u(t)\|\le\|\phi'\|+2(h+\pi/a)=\pi/(2a)+2(h+\pi/a).
```

Here $R$ is bounded, so the domain remains the periodic first Sobolev space. The discarded norm is at most

$$
\eta=\frac{\tau[\pi/(2a)+2(h+\pi/a)]}{2\pi(M+1)}.
$$

The equation for $P_M u$ differs from the truncated equation only by $P_M R(I-P_M)u$, of norm at most $\pi\eta/a$. Integrating and charging both projection and normalization yields a simultaneous trace-distance bound through $L$ inspections of

$$
\boxed{8Lah+(2+L\tau\pi/a)\eta.}
$$

All estimates hold with an untouched reference. First shrink $a$, then increase $M$. The actual finite model has apparatus dimension $(2M+1)L\dim B$ and fixed coupling norm at most $2\pi M/\tau+\pi/a$. Its only unknown term is the directly active $H$. The numerical examples use much smaller cutoffs than this conservative sufficient bound and test selected inputs only.
