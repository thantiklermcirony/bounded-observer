[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Echo/Clock.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A fixed finite clock and its price

[Echo](README.md) · [Clock arithmetic](../../../../papers/signal-2026-12-25/Inside-R131/Echo/bounds.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R131/Echo/bounds.txt) · [A different stationary filter](../Gate/README.md)

A clock whose exact levels are tailored to each hidden Hamiltonian would import spectral knowledge. Here are two ways to avoid that.

* On the continuous band, the [physical inner product](../Gate/README.md) is exact on distributional solutions. The flag observables need only the two clock harmonics at delays $T$ and $-T$. This assumes coherent access to $q$ and one can act with a phase proportional to it. It does not require a clock-bin selection or a list of energies.
* Below, a **finite** clock has a fixed grid and a normalizable history. Its additive constraint has an explicit nonzero error bound. This alternative requires coherent controlled propagation. The small residual alone would not ensure a good record. We bound both errors.

## Why one cannot just ask for a fixed finite exact clock

On any interval where a bright eigenvalue of $H_s$ is strictly increasing, each fixed clock level can pair with that eigenvalue at most once under $q+H_s=0$. For a regular scalar positive bump, all ordered levels are simple and strictly increasing since their derivatives integrate a positive weight times a nonzero squared wave. A fixed finite set of clock energies therefore allows nonzero strong solutions at only countably many settings. No exact implementation works throughout a continuous sweep with that spectrum and this additive constraint. Different constraints and a clock retuned for a finite menu are outside this argument.

## Construction

Choose an even number $M$ of clock states and a time step $\delta$. Use

```math
 q_k=\frac{2\pi k}{M\delta},\qquad -M/2\le k<M/2,\qquad
 w_j=\sqrt{2/(M+1)}\sin\!\left(\frac{\pi(j+1)}{M+1}\right),\quad 0\le j<M.
```

For the same raw two-arm state $\Psi$ as in the echo build
$$
 \Omega=\frac1{\sqrt M}\sum_{k,j}|k\rangle w_j e^{-ij\delta q_k}e^{-ij\delta H}\Psi .
$$
This is a normalized sine window on the time indices followed by a unitary discrete Fourier transform. The state prescription needs no eigenvalues and no band projection. Its physical cost includes the controlled evolutions, potentially as long as $(M-1)\delta$. The clock grid is a physical input. The chosen step is shared across all settings of an experiment.

For a spectral component $E$, denote expectation in its normalized clock state by $\mathbb E_E$. Finite Fourier orthogonality and the elementary sine recurrence give
$$
 \mathbb E_E\cos(\delta(q+E))=\sum_{j=0}^{M-2}w_jw_{j+1}
  +w_0w_{M-1}\cos(M\delta E)
 =\cos\frac{\pi}{M+1}+w_0^2\cos(M\delta E).
$$
Hence
$$
 \mathbb E_E|e^{i\delta(q+E)}-1|^2
 \le \left(\frac{\pi}{M+1}\right)^2(1+4/(M+1)).
$$
On the good band $|E|\le1/\delta$ the angle is bounded by $\pi+1$, where $|x|\le3|e^{ix}-1|$ by concavity of sine on the positive half-angle interval. Thus for $M\ge16$ the root mean square of $q+E$ here is at most $12/(M\delta)$.

Put $B_g$ for this band, $b_g$ for the largest rejected packet norm, and $`h_g=\|H(1-B_g)\Psi\|`$. As $|q|\le\pi/\delta$,

```math
 \|(q+H)\Omega\|\le 12/(M\delta)+(1+\pi)h_g.
```

If a band preparation is supplied the second term vanishes. For raw packets this term is bounded separately. To approximate an exact strong constraint arbitrarily closely one may take $\delta$ to zero and $M\delta$ to infinity for fixed packets in the operator domain, allowing the clock bandwidth to increase. The radiation positivity condition eventually limits this procedure at fixed $P$ if all clock labels must have $q>-P$.

Apply the same two flag tests at delay $T$. In the cross matrix element the scalar factor $e^{-iET}$ is now replaced by $\mathbb E_E e^{iqT}$. Their difference is bounded by $12T/(M\delta)$ in the good band by Cauchy–Schwarz and by two outside. Cross weights at each energy have magnitude at most the average of the two launch probabilities, so
$$
 |Z_M(T)-\langle O|e^{-iHT}|I\rangle|
 \le12T/(M\delta)+2b_g^2.
$$
This is a direct observable estimate even if the small rejected norm carries a large energy. The finite comparison uses a common clock and two binary marker observables, with no postselection.

## Worked sizes

| Trip | $\delta$ | Clock size | Comparison error before propagation | Raw constraint residual |
|---|---:|---:|---:|---:|
| Short | $1/1024$ | $2^{36}$ | below $2\cdot10^{-7}$ | below $0.00012$ |
| Long | $W/2^{18}$ | $2^{48}$ | below $1.5\cdot10^{-7}$ | below $75/W$ |

For the short packet $h_g\le1024 b_{\rm bound}$ using the tenth moment bound from the [echo proof](README.md), where $b_{\rm bound}$ is the displayed short-trip norm bound. This finite clock reaches $|q|\le1024\pi$, a wider range than the continuous-band example. For the long packet use $`\|H\Psi\|<18/W`$ and $b_g\le18/2^{18}$. Both clocks keep radiation energy positive. The large clock size in the second row is independent of $W$ because the packet broadens with the room. The physical comparison delays and preparation times still grow with $W$. No claim of optimal cost is made.

A controllable Fourier state preparation is an additional assumption. Neither the constant clock profile on the continuous band nor the controlled powers of the propagator in the finite construction have been derived as self-assembling apparatus inside this cosmology.
