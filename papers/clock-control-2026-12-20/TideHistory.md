# What two crossing waves can reveal that a whole expansion history misses

[Two skies](TwoSkies.md) · [Joint theorem](JointLaw.md) · [Light across a tide](MixedWave.md) · [Exact checks](TideHistory.py) · [Results](TideHistory.txt)

Suppose observers record the entire homogeneous expansion, every light distance and the linear response to every gravitational wave in that smooth universe. Could they infer that the local law needs only the metric and its curvature to describe gravity?

**[F] Sufficiency of complete background and linear data on conformally flat regions.** Even perfect data of that kind leave a coefficient entirely free. Two waves crossing in vacuum can reveal it at second order in amplitude. At a particular crossing both first-order tides vanish, yet three freely falling pairs can detect a difference in the **sum** of their relative accelerations. This is an ideal calculation. No such detection is claimed.

## 1. A law outside the derivative restriction

Use four classical spacetime dimensions, signature $(-+++)$ as in [Two skies](TwoSkies.md), $c=1$, and $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\cdots`$. In the action

```math
 S=\frac{1}{2\kappa}\int\sqrt{-g}\,(R-2\Lambda+\lambda J)\,d^4x+S_m,\qquad
 J=C_{ab}{}^{cd} C_{cd}{}^{ef} C_{ef}{}^{ab},
```

$C$ is the Weyl tensor and $\lambda$ has units of length to the fourth power. Keep the same matter, including minimal Maxwell theory, and the same metric for all rods and clocks. Write $K_{ab}$ for the variation of the integral of $J$ with respect to $g^{ab}$ divided by $\sqrt{-g}$. Then $G_{ab}+\Lambda g_{ab}+\lambda K_{ab}=\kappa T_{ab}$. Diffeomorphism invariance gives $\nabla^a K_{ab}=0$.

**[P] On any open region with $C=0$, both $K$ and its first variation vanish.** Under $g\mapsto g+\epsilon h$ the added action starts at order $\epsilon^3$. This holds for arbitrary compact variations on the region. Thus the exact homogeneous and isotropic cosmologies of Einstein gravity, including spatially curved ones, persist. All regular linear perturbation equations agree, with the same two gravitational helicities on the usual Einstein branch. With matched matter, initial and boundary data, all background light distances, redshift drifts and all linear wave responses there coincide. Sources or paths in a separate region with nonzero Weyl curvature, nonlinear emission, independently specified primordial correlations and quantum corrections are outside this comparison.

The mechanism is established. [Anselmi, sections 2–4](https://arxiv.org/pdf/1302.7100) treats conformally flat solutions, fluctuations and black hole corrections. [Maldacena and Pimentel, section 2](https://arxiv.org/pdf/1104.2846) calculate the effect of the cubic Weyl interaction on the de Sitter graviton three-point function. Below we give a local classical test with a fixed normalization.

## 2. The first differing order in flat vacuum

Set $\Lambda=0$ here. Use two incident plane waves with common plus polarization. The first-order perturbation in $g=\eta+\epsilon h+O(\epsilon^2)$ is

$$
 h_{xx}=-h_{yy}=f(u)+b(v),\qquad u=t-z,\quad v=t+z,
$$

with all other components zero. Write $A=f''(u)b''(v)$, with primes denoting derivatives of each profile. In the coordinate order $(t,x,y,z)$ define the operator

```math
 D[A]=
 \begin{pmatrix}
 8 A_{zz}&0&0&8 A_{tz}\\
 0&-4(A_{tt}-A_{zz})&0&0\\
 0&0&-4(A_{tt}-A_{zz})&0\\
 8 A_{tz}&0&0&8 A_{tt}
 \end{pmatrix}.
```

**[P] The added equation has $K_{ab}=\epsilon^2 D_{ab}[A]+O(\epsilon^3)$.** Either incident wave alone gives zero at this order. In the overlap the total Ricci tensor of the vacuum solution through second order is

$$
 R_{ab}=-\lambda\epsilon^2 D_{ab}[A]+O(\epsilon^3).
$$

This includes the curvature quadratic in the incident fields and the linear curvature of the second-order metric. The leading Ricci signal is invariant under perturbative coordinate changes because the background and first-order Ricci tensors both vanish.

**Proof.** Represent $C_{ab}{}^{cd}$ as a matrix on ordered pairs $`a<b,c<d`$. Then $`J=8\,\mathrm{tr}(C^3)`$. For the incident fields the linear Weyl matrix has only two blocks. In the bases $(0i,iz)$ with $i=x,y$ they are

```math
 \pm\frac12\begin{pmatrix}s&-d\\d&-s\end{pmatrix},\qquad
 s=f''+b'',\quad d=f''-b'' .
```

Each block squares to $A$ times the identity. The Weyl matrix of an arbitrary test variation $q_{ab}=\delta g_{ab}$ has zero trace. Its remaining two diagonal entries for $0z,xy$ both equal $-\delta C_{0z0z}$. Hence the cubic action varied once gives $`48 A\,\delta C_{0z0z}`$ at quadratic order. The linear curvature formula, dropping transverse derivatives under the integral since $A$ depends only on $t,z$, gives

$$
 \delta C_{0z0z}=\tfrac13 q_{0z,tz}
 -\tfrac16(q_{00,zz}+q_{zz,tt})
 +\tfrac1{12}(\partial_t^2-\partial_z^2)(q_{xx}+q_{yy}).
$$

Integrate twice by parts and use $\delta g^{ab}=-q^{ab}$ at the background, counting both off-diagonal entries. This yields $D[A]$. Its trace and divergence vanish directly, giving the stated Ricci result.

There is a local metric realizing the difference to this order. Add to the Einstein second-order metric coefficient

```math
 \Delta h^{(2)}_{ab}=-\frac{\lambda}{2}D_{ab}[f'b'].
```

This is trace-free and divergence-free. Since $\Box(f'b')=-4A$, its linear Ricci tensor $-\Box\Delta h^{(2)}/2$ is exactly $-\lambda D[A]$. For compact pulse profiles this addition vanishes before overlap. This calculation is local and perturbative, with no assumption of an exact global collision solution.

**Reading.** Let both profiles be $`\sin(\omega\,\cdot)`$ near zero, smoothly cut off farther out. At $t=z=0$ both incident curvatures vanish, $A_{zz}=-2\omega^6$, and

$$
 R_{\hat0\hat0}=16\lambda\epsilon^2\omega^6+O(\epsilon^3).
$$

Use an observer initially at rest in the displayed frame. Sum the instantaneous outward relative accelerations per separation of three orthogonal, initially comoving free pairs. In the small separation limit geodesic deviation gives $-\sum_i R_{\hat0 i\hat0 i}=-R_{\hat0\hat0}$. Einstein vacuum gives zero for this sum even when the individual pairs accelerate. Reversing one incident phase flips the leading signal. The choice of minimal matter coupling is essential. A redefinition of the metric in the gravitational action must also transform the detector law.

**Finite coverage.** In the sinusoidal overlap $A=\omega^4[\cos(2\omega z)-\cos(2\omega t)]/2$. The Ricci signal above acquires a factor $\cos(2\omega z)$. A uniform average of local readings over a slab $|z|\le L/2$ gives $\sin(\omega L)/(\omega L)$ at leading order. One half-wavelength of coverage erases the average exactly at this order. For any normalized nonnegative weighting on a narrower slab with $\omega L<\pi/2$, the factor is at least $\cos(\omega L)$. Let the measured average’s absolute value plus a total error bound be $\Delta$. Include finite pair separation, matter, calibration and higher orders. Then

$$
 |\lambda|\le\frac{\Delta}{16\epsilon^2\omega^6\cos(\omega L)} .
$$

The slab must lie inside the overlap and its phase must be known. The pairs sample local curvature, with the average formed afterwards. For compact pulses a distant receiver after the overlap could miss the effect.

## 3. An exact comparison with a steady tide

Under $g\mapsto e^{2\sigma}g$, the cubic Weyl density has weight $-2$ with no derivatives of $\sigma$. Varying with compact support gives $`K^a{}_a=J`$, hence exactly

```math
 R-4\Lambda+\kappa T^a{}_a=\lambda J .
```

On a Schwarzschild trial exterior $J=96(M/r^3)^3$ in geometric units. It therefore fails the modified vacuum law for nonzero $\lambda$ and $\Lambda=0$.

For an exact vacuum example take a product of a Lorentzian and a Riemannian two-space of equal constant sectional curvature $k>0$. Here $R=4k$ and $J=32k^3/9$. The response $K$ is proportional to the metric on each factor by symmetry. The coefficients agree since for curvatures $k_1,k_2$ the scalar is $4(k_1+k_2)^3/9$, and a constant inverse-metric rescaling on factor $i$ gives coefficient $(k_i\partial_{k_i}J-J)/2$ there. Curvature is parallel, so the integrated derivative terms in the variation vanish. Thus $K_{ab}=Jg_{ab}/4$, consistent with [Hervik, Pravda and Pravdová](https://arxiv.org/abs/1707.00264). The equation reduces to

$$
 k-\Lambda=\tfrac89\lambda k^3.
$$

For fixed $\Lambda>0$ and small $\lambda$ a smooth solution exists near $k=\Lambda$ by the implicit function theorem. The de Sitter vacuum expansion fixes the same $\Lambda$ in both laws, while the product vacuum curvature differs. These are distinct allowed backgrounds. No claim is made that our sky contains such a product region.

In any measured region with $|J|\ge J_{\min}>0$, a bound $\delta$ on the absolute left side of the trace equation implies $|\lambda|\le\delta/J_{\min}$ in this model, with stress and calibration uncertainties included. This exact scalar test would miss the quadratic wave signal, which has zero trace.

## 4. The cost and the limit

One can see the failure of instantaneous curvature sufficiency even on trial fields. In the wave ansatz take both profiles to be $`(\omega\,\cdot)^3/6`$ near zero. At the crossing the metric, its first two derivatives and its curvature agree exactly with flat spacetime. Yet $K_{00}=-16\epsilon^2\omega^6$ there. This result is exact for the trial metric $\eta+\epsilon h$ because only products of first derivatives of curvature survive in the variation at that point. This comparison concerns the local operator. The earlier wave calculation gives solutions through second order.

The cubic term contains six derivatives counted across the three curvatures. Its metric equation generally reaches fourth derivatives. For example in an orthonormal frame with zero magnetic Weyl part and $`E_{ij}=C_{0i0j}=m\,\mathrm{diag}(-2,1,1)`$, the product example has $m=k/3$. For spatial perturbations varying only in time, let $H$ be the trace-free part of $\partial_t^2 h_{ij}$. At highest derivative order $\delta E=-H/4$ and the magnetic variation vanishes. Since $`J=-16\,\mathrm{tr}(E^3)`$ on purely electric fields, the term quadratic in accelerations is $`-3\,\mathrm{tr}(EH^2)`$. In coordinates $(H_{xx},H_{yy},H_{xy},H_{xz},H_{yz})$ its quadratic form has determinant $1458m^5$. All five directions survive for $m\ne0$ and none for $m=0$ in this example.

This rank measures highest time derivatives before the full constraints. It neither counts healthy particles nor establishes stability. A perturbative effective theory keeps the branch connected to Einstein gravity, with $|\lambda|\omega^4\ll1$ for the wave calculation and other corrections controlled. The unrestricted fourth-order theory has no such guarantee. The [joint theorem](JointLaw.md) excludes this derivative dependence by premise.

Finally, for any fixed perturbation order $N$, adding $J^p$ for an integer $p\ge 1$ with $3p-1>N$ leaves the conformally flat equations unchanged through order $N$ in amplitude. Its metric variation has trace $(3p-2)J^p$, so the term is genuine. A finite perturbative order cannot select a unique action within this unrestricted family. This statement concerns coefficients about conformally flat backgrounds. Access to another tide changes the question.

[TideHistory.py](TideHistory.py) checks the wave variation by direct tensor contraction for all ten test components at selected exact momenta and polarizations, the induced Ricci tensor, the spatial harmonics of the sine crossing, the acceleration form and both steady curvatures. [Results](TideHistory.txt) record algebraic checks only.
