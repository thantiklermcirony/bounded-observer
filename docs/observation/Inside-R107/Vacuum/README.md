[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R107/Vacuum/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What does the vacuum tell a single observer?

[R107](../README.md)

A comoving observer with a proper clock can distinguish the two proposed geometries even if the electric field has **zero mean**. The distinction survives in the commutator of two time averages. There is also an exact limit. Different expansion histories can give every pointlike Maxwell vacuum experiment in the class below the same statistics.

We give a one-pass qubit protocol for the two specific geometries. Its success probability exceeds **0.995** on each in the specified driven free-field model. This is an active experiment. It uses a calibrated polarization source, a coherent control and a finite region around the observer. Its added electromagnetic energy can be small compared with the background at sufficiently long scales. The energy and construction of the controlling apparatus remain separate questions.

## 1. Exactly what can be identified

Work on spatially flat, conformally Minkowski spacetime in four dimensions with unbounded space, no boundaries and $c=\hbar=6\pi G_{\rm N}=1$. Write $R(\tau)>0$ for the smooth scale factor relative to its central value and $u'(\tau)=1/R(\tau)$ for conformal time. Use a comoving worldline, orthonormal axes, the free Maxwell conformal vacuum and a common calibrated proper time $\tau$.

Each proper electric component is the conformal component multiplied by $(u')^2$. The transverse projector averaged over directions gives $2/3$ per axis. Thus the two-point function on this line is diagonal, with entry

```math
W(\tau,\sigma)=\frac{[u'(\tau)u'(\sigma)]^2}{6\pi^2}
\int_0^\infty k^3 e^{-ik(u(\tau)-u(\sigma)-i0)}\,dk
=\frac{[u'(\tau)u'(\sigma)]^2}{\pi^2(u(\tau)-u(\sigma)-i0)^4}.
```

The magnetic entries agree and mixed entries vanish by angular symmetry. Compare the four-dimensional conformal reduction in [this calculation of electromagnetic two-point functions](https://arxiv.org/pdf/1308.0276#page=3). We use rationalized Maxwell normalization.

**Equivalence criterion.** Two such experiments have identical joint vacuum laws for all proper-time smearings of the field strengths on a connected interval exactly when

$$
u_2=\frac{a u_1+b}{c u_1+d},\qquad ad-bc>0
$$

with no pole there. Equivalently they have the same Schwarzian derivative

```math
S=\{u,\tau\}=\frac{u'''}{u'}-\frac32\left(\frac{u''}{u'}\right)^2
=-\dot H-\frac12 H^2,\qquad H=\dot R/R .
```

For sufficiency the fractional linear map preserves the kernel including its boundary prescription. Locally the difference acquires the positive smooth factor $(ad-bc)/[(cu_1(\tau)+d)(cu_1(\sigma)+d)]$. The derivative factors cancel its fourth power. Gaussianity then fixes all products and the Weyl expectations. For necessity take the positive square root of $\pi^2 W$ at distinct times. Its expansion at separation $h$ is $h^{-2}+S(\tau)/6+O(h)$. Equal Schwarzians imply the stated relation because $\sqrt R$ and $u\sqrt R$ are independent solutions of $v''+Sv/2=0$. See [Matone on Schwarzian forms of cosmological equations](https://arxiv.org/abs/2110.01557).

This is an obstruction for every protocol determined only by these smeared fields, common state-independent apparatus operations and their joint laws. It excludes spatial gradients, independent geometric readings and any additional prescription for coincident local products that itself supplies metric information. For instance $R=1$ and $R=(1+c\tau)^2$ have the same vacuum data where $1+c\tau>0$. A nonzero fixed comoving electric displacement supplies extra information through a proper mean proportional to $R^{-2}$. Its normalized history would break that ambiguity.

## 2. How to get a signed signal in one pass

For one proper electric component write $X(f)=\int f(\tau)E(\tau)d\tau$. Antisymmetrize the kernel. In conformal time the commutator distribution is $-i\delta'''/(3\pi)$. Transforming the smearing to $f/R$ and integrating by parts gives

$$
[X(f),X(g)]=-\frac{i}{3\pi}\int \left[fg'''+S(fg'-f'g)\right]d\tau .
$$

Disjoint time windows commute. A formal sequence that applies the same overlapping pulses twice in reverse order would require extra access. Instead use **two orthogonal electric components of one field**. A qubit in an equal superposition controls two possible source histories. In one branch apply the vector $(f,g)$ and in the other its constant rotation $(f\cos\theta-g\sin\theta,f\sin\theta+g\cos\theta)$. In both, use the same radial spatial weight. The source is a coupling in the action to the proper electric field.

For finite smearing the interaction-picture evolution is a displacement $\exp(iX)$ times a number phase. The commutator is central, so time ordering contributes only a quadratic phase. The two branches have exactly the same such phase because rotation preserves every two-time dot product. A rotationally invariant local polarization self-energy cancels for the same reason. The exact Magnus argument for a related linear field detector is given in [equations 17–24 here](https://arxiv.org/pdf/2605.00956#page=3). We assume no independent branch-dependent controller phase. One cannot drop unrelated material phases by this argument.

In the product of the second evolution's adjoint and the first evolution the remaining phase is half their commutator. Take $y=\tau/T$, $f=DT F(y)$, $g=DT G(y)$ with

$$
F=(1-y^2)^4,\qquad G=yF\quad(|y|\le1),
$$

zero outside. Let $J$ denote the bracket integral above divided by $D^2$, and $n$ the sum of both component variances divided by $D^2$. The output qubit has populations one half and

$$
2\rho_{01}=e^{-\Gamma+i\Theta},\qquad
\Theta=-\frac{D^2\sin\theta}{3\pi}J,\qquad
\Gamma=D^2(1-\cos\theta)n .
$$

These formulas apply to the finite smearing as well, with its own $J,n$. The commutator is independent of state. The visibility uses the vacuum. A background along a known third axis does not affect either transverse component. Unknown transverse means would introduce additional phases. At fixed signal the small rotation reduces which-branch information by increasing the common drive. There is no free amplification.

## 3. Two candidate metrics

Take $L_E=A e^x/2$, $L_B=A\cosh x$, $`d\tau=L\,dx/2`$, with the same origin $x=\tau=0$, and $T=A/10$. On the unloaded histories $R=[L(x)/L(0)]^{1/3}$. In the dimensionless coordinate $y$ the two cases give

| Law | $R$ | $T^2 S$ |
|---|---|---|
| E | $(1+2y/5)^{1/3}$ | $(2/45)/(1+2y/5)^2$ |
| B | $(1+y^2/25)^{1/6}$ | $(-1/75+y^2/2250)/(1+y^2/25)^2$ |

The signs differ throughout the experiment. With derivatives now taken in $y$, the pointlike signal is

$$
J_0=-\tfrac32\int_{-1}^1 (F')^2dy+\int_{-1}^1 T^2 S F^2dy .
$$

Its values are $-4.337376735$ and $-4.372642452$ respectively. The first term is a common flat-space contribution. We keep it in the phase reference. Take

$$
D^2=42000000(1+10^{-10}),\qquad \tan(\theta/2)=10^{-5}.
$$

Then $D^2\sin\theta=840$. Use the same equatorial readout with reference $\varphi=386.57637$ radians modulo $2\pi$. The probability of the positive result is $[1+e^{-\Gamma}\cos(\Theta-\varphi)]/2$. Predict E on positive and B on negative.

The bounds below put $\Theta$ within 0.014 rad of $\varphi$ on E and $\varphi+\pi$ on B, with $\Gamma<0.00862$. Even allowing an additional 0.036 rad of phase error with this visibility bound intact, both success probabilities exceed

$$
\frac{1+(1-0.00862)(1-0.05^2/2)}2>0.995 .
$$

This is a demanding calibration. A 0.036 rad error on an unwrapped phase near 387 rad corresponds to about nine parts in $10^5$. The two profiles, duration scale and central mark are specified in advance. An arbitrary origin or uncontrolled physical time standard would define another problem.

## 4. A fixed proper radius with an error certificate

Choose the proper radius $\ell=\rho T$ with $\rho=1/2000$. In the comoving rest slice average with density $\ell^{-3}b(\mathbf X/\ell)$ in physical displacement $\mathbf X$, where

```math
b(\mathbf z)=\frac{315}{64\pi}(1-|\mathbf z|^2)_+^3 .
```

Its integral is one and each axial second moment is $1/11$. Both metrics use this same physical rule. The apparatus is centred on the reader and extends to a small ball. It cannot be treated as a strictly pointlike device for the energy estimate.

Put $s=u/T$, $ds=dy/R$, and $h=R'/R$ in $y$ units. For either $P=F,G$, the point smearing in scaled conformal time is $p_0(s)=P(y)/R(y)$. The Fourier factor of the ball averages over the displacement along the wave direction. Consequently the exact effective smearing $p$ is the average of

```math
s_z=s+\frac{z}{R},\qquad d_z=1-zh,\qquad
p_z(s_z)=\frac{P(y)}{R(y)d_z},\qquad z=\rho\,\mathbf z\cdot\widehat{\mathbf k}.
```

Here $s_z$ is a monotone change of variables, $`ds_z=d_z\,dy/R`$. The average uses $b(\mathbf z)d^3z$ and is direction independent. Apply this construction to $F,G$ and call the results $p,q$. With primes in $s$ units,

```math
J=-\int p' q''\,ds,\qquad
n=\frac1{6\pi^2}\int_0^\infty k^3(|\widehat p|^2+|\widehat q|^2)dk
\le\frac{\|p'\|_2\|p''\|_2+\|q'\|_2\|q''\|_2}{6\pi}.
```

The last step is Parseval and Cauchy–Schwarz. To bound the radius correction, differentiate the pushforward at a **fixed output coordinate** twice in $z$. This yields $\partial_{s_z}^2[P/(R^3d_z)]$ as a function of $s_z$, as is seen by testing against a smooth function. Taylor's linear term averages to zero. For orders $j=1,2$ the error in the corresponding derivative norm is bounded by

```math
\frac{\rho^2}{22}\sup_{|z|\le\rho}
\left\|\left(\frac R{d_z}\partial_y\right)^{j+2}\frac{P}{R^3d_z}\right\|_{L^2(ds_z)} .
```

The two suprema are below 340 and 3800. The rational calculation in **check.py** verifies them as follows.

1. Bernstein coefficients on 32 subintervals bound derivatives of both polynomials through order four by $(1,2,8,40,400)$. Extension by zero has a bounded fourth weak derivative since the first three derivatives vanish at the endpoints.
2. In either geometry $R,1/R\le6/5$ and $|h^{(j)}|/j!\le (2/9)(2/3)^j$, directly from the rational formula for $h$. For B use $h=y/[3(25+y^2)]$ and its two simple poles. Majorize Taylor coefficients in absolute value up to degree four using $R'=hR$, $(R^{-3})'=-3hR^{-3}$ and $d_z^{-1}=1+zhd_z^{-1}$. The script uses $|z|\le1/1000$ in this step.
3. Repeat polynomial differentiation and multiplication by the majorant for $R/d_z$, dropping one degree each time. The constant term bounds each derivative pointwise. Multiply by the square root of the support length, at most $\sqrt{2(6/5)(1+0.001\cdot2/9)}$.

Thus the two derivative errors are below $0.000004$ and $0.000044$. At zero radius the derivatives are $P'-hP$ and $R(P''-hP'-h'P)$ with derivatives of $P$ in $y$. Integrating the polynomial squares and including the radius errors gives norm bounds $(2.1,7.5)$ for $p$ and $(0.85,4.2)$ for $q$. In particular $|J-J_0|<0.00011$. The script encloses the rational Schwarzian integrals using 33 terms of $(1+v)^{-2}$ with an absolute tail bound. The remaining probability checks use rational bounds on $\pi$ and elementary inequalities. See **results.txt** for the replay.

## 5. How much energy is driven into the field?

There are two costs. The late radiated proper energy is

```math
\frac{2\times10^7}{T}<E_{\rm late}=\frac{D^2}{6\pi T R_{\rm exit}}(\|p''\|_2^2+\|q''\|_2^2)<\frac{2\times10^8}{T}.
```

Evaluate this on the exit slice, just after switching off. The expression follows by weighting the photon number spectrum by physical frequency. For the lower bound the effective time profiles lie in a common interval of length less than 2.41 in $s$ units. Poincaré's inequality on $p'$ gives $`4.33<|J|\le(2.41/\pi)\|p''\|_2\|q''\|_2`$.

The excess energy lies inside a physical ball of radius $3T$ at exit by finite propagation, since $R_{\rm exit}(\Delta u+\ell/\min R)<3T$. The reference stiff density there is at most $1/(0.7A)^2$, so that ball contains less than $2.4T$ of the original homogeneous energy. **At the old scale $A=1$, $T=0.1$, this particular experiment would overwhelm its own background.** A flat fixed-background computation at that scale cannot establish physical feasibility.

During contact the near field also matters. In comoving spatial coordinates $\mathbf x$ the polarization in the conformal Maxwell action is, up to a constant rotation,

```math
\mathbf J(u,\mathbf x)=\frac{DT R^2}{\ell^3}
 (F(y),G(y),0)\,b(R\mathbf x/\ell).
```

The retarded classical fields $\Psi=(\mathbf E,\mathbf B)$ in conformal units start at zero. Their Maxwell evolution has forcing $-\partial_u\mathbf J$ in the electric equation, including the longitudinal response. Spatial $L^2$ energy estimates by free propagation give

```math
\|\Psi\|_2\le\int\|\partial_u\mathbf J\|_2du<6DT\,\ell^{-3/2},
\qquad
\|\Delta\Psi\|_2\le\int\|\partial_u\Delta\mathbf J\|_2du<200DT\,\ell^{-7/2}.
```

For the first bound use $`\|b\|_2<0.84`$, $`\|(2+\mathbf z\cdot\nabla)b\|_2<1.33`$ and the scale factor $R^{1/2}$ after spatial rescaling. For the second use $`\|\Delta b\|_2<15`$, $`\|(4+\mathbf z\cdot\nabla)\Delta b\|_2<73`$ and $R^{5/2}$. The integrals of the Euclidean lengths of the pulse vector and of its derivative in $y$ are each below four by direct integration or total variation. The script verifies the radial norms.

Fourier Cauchy–Schwarz with multiplier $(1+\ell^2|\mathbf k|^2)^{-1}$ bounds the pointwise field by $`(\|\Psi\|_2+\ell^2\|\Delta\Psi\|_2)/\sqrt{8\pi\ell^3}`$. In each branch the excess free-field energy density over vacuum is the coherent classical value. Uniformly through contact,

$$
\Delta\rho_{\rm EM}=\frac{|\Psi|^2}{2R^4}
<\frac{1800 D^2}{\rho^6 T^4}.
$$

For the reference stiff source $V=q_{\rm scalar} L$, the prescribed density $1/L^2$ is at least $1/(104T^2)$ throughout contact. At **$A=10^{21}$**, so $T=10^{20}$, the additional electromagnetic density is below $6\times10^{-8}$ of that reference density. Increasing the duration together with the geometric scale dilutes the generated field. The ratio bound falls as $T^{-2}$.

This comparison bounds field energy in the prescribed driven solution. It does not bound the stress of the polarization material, synchronize a spatially extended quantum control, prove that the inferred metric solves a coupled field equation, or include metric fluctuations. A single qubit conditionally driving an entire ball is an ideal coherent control. Implementing it causally would require locally available controls or a distributed prior preparation, and a return path for the result. Extra causal margins would be needed beyond the contact endpoints.

The pointlike equivalence theorem and the finite-radius decision answer different questions. The first limits what can be learned from vacuum data on a line. The second converts a difference already visible on that line into a binary record with explicit field costs. It uses controlled emission and vacuum coherence. It does not read a passive classical number hidden in empty space.
