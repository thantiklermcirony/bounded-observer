# Which part of pressure can a clock measure?

[Map](../README.md) · [Lean](Pressure.lean) · [Log](Lean-log.txt) · [Checks](check.py) · [Output](results.txt)

A clock can keep excellent time in a material that resists compression. Comparing several clocks can reveal **differences** in how they gravitate. An additional mechanical condition is needed to recover pressureless matter.

## Work in the material frame

Take a metric of signature $-+++$ and use natural units. Three independent comoving labels $\chi$ give the number current $nU^\mu$ by dualizing their pulled-back volume form. Choose its orientation future-pointing and assume $n>0$. Its divergence vanishes identically. The physical normalization of an element is a separate input. Let $y=U^\mu\partial_\mu\alpha$ be the rate of an internal phase. For a fluid with volume-preserving relabeling symmetry and independent choice of phase origin $\alpha\mapsto\alpha+g(\chi)$, the leading scalar action in this class is $\int\sqrt{-g}F(n,y)$. The phase shift changes the full spatial gradient arbitrarily at one event. This is the [charged fluid construction](https://arxiv.org/abs/1107.0731), also discussed in [Nicolis, Penco and Rosen](https://arxiv.org/abs/1307.0517). [Dust as a time reference](https://arxiv.org/abs/gr-qc/9409001) has a long history.

On a regular Legendre branch $F_{yy}>0$, the phase equation and the proper energy per element are

$$
q=F_y/n,\qquad U^\mu\partial_\mu q=0,\qquad
E(n,q)=q y-F/n,\qquad E_q=y.
$$

Varying the metric at fixed labels gives $\rho=y F_y-F=nE$ and $`p=F-nF_n=n^2 E_n|_q`$. For a discrete preparation $i$ use the same work relation for $E_i(n)$ by differentiating the total energy at fixed element count and state. This presumes a reversible compression.

## What stays the same as the sample changes

On connected ranges, rate independence from $n$ for every fixed $q$ gives $E=e(q)+C(n)$ by integration. For resolved discrete levels the identical statement follows by subtracting a reference energy. It suffices for gaps on a connected comparison graph to stay fixed. Sum along a path. Separate connected components allow separate offsets. Equivalently, every state exerts the same pressure at given density. With absolute drift per resolved edge bounded by $\epsilon$, the drift of an inferred gap is at most the shortest path length times $\epsilon$. A chain with identical signed errors attains the bound.

When only charge-preserving exchanges can be read, this inference weakens. Let $d_i=E_i(n)-E_i(n_0)$ for integer charges $i\ge0$. All exchange comparisons fixed at equal densities say

$$
d_{i+1}+d_j=d_i+d_{j+1}
\quad\Longleftrightarrow\quad d_i=d_0+i(d_1-d_0).
$$

Set $j=0$ and iterate. A density-dependent energy proportional to charge is invisible. Allow independent compressions in the two arms and compare one with the reference density, keeping the charge transfer and work calibration fixed. This kills the slope as well. Charge conjugation symmetry across positive and negative charges would do the same.

## A gravitational cross-check

Assume Einstein's equation, a separately controlled perfect-fluid source, matched $n$ and four-velocity, and a null test vector $k$. Define $\mathcal F=R_{\mu\nu}k^\mu k^\nu/[8\pi G_N n(U\cdot k)^2]$. Subtracting the other controlled sources leaves $(\rho+p)/n$. For $\delta E=E_i-E_j$,

```math
\boxed{\delta\mathcal F=\delta E+n\partial_n\delta E
=\delta E-\tfrac13\,d\delta E/d\log a}\quad(n\propto a^{-3}).
```

Thus a stable gap must equal the change in gravitational focusing per particle. Conversely equality on an interval forces the gap to be constant there. Focusing alone determines $`n\,\delta E`$ up to an integration constant. A small gap error at finite resolution need not give a small derivative. Add $`\epsilon\sin(\omega\log(n/n_*))`$ and the focusing correction at $`n_*`$ is $\epsilon\omega$. This identity uses local Ricci curvature. Isolating it observationally would require more than a redshift and a light intensity.

## The mechanical premise that does the extra work

For $F=n(Iy^2/2-m)-\kappa n^2-\Lambda$, all rates and gaps are stable, yet

$$
p=\kappa n^2-\Lambda,\qquad c_s^2=\frac{2\kappa n}{m+q^2/(2I)+2\kappa n}.
$$

The whole medium can accelerate. Splitting its energy into two terms does not guarantee separately conserved stresses.

One physical choice is independent superposition of noninteracting comoving streams in the same proper volume at fixed $q$. Subtract a fixed vacuum density $\Lambda$ and require $D(n)=nE(n,q)-\Lambda$ to satisfy $D(n+t)=D(n)+D(t)$ for nonnegative densities. Differentiating in $t$ at zero from the right gives $`D'(n)=D'_+(0)`$ under the indicated smoothness. Hence $\rho=n e(q)+\Lambda$, $p=-\Lambda$. Ordinary additivity across disjoint volumes would be too weak. Conversely $p=-\Lambda$ on an open state domain integrates to $F=n f(y)-\Lambda$. Then $q=f'(y)$ fixes a constant proper rate along each stream. The [advection paper](../Advection/README.md) treats this case in spacetime. [Dilution](../Dilution/README.md) asks how much spatial transport that equation of state can tolerate.

Lean checks reference subtraction, neutral exchange, the chain bound, the derivative identity after the Einstein and fluid reductions, and equality of parcel derivatives. Those physical reductions and differentiability assumptions are explicit inputs.
