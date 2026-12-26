# One field, two fields, or a split pair?

**Daniel John Murray · The Bounded Observer · R205 · 26 December 2026**

[Guide](README.md) · [Filter theorem](Modes.md) · [Replay](modes.py) · [Results](modes.txt) · [Interactive example](index.html)

The general theorem allows the signal to be extremely small. Here is a free field example where the separation has a definite size. We also show exactly how a nearby alternative can survive any preassigned finite accuracy.

## 1 · Local probes with a visible signal

Set $c=\hbar=m=1$. First take two identical, independent neutral real free scalar fields in four spacetime dimensions, with their joint vacuum. Work in the full Weyl net. The vacuum is at mass zero, the sharp one-particle sector has two spin-zero copies, and the multiparticle continuum starts at mass two. Use a smooth mass weight $0\le h\le1$ supported inside $(3/4,5/4)$ equal to one near mass one.

For each field choose the same time-zero probe

$$
 A_i=\sin\phi_i(0,f),\qquad f=\sqrt2(2L)^{-3/2}\mathbf1_{[-L,L]^3},\qquad L=32 .
$$

It is a Hermitian contraction in any slightly enlarged room containing the cube, by strong continuity of Weyl operators and approximation of the time-zero data. With unitary Fourier convention and $E(p)=\sqrt{1+|p|^2}$ write $u(p)=\widehat f(p)/\sqrt{2E(p)}$, $`r=\int|u|^2\,d^3p\le1`$. For $`\phi=a^*(u)+a(u)`$, normal ordering of the two exponentials gives one-particle vector $e^{-r/2}u$ under ordinary momentum measure. The sine's other contributions are outside the selected band. See also [Dybalski on the massive scalar expansion](https://arxiv.org/pdf/0706.4049#page=17).

Pass to the velocity measure of [Modes](Modes.md). Here the spatial component of the unit four-velocity is $p$ and $du=d^3p/E(p)$. The corresponding amplitude before the exponential is $b(p)=\sqrt{E(p)}u(p)$. Take a real even smooth cutoff $0\le\chi\le1$, one on $|p_j|\le1/8$ for all three coordinates and zero outside the cube of half-width $1/4$. Use the common normalized packet $`w=\chi b/\|\chi b\|`$. The projected Gram matrix is $\gamma I_2$, with

```math
 \gamma=e^{-r}\frac{\left(\int\chi|b|^2\,du\right)^2}{\int\chi^2|b|^2\,du}
 \ \ge\ e^{-1}\int_{\mathrm{inner\ cube}} |u|^2\,d^3p .
```

In each coordinate the normalized Fourier weight beyond $|Lp_j|=4$ is bounded by $`\pi^{-1}\int_{|z|>4} z^{-2}\,dz=1/(2\pi)`$. The bound follows from the box transform proportional to $\mathrm{sinc}(Lp_j)$. The three weights factor. On the inner cube $E\le\sqrt{67/64}$. Therefore

$$
 \gamma\ \ge\ \frac{e^{-1}(1-1/(2\pi))^3}{\sqrt{67/64}}
 \ >\ \frac15 .
$$

For instance use $1-1/(2\pi)>5/6$, $e<11/4$ and $\sqrt{67/64}<33/32$. This lower bound controls the signal in the ideal model. It gives no bound on the engineering cost of the integrated filter.

## 2 · A finite rejection rule

Take a simultaneous error bound of $0.04$ on each complex entry **including** filter approximation, measurement, systematic and rounding errors. Require $|H_{ii}|>|H_{ij}|+0.08$ in both rows for $i\ne j$. On the error event in the two-copy model, each measured diagonal exceeds $0.16$ and each off-diagonal is at most $0.04$. The test always passes. In a world with just one spin-zero copy in the selected mass band it cannot pass on the error event, for **any** two local probes of the stated norm. This is the implication in [Rank](Rank.md) and [Readings.lean](Readings.lean).

One possible allocation is $0.01$ operator approximation, $0.01$ combined systematic and rounding allowance, and $0.02$ simultaneous sampling allowance. At 95% coverage and actual coefficient budget $W$, [Modes §5](Modes.md) permits $`N\ge 40000\,W^2\log(320)`$ independent trials per real or imaginary part, rounded up. This is conditional on the ideal group implementation and the stated error budget. The potentially large $W$ and apparatus sequence have not been costed for this particular filter.

**Control.** In a one-field model replace the second smear by $f$ times the sign of the first spatial coordinate. It is odd, of the same spatial support and norm. Its one-particle vector is nonzero and orthogonal to the first by parity. The raw mass window has Gram rank two. After selecting $w$, the odd vector has zero overlap and the rank falls to one.

## 3 · Why exact coincidence needs an extra premise

Keep both fields and change the second mass to $1+\delta$ with $0<\delta\ll1$. The filtered table can still pass. Its second state may now belong to a different sharp mass. This ambiguity persists at arbitrarily high **fixed finite accuracy** for any finite menu of the following local protocols.

Take finite sums and products of vacuum Weyl observations with fixed smooth compact spacetime test functions, and finitely many changes of frame or position. After the specified transformations each test function is still fixed and smooth. In an ordinary momentum realization the one-particle amplitudes have the form

$$
 u_m(p)=\widehat f(\sqrt{m^2+|p|^2},p)/\sqrt{2\sqrt{m^2+|p|^2}}
$$

up to a fixed normalization convention. They are continuous in $L^2(d^3p)$ as $m\to1$, by rapid decay and dominated convergence. The conclusion also holds for the time-zero box above and fixed transformed copies. For a boost, on ordinary momentum space the argument is the spatial part of the inverse-transformed on-shell momentum and the square-root measure ratio restores unitarity. For continuous compact momentum profiles this is strongly continuous in mass by a common compact support bound. Approximation and unitarity extend it to the box data. A fixed translation contributes a continuous unit phase.

The vacuum expectation of a product of Weyl operators is the exponential of minus half the squared norm of the sum of the amplitudes times a unit phase made from their pairwise imaginary inner products. This follows by normal ordering or the Weyl relations. It depends continuously on the masses. So do the probabilities of any fixed finite circuit expressible by these sums and products. For any positive tolerance one can make all the finitely many deviations smaller at once. In a fixed finite collection of repeated binary tests, coupling corresponding trials by common uniform random numbers bounds total variation by the sum of the deviations. There is no fixed positive statistical separation as $\delta$ tends to zero.

This is a continuity obstruction for specified protocols. It says nothing against resolving a fixed nonzero splitting with increasing resources. It shows why a finite lower bound on band dimension cannot by itself prove an exact degeneracy.

## 4 · What a second mass reading adds

In the full-span finite case of [Modes §4](Modes.md), write $`G=X^*X`$ and $`B=X^* M X`$. The roots of $\det(B-zG)=0$ give the masses with multiplicity. [Readings.masses](Readings.lean) checks the determinant identity and the equivalence of roots for a square invertible family. To quantify uncertainty suppose Hermitian tables satisfy $`\|\widehat G-G\|\le a`$, $`\|\widehat B-B\|\le b`$, $\widehat G\ge c I$ with $c>a$ and the band has upper mass bound $M_{\max}$. For any nonzero vector the difference between the two Rayleigh quotients is at most

$$
 (b+M_{\max}a)/c .
$$

Subtract the exact quotient times the estimated denominator from the estimated numerator and use $0\le B\le M_{\max} G$. The min-max principle gives the same bound for each ordered generalized eigenvalue. Disjoint error intervals certify a split under the stated spanning assumption. Overlap leaves both possibilities open. With no spanning assumption these estimates apply to compressed values only.
