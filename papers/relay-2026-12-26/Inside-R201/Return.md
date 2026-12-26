# One local tick rules out the preferred direction

**Daniel John Murray · The Bounded Observer · R201 · 26 December 2026**

[Guide](README.md) · [Lean](ReturnTest.lean) · [Dependencies](ReturnTest-log.txt) · [Numerical replay](returns.py) · [Output](returns.txt) · [Finite precision](Finite.md)

A wave travelling a finite distance in one tick leaves a constraint on its frequencies. Applied to the family left over from the R200 collision argument, that constraint selects the familiar massive dispersion. It works without asking a collision to transport the record of a single particle independently of its partner. It requires a finite coherent wave that actually carries the frequency under study. That last requirement can fail in a radiation field.

## 1 · Exactly what is selected

Here is the conditional classification used as input. In three dimensions take a smooth energy with positive Hessian and group velocities covering the open light-speed ball. Suppose a connected group acts transitively on the velocities, preserves their hyperbolic record distances and preserves the energy and momentum equalities of identical-particle collisions. The classification in R200, Anisotropy §4, gives the following family. **The theorem below starts at the displayed family.** Its selection result does not depend on the exhaustiveness of that earlier argument.

Use speed one and write $[X,Y]=X^0Y^0-\mathbf X\cdot\mathbf Y$, $U=\gamma(1,v)$, $\gamma=(1-|v|^2)^{-1/2}$. Let $N=(1,n)$ with $|n|=1$ and $q=[N,U]$. Subtract a constant four-vector $A$ from the physical frequency and wave vector. The remainder is

```math
 P_b(U)=\begin{cases}
 c q^b(U+\frac{b}{1-b} N/q),&-1<b<1,\\
 c(qU-\log(q) N),&b=1,
 \end{cases}\qquad c>0.
```

These models preserve every hyperbolic record comparison and the allowed collision incidences under a transitive subgroup that fixes the ray of $N$. For the interior family [Gibbons, Gomis and Pope, equations 17–19](https://arxiv.org/pdf/0707.2174#page=3) identify a generally nonlocal scalar wave equation. The endpoint here takes a translated limit with a variable mass scale, distinct from their fixed-mass endpoint. The question is whether **any finite number of hidden components** could repair locality and stability together.

**Selection theorem.** Suppose an entire function $D(E,p)$ of complex frequency and three complex wave numbers has only real frequency zeros at real wave numbers. Work in the shifted coordinates above. If $D(P_b(U))$ vanishes on any nonempty open patch of velocities, then

$$
 b=0,\qquad D(\sqrt{c^2+|p|^2},p)=D(-\sqrt{c^2+|p|^2},p)=0
 \quad\text{for every real }p.
$$

The same result holds for a characteristic function in the original coordinates by composing with the real shift. In that form the two frequencies are $A^0\pm\sqrt{c^2+|p_{\rm lab}-\mathbf A|^2}$. There is no claim about multiplicities, observability of the second branch, or a physical negative storage energy. A discrete tick determines phases only, and the two phases can coincide at particular momenta.

## 2 · Two independent sources of the characteristic function

**One finite tick.** On a homogeneous continuum take a linear wave with finitely many complex components and positive constant norm, using a basis that makes the norm standard. Suppose its update over time $\tau>0$ is unitary, translation invariant, and has a convolution kernel supported in a bounded region. The region can have any shape. The matrix Fourier transform $V(p)$ is entire, including for compactly supported distributional kernels. Indeed after a cutoff equal to one near the support, the exponential power series converges with all derivatives on that support, uniformly on compact sets of the complex parameter. A distribution of finite order on the cutoff region therefore acts term by term. Unitarity gives a unitary matrix for almost every real $p$, hence for every real $p$ by continuity. Use

$$
 D(E,p)=\det(e^{-i\tau E}I-V(p)).
$$

A zero at real momentum requires $`|e^{-i\tau E}|=\exp(\tau\,\mathrm{Im}\, E)=1`$. This is the needed reality property. Enough for the theorem is an actual eigenphase on the patch. We never choose a logarithm of the update, require small ticks, or assume a specific spin. The comparison of physical energy with the phase generator in common units is a physical input.

**Local interference.** The finite positive record construction of R192 and R195 gives a second route. Let $F$ have the local mode amplitudes as columns $u_j$ spanning the record, and let $J_i$ be Hermitian current tables. Require consistent interference for every finite superposition and $`|z^\dagger J_i z|\le C_i\|Fz\|^2`$. The two positive matrices $C_i F^\dagger F\pm J_i$ annihilate the kernel of $F$, so $J_i=F^\dagger B_i F$ for Hermitian $B_i$. The construction applies to a finite spanning set and its extensions, with the same matrices by uniqueness. The local continuity equation for every pair of modes gives

$$
 (E_k-E_j)u_j^\dagger u_k=\sum_i(p_{ki}-p_{ji})u_j^\dagger B_i u_k.
$$

Put $W_j=(E_j I-\sum_i p_{ji} B_i)u_j$. Then $F^\dagger W=W^\dagger F$. The kernel of $F$ lies in that of $W$ since $F^\dagger$ is injective. Thus $W=BF$ with $B$ Hermitian. Every nonzero measured amplitude supplies a zero of

$$
 D(E,p)=\det(E I-B-\textstyle\sum_i p_i B_i).
$$

Here the conclusion follows from **observed modes only** under exact interference assumptions. Hermiticity gives reality also at untested real momenta. The proof requires no wave equation assumed in advance and no calibrated isotropic flux bound. A scalar density without the cross terms would not supply this constraint.

## 3 · The return to real momentum

A real analytic function on the connected velocity ball which vanishes on an open patch vanishes throughout. Apply this to $D(P_b(U))$, using real and imaginary parts. Hence we may examine the preferred axis, even if the measured patch misses it. For the argument on an already known axis it suffices to have zeros accumulating at a finite real parameter.

Set $U=(\cosh t,-n\sinh t)$, $q=e^t$, and abbreviate the signed spatial component by $p$. For $`-1<b<1`$ the two combinations are

$$
 E-p=c e^{(1+b)t},\qquad E+p=c\frac{1+b}{1-b} e^{(b-1)t}.
$$

Choose $t_0=\frac12\log((1+b)/(1-b))$ and $M=c e^{(1+b)t_0}$. Centering at **zero shifted momentum** gives an entire parametrization in $z=t-t_0$,

$$
 E(z)=M e^{bz}\cosh z,\qquad p(z)=-M e^{bz}\sinh z.
$$

The composed determinant vanishes identically by the one-variable identity theorem. At the complex point $z=i\pi$ we have

```math
 p=0,\qquad E=-M e^{i\pi b},\qquad \mathrm{Im}\, E=-M\sin(\pi b).
```

The momentum is real again. Stability requires the imaginary part to vanish. In the allowed open interval only $b=0$ works. The complex path is a proof technique, with no imaginary laboratory speed or time. Even a rational exponent that permits a polynomial after taking powers cannot evade the extra nonreal root.

For $b=1$ the previous centering is singular. Use $E/c=(1+e^{2t})/2-t$ and $p/c=(1-e^{2t})/2-t$. At

$$
 t=\tfrac12\log(3\pi/2)+3i\pi/4
$$

we have $e^{2t}=-3i\pi/2$. Again $p$ is real, but $`\mathrm{Im}\, E=-3\pi c/2`$. This excludes the endpoint by a different return.

Finally for $b=0$ choose any real axis, since $N$ has dropped out. Replacing $z$ by $-z+i\pi$ leaves $p$ fixed and changes the sign of $E$. This forces the second sheet. With a matrix pencil the conclusion concerns an actual root of the generator. With a tick it concerns its phase.

[ReturnTest.lean](ReturnTest.lean) checks the one-variable identity step, both returns, the sign reversal and the phase reality implication. The spectral and real analytic reductions to that step are given here on paper. The code can also be applied on a connected domain reaching the indicated return, without global analyticity.

## 4 · What forces a Dirac wave?

Assume the Hermitian pencil from §2, with its **whole** spectrum exhausted by finitely many massive families from §1 or their reflected frequencies, using common origins and the same cone. Each family is realized on an open patch. Reflected families reduce to the same calculation by reversing the energy sign in the determinant. Every frequency now has the form $\pm\sqrt{c_j^2+|p|^2}$. Write $A(p)=\sum_i p_i B_i$. The Hermitian matrix

```math
 (B+tA(u))^2-t^2|u|^2 I
 = B^2+t\{B,A(u)\}+t^2(A(u)^2-|u|^2 I)
```

has bounded norm for all real $t$ because its eigenvalues belong to the finite list $c_j^2$. Both nonconstant coefficients vanish. Polarization gives $`\{B_i,B_j\}=2\delta_{ij}I`$, $`\{B,B_i\}=0`$. Each eigenspace of $B^2$ is invariant. On it $B/c_j$ is a fourth anticommuting Hermitian involution. This gives the free Dirac algebra with unspecified multiplicities. For background see [Netzer and Thom, example 4.5](https://arxiv.org/pdf/1008.1931#page=17). Neither masses nor interactions nor a quantum statistics rule follow.

**One missing mode changes the answer.** The Hermitian pencil

```math
 \begin{pmatrix}1 & p_1-ip_2 & p_3\\ p_1+ip_2 &-1&0\\ p_3&0&-1\end{pmatrix}
```

has frequencies $\pm\sqrt{1+|p|^2}$ and $-1$ by taking the determinant. It has no constant reducing subspace of dimension one or two. A matrix commuting with the rest matrix must be block diagonal, and commuting with the first and third direction matrices then makes its lower block the same scalar as its first entry. Even two perfect observed sheets need not come from a separate Dirac block.

## 5 · Where the argument breaks

* **Short analytic range.** For the interior case it suffices that the composed determinant be analytic along the return. For example, entire dependence on energy and a momentum tube $`|\mathrm{Im}\,p|<R`$ suffice on the axis if $R>M\max_{0\le\theta\le\pi}|\sin\theta\cos(b\theta)|$, since $p(i\theta)=-iM e^{ib\theta}\sin\theta$. The positive square root alone at $b=0$ has a branch point at $p=iM$. Its real group speed is bounded, yet its single phase does not extend through the return. A group-speed limit alone gives no compact support.
* **A finite lattice update.** A finite-range lattice tick has an entire periodic symbol. Even $b=0$ cannot hold exactly on an open patch for a massive branch. At shifted momenta $p=jG$ along any nonzero reciprocal vector the same matrix would have to contain all phases of $\sqrt{c^2+j^2|G|^2}$ for positive integers $j$ up to a common phase. Consecutive phase ratios would belong to a finite set and converge, hence be eventually constant. The successive energy increments increase strictly to $|G|$ and eventually lie within one phase period, a contradiction.
* **An infinite internal record.** For any smooth strictly convex branch covering the velocity ball write $d(v)=\min_k(E(k)-v\cdot k)$. On the direct integral with Lebesgue measure over that ball take the multiplication generator $H(p,v)=d(v)+v\cdot p$. Each component translates at velocity $v$ and acquires a phase. The joint wave is unitary with propagation at most one. Its **upper** spectral edge is exactly $E(p)$ by the supporting-plane inequality and continuity at the maximizing velocity. A single maximizing velocity has measure zero. There is no eigenvector there. This construction can carry every preferred-direction edge of §1. The full pencil has no lower energy bound over momentum and fails the positive spectrum premise in [the threshold paper](Threshold.md). A finite readout need not make an infinite field into a finite coherent wave. The [replay](returns.txt) approaches a deformed branch with successively more tangent translations.

With arbitrarily soft radiation a charged particle can lose its sharp frequency. [Thresholds](Threshold.md) give a separate approach under stronger spectral hypotheses. [Reaction comparisons](Offsets.md) allow one constrained species to constrain others. [Radiation](Interference.md) gives a way to test the earlier collision comparison without isolating either charge.
