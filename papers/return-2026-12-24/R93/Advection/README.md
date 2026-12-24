# A clock can ride the dust without sending a wave

[Overview](../README.md) · [Growth](../Growth/README.md) · [Counterflow obstruction](../Neighbour/README.md) · [Calculation](check.py) · [Results](results.txt)

**Removing all spatial clock cost gives exact geodesic dust with an independent clock on each worldline.** Arbitrary spatial phase gradients then cost no energy and carry no current. An observer attached to one label can compare the moving phase with a small, initially stationary pointer. This requires extra degrees of freedom. Nothing in this branch transmits a tick between labels.

## 1 · Exact nonlinear motion in material coordinates

Use the number current $N^\mu=nU^\mu$ and proper-time rate $y=U^\mu\partial_\mu\alpha$ of [Growth](../Growth/README.md). Assume a prescribed material volume form, three independent spacelike label gradients, $n>0$, $f''(y)>0$ and positive energy per label $\varepsilon(y)=yf'(y)-f(y)$. Set

$$
L=n f(y)
$$

**exactly**. In particular the coefficient $G$ and all higher spatial clock terms vanish. The symmetry $\alpha\mapsto\alpha+h(\chi)$ allows an independent, constant origin on every trajectory. In a local chart the spatial derivatives of $h$ can change the entire transverse gradient at any event. Where one clock is compared with another on the same trajectory, their common choice of origin should be changed together.

Let $a$ denote the labels, $`dN=\lambda(a)\,d^3a`$ their number and $x=X(t,a)$ the flow in a spacetime chart with time coordinate $t$. Write $J_X=\det(\partial X/\partial a)>0$ and $U^0=dt/d\tau$. Before loss of invertibility,

```math
n(t,X)=\frac{\lambda(a)}{\sqrt{-g(t,X)}\, U^0 J_X},
\qquad
\int\sqrt{-g}\,L\,d^4x=\int dN\int f\left(\frac{d\alpha}{d\tau}\right)d\tau.
```

Thus $q(a)=f'(y)$ is conserved along each line. Strict convexity fixes $y=m(a)$ there and

$$
\alpha(t,X)=\alpha_0(a)+m(a)\int_{t_0}^{t}\frac{dt'}{U^0(t',X(t',a))}.
$$

For a rotor this equation holds modulo $2\pi$. To vary the trajectory at fixed momentum subtract $`q\,d\alpha`$ in the worldline action. The reduced action is $`-\int dN\int\varepsilon(m(a))\,d\tau`$. Each trajectory is geodesic, including when $m$ varies sharply between labels. Simply substituting a fixed rate before varying would give a different coefficient.

Equivalently the covariant currents and stress are

$$
J^\mu=qN^\mu,\qquad
T^{\mu\nu}=n\varepsilon(m)U^\mu U^\nu,\qquad
\nabla_\mu N^\mu=\nabla_\mu J^\mu=\nabla_\mu T^{\mu\nu}=0 .
$$

These follow from the metric variation in Growth at $G=0$, number conservation, the advected charge and the geodesic equation. No irrotationality, globally synchronous time or homogeneous expansion is needed. A tilted phase is a different choice of origins and/or a history of different local rates. There is no second material velocity.

**Exact gravitational ambiguity.** Given any regular positive-density dust solution $(g,U,\rho)$ and any permitted smooth $m(a)$, set $n=\rho/\varepsilon(m(a))$. Then $nU$ is conserved. Choose the initial label measure to give this density and transport the labels. Integrate the phase as above. All of these solutions have precisely the same gravitational stress, including beyond linear order. This degeneracy uses freedom in the number measure. Independent measurements of $n$ and $\rho$ can fix $m$ on a positive-rate branch since $\varepsilon'=y f''>0$ there. They still do not determine the phase origins.

## 2 · What is left of the characteristics?

Freeze coefficients in material rest axes with $\partial_i\chi^I=A^I_i$ and $\partial_\mu\alpha=(y,p)$ for any spatial vector $p$. Use a rank-one variation $s(Au,\pi)\otimes(-c,e)$ where $e$ is unit and $u$ is a three-vector. For $\sigma=e\cdot u$,

$$
N_s^2=(1+s\sigma)^2-s^2c^2|u|^2,\qquad
n_s=nN_s,\qquad
y_s=\frac{(1+s\sigma)y+sc(p\cdot u-\pi)}{N_s}.
$$

Differentiating twice gives

$$
\mathcal Q=c^2\left[W|u|^2+K(p\cdot u-\pi)^2\right],
\qquad W=n\varepsilon(y),\quad K=n f''(y).
$$

The matrix determinant is $W^3 K c^8$. Every material characteristic has speed zero relative to the matter. The [nonreal counterflow pair](../Neighbour/README.md) requires $G>0$ and cannot be continued to this case by dividing through by $G$. The light-speed clock wave also disappears.

Real repeated roots alone are insufficient for a well-conditioned evolution in every formulation. In a flat fixed metric about uniform resting dust, the Eulerian principal equations contain

```math
\partial_t\delta v=0,\qquad
\partial_t\delta n=-\bar n\,\nabla\cdot\delta v,\qquad
\partial_t\delta q=0.
```

A longitudinal Fourier perturbation gives $`\delta n(t)=\delta n(0)-it\bar n\, k\cdot\delta v(0)`$. This is a Jordan block and costs one spatial derivative of velocity in an equal-order density estimate. In material coordinates the worldlines satisfy ordinary geodesic equations for a given smooth metric. Recovering density differentiates the flow map and requires $J_X>0$. These observations supply no strong hyperbolicity claim for the full coupled gravitational equations in an arbitrary gauge.

A concrete flat-space example in a prescribed Minkowski metric uses labels $(a,b,c)$,

$$
X=(a-0.4t\sin a,\ b+0.2t\sin a,\ c),\quad
\lambda=1+0.1\cos(2a),\quad m=1+0.2\cos b .
$$

The velocities are subluminal with transverse shear. Here $J_X=1-0.4t\cos a$ and the first caustic occurs at $t=2.5$. At $a=0$ the rest density grows from $1.1$ to $27500$ by $t=2.4999$. A phase shift $7\sin(a+b)$ leaves this unchanged. The [replay](results.txt) checks all six current and stress divergences through the inverse map. This is a test of the matter equations in a fixed geometry. The self-gravitating shell-crossing example in [Growth](../Growth/README.md) also applies to this branch. Multiple particle streams may be followed individually past a crossing in a given regular metric, but a single velocity and a smooth inverse label map generally cease to exist.

## 3 · A weak local comparison that keeps the stress pressureless

An absolute phase at one event is absent from the shift-invariant data of the single free rotor. A phase **difference** accumulated on a trajectory makes sense. To exhibit an autonomous local comparison, equip a small tagged subset of labels with a second rotor $\beta$ on the same trajectory. It begins at rest and requires no independent drive. For a tagged label use

$$
L_{\rm line}=\frac I2\dot\alpha^2+\frac J2\dot\beta^2
-\epsilon[1-\cos(\alpha-\beta)]-M,\qquad I,J,\epsilon>0,\quad M\ge0 ,
$$

where dots mean proper-time derivatives. The common shift of the two angles remains a symmetry. This is a local extension of the quadratic case. No strain, neighboring phase or time-dependent switching enters. A tag is a fixed material property, so the interaction stays on its own trajectory. Start at $\theta=\alpha-\beta=0$, $\dot\alpha=m>0$, $\dot\beta=0$. The total momentum is $I m$ and the total energy per tag is $M+I m^2/2$. Since this line energy is constant and the line action depends on its path only through proper time, its spacetime equation is again geodesic with that mass. In the ideal model $M=0$ the gravitational source is exactly unchanged. A nonzero added rest energy contributes the tag density times $M$.

With $\mu=IJ/(I+J)$ and $A=4\epsilon/(\mu m^2)$, the relative phase obeys

$$
\dot\theta^2=m^2(1-A\sin^2(\theta/2)),\qquad
\dot\beta=\frac I{I+J}(m-\dot\theta),\qquad
m-\dot\alpha=\frac JI\dot\beta .
$$

For $`0<A<1`$ the pointer speed has one maximum per relative revolution. The time between maxima and the exact disturbance bounds are

$$
T=\frac4m\int_0^{\pi/2}\frac{dx}{\sqrt{1-A\sin^2 x}},
\qquad \frac{T}{2\pi/m}=1+\frac A4+O(A^2),
$$

$$
\frac{\max\dot\beta}{m}=\frac I{I+J}(1-\sqrt{1-A}),\qquad
\frac{\max|m-\dot\alpha|}{m}=\frac J{I+J}(1-\sqrt{1-A}).
$$

At $A=1$ the pointer approaches the unstable relative angle asymptotically. For $A>1$ the motion librates, so the revolution count fails. A fixed apparatus must use a rate range above $2\sqrt{\epsilon/\mu}$. If a calibrated peak speed is available then $B=(1+J/I)\max\dot\beta$ gives the initial rate $m=(B^2+4\epsilon/\mu)/(2B)$ without truncating the period expansion.

For $A=0.04$, $J/I=10^{-3}$ the period exceeds the free period by about $`1.02\%`$. The peak pointer speed is $`2.0184\%`$ of $m$ while the clock rate changes by at most $`0.002019\%`$. The comparison period and the clock rate have different errors. Small rate error can also accumulate over many cycles.

**A visible local response has a cost.** At fixed $A$, taking $J/I\to0$ at fixed $I,m$ also reduces $\epsilon$ in proportion to $J$. A finite angular-speed excursion survives, but the pointer momentum and available kinetic energy vanish. Indeed $J\max\dot\beta=I\max|m-\dot\alpha|$ exactly. A fixed positive momentum resolution therefore puts a lower bound on the disturbance. Diluting the tags reduces their mean added energy, without improving any individual readout. No irreversible record, photon, distant receiver or zero-cost quantum measurement follows from this classical pointer. A local signal is possible with the stated comparator and resolution. Recording and communicating it require further physics.

## Replay

Run **python -B check.py** with NumPy. The replay differentiates the inhomogeneous flow by complex steps, checks the full tilted principal form for an anharmonic rotor and independently integrates the two rotor equations against the period integral and peak-speed predictions. All numbers are illustrative.
