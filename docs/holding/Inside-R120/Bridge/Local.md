[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R120/Bridge/Local.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Give the expansion reading a physical carrier

[The coupling test](README.md) · [Numerical integration](../../../../papers/records-2026-12-25/Inside-R120/Bridge/local.py) · [Output](../../../../papers/records-2026-12-25/Inside-R120/Bridge/local.txt) · [Interactive curves](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R120/index.html)

What part of the apparatus tells an observer that the volume has grown by $e^2$? A local scalar density made of three material gradients can label that event. It costs energy. This note includes the energy in the constraint and checks whether it erases the separation in the [finite decision](README.md).

## 1. A locally defined density

On the unit coordinate three-torus introduce three periodic scalar fields $Z^i$ of period one with action contribution

```math
 -\frac{\epsilon}{2}\int\sqrt{-g}\sum_i g^{\mu\nu}\partial_\mu Z^i\partial_\nu Z^i\,d^4z,\qquad \epsilon>0 .
```

Use one unit of winding along each coordinate, $Z^i=z^i$ modulo one, with zero temporal momenta. This solves the field equations in a homogeneous isotropic metric. The three contributions sum to isotropic stress, with energy density $3\epsilon/(2a_{\rm FRW}^2)$ and pressure $-\epsilon/(2a_{\rm FRW}^2)$. The local invariant

```math
 J=\sqrt{\det [g^{\mu\nu}\partial_\mu Z^i\partial_\nu Z^j]_{ij}}=1/V
```

therefore marks $`u=\log(J_*/J)`$. Equivalently $J$ is the norm of the current dual to the wedge of the three gradients. The ratio is insensitive to a constant rescaling of the labels. This equality assumes the specified uniform winding, homogeneous geometry and fixed comoving domain. A varying field density in a general inhomogeneous world need not determine its total volume.

The fields add $3\epsilon V^{4/3}$ to the constraint after multiplication by $2V$. Their zero modes can have sharp zero momentum, since only the gradients enter the marker. The winding configuration and its stress are retained in the truncation. No fluctuations of the inhomogeneous modes are quantized.

## 2. An exact expanding reduced evolution

Use the same incoming angular sector and well as before. Set $C=\sqrt{2/(3\kappa)}$. Solve classically for the expanding momentum first and quantize the positive Hamiltonian in $u$. Then

```math
 i\partial_u\Psi=C\sqrt{H+3\epsilon V_*^{4/3} e^{4u/3}}\ \Psi .
```

The added term is a scalar on the matter Hilbert space. Generators commute at all settings. In the exact packet formula replace $x\omega(p)$ by

```math
 \phi(p,u)=C\int_0^u\sqrt{p^2+b^2+3\epsilon V_*^{4/3}e^{4s/3}}\,ds .
```

Initialize at $u=0$ with the specified scattering coefficients and phases. This is a common initial state for both candidate couplings. The experiment assumes the preparation can be supplied. Its small spatial tails are part of the calculation.

Take $`V_*=\epsilon=1`$, $\lambda=1000$, $b=2\lambda$, $q=p/\lambda\in[1.9,2.1]$ and $0\le u\le2$. The derivative with respect to $q$ of the phase, divided by $\lambda$, integrates the speed
$$
 \frac{C q}{\sqrt{q^2+4+3 e^{4u/3}/10^6}} .
$$
Over the whole interval $3e^{4u/3}<48$. For $\kappa=0.8$ this speed stays in $[0.6287,0.6611]$ and for $\kappa=0.4$ in $[0.8891,0.9349]$. The earlier second-moment bound applies directly to the integrated phase by bounding its derivative about the midpoint of each bracket. At $`J/J_*=e^{-2}`$ and $R=1.54$, the first probability is at most 0.018104 and the second at least 0.168019. Both allow an additional absolute error of 0.00001 before reaching the more conservative thresholds of 0.019 and 0.168. The [calculation](../../../../papers/records-2026-12-25/Inside-R120/Bridge/local.py) checks the inequalities by rational arithmetic, then computes the two simulated curves by spectral synthesis. At $u=2$ the probabilities are approximately 0.00000368 and 0.20011231.

## 3. Check the second-order equation separately

Quantizing the quadratic constraint first produces a different problem. A time-dependent square root cannot just be factored through a derivative. For comparison, use the same ordering in $u$ and consider each continuum mode on the finite interval from 0 to 2,
$$
 y''+\Omega(u)^2 y=0,\qquad
 \Omega=C\sqrt{p^2+b^2+3e^{4u/3}} .
$$
Specify a unit expanding incoming wave at 0 and zero incoming contracting wave at 2 in instantaneous flux-normalized coordinates. Count exit to either side. This is a **two-boundary scattering prescription**. The second boundary condition does not follow from the quadratic constraint.

As in the [transfer calculation](../Meter/Scale.md), take amplitudes $(\sqrt{\Omega}y\pm i y'/\sqrt\Omega)/2$. Removing the diagonal phase $\exp(\mp i\int\Omega)$ leaves a generator of norm $|\Omega'|/(2\Omega)$. Its integrated norm is
$$
 I=\tfrac12\log\frac{\Omega(2)}{\Omega(0)}
 <\frac{45}{4\cdot7.61\cdot10^6}<1.5\times10^{-6}.
$$
The transfer matrix differs in operator norm from pure phase transfer by at most $e^I-1$ by the iterated integral expansion. If its first row is $(\alpha,\beta)$, the second is $(\bar\beta,\bar\alpha)$ and $|\alpha|^2-|\beta|^2=1$. With the stated boundary data the forward amplitude is $1/\bar\alpha$. Its distance from $e^{-i\int\Omega}$ is at most $e^I-1$ because $|\alpha|\ge1$. The backward amplitude is bounded by the same number.

The estimate is uniform on the prepared band. In the flux-normalized output channel apply the same matter projection at the final boundary, counting any return to the initial side as failure. Both forward vectors have norm at most one. Thus the change in projected probability is at most $2(e^I-1)<10^{-5}$. The finite decision bounds survive also in this separately stipulated model. A general physical inner product or boundary condition for quantum gravity has not been selected.

## 4. What has been paid for

The density, the reference angles, and the clock now all contribute to gravity. The record and the event identifying when to inspect it can be specified by fields at one location in the symmetry-reduced model. The projected probability remains an observable evaluated at the specified event. An automatic latch that compares densities, amplifies the flag, and keeps a later classical record is additional apparatus. The ideal scan theorem presumes an autonomous dispersion and is **not** asserted for the loaded dynamics above. This note only transfers the finite decision. No observational precision or experimental accessibility follows from the numerical choice of units.
