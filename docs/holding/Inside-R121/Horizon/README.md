[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R121/Horizon/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When can different physical clocks share one time?

**Daniel John Murray · Bounded Observer R121 · Research draft · 25 December 2026**

[Overview](../README.md) · [Physical apparatus](../Latch/README.md) · [Arithmetic](../../../../papers/records-2026-12-25/Inside-R121/Horizon/check.py) · [Scalar identities in Lean](../../../../papers/records-2026-12-25/Inside-R121/Horizon/Curvature.lean)

An observer might correct a drifting clock by changing the scale of its dial. Give the clock **three** equally spaced internal energy levels. A change of the time coordinate shifts the phases in proportion to energy. The middle phase should then stay halfway between the others up to a fixed calibration. Any accumulating bend in those three phases survives every common change of dial.

For the reduced dynamics considered here, the accumulated bend and the disturbance from a noncommuting angular measurement have the **same integrability threshold** for the universal guarantee. The proof gives a two-sided asymptotic comparison, including for an unbounded pointer kinetic energy. Even here clocks and light horizons can disagree.

## The precise claim

In units with initial volume one, use $V=e^u$ for $u\ge0$, $C>0$ and a positive smooth background $D(u)$ with $D^2\ge c V$ for some $c>0$. A common rest energy can be absorbed into $D^2$. Compare the generators

```math
 C X=C\sqrt{D^2+A+2V M},\qquad
 C Y=C(D+wM),\qquad w=V/D,\quad T(u)=C\int_0^u w(v)\,dv .
```

The exact and comparison propagators from zero are $U(u)$ and $W(u)$. The comparison factors into a scalar phase and the ordinary evolution $\exp(-i T M)$, with the same time for every level. In the flat homogeneous Einstein reduction with only the supplied background, $du/d\tau=D/(CV)$ for background proper time $\tau$. This identifies the reference clock.

Take $A\ge0$ to be the scalar kinetic operator of the [pointer model](../Latch/README.md), or a uniformly elliptic operator of the same form with bounded angular matrix independent of angles. Include the option of a fixed scalar $A=a\ge0$. Take $M=M_0+F\ge0$ where $M_0\ge0$ is an arbitrary self-adjoint internal operator acting only on another Hilbert space and $F$ is bounded self-adjoint multiplication in the angles, independent of $r$, with bounded first and second angular derivatives in operator norm. A smooth finite-dimensional clock is allowed, as are the two real pointer coordinates and their unbounded momenta. For the latter absorb the constant calibration $`m_*`$ and $V_0$ into $M$ and $D$. Tensor identities are implicit.

**Criterion.** The following are equivalent for this class.

1. $`I=\int_0^\infty V^2/D^3\,du<\infty`$.
2. For every such system $W(u)^\dagger U(u)$ and its adjoint converge strongly as $u\to\infty$. Their limits are inverse unitaries.
3. Even just the constant three-level test $M=\mathrm{diag}(0,m,2m)$, $m>0$, $A=a$, admits convergent relative evolution after some common scalar phase and one possibly retimed evolution linear in $M$.

For an indefinitely running clock impose **also** $T(\infty)=\infty$. The equivalence itself permits a clock with finite remaining time. A fixed limiting unitary can mix states and encode an entire early interaction. It need not be close to the identity or a scalar offset. Strong convergence here concerns each fixed input. It gives no uniform control over unlimited energy.

## Why three levels decide necessity

Write $x(z)=\sqrt{D^2+a+2Vz}$. The phase combination at levels $0,m,2m$ eliminates both possible retimings and the common phase. Its instantaneous generator divided by $C$ is

```math
 x(2m)-2x(m)+x(0)
 =-\int_0^m\!\int_0^m \frac{V^2\,ds\,dt}{(D^2+a+2V(s+t))^{3/2}} .
```

Its magnitude lies between $m^2V^2/D^3$ and that quantity times $(1+(a+4m)/c)^{-3/2}$, in descending order. If $I$ diverges, the continuous unwrapped phase winds monotonically without bound. It crosses opposite points of the unit circle arbitrarily late. No fixed calibration can make the relative evolution converge. This proves 3 implies 1. Condition 2 implies 3 by restriction. Two levels alone allow a tailored time coordinate to absorb their only gap.

## Sufficiency including back reaction

Here are details because the angular gate does not commute with the angular kinetic operator. Work first in the range of
$P_N=\mathbf1_{A\le N}\mathbf1_{M_0\le N}$. Compress $A,M$ there and use the same letters. They are bounded positive operators. Constants in estimates below are independent of $N$ and time. They can depend on the initial state, $c$, the angular metric, $C$ and the gate. Use unit vectors, and write $`b(\psi)=\|A^{1/2}\psi\|`$.

**One commutator suffices.** The angular derivatives commute with $P_N$. Since $F$ has no $r$ dependence, $[M,A]$ is the compression of a first-order angular operator and

```math
 \|[M,A]\psi\|\le K(1+\|\nabla_\Phi\psi\|),\qquad
 \|\nabla_\Phi\psi\|\le K b(\psi)
```

for elliptic $A$. For scalar $A$ the commutator vanishes and the following estimate is immediate. In the elliptic case let $P_j=-i\partial_{\Phi_j}$. Solving the Sylvester equation for $[P_j,X]$ gives $`\|[P_j,X]\|\le w\|\partial_j F\|`$ since $X\ge D$. Thus

```math
 \|\nabla_\Phi e^{-sX}\psi\|\le e^{-sD}\big(\|\nabla_\Phi\psi\|+Ksw\big).
```

The identical Sylvester formula with $[M,X^2]=[M,A]$ yields

```math
 [M,X]=\int_0^\infty e^{-sX}[M,A]e^{-sX}\,ds,\qquad
 \|[M,X]\psi\|\le \frac{K'}{D}(1+b(\psi)).
```

Use $w/D\le1/c$ in the last step. No derivative with respect to a pointer coordinate enters this bound.

**Growth on either trajectory.** Since $[A,X]=-2V[M,X]$,
$$
 \left|\frac{d}{du}b(\psi)^2\right|\le K Cw (1+b(\psi))
$$
under the exact evolution. Under the comparison the same bound follows from $[A,M]$. Hence $\sqrt{1+b^2}$ grows at most linearly in the elapsed $T$ for either. Furthermore under the exact evolution

```math
 \|M\psi(u)\|\le\|M\psi(0)\|+K C\int_0^u (1+b(\psi(v)))/D(v)\,dv
```

by Duhamel applied to $M\psi$. Under comparison this norm is constant. All bounds hold also on a path which starts with one evolution and changes to the other at arbitrary $s$.

**The integrals.** Put $h=V^{2/3}/D$, extended by zero to $u<0$. Then $\int h^3=I$ and

```math
 e^{-u/3}T(u)=C\int_0^\infty e^{-s/3}h(u-s)\,ds .
```

Young's convolution inequality bounds its $L^3$ norm by $`3C\|h\|_3`$. Hölder gives

```math
 \int_0^\infty T^2/D\,du\le9C^2 I,\qquad
 \int_0^\infty 1/D\,du\le2/\sqrt c .
```

Thus $`\|M\psi\|`$ stays bounded and $b(\psi)\le K(1+T)$ for any of these evolutions.

**A form estimate avoids two extra derivatives.** Exactly,
$$
 2D(X-Y)=A-(X-D)^2 .
$$
Since $A\le X^2$, $`\|(X+D)^{-1}A^{1/2}\|\le1`$ by adjunction. Therefore

```math
 \|(X-D)\psi\|\le b(\psi)+w\|M\psi\|
```

by applying $(X+D)^{-1}$ to $(A+2VM)\psi$. Take two paths from the same regular input, identical through $s$ and then following opposite evolutions. The derivative of their overlap is bounded in magnitude by

```math
 C|\langle\psi,(X-Y)\xi\rangle|
 \le K C\,(1+T^2+w^2)/D .
```

Its tail integral tends to zero since $w^2/D=V^2/D^3$. At time $t\ge s$ the squared distance is bounded by twice this tail integral. Starting both paths on $U$ and undoing $W(t)$ proves the Cauchy estimate for $W^\dagger U$. Starting on $W$ gives it for $U^\dagger W$.

**Removing the compression.** Begin with a unit vector in a fixed spectral cutoff. On the full space use $F_N=P_NFP_N$ and $M_0+F_N$, which is block diagonal and positive. The restricted dynamics above is exact there for $N$ large enough. $F_N$ is uniformly bounded and converges strongly. At each fixed time the squared roots' arguments $D^2+A+2V(M_0+F_N)$ converge in strong resolvent sense by the resolvent identity. Thus their root semigroups converge strongly. Subtract the free root with $F=0$ by the Sylvester formula with insertion $2VF_N$. Dominated convergence gives strong convergence of these differences bounded by $`w\|F\|`$. Duhamel in the commuting free evolution gives convergence of both propagators and their inverses on compact intervals. The same argument for $Y$ uses the bounded gate directly. This passes the cutoff-independent distance bounds to the original evolutions at each $s,t$. The union of cutoff ranges is dense. Unitarity extends the Cauchy estimates in the strong topology to every vector. Both products of the limiting operators are the identity since both sequences are uniformly bounded and mutually inverse. This proves 1 implies 2.

## Expansion, light and dimension

For $D=D_0V^\beta$ with $\beta\ge1/2$ the clock runs indefinitely iff $\beta\le1$. The phase criterion is $\beta>2/3$. At equality the three-level discrepancy grows linearly in log volume, even though free scalar packet motion can have a finite limit because $\int 1/D$ is finite. This distinguishes preservation of a record from availability of a universal clock.

For flat expanding Einstein backgrounds in $d\ge2$ spatial dimensions, write $V=a^d$. The homogeneous gravitational kinetic term is $-(d-1)\dot V^2/(2d\kappa N V)$, so $C^2=(d-1)/(d\kappa)$. With $D^2=2\rho V^2$ and constant pressure ratio $w_b$, conservation $`d(\rho V)=-w_b\rho\,dV`$ gives $\beta=(1-w_b)/2$. On this branch the above infinite-clock range becomes
$$
 -1\le w_b<-1/3 .
$$
A radial light ray has remaining comoving distance proportional to $`\int V^{1-1/d}/D\,du`$ on the covering space. For powers it is finite iff $\beta>1-1/d$, also the accelerated-expansion threshold from the background equation. **The two critical exponents agree exactly in three spatial dimensions** within these power laws.

| Spatial dimensions | Critical exponent for light | Critical exponent for the three-level test |
|---:|---:|---:|
| 2 | $1/2$ | $2/3$ |
| 3 | $2/3$ | $2/3$ |
| 4 | $3/4$ | $2/3$ |

This comparison concerns background null distance. Global identifications on a torus and local causal accessibility are separate questions. In three dimensions light integrates $h$ while the clock integrates $h^3$. Take $D=V^{2/3}\sqrt{1+u}$. The clock cost is exactly 2, the remaining light distance diverges, and the clock runs indefinitely. Even the eventual sign of the acceleration does not settle both questions for general backgrounds.

## A direct signal at the boundary

The dimensionless ratio of the two adjacent coherence phases, with the same orientation of the gaps, cancels a common time shift. For a calibrated coherent three-level preparation with nonzero coherences, its unwrapped drift magnitude per $u$ tends to $C m^2/D_0^3$ at $\beta=2/3$. This follows from the second difference by dividing through by $D^3$. An affine-in-energy generator with the same instantaneous ground and first excited phases predicts zero curvature. For $2/3<\beta\le1$ the drift is integrable. A nonlinear clock Hamiltonian, extra interactions or unknown phase noise can imitate a curvature signal. No observational detection or new deviation from Einstein gravity is inferred.

The argument does not select an equation of state, spatial dimension or quantization. It tells us which supplied backgrounds can support a particular demand on clocks. Relaxing linearity in the mass, abandoning coherent superpositions or permitting separate retimings of each transition changes the question. The estimates are written operator mathematics. The accompanying Lean and numerical files check selected identities and examples.
