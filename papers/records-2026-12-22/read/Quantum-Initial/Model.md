[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Initial/Model.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A finite quantum universe with a testable inconsistency

[Guide](README.md) · [Information limit](Limit.md) · [Joint evolution](Radial.md) · [Calculations](Checks.md)

## 1. A specified mean-source model

We test a strong reading of semiclassical gravity. Evolve a single classical metric using quantum mean stress, evolve the quantum systems in that metric and use the resulting states directly for probabilities on individual trials. We require ordinary quantum preparation statistics, a common measuring procedure and no hidden input identifying the chosen preparation. The conflict below concerns that combination of claims. It does not rule out using means as approximations.

Use a spatially flat, homogeneous isotropic metric $ds^2=-dt^2+a(t)^2 d\mathbf{x}^2$ on a periodic cell of coordinate volume $\mathcal V=(2\pi)^3$. We retain one sine and cosine pair per axis of a real free massless minimally coupled scalar. This gives six real oscillators in a group. Include $N$ independent copies of this group. We keep all zero-point terms of these finite systems. There are no other field modes. This choice is an explicit truncation and has no asserted continuum or renormalization limit. The zero point energy of the retained system is part of its specified gravitational source.

Each oscillator is the coefficient $q$ multiplying a sine or cosine of unit coordinate wavenumber. Its Lagrangian is $\mathcal V(a^3\dot q^2-aq^2)/4$. Set $p=a^3\dot q$ and $\epsilon=\hbar/\mathcal V$ in the chosen units, so $[q,p]=2i\epsilon$ and the Hamiltonian is $\mathcal V(p^2/a^3+a q^2)/4$. The same mode state is used independently on all six factors, with zero means. The individual wavelengths depend on direction. Adding equal sine and cosine moments makes the expected stress uniform, and summing the three axes makes it isotropic. These are properties of the mean. No spatial homogeneity of stress fluctuations is assumed.

Include $N$ homogeneous two-level clock degrees of freedom. Each has energies $0,2\mathcal V$ and starts in their equal positive superposition. Its expected energy is $\mathcal V$. Pressure is zero because its Hamiltonian is independent of $a$, and the mean density per clock is $d=a^{-3}$. This is a homogeneous collective clock model. The detector comparisons below assume a light echo can trigger readout of those clocks. Spatially resolved clock hardware, pulse energy and gate energy are outside the model. The independent field test does not require the echo trigger.

Use $\kappa_N=g/N$ with $g=3/4$, zero cosmological constant, and expanding initial data. Varying $N$ describes a family at fixed aggregate gravitational scale. It does not imply that a constant of nature varies when an observer adds detectors.

## 2. Evolution

Put $b=1/a,\ H=\dot a/a$, and use the following symmetrized second moments of a representative oscillator,
$$
 X=\langle q^2\rangle/a^2,\quad Y=\langle p^2\rangle/a^6,\quad
 Z=\langle qp+pq\rangle/(2a^4).
$$
For one group the scalar density and pressure are $\rho=3(X+Y)/2$ and $P=(3Y-X)/2$. This follows from the spatial gradients along the three axes and their equal kinetic contributions. With $s$ the travelled conformal distance, the coupled system is

```math
 \begin{aligned}
 \dot b&=-Hb,&\dot d&=-3Hd,& \dot s&=b,\\
 \dot H&=-g(X+3Y+d)/2,& H^2&=g[(X+Y)/2+d/3],\\
 \dot X&=2bZ-2HX,&\dot Y&=-2bZ-6HY,&
 \dot Z&=b(Y-X)-4HZ .
 \end{aligned} \tag{1}
```

The moment equations follow directly from $\dot q=p/a^3,\ \dot p=-a q$. Differentiate the Friedmann constraint using (1) to see that its residual is constant. The determinant $XY-Z^2$ scales as $a^{-8}$, exactly compensating the commutator rescaling. [Selected algebra](../../collection/Quantum-Initial/Quantum.lean) checks both identities.

Initialize $a=d=1,\ s=0$ and
$$
 X=Y=r,\quad Z=\pm z,\qquad r=\sqrt{\epsilon^2+z^2}.
$$
Choose the positive square root for $H$. The initial states are pure minimum-uncertainty Gaussians. For one mode at $a=1$ the wave functions are
$$
 \psi_\pm(q)=(2\pi r)^{-1/4}\exp[-q^2/(4r)\ \pm i zq^2/(4\epsilon r)] .
$$
The $q$ and $p$ distributions separately match. So do the initial full mean stress, expansion and acceleration. The sign is in the symmetrized field–momentum correlation. The first derivative of the pressure differs by $-8z$ between plus and minus. The initial third derivative of $a$ differs by $4gz$. Thus a test echo returning at $s=2D$ from comoving distance $D<\pi$ has

```math
 T_+(s)-T_-(s)=gz\,s^4/6+O(s^5),\qquad
 f_-(s)-f_+(s)=2gz\,s^3/3+O(s^4).
```

Here $T$ is proper return time and the frequency fraction $f$ equals $b$ upon return, as in [the classical echo](../Initial-Data/Echo.md).

## 3. Which part requires a quantum preparation?

One group, $\epsilon=3/5,\ r=1,\ z=4/5$ gives covariance eigenvalues $1/5,9/5$ in the initial units. In any positive mixture of coherent states the covariance minus $\epsilon I$ is the positive covariance of their centers. Thus if the diagonal entries are 1, $|Z|\le 2/5$. The squeezed preparations exceed this bound. See [Weedbrook and colleagues on Gaussian states](https://arxiv.org/abs/1110.3234).

At $s=1/25$ the following enclosures come from [bounds.py](../../collection/Quantum-Initial/bounds.py). For conformal-time integration set $h=aH,\ u=a^2X,\ v=a^2Y,\ w=a^2Z$. Primes in the next equation denote $s$ derivatives.
$$
 h'=-g(v+b/6),\quad b'=-hb,\quad u'=2w,\quad
 v'=-4hv-2w,\quad w'=v-u-2hw,\quad a'=ha,\quad T'=a.
$$

| Initial correlation | Return time interval | Returned frequency fraction |
|---|---|---|
| $+4/5$ | [0.040801615744, 0.040801615745] | [0.961420036092, 0.961420036093] |
| Any in $[-2/5,2/5]$ | [0.040801420330, 0.040801559163] | [0.961424546485, 0.961438728263] |
| $-4/5$ | [0.040801363748, 0.040801363749] | [0.961443238912, 0.961443238913] |

The calculation distinguishes squeezed preparations from the specified coherent mixtures **inside this mean law**. Unrestricted classical random waves can mimic these second moments. A positive Gaussian Wigner density evolves by the same linear symplectic flow at any fixed metric. This comparison is not a general witness of quantized gravity.

## 4. The problem with a single-trial interpretation

For two zero-mean pure one-mode Gaussians with canonical covariance matrices $C_\pm$ of determinant $\epsilon^2$, the squared overlap is $2\epsilon/\sqrt{\det(C_++C_-)}$. This follows by integrating their Gaussian Wigner functions against each other with phase-space factor $4\pi\epsilon$. Equivalently integrate the wave functions above with their propagated variances and covariance. Six independent modes per group give

```math
 F=\left(\frac{4\epsilon^2}{\det(C_++C_-)}\right)^{3N},
 \quad C=\begin{pmatrix}a^2X&a^4Z\\a^4Z&a^6Y\end{pmatrix},
 \quad F_\text{in}=(\epsilon/r)^{6N}. \tag{2}
```

The clock input is common. We identify the same comoving canonical $q,p$ observables in both histories. A state-dependent choice of basis or preparation label would change the information problem.

For the one-group example $F_\text{in}=0.046656$. At proper time four the enclosed determinant in (2) exceeds 6.5365, so $F_\text{out}<0.01070$. A projection onto the plus target has a difference in probabilities above 0.98930, while the largest possible input difference is $\sqrt{1-F_\text{in}}<0.977$. Even that single ideal effect conflicts with a common quantum channel.

There is another check. At $s=2.1$ the two return times lie in $(5.41,5.42)$ and $(4.49,4.50)$. The qubit clock that contributed to the initial density has evolved through a relative phase $2T/\epsilon$. Its two predicted states have trace distance $|\sin((T_+-T_-)/\epsilon)|>0.998$, also larger than the input limit. This comparison presupposes a common autonomous trigger and an ideal phase reference. Taking the two return times as externally supplied inputs would leak the answer.

The familiar objection to an exact deterministic mean field has a substantial history. For alternative dynamical responses and the role of noise see [Tilloy and Diósi](https://arxiv.org/abs/1509.08705) and [Tilloy's review](https://arxiv.org/abs/2201.10452). The [next calculation](Limit.md) gives a test with simple binary statistics, small relative fluctuations and an explicit lower bound on missing noise. [A reduced joint model](Radial.md) treats the scale factor as a degree of freedom with its own fluctuations.
