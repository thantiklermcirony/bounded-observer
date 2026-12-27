[Reading edition](../README.md) · [R300 overview](../R300.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R300/Motion.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html)

# When a direction of travel is the answer

Daniel John Murray · Bounded Observer · R300 · 27 December 2026 UTC

[Guide](README.md) · [Late questions](Aim.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R300/motion.py) · [Results](../../../papers/relay-2026-12-28/Inside-R300/motion.txt) · [Interactive example](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html)

There is a way to test whether the geometry of a private record can become the geometry of motion. Use the private register itself to choose the direction in which a packet leaves. Score the direction as the answer to the question. This makes the identification of the reader with the velocity measurable.

We derive a conditional result in three parts. A finite routing test forces the leading propagation matrices. In an affine continuum model four complete spectra in three dimensions can then force a single shifted relativistic dispersion. A separate argument connects that model to the support rule of R225 and explains where exact finite inference stops.

## 1. A single router, several preparations

Assume the tests of [Aim](Aim.md), $n=2k-1\ge3$, and let the memory be the full internal space of a homogeneous unitary router. Its sites are labelled by $n$ independent integer counters with commuting translations. One tick changes each counter by either $+1$ or $-1$. There is no hidden internal space. For a finite demonstration use a periodic array with at least five positions per counter.

We have supplied the number of counters, the routing rule, a common tick and a means to prepare the packet. Each counter uses its own unit of displacement. The labels need no prior concept of length or perpendicularity. The chosen range is a substantial physical assumption.

The momentum matrix is a finite sum

```math
 W(\theta)=\sum_{a\in\{-1,1\}^n}C_a e^{-i a\cdot\theta}.
```

Unitarity on the finite grid implies unitarity for all phases. In either product with its adjoint the frequencies in each coordinate are among $0,\pm2$, distinguishable on this grid. Discrete Fourier inversion therefore gives the full polynomial identity.

**Ask for bit $i$.** Set counter $i$ to zero. Prepare each other counter in its uniform coherent state of momentum zero. This preparation is chosen after writing the word, independently of its contents. Apply the same router once and report the sign of the displacement in counter $i$. Neither the router nor the memory gets an extra index register. A position-localized start in every coordinate would give a simultaneous list of signs and could not reach the optimum.

On the chosen axis write $W(s e_i)=C_+e^{-is}+C_-e^{is}$, grouping the coefficients by sign. Unitarity gives $C_+^\dagger C_-=C_+ C_-^\dagger=0$ and both sums of the two diagonal products are identity. Set $W_0=W(0)$. The effects $P_\pm=C_\pm^\dagger C_\pm=W_0^\dagger C_\pm$ are complementary projections. For example $P_+P_-=C_+^\dagger C_+ C_-^\dagger C_-=0$. Consequently

$$
 A_i=P_+-P_-,\quad W(s e_i)=W_0 e^{-is A_i},\quad
 i W_0^\dagger \partial_i W(0)=A_i .
$$

The last identity makes the measured displacement observable precisely the phase derivative. Reaching the optimum for strictly positive question probabilities now forces $A_i A_j+A_j A_i=2\delta_{ij}I$ by the finite information argument. Conversely these projectors can run together. For any such family,

$$
 W(\theta)=W_0\prod_{i=1}^n e^{-i\theta_i A_i}
$$

is an allowed router, in any fixed order, because each factor is a conditional shift. For a matching optimal serial writer use the [explicit family](Fixed.md) or a common unitary conjugate. The last update requires both sectors of $\Omega$ in equal dimensions. Different orders give identical axis tests and can give different mixed phase responses. Saturation does not fix a full discrete dynamics.

## 2. What follows as the scale changes

Normalize away $W_0$ by a fixed internal undoing after the tick, or build the router with $W_0=I$. Add an optional on-site unitary $e^{-ihB}$ with $B$ Hermitian. Here $h$ is the tick duration and each step is $h$ in its calibrated counter units. For uniform convergence of the unitaries down to one tick, the zero-phase step must approach identity. Probabilities alone can ignore a global phase, and convergence on a subsequence of times is weaker. Neither the calibration nor the on-site term follows from optimality.

For fixed momentum $p$, put $H(p)=B+A(p)$. Write $U_h(p)=e^{-ihB}W_0^\dagger W(hp)$ and $`L=\|p\|_1`$. With the operator norm and $t=mh$,

```math
 \left\|U_h(p)^m-e^{-itH(p)}\right\|
 \le \tfrac12 t h\left[\|B\|^2+2\|B\|L+
      2^n L^2+\|H(p)\|^2\right].
```

To check this, each coefficient is a Fourier average of unitaries, of norm at most one. The two one-step expressions have the same value and derivative at zero. Their second derivatives in the step parameter have the indicated combined bound, using $`\|\partial_h W(hp)\vert_{h=0}\|=\|A(p)\|\le L`$ for the cross term at zero. At other step sizes the same first derivative bound follows by freezing all phases except one. Each resulting two-term unitary has a unitary phase derivative up to a scalar phase factor. The triangle inequality gives $L$ everywhere. Integrate twice and telescope the unitary powers. The bound holds uniformly over a fixed momentum window. It need not be small near the moving frequency cutoff.

The derivative argument on each axis is finite. The continuum over all momenta uses a family of finer arrays and, for unbounded physical space, growing lengths. The product version is a familiar quantum walk approximation. See [Arrighi, Nesme and Forets](https://arxiv.org/abs/1307.3524). Here the optimal direction test fixes the leading matrices even for routers that have no specified product order.

## 3. Four measurements can force the dispersion

Now assume exactly the continuum family $H(p)=B+A(p)$ with constant $B$. Center the energy by subtracting $\tau(B)I$ from $B$. The trace of every $A_i$ vanishes, so the energy subtraction is independent of $p$. In this section $B$ denotes the centered matrix.

A complete spectral reading at $p$ tests whether **every** centered eigenvalue has the same square. It must resolve all sectors and their multiplicities. Squaring only the most visible line would lose the test. Define the traceless part of the square,

```math
 F(p)=H(p)^2-\tau(H(p)^2)I
 =F(0)+\sum_i p_i\left(\{B,A_i\}-\tau(\{B,A_i\})I\right).
```

The quadratic part has disappeared. This is affine in the counters. Thus $F=0$ at $n+1$ affinely independent momenta forces $F=0$ everywhere. In three dimensions choose the origin and one point on each calibrated axis. In fact only a bound on the spread is needed for a finite prediction. If at anchors $p_j$ the deviations from their mean square have magnitude at most $\eta_j$, any $p=\sum_j w_j p_j$, $\sum_j w_j=1$ satisfies

```math
 \|F(p)\|\le\sum_j |w_j|\eta_j .
```

For example, the three unit axes and the origin each measured to $0.01$ in squared-frequency units bound the unseen point $(1,1,1)$ by $0.05$. This bound assumes the exact leading matrices and an affine Hamiltonian across the test region. It is not a confidence interval for a particular instrument.

Under exact agreement put $c_i=\tau(BA_i)$ and $M=B-A(c)$. Then $`\{M,A_i\}=0`$ for all $i$. The last-letter result in [Aim](Aim.md) gives $`M=aG+b\,i\Omega G`$ and

$$
 \boxed{\ H(p)^2=\left(\sum_i(p_i+c_i)^2+m^2\right)I,\quad
        m^2=a^2+b^2=\tau(B^2)-\sum_i c_i^2\ge0.\ }
$$

The anchor means also determine $c_i$ by subtracting the origin and the known squared displacement and dividing by twice the axis displacement. Recentring the momentum gives the familiar free Dirac dispersion. The phase of the two mass coefficients, the gap size, the common calibration of different carriers and the choice of dimension are not selected by this result.

## 4. Why a whole plane can fail

For $m>0$ take the alternatives

$$
 B_{\rm gap}=mG,\qquad B_{\rm split}=m\Omega A_n .
$$

The second matrix is Hermitian, squares to $m^2 I$, anticommutes with every transverse reader and commutes with $A_n$. Both are traceless. For the split model, in sector $\Omega=\pm1$ the centered squared energies are

```math
 \sum_{i<n}p_i^2+(p_n\pm m)^2 .
```

Within each sector the matrices have zero trace by anticommutation with another reader. Both signs of the energy therefore occur with equal multiplicity away from zero. The two models give identical **complete spectra** for every momentum in the plane $p_n=0$. Off the plane one has a gap everywhere, while the other has two zeros.

For $m=1$, at the origin and at either of the first two unit axes the common absolute energies are $1,\sqrt2,\sqrt2$ respectively. At the third unit axis the gapped model gives $\sqrt2$ twice on the positive side, while the other gives absolute energies $0$ and $2$, each twice in the full spectrum. [Move the probe](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html).

The same counterexample works for any affine hyperplane after choosing a unit normal $u$ in the derived metric, replacing $A_n$ by $A(u)$, and translating the momentum origin to the plane. Hence no fixed set of fewer than $n+1$ momenta suffices for the universal test by complete eigenvalues alone. This does not address measurements of eigenvectors. The splitting mechanism is familiar in Dirac and Weyl systems. See the [four-band discussion in Chiu and colleagues](https://arxiv.org/pdf/1505.03535#page=48).

## 5. Returning to the four signs of R225

There is a second, stronger test in the unbounded continuum. Fix the energy and momentum origins. For the affine Hamiltonian above consider the scalar distribution $T(t,x)$ whose spatial transform is $\tau(e^{-itH(p)})$. Use phase pairing $\omega t-p\cdot x$. Its spacetime Fourier support is exactly the union of all eigenvalue graphs. Indeed the temporal transform at each momentum is a positive sum of point masses with the multiplicities as weights. These bounded spatial multipliers define tempered distributions.

**Claim.** For this response the four-sign test of R225 holds if and only if $`\{B,A_i\}=0`$ for every $i$. Thus the spectral shift allowed in section 3 matters when a physical phase reference is fixed.

1. The response is supported in $`\|x\|_2\le |t|`$. For a smooth compact initial packet the equation is $\partial_t\psi=-\sum_i A_i\partial_i\psi-iB\psi$. The density $\psi^\dagger\psi$ has conserved current $\psi^\dagger A_i\psi$. The magnitude of the normal current is bounded by the density since $`\|A(u)\|=1`$ for unit $u$. Integrating over the exterior of an expanding ball gives nonincreasing exterior probability. Apply also to reversed time. Approximate a point source in each component by compact smooth bumps and take the distributional limit.
2. Every ray $(1,u)$ with $`\|u\|=1`$ is a limit of positively rescaled support points. Indeed $s^nT(st,sx)$ as $s\downarrow0$ has the same multiplier formula with $B$ replaced by $sB$. Bounded convergence against Schwartz tests gives the massless multiplier $`\cos(t\|p\|)`$. At $t=1$ its projection on any unit axis $u$ has Fourier transform $\cos r$ and hence two half-weight atoms at $\pm1$. The projected distribution exists by compact spatial support. Within the unit ball the only preimage of $+1$ under $x\mapsto u\cdot x$ is $u$. Continuity in time of the spatial distributions then puts $(1,u)$ in spacetime support of the limit. Any small open neighborhood meeting the limit in this way must meet the rescaled supports. Both the position and frequency supports span, the latter also by the large momentum limits $`\omega/\|p\|\to\pm1`$ along each ray.
3. If a frequency $(\omega,p)$ had $`|\omega|<\|p\|`$, it would give opposite signs on $`(1,\pm p/\|p\|)`$. A second frequency at large perpendicular momentum with positive energy gives positive signs on both. These strict signs persist on nearby rescaled support points, violating the four-sign test. Conversely, if every frequency satisfies $`|\omega|\ge\|p\|`$, the position support bound ensures each nonzero pairing has the sign of $\omega t$. Every rectangular product is nonnegative.
4. The frequency test is precisely $`H(p)^2-\|p\|^2 I\succeq0`$ for every $p$. On the line $p=r e_i$ this says $`B^2+r\{B,A_i\}\succeq0`$ for every real $r$. Every scalar expectation has zero slope, forcing the anticommutator to vanish. The converse follows by squaring.

At two finite opposite probes $\pm R e_i$, if every squared energy is at least $R^2-\epsilon$, the same reasoning gives $`\|\{B,A_i\}\|\le(\|B\|^2+\epsilon)/R`$. A finite number of such bounds alone cannot certify the exact unbounded support rule. Section 3 uses different information, the whole spectral spread.

The argument takes a calibrated affine generator as an input. It neither applies the continuous sign rule literally on a finite room nor obtains a unique generator from observation alone. A motionless device can answer by a direct measurement and need never carry its answers over any distance. Even with the routing test, both alternatives of section 4 can succeed because an on-site rotation after the shift leaves the displacement probabilities unchanged. A physical theory must say **why this routing task, why these translations, and why one spectrum rather than the other**. A finite test that separates them is now available within the stated model.
