# An expanding clock with two distinct wave arrivals

Daniel John Murray · Bounded Observer programme · R92 · Constructive example

[Overview](../README.md) · [Try it](../Demo/index.html) · [Inequality](../Sound/README.md) · [Perturb the preparation](../Neighbour/README.md) · [Checks](check.py) · [Results](results.txt)

**An expanding solution exists if the fastest disturbance sets the signal boundary and slower signals are allowed.** The clock and the rods are made from the same four fields. A disturbance injected into the clock couples to both longitudinal waves. Their speeds in light units are one and two thirds. This construction answers an existence question in a prescribed relativistic theory. It adds an interaction and a density law. Neither follows from the finite comparison rule alone.

## 1 · Build one local action

Write $\chi$ for three material labels valued in a unit spatial target with metric $\gamma$, and $\alpha$ for a phase. Use a local orthonormal target frame to define the positive spatial Gram matrix $B^{ij}=g^{\mu\nu}\partial_\mu\chi^i\partial_\nu\chi^j$. Work where the gradients span a spacelike three-plane. Define

$$
b=(\det B)^{1/6},\quad n=\text{future unit vector annihilating the three gradients},
\quad y=n^\mu\partial_\mu\alpha,\quad
Y^2=g^{-1}(d\alpha,d\alpha)+y^2.
$$

Here $Y^2$ is the squared spatial clock gradient in the material rest frame. Choose an energy function $\rho(b)$ with $W=b\rho'(b)/3>0$. Define

$$
c_a^2=\frac{b\rho''/\rho'-2}{3},\quad
K=\frac W{b^2},\qquad G=K/2,\qquad
T=K\left(\frac5{12}-\frac34c_a^2\right).
$$

Take the local scalar Lagrangian

```math
\boxed{\mathcal L=-\rho(b)+\frac K2(y-b)^2-\frac G2Y^2
 -\frac{T}{4b^2}\left[\mathrm{tr}(B^2)-\frac13(\mathrm{tr}\,B)^2\right].}
```

Include the Einstein gravitational action with reduced Planck mass $M_{\rm Pl}$. An additive constant in $\rho$ acts as vacuum energy. This particular derivative interaction is a choice designed to attain the speed inequality. It goes beyond the additive quadratic cost used as the entire field law in the earlier programme. Turning the operator cost into this collective action remains an open derivation.

## 2 · A solution, including the force balance

Use a closed FLRW metric $-dt^2+a^2\gamma$ with $\gamma$ the unit three-sphere metric. Take $\chi$ to be the spatial identity and $\alpha=\eta+\mathrm{constant}$ with $d\eta=dt/a$. Then $B=b^2I$, $b=1/a$, $y=b$ and $Y=0$. All three correction terms and their first variations vanish. The charge current of the phase is zero. The spatial label equation is the one for $-\rho(b)$, satisfied by the homogeneous rest configuration. Equivalently the resulting stress is homogeneous and conserved, which implies all four field equations by the diffeomorphism identity since the four gradients are independent.

The exact background equations are

$$
p=W-\rho,\qquad H^2=\frac{\rho}{3 M_{\rm Pl}^2}-b^2,\qquad
\dot H=b^2-\frac W{2M_{\rm Pl}^2}.
$$

On any expanding branch of the first equation for $H$ the second follows by differentiation. Zero shift charge gives the desired motion. For homogeneous initial data with nonzero conserved charge per comoving volume $Q$, $y=b+Q/(a^3K)$. Thus exact agreement still needs an initial condition. A vanishing current is not a general ground-state or attraction argument.

For illustration choose

$$
\rho=\rho_\Lambda+D b^3+F b^4,\qquad D,F\ge0,\quad D+F>0.
$$

Then $0\le c_a^2\le1/3$ and $W=Db^3+4Fb^4/3$. The last two terms scale like pressureless matter and radiation in the expansion equation. Their response to perturbations is different from the usual independent matter components.

## 3 · Derive the two arrivals

Freeze the coefficients at one event. In physical axes let $\pi$ perturb the phase and $\mathbf u$ the labels. At first order $\delta y=\dot\pi$, $`\delta b=\mathrm{div}\,\mathbf u/3`$. To second order $Y^2=|\nabla\pi-\dot{\mathbf u}|^2$. The traceless part of $\delta B$ is $b$ times the traceless symmetrized gradient using the sum of the two transposed terms, without a half.

The density term supplies label kinetic coefficient $K$, longitudinal stiffness $Kc_a^2$ and zero transverse stiffness. The clock-rate square contributes $`K(\dot\pi-\mathrm{div}\,\mathbf u/3)^2/2`$. The spatial clock term subtracts $G$ from the label kinetic coefficient and supplies the mixing $G$. The shear term adds $4T/3$ longitudinal and $T$ transverse stiffness. Thus in [the local convention](../Ward/README.md)

$$
R=K/2,\qquad M=G-K/3=K/6,\qquad
L=K c_a^2-K/9+4T/3=4K/9.
$$

The longitudinal speeds squared solve

$$
(q-1/2)(q-8/9)-q/18=(q-1)(q-4/9)=0.
$$

Both transverse speeds squared are $T/R=5/6-3c_a^2/2$, between $1/3$ and $5/6$. The kinetic and gradient energies are positive on the specified solution. The calculation is for the principal part. It does not establish global or finite-wavelength stability. In particular [the unmodified action admits faster waves on nearby configurations](../Neighbour/README.md).

The diagonal clock propagator, apart from a common normalization and for $q=\omega^2/k_{\rm phys}^2$, is

$$
\frac{q-8/9}{(q-1)(q-4/9)}
=\frac{1/5}{q-1}+\frac{4/5}{q-4/9}.
$$

Both residues are nonzero. They are spectral coefficients. Detector pulse heights require a source and receiver model. On a direct path of comoving length $\chi_0$ with other paths excluded, a sharp excitation of both modes has characteristic arrivals at $\Delta\alpha=\chi_0$ and $3\chi_0/2$. The same phase tracks the fastest front. For the inverse calculation $f=1$, $w=5/9$ and the speed split attains the lower bound exactly. The calibrated time units and the clock orientation are those of the R91 comparison.

## 4 · What the same example gets right and wrong

Take $F=0$ and a common comoving acoustic ruler. In [the data convention](../Sky/README.md) a closed member of this action's backgrounds has

$$
(Hr_d)^2=0.00080692-10^{-6}(1+z)^2+0.00034151(1+z)^3,
\qquad r_d/a_0=0.001.
$$

The negative quadratic coefficient is exactly the required curvature term. A separate [replay](results.txt) using the Sky covariance and rational quadrature routines bounds its squared residual by **10.296389** for all 13 archived summaries. In the integration range $F_H=(H r_d)^2>0.001$, $`0<y F_H'/F_H<3`$ and $`0<y^2F_H''/F_H<6`$ for $y=1+z$. These direct polynomial inequalities give $|(F_H^{-1/2})''|<320$ as required for the enclosure.

The coefficients were chosen using these data. This is a background feasibility check with an external acoustic ruler and the usual metric redshifts. The action has no baryon or photon sector to generate and read that feature. In fact **the aligned phase alone cannot see ordinary redshift by comparing frequencies**. [Operational measurements](../Readout/README.md) study this limitation directly.

The pressureless term has $c_a^2=0$ yet the dynamic shear modulus is $\mu=5W/12$. Even the slower longitudinal mode has speed $2/3$. On scales well inside the horizon the principal restoring term scales as the squared physical wavenumber, whereas the cosmological gravitational terms do not. This is a poor candidate for a component that clusters like cold dust. Background agreement supplies no agreement with growth, lensing or the microwave sky.

The [code](check.py) computes second derivatives from the covariant action using rational truncated Taylor series at 24 backgrounds. It checks the coefficients, speeds and residues independently of the displayed perturbation derivation, then computes the distance enclosure. The [neighborhood audit](../Neighbour/README.md) tests the limits of using these background results.
