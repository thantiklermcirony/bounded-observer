# The price of obtaining independent records in a small region

**Daniel John Murray · The Bounded Observer · R203 · 26 December 2026**

[Guide](README.md) · [Calculation](cost.py) · [Replay](cost.txt)

A source can access every one of several independent directions and still leave an almost invisible record. In a free field model we can bound this loss for **every bounded local source** and exhibit sources that achieve the leading constant at fixed energy.

Halve the radius and duration of the source region while keeping its mean excitation energy fixed. For a small enough region the best guaranteed strength of a prescribed number of independent one-particle responses falls by a factor approaching **eight**. If only the operator norm is limited and the energy budget may increase, the optimum instead scales as radius squared, up to constants. The factor of eight concerns three spatial dimensions and a fixed momentum band.

This result tests the cost of a rank hypothesis like the one in R202. The model has no reaction opening. Its species are accessible neutral free fields. Neither a lower bound on a charged reaction rate nor the existence of a complete physical detector follows.

## 1 · A finite access problem

Use a vacuum Fock space of $r$ independent real Klein–Gordon fields in three space dimensions with the same mass $m>0$. Set $\hbar=c=1$, $\omega_p=\sqrt{m^2+|p|^2}$, and use one-particle measure $d^3p$. The Hamiltonian $H$ is the sum of the one-particle energies, with vacuum energy zero. Localize each probe $A$ in the double cone $`|t|+|x|<R`$. Require $`\|A\|\le1`$ and charge it the symmetric energy

```math
 {\cal E}(A)=\tfrac12\left(\|H^{1/2}A\Omega\|^2+
                      \|H^{1/2}A^\dagger\Omega\|^2\right)\le E .
```

This is an excitation budget. It equals the unnormalized energy of a Hermitian probe acting on the vacuum. For a general operation both directions count. Dividing by a small outcome probability to renormalize a selected event does not increase its contribution to this budgeted signal. No cost for building a detector is included.

Write $\psi_A=P_1 A\Omega$ for the projection to exactly one particle. With $n$ probes assemble the $r$ by $n$ matrix $X(p)$ with columns $\psi_{A_j}(p)$. Fix $1\le q\le\min(n,r)$ and $`0<P<\infty`$. Define

```math
 {\cal S}_q=\sup_{\{A_j\}}\ \mathop{\rm ess\,inf}_{|p|\le P}
       (2\pi)^3\omega_p\,\sigma_q(X(p))^2 .
```

The singular values are ordered largest first. The factor $\omega_p$ compensates for our momentum measure. The quantity tests the weakest of the first $q$ independent responses everywhere in the band up to a null set. The error tolerance for the corresponding Gram matrix is set by this **squared** singular value. For example, an operator-norm perturbation smaller than $\sigma_q^2$ cannot drive its $`q`$th eigenvalue to zero. In R202's reciprocal test the analogous target is $q=\lfloor r/2\rfloor+1$ if the interface rank is $r$. Identification with that interface requires an additional dynamical argument.

Put $V=4\pi R^3/3$, $y=R\sqrt{m^2+P^2}$, and $e=\min(E,2\pi/(3R))$. For $RP<\pi/2$ our bounds are

```math
 \frac{n}{q}Ve\,\exp(-3eR/(2\pi))\cos^2(RP)
 \le {\cal S}_q \le
 \frac{n}{q}\min\left\{VE(1+4y^2/9),R^2 C(y)\right\}.
```

The explicit $C(y)$ in §3 stays finite at zero. For every fixed positive budget the ratio of the optimum to $nVE/q$ tends to one as $R\downarrow0$. With unbounded budget the same lower construction uses energy proportional to $1/R$. The area power in this second limit is a property of localized free waves in a fixed band. It gives no entropy or gravitational area law.

## 2 · The upper bound from locality and energy

Use the unitary Fourier transform with factor $(2\pi)^{-3/2}$. In these conventions the time-zero field and conjugate momentum acting on the vacuum give

$$
 \psi(f,g)(p)=\frac{\widehat f(p)+i\omega_p\widehat g(p)}{\sqrt{2\omega_p}} .
$$

Every one-particle vector is of this form with real distributional data $f,g$. Indeed separate $\sqrt{2\omega_p}\psi$ into its symmetric and antisymmetric pieces under conjugation and $p\mapsto-p$. The imaginary part of the inner product of two such vectors is half the real pairing of $f g'-g f'$ integrated over space. For the underlying free-wave localization argument see [the Cauchy-data pairing and Proposition 3.1 in The information in a wave](https://arxiv.org/pdf/1906.01707#page=12).

For Hermitian $A$ the vector $\psi_A$ has data supported on the closed ball of radius $R$. To prove this, commute $A$ with every time-zero Weyl unitary smeared strictly outside the ball, using spacelike separation. Differentiate its vacuum matrix element at zero Weyl parameter, acting on the vacuum in the ket or bra. The resulting imaginary pairing of $\psi_A$ with every exterior field and momentum vector is zero. These tests force both data to vanish outside. This argument never differentiates an unbounded field on $A\Omega$.

Write an arbitrary $A=A_1+iA_2$ in Hermitian parts, and combine their supported real data into complex $f,g$. Parallelogram identities for the two directions $A,A^\dagger$ and positivity of the omitted particle sectors give

```math
 \tfrac12\big(\|f\|_2^2+\|\nabla g\|_2^2+m^2\|g\|_2^2\big)
 \le {\cal E}(A).
```

For each Hermitian part this follows by integrating $\omega_p|\psi|^2$, since the cross term is odd in $p$. Thus $g$ lies in the zero-boundary Sobolev space on the ball. Integrating the divergence of $x |g|^2$ and applying Cauchy–Schwarz gives $`3\|g\|_2\le 2R\|\nabla g\|_2`$. The argument holds by approximation. Applying the finite-volume Fourier bound to $f$ and $g$ and then Cauchy–Schwarz to the two terms gives

```math
 (2\pi)^3\omega_p|\psi_A(p)|^2
 \le \tfrac V2 (\|f\|_2+\omega_p\|g\|_2)^2
 \le VE(1+4y^2/9).
```

All norms include the species components. Finally $`q\sigma_q^2\le\|X\|_F^2=\sum_j|\psi_{A_j}|^2`$. This proves the first upper estimate even for nonlinear bounded probes.

## 3 · What a larger energy supply still cannot do

Use $`\|h\|_\pm^2=\int \omega_p^{\pm1}|\widehat h(p)|^2\,d^3p`$. Applying the same two-direction calculation to norms alone gives

```math
 \|f\|_-^2+\|g\|_+^2
 = \|P_1 A\Omega\|^2+\|P_1 A^\dagger\Omega\|^2\le2 .
```

Take the radial cutoff $`\chi_R(x)=\min(1,(2-|x|/R)_+)`$ and put $h=\chi_R e^{ip\cdot x}$. For data supported in the ball, Fourier evaluation is pairing with $h$ up to normalization. To handle distributional data, first enlarge the cutoff radius infinitesimally so it equals one on an open neighborhood of the support. Smooth it outside that neighborhood and pass to the limit in the two norms. Duality and Cauchy–Schwarz give

```math
 (2\pi)^3\omega_p|\psi_A(p)|^2
 \le \|h\|_+^2+\omega_p^2\|h\|_-^2.
```

At unit radius the squared $L^2$ norm, squared gradient norm and $L^1$ norm of the cutoff are $c_0=52\pi/15$, $c_1=28\pi/3$ and $c_2=5\pi$. Interpolating the zeroth and second frequency moments gives $`\|h\|_+^2\le R^2\sqrt{c_0(c_1+c_0 y^2)}`$. In the minus norm split Fourier space at radius $1/R$. Inside, bound the Fourier amplitude by $c_2 R^3/(2\pi)^{3/2}$ and the weight by inverse radius. Outside, bound the weight by $R$ and use Parseval. This gives $`\|h\|_-^2\le R^4(c_0+c_2^2/(4\pi^2))`$. The second upper bound follows with

$$
 C(y)=\sqrt{c_0(c_1+c_0y^2)}+y^2(c_0+c_2^2/(4\pi^2)).
$$

## 4 · Local probes achieving the leading term

Choose a unit real species vector $u$, $`f=\sqrt{2e/V}\,u\,\mathbf1_{|x|<R}`$, $g=0$. The unitary $A=\exp(i\phi(f))$ is local. The indicator can be approached in $L^2$ by real smooth profiles compactly supported inside the ball, which gives strong Weyl convergence. The time-zero operators for those profiles likewise arise by time smearing within the cone and taking a strong limit. With $v=\psi(f,0)$ and $`s=\|v\|^2`$, the coherent state expansion gives

```math
 P_1 A\Omega=i\exp(-s/2)v,\qquad {\cal E}(A)=\int \omega_p|v(p)|^2\,d^3p=e.
```

These identities follow by expanding the exponential vector and summing the energy over all particle numbers, as in the [Weyl vacuum formula, Longo, equation 2](https://arxiv.org/pdf/1901.02366#page=3). The Hermitian contraction $\sin\phi(f)$ has the same single-particle weight and costs at most $e$ because only odd sectors remain.

For a simple bound on $s$, replace $1/\omega_p$ by $1/|p|$. In the chosen Fourier convention the quadratic form kernel of this multiplier is $1/(2\pi^2|x-x'|^2)$, obtained by radial integration with an exponential regulator. Its double integral over the unit ball is 2. Indeed at displacement $d\in[0,2]$ the overlap volume is $\pi(4+d)(2-d)^2/12$, with integral $\pi$ in $d$. Scaling then gives $s\le 2e R^4/V=3eR/(2\pi)$. The real part of each plane wave in the ball is at least $\cos(RP)$, so

```math
 (2\pi)^3\omega_p|\psi_A(p)|^2\ge Ve\,\exp(-3eR/(2\pi))\cos^2(RP).
```

Take $n$ unit vectors $u_j$ in the first $q$ species with $\sum_j u_j u_j^T=(n/q)I_q$. The first $q$ singular values are then equal, yielding the claimed lower bound. For $n=q$ use the coordinate basis. For $n>q$ use normalized pairs of sine and cosine rows at frequencies $1,\ldots,\lfloor q/2\rfloor$ on $n$ equally spaced angles, appending the constant row for odd $q$. Scaling each trigonometric row by $\sqrt{2/q}$ and the constant by $1/\sqrt q$ gives the identity by discrete orthogonality. Merely repeating one species direction leaves rank one. Redundancy costs energy and trials. With a shared total budget the upper estimate in §2 uses the sum of the budgets instead of $n E$.

## 5 · What it costs to see an event

For a single source integrate the lower and upper estimates after multiplying by

$$
 D_P=(2\pi)^{-3}\int_{|p|\le P}\frac{d^3p}{\omega_p}
 =\frac{P\sqrt{m^2+P^2}-m^2\mathrm{asinh}(P/m)}{4\pi^2}.
$$

For the constructed Weyl source this bounds the probability of exactly one particle in the band and no other particles. This readout presumes ideal outgoing number and momentum resolution. Only the preparation is localized to the small cone. For example, take $m=P=E=1$ in common units, with three independent species probes. With lower probability bound $L$ per preparation, $\lceil\log(3/0.05)/L\rceil$ independent repetitions **per probe** suffice for a probability at least 0.95 of seeing at least one such event in each probe. This follows by a union bound. Conversely, if the universal upper probability bound is $U<1$, even one probe needs at least $\log(1/0.05)/[-\log(1-U)]$ trials for the same success probability under independent resets.

| Radius | Lower probability | Estimated Weyl probability | Upper probability | Sufficient trials per probe |
|---:|---:|---:|---:|---:|
| 0.25 | 0.0007360 | 0.0007810 | 0.0009325 | 5,564 |
| 0.125 | 0.0001024 | 0.0001039 | 0.0001120 | 39,981 |
| 0.0625 | 0.00001334 | 0.00001339 | 0.00001385 | 306,815 |

For a postselected operation let $`p_A=\|A\Omega\|^2`$ be its success probability. If the normalized output has squared overlap at least $1-\delta$ with a prescribed unit one-particle packet supported in the band, then $p_A(1-\delta)\le U$, where $U$ is the universal single-probe upper bound after band integration. This follows by projecting the unnormalized output onto that packet. Thus the ability to approximate a desired state with arbitrary fidelity leaves a quantitative price in success probability even before any readout errors.

These counts target an event in each known source, with no background. Certifying rank in an unknown apparatus also requires coherent comparisons, error bounds and control of channel selection. A bin-integrated Gram matrix can have higher rank than the matrix at every individual momentum. The band count alone cannot establish pointwise rank.

[The replay](cost.txt) checks the cutoff and ball constants, 2,176 weighted rank comparisons, both scaling powers and the trial estimates. It uses radial quadrature for the middle column and analytic inequalities for the two outside columns. The numerical quadrature is a cross-check. The asymptotic statements follow from the bounds. A dense set of attainable vectors can coexist with vanishing unnormalized weight at fixed budget. This distinction is the reason that a proof of access needs its own resource analysis.
