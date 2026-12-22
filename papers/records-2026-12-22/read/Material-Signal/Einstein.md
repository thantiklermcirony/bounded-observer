[All studies](../../ORDER.md) · [Original source](../../collection/Material-Signal/Einstein.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A signal, the clock that opens the detector, and the geometry they source

[Guide](README.md) · [Future evolution](Future.md) · [Quantitative record](Memory.md) · [Timing bounds](../../collection/Material-Signal/pulse.txt) · [Earlier obstruction](../Clock-Network/Patches.md)

**Claim in a specified classical theory.** There are fully three-dimensional solutions of the Einstein equations with canonical scalar matter in which two initially localized preparations give exactly the same spacetime metric, the same clock readings and the same stress tensor everywhere. A distinct material field records their opposite signs. At each receiver event the coupling uses only the values of fields there. For sufficiently small but nonzero signals the record tends to a nonzero constant of the correct sign in the infinite future. No region-wide register has to switch at once.

This is a conditional result. The model and its initialized fields are supplied. We prove existence with a smallness condition, not the largest usable signal or the noise floor of a physical apparatus. The conclusion concerns classical fields. Quantization of the evolving metric and of the entire detector remains open.

## 1. What the model assumes

Use signature $(-,+,+,+)$, unit null speed and $G_{\mu\nu}=\kappa T_{\mu\nu}$ without cosmological constant. Take $\kappa=1/25$ in the chosen field and length units. There are seven canonically normalized real scalar coordinates
$$
 \phi=(T,X^1,X^2,X^3,D,A,B).
$$
The three $X^i$ are angles with period 16. The other fields take real values. A local lift suffices for angular derivatives. Use a spatial three-torus of the same coordinate period. The scalar target metric is flat. No claim is made that a spatially flat slice or a Euclidean metric on field values follows from bounded observation. They are inputs to this example.

The action, including the detector, is

```math
 S=\int\sqrt{-g}\left[\frac{\mathcal R}{2\kappa}
 -\frac12\sum_\phi \partial_\mu\phi\,\partial^\mu\phi
 -\frac{b}2\,c(T)w(X)(A-B)^2\right]d^4x,\qquad b=1/500 .
```

Write $\chi=c(T)w(X)$ and $V=b\chi(A-B)^2/2$. The interpretation is

* $T$ times the detector. $X^i$ locate it by material values.
* $D$ supplies energy for changing the initial signal without changing the initial gravitational data. It is itself dynamical.
* $A$ is the emitted field. $B$ is a second propagating field initially at rest. Its sign relative to the prepared zero is the readout.

Take smooth cutoffs in $[0,1]$. The clock window $c$ vanishes outside $(2.10,2.23)$ and is one on $[2.13,2.20]$. The receiver $w$ is one within radius $1/8$ of $y=(4,0,0)$ and zero at and beyond radius $1/4$ in label space. The source $f$ equals one within radius $1/2$ of zero and vanishes at and beyond radius 1. Use the periodic extensions. One explicit choice multiplies smooth steps across the specified transition zones, with step $L(u)=j(u)/(j(u)+j(1-u))$, $j(u)=\exp(-1/u)$ for $u>0$, zero otherwise. Flat inner regions avoid the origin of the radial coordinate. These programs are fixed functions of fields in the action. No coordinate-time coefficient or instantaneous spatial average enters the coupling.

The equations are

```math
 R_{\mu\nu}=\kappa\left(\sum_\phi\partial_\mu\phi\,\partial_\nu\phi+g_{\mu\nu}V\right),\qquad
 \Box_g\phi=V_{,\phi}.
```

In particular $\Box_g A=b\chi(A-B)$, $\Box_g B=-b\chi(A-B)$. The equations for $T$ and $X^i$ contain $b(A-B)^2\chi_{,\phi}/2$. Omitting those terms would omit the reaction on the clocks and rulers. The total stress is divergence-free on the field equations. The kinetic part of each scalar obeys the dominant energy condition since the energy in any orthonormal frame is $(\dot\phi^2+|\nabla\phi|^2)/2$ and the flux magnitude is $|\dot\phi||\nabla\phi|$. The nonnegative potential contributes rest energy with pressure $-V$ and zero flux. No compensating negative mass is used.

## 2. Exact initial constraints

Let $n$ be the future unit normal. Use spatial metric $\gamma_{ij}=\delta_{ij}$ and second fundamental form $K_{ij}=-H\gamma_{ij}$ with $H=1/5$. At launch set $X^i=x^i$, $nX^i=0$. All four nonangular fields vanish and their velocities are
$$
 nT=1,\quad nD=\sqrt{2-\lambda^2 f(x)^2},\quad nA=\lambda f(x),\quad nB=0,
 \qquad |\lambda|<1 .
$$
Outside the source ball the data do not depend on $\lambda$. The angular gradient energy is $3/2$, the kinetic energy is $[1+2-\lambda^2 f^2+\lambda^2 f^2]/2=3/2$, the potential is zero, and the momentum density vanishes pointwise. Thus

```math
 {}^{(3)}R+(\mathrm{tr}\,K)^2-|K|^2=6H^2=2\kappa\cdot3,\qquad
 \nabla^j(K_{ij}-\gamma_{ij}\mathrm{tr}\,K)=0 .
```

This exact family avoids solving a different elliptic constraint problem far from the source when the sign is changed. The total initial proper matter energy is $3\cdot16^3$ in these units. It is the integral in the initial normal frame. No invariant conserved energy of a closed expanding spacetime is inferred.

The transform $(A,B)\mapsto(-A,-B)$ is an internal symmetry. All remaining fields, including the geometry, have identical initial data for $\lambda$ and $-\lambda$ and obey the same equations under this transform. Uniqueness of the development in a common gauge implies

```math
 g_{+}=g_{-},\quad (T,X,D)_{+}=(T,X,D)_{-},\quad (A,B)_{+}=-(A,B)_{-}.
```

Thus the total stress and every readout built solely from the metric and common reference fields agree throughout. The matter equations retain a binary distinction that gravity cannot recover. This distinguishes an internal symmetry from a spacetime diffeomorphism. The assumed observables include a signed linear response to $B$ using a common calibration. If this symmetry were gauged or the only accessible couplings were sign-even, a sign readout would require another reference. [Memory](Memory.md) discusses this restriction.

## 3. Causality and well-posedness

In generalized wave coordinates the second derivatives of the metric and all scalar fields have the same principal wave operator. Terms from the potential are algebraic. Local Cauchy development, uniqueness, finite propagation, propagation of constraints and continuous dependence on smooth data use the usual Einstein–scalar hyperbolic reduction. See [Rendall's survey](https://arxiv.org/abs/gr-qc/0001008) for context. The periodic scalars can be treated as lifts with the linear winding subtracted. Smooth data and a bounded range of fields on every fixed compact time interval ensure smooth lower-order terms. Working with several spare Sobolev derivatives allows differentiation in the one smooth parameter $\lambda$ on each such interval by the linearized equations and a difference estimate at lower order.

If two preparations agree outside the source ball, their solutions agree throughout its exterior domain of dependence. No receiver can distinguish them there through a changed local field. The labels of an apparatus element are evaluated at the event itself. The potential changes no principal characteristic. At $\lambda=0$ the infimum of receiver arrival times in conformal units is $4-1-1/4=2.75$. For nonzero signals the null surfaces are those of the actual metric. The exact causal statement is geometric, with a uniform early interval on any strictly smaller compact range for sufficiently small amplitudes. In the present model $B$ is zero even longer because the clock has not opened the coupling. This last delay by itself would be a poor test of causality.

## 4. The expanding solution about which we vary the signal

At $\lambda=0$ take $g=a(\eta)^2(-d\eta^2+dx^2)$ with $\eta=0$ at launch. Then $X=x$, $T'=a^{-2}$, $`D'=\sqrt2\,a^{-2}`$ and $A=B=0$. The flat Friedmann constraint fixes
$$
 \rho=\tfrac32(a^{-6}+a^{-2}),\quad
 a'^2=\frac{H^2}2(a^{-2}+a^2),\qquad
 W=\frac{a''}a=\frac{H^2}2(1-a^{-4}).
$$
The $a^{-2}$ term is the energy in the three winding fields. For prior work on how constant gradients in a scalar triad can give isotropic stress, see [Armendáriz-Picón](https://arxiv.org/abs/0705.1167). Their pressures sum to an isotropic contribution with ratio $-1/3$. Removing their stress would change the propagation calculation. With $h=H/\sqrt2$ and $u_0=\mathrm{arsinh}(1)$,
$$
 a^2=\sinh(u_0+2h\eta),\qquad
 T_0(\eta)=\frac1{2h}\log
 \frac{\tanh((u_0+2h\eta)/2)}{\tanh(u_0/2)} .
$$
In particular $a'/a\to h$ and $T_0$ approaches the finite limit $`T_*=\log(1+\sqrt2)/(2h)>3.11`$. In proper time the expansion approaches linear growth. The future proof will use the spatial marks as coordinates, with a separate gauge time. The physical switching depends only on $T,X$.

For the next step, [Memory](Memory.md) computes the first variation with a strictly positive late limit. [Future](Future.md) explains why that limit controls actual sufficiently small nonlinear solutions, including the infinite future. The distinction is necessary because a result on every fixed time interval alone need not control a late-time sign.
