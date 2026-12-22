[All studies](../../ORDER.md) · [Original source](../../collection/Finite-Memory/Pointer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the reader accumulate the signal in order?

[Guide](README.md) · [Single-quadrature theorem](Threshold.md) · [Earlier pointer calculation](../Autonomous-Reader/Echo.md) · [Numerics](../../collection/Finite-Memory/pointer.py) · [Output](../../collection/Finite-Memory/pointer.txt)

The [nonlinear qubit](Threshold.md) assumes coherent control of a complete interval. A second construction attains the same leading logarithmic cost with a linear interaction, a continuous pointer and a final sign test. It needs a short coherent delay, a calibrated correction to the motion of the pointer and an external control. Its outgoing field disturbance does not depend on any future part of the incident waveform.

## 1. A blank of finite width

Take one canonical pair $[q,P]=i\hbar$, initially independent, with wavefunction

```math
 \psi(q)=m^{-1/2}\cos(\pi q/(2m))\,1_{|q|\le m},\quad m>0 .
```

The function vanishes at the endpoints and has a square-integrable weak derivative. It has mean momentum zero and $\langle P^2\rangle=\pi^2\hbar^2/(4m^2)$ in the quadratic-form sense. The non-Gaussian choice matters. **A bounded initial position error adds only a constant allowance to the required field excursion**, even when the target probability of error is arbitrarily small.

With the same $B=J(h)$ as in [Meter](Meter.md), apply $U=\exp[-iPB/\hbar]$ on distinct pointer and field factors. The commutators give
$$
 U^\dagger q U=q+B,\qquad
 U^\dagger j(u)U=j(u)+P h'(u)/2,\qquad
 U^\dagger P U=P .
$$
Here the last field equation is understood after smearing. Each momentum sector acts as a Weyl displacement. The final sign is obtained by measuring the sign of $q+B$. Its error for either hypothesis is exactly

```math
 \int_{-1}^1 \cos^2(\pi t/2)\,
      \Phi\!\left(-\frac{\Delta+mt}{\sigma}\right)dt .
```

The unconditional outgoing mean flux is
$$
 j_{\rm out}=c^2+\frac{\pi^2\hbar^2}{16m^2} w_L^2 .
$$
This contribution is present even on a blank input. The pointer preparation and free motion still require resources. A free pointer of mass $M$ has kinetic energy $\pi^2\hbar^2/(8Mm^2)$ initially, unchanged by the ideal interaction. Localizing the blank more tightly raises both costs.

## 2. Same leading coefficient

Set $\Delta=m+\sigma z_\epsilon$. The error is at most $\epsilon$. The added field energy is fixed at fixed $m,L,w$. Use the same reduced pulse $`q_{\rm amp}<Q_*`$ and $R=\sqrt\Gamma\Delta/q_{\rm amp}$ as in [the proof](Threshold.md). The extra normalized focusing tends to zero. The pointer decision is a stochastic rule on $B$, so the same single-quadrature lower bound applies. Taking the limits in the same order gives exactly the coefficient in (3) of that proof.

A sharp sign projection on the pointer is an ideal final measurement. One can instead couple a fresh bit to its position through the smooth transition of halfwidth $m_2$ from [the other reader](Threshold.md). Then $\Delta=m+m_2+\sigma z_\epsilon$ suffices. The coefficient is unchanged. A bounded derivative gives finite mean momentum recoil for each fixed $m_2>0$. No return action on the departed field is needed.

## 3. Order of access and limits of the construction

In the interaction picture, use $P h_0(t)J(\chi_\delta(t-\cdot))$ at time $t$ for a smooth unit-mass kernel supported in $`0<t-u<\delta`$. Only received data within the most recent delay are needed. The envelopes $h_0$ have smooth transitions inside the two sampling windows, full height on the write, and room for the delay. Since the commutator of two generators is a scalar times $P^2$, the ordered product is the desired exponential for
$$
 h(u)=\int h_0(t)\chi_\delta(t-u)dt
$$
times a known pointer phase $\exp(i\alpha P^2)$ for real $\alpha$. This follows by combining pairs of Weyl operators in each momentum sector. For fixed smooth kernels the commutator double integral is finite and Riemann sums converge sectorwise, hence strongly on pointer wave packets by the unitary bound. Compensate the phase and any known free shear before the final sign decision. This assumes the ability to realize that pointer operation. Finite partial smears have finite mean field energy. Smooth interior approximations and then small fixed delays approach any desired truncated sampler in derivative norm, preserving the signs and masses of its two sampling densities. No zero-delay product of distributional operators is required.

The numerical examples use ideal target smears. In the [unit example](../../collection/Finite-Memory/pointer.txt) at 99.9% success, $m=1$ gives normalized area 59.17 against 33.48 for the whole-interval qubit and a lower bound of 2,105 for the linear qubit. These are different resource assumptions. The pointer has an infinite-dimensional state space even with a compact blank and finite mean energy. Only the final stored answer is a bit. The apparatus must accommodate a growing excursion. No bound on the required delay hardware, loading of the beam during interaction, clock recoil or gravity of the apparatus has been inferred. A fixed finite-dimensional device with one chronological pass and no auxiliary continuous pointer remains a distinct problem.
