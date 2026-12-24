# When the clock and the light wave both slow down

Daniel John Murray · Bounded Observer programme · R92

[Guide](../README.md) · [Medium](../Medium/README.md) · [Free model echoes](../Radar/README.md) · [Quantum comparison](../Rotor/README.md) · [Lean](Readout.lean) · [Replay](results.txt)

## 1 · A hidden assumption in the astronomical comparison

A comoving receiver measures a freely propagating short light wave of conserved comoving wavenumber $k$ at metric frequency $k/a$. If the receiver counts cycles against a material phase with $d\alpha/dt=y$, it obtains a frequency proportional to $k/(ay)=k/r$. A signal calibrated to that phase at emission has an apparent redshift factor **$r_{\rm rec}/r_{\rm em}$** against the same phase standard at reception. The metric factor would instead be $a_{\rm rec}/a_{\rm em}$.

The two agree for a constant proper-time frequency standard. In the locked model $r=1$ the phase comparison gives **one at every epoch**. A free quadratic phase with $r\propto a^{-2}$ would even reverse the usual direction of the shift.

A model in which all emitters and receivers use only the aligned phase as their frequency standard fails to account for the nonzero spectroscopic redshifts used by [the distance test](../Sky/README.md). Passing that conditional test assumes another physical calibration. Deriving atomic transitions and their relation to the material record is essential. The alternative local record below reveals the scale-factor ratio under specified assumptions. It does not supply a spectrum of atoms.

## 2 · Follow a weak wavefront

In the [explicit expanding medium](../Medium/README.md), take a radial front in the slow longitudinal mode, with speed $v=2/3$. Use conformal time $\eta$ and radial angle $\chi$ on the unit sphere with $0<\chi<\pi$. Work in the linearized equations about exact lock. Let $(\pi,u)$ perturb the phase and the radial label, using local orthonormal target components. For an outgoing wave their polarization is proportional to $(1,-1/2)$ since

$$
(v^2-1/2)\pi-(v/6)u=0,\qquad
(v^2/2-4/9)u-(v/6)\pi=0 .
$$

The incoming polarization flips the second component. A useful local scalar is $y/b$ formed from the label gradients. Its background value is constant so the first variation is unchanged by a coordinate perturbation. If the fields are continuous with a jump in their first normal derivative, the jump in this scalar is

$$
\left[\delta(y/b)\right]
=\left[\partial_\eta\pi-\tfrac13\partial_\chi u\right]
=\tfrac34[\partial_\eta\pi].
$$

The $u\cot\chi$ term from the radial divergence is continuous. A continuous metric gives no jump term either. On the inward leg the two changes of sign cancel. This is a response of the phase relative to the rods. Operational use requires trusted access to this gradient comparison.

## 3 · Why propagation changes the reading

Let $Z$ be the jump just calculated. The time-dependent factor multiplying all the longitudinal two-derivative terms in radial conformal coordinates is

$$
\mathcal B=a^2K=f W a^4.
$$

The factor $a^4$ is the volume element and $a^{-2}$ converts the two derivatives. For this particular medium $f=1$. In the radial action the other geometrical factor is $\sin^2\chi$.

To check the transport law, change coordinates on either leg to $(\xi,\chi)$ with $\xi=\eta\mp\chi/v$ constant along the front. The self-adjoint linearization has divergence principal term $\partial_\mu(A^{\mu\nu}\partial_\nu)$ with $A^{\mu\nu}=(A^{\nu\mu})^\top$. Additional first-derivative matrices are skew in the two field labels after writing the principal term in this form. At the front take the jump and contract on the left with the constant polarization $e$. The term involving an unknown second normal derivative vanishes by $e^\top A^{\xi\xi}=0$. The skew first-derivative part has zero contraction with $e$ twice. Since the characteristic is simple, $e^\top A^{\chi\xi}e$ is a nonzero constant times $\mathcal B\sin^2\chi$ and $e^\top A^{\xi\xi}e$ is identically zero. Metric perturbations enter the matter equation through at most first derivatives. In wave gauge the slow front is noncharacteristic for the metric, so a continuous metric perturbation has no first-derivative jump there in the absence of surface stress. This is why the slower front is used.

Writing $`B_*=\mathcal B\sin^2\chi`$, the contracted equation is $`2B_*\,dZ/d\chi+(dB_*/d\chi)Z=0`$ along each leg. Hence $`B_*Z^2`$ is transported. This is an amplitude statement for a weak discontinuity. It does not assume conserved photon number.

## 4 · A measurement from one returning pulse

Assume a fixed radial path and a comoving reflector of unit slow-mode gain, with no mode conversion, and the same calibrated receiver before and after. The area factor cancels on returning to the launch station. For the density $\rho_\Lambda+D b^3+F b^4$,

$$
\boxed{\frac{Z_{\rm em}^2}{Z_{\rm rec}^2}
=\frac{\mathcal B_{\rm rec}}{\mathcal B_{\rm em}}
=\frac{D a_{\rm rec}+4F/3}{D a_{\rm em}+4F/3}.}
$$

* **Dust-shaped density, $F=0$.** The squared jump ratio gives the metric redshift factor directly. A synthetic example with magnitudes $0.900$ and $0.750$, each within $0.001$, puts it between $1.432$ and $1.448$. The local comparison of frequencies still gives one.
* **Radiation-shaped density, $D=0$.** The jump and frequency ratios are both one for any expansion on this branch. Equal phase travel times, a constant jump and unchanged apparent colour do not establish static geometry.
* **Mixture.** A single jump ratio does not separate $D a$ from the constant radiation term. A drifting detector gain can mimic a changing $\mathcal B$. An independent [recoil test](../Rotor/README.md) would compare the same combination under different apparatus assumptions.

The ratio concerns the energy function of this material. Another independent gravitational component could affect $a$ without entering $W$. The cubic and quartic corrections of [the neighboring-state calculation](../Neighbour/README.md) vanish through second variation on the exact background, so the linear transport calculation is unchanged. Finite waves can interact and spread. The ideal reflector, the measurement of gradients and the omission of finite bandwidth all require further physical work.

[Lean](Readout.lean) checks the mode polynomial, residue decomposition, slow probe, conservation derivative, dust ratio and a reciprocal calibration identity. The [replay](check.py) tests both directions and three different scalings using illustrative scale factors. The wavefront projection and detector model are written arguments.
