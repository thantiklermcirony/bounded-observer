[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R126/Cell.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Which terms are physical assumptions?

**Daniel John Murray · Bounded Observer R126 · 25 December 2026**

[Overview](README.md) · [Device](Device/README.md) · [Positive-volume proof](Packet/README.md) · [Finite clock](Finite/README.md)

## A material time standard

Use a homogeneous, spatially flat cell of volume $a^3$ in units $c=\hbar=1$. Spatial flatness is an explicit model restriction. Take the Einstein kinetic term, $\kappa=3/P$, $P=2^{40}$, and a conserved number density $\nu=a^{-3}$. The matrix law below is a function of this density. The internal spaces and quantum probability rule are inputs.

Specify a radiation clock in the homogeneous action. Give the system a variable $T$ and momentum $q$, with canonical term $q\dot T$ and energy $(P+q)/a$ in proper lapse. The remaining matter has integrated energy $P(G-I)/a$. With proper lapse $N$, the constraint is
$$
 C_N=-\frac{\kappa p_a^2}{12a}+\frac{P G(a)+q}{a}.
$$
Multiplication by $a>0$ gives
$$
 C=q-\frac{p_a^2}{4P}+P G(a).
$$
The offset is conserved. The classical reading advances as $dT/dt=N/a$, so it is conformal time. On the retained band $|q|\le1024$ the radiation contribution is positive. The kinetic term follows by varying $-3a\dot a^2/(\kappa N)$. This assumes the gravitational action and radiation law. Related work includes [Lemos on radiation and self-adjoint boundaries](https://arxiv.org/abs/gr-qc/9511082) and [perfect fluid Friedmann models](https://arxiv.org/abs/gr-qc/0106051).

## One quantization

Quantize the rescaled constraint with measure $da$, $q=-i\partial_T$ and $p_a^2=-\partial_a^2$ with Dirichlet boundary conditions on the positive interval or half-line. No self-adjoint translation momentum on the half-line is required. The equation is
$$
 i\partial_T\psi=H\psi,\qquad H=\partial_a^2/(4P)+P G(a).
$$
A spectral line is $e^{iqT}\phi_q(a)$ where
$$
 \phi_q''+4P^2(G(a)+q/P)\phi_q=0 .
$$
Expansion corresponds locally to the negative momentum root since group velocity is $-p_a/(2P)$. A forward wave therefore has phase $`\exp(-i\int 2P\sqrt{G+q/P}\,da)`$. This is the earlier scale response. It need not exactly solve the second-order equation. Differentiating once more leaves a derivative of the root even for one scalar channel. On a bounded interval there can also be returns. We control the error through a finite deadline.

Changing lapse before quantization can affect operator ordering and the inner product. We use the same quantization for both clock readings. [Höhn and Vanrietvelde](https://arxiv.org/abs/1810.04153) discuss the general problem. Here the conserved current tests whether two calculations address the same recorded event.

## Pressure and calibration

The density and pressure on a line are
$$
 \rho=a^{-4}(PG+q),\qquad
 p=-\frac{d[(PG+q)/a]}{d(a^3)}
   =\frac{PG+q-aPG'}{3a^4}.
$$
Vary the volume at fixed internal coordinates. Each active interval has one fixed basis for $G$. With $G=2(1+z)$ on an eigenline put $g=1+z+q/(2P)$. Dots now denote derivatives in $\log a$. The derivative ratio is
$$
 \frac{dp}{d\rho}=\frac{4g-5\dot g+\ddot g}{3(4g-\dot g)} .
$$
All gate switches, storage and readout in the [device](Device/README.md) are included in $z$. Its magnitude is below $2.52\times10^{-6}$, its first and second ordinary derivatives below $1.01\times10^{-6}$ and $3.4\times10^{-7}$. These imply $g>|\dot g|$, $4g>5|\dot g|+|\ddot g|$ and $8g>2|\dot g|+|\ddot g|$ on the support through $a=100$. Outside, the line is radiation. Thus $`0<p<\rho`$, density decreases, and $`0<dp/d\rho<1`$ on each constitutive line. The [checks](../../../papers/records-2026-12-25/Inside-R126/Packet/bounds.py) include the full band. There is pressure work during a pulse even if the endpoint shifts vanish.

These are tests of a prescribed homogeneous constitutive law. Stability of spatial perturbations remains open. A superposition of lines is not itself one classical constitutive line.

## What the apparatus consumes

The switches are autonomous under $H$, with no explicit $T$ dependence. The calibration is encoded in the material law. A finite menu can reside in a degenerate program register by taking a block sum of the corresponding laws. Supplying the right program, localized input, phase conventions, clean memory, readout access and large background is still required. Access to arbitrary Hermitian gates on selected subsystems is a strong control assumption.

The reporter is an internal register. The Born rule supplies the probability of finding its value. A model of consciously experiencing it remains open. The finite clock construction replaces the continuous time description with an exact finite history and clock effects. It also exposes a cost of selecting the reading.
