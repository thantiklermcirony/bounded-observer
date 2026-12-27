# A moving clock with a stay amplitude

[Guide](README.md) · [Calculation](stay.py) · [Results](stay.txt)

Can a clock built into the step read $\sqrt{1-v^2}$ at every accessible speed, even when different coins give different maximum group speeds? Yes, in linear response on one oriented band. A range-one walk can do it if it can stay at the current site. Two rest calibrations and a symmetry then fix the dispersion. The same construction exposes a readout problem for a launch at a single site.

## A local step and its signs

Use one lattice site and one tick as units. With forward transform $\widehat\psi(k)=\sum_x e^{ikx}\psi(x)$, take $`0<c<1`$, $s=\sqrt{1-c^2}$ and

```math
U_0(k)=
\begin{pmatrix}e^{ik}&0\\0&e^{-ik}\end{pmatrix}
\begin{pmatrix}c&s\\s&-c\end{pmatrix},
\qquad H(k)=\begin{pmatrix}0&e^{ik}\\e^{-ik}&0\end{pmatrix}.
```

The Hermitian involution $H$ gives a controlled change of the motion,

```math
U_\lambda=e^{i\lambda H}U_0
=\cos\lambda\,U_0 + i\sin\lambda
\begin{pmatrix}s&-c\\c&s\end{pmatrix}.
```

The second term stays on site since $HU_0$ is independent of $k$. Each step is unitary with determinant $-1$. For $|\lambda|<\arccos c$ its eigenvalues are $e^{i\omega_\lambda}$ and $-e^{-i\omega_\lambda}$, with

$$
\sin\omega_\lambda=c\sin k\cos\lambda+s\sin\lambda,\qquad
D_\lambda=\cos\omega_\lambda>0.
$$

The band of positive real part has group velocity and signed phase response

$$
v_\lambda=\partial_k\omega_\lambda
=\frac{c\cos k\cos\lambda}{D_\lambda},\qquad
r_\lambda=\partial_\lambda\omega_\lambda
=\frac{s\cos\lambda-c\sin k\sin\lambda}{D_\lambda}>0.
$$

Both signs reverse in the other band. Squaring and adding gives

$$
r_\lambda^2+\frac{v_\lambda^2}{\cos^2\lambda}=1,\qquad
r_0=\frac{s}{D_0}=\sqrt{1-v_0^2}.
$$

Thus the speed scale in the response at zero is one site per tick, even though $|v_0|\le c$. For the negative band the clock orientation must be reversed to give a positive reading.

This equality is differential. At $k=0$ the two settings $\pm h$, $`0<h<\arccos c`$, have the same velocity $`v_h=c\cos h/\sqrt{1-s^2\sin^2h}<c`$. Their positive-band phase difference gives

```math
\frac{\omega_h-\omega_{-h}}{2h}=
\frac{\arcsin(s\sin h)}{h}<s<\sqrt{1-v_h^2}.
```

The first inequality follows by differentiating the numerator. Even equal group speeds in the two arms do not repair the finite difference. This comparison concerns eigenphases. At finite $h$ a common input need not be an eigenvector of both steps.

## What fixes the response

Consider any differentiable family through $U_0$ of translation-invariant, two-state, range-at-most-one unitary steps on the line. Fix determinant $-1$, or take half the difference of the two band phase derivatives as the clock rate. This removes a possible common phase. Indeed the determinant is a finite Laurent polynomial of modulus one and hence a monomial. Two distinct extreme powers would give a nonzero outer Fourier coefficient of the squared modulus. The winding stays zero by continuity from $U_0$, so a scalar independent of momentum suffices to normalize it. A controlled scalar phase would still be visible in an interferometer unless removed by calibration.

The normalized trace divided by $2i$ is real and has Fourier degree at most one. Near zero control it has the unique form

$$
\sin\omega_\lambda(k)=d(\lambda)+a(\lambda)\sin u,\qquad
u=k+\phi(\lambda),\qquad a(0)=c,\quad d(0)=\phi(0)=0,
$$

with $a>0$ and $\phi$ chosen continuously. The two extra premises on the positive band are

1. The signed response at each instantaneous rest point $u=\pm\pi/2$ is $+1$.
2. The response agrees at $u$ and $\pi-u$, which have opposite velocities.

The derivative at fixed $k$ is

$$
\partial_\lambda\omega_\lambda
=\frac{d'+a'\sin u+a\phi'\cos u}{\sqrt{1-(d+a\sin u)^2}}.
$$

At zero the rest equations give $d'\pm a'=s$. The reflection condition gives $\phi'=0$. This forces precisely the rate $s/D_0$. If the premises hold throughout an interval about zero with open band gap and $a>0$, then $\phi'=0$ throughout. Also

$$
\arcsin(d\pm a)=\lambda\pm\arcsin c
$$

by integration along the two rest points, since the derivative in $k$ vanishes there. Hence $d=s\sin\lambda$, $a=c\cos\lambda$, $\phi=0$. This determines the dispersion only. Eigenvectors and implementations remain free. The rest and symmetry premises are additional physical requirements.

**Obstruction for strict shifts.** Without any on-site term the trace has $d\equiv0$, incompatible with both normalized rest readings. Even allowing a common phase, the general response at zero has the form

$$
A+B v_0+C\frac{\sin k}{D_0}.
$$

Momenta $k,-k$ have the same velocity. A reading determined by velocity alone forces $C=0$. Equal readings at opposite velocities then force $B=0$, leaving only a constant. For instance, varying the coin angle by $c(\lambda)=\cos(\arccos c+\lambda)$ gives $-s\sin k/D_0$ on the positive band. Its magnitude is $\sqrt{1-(v_0/c)^2}$ and its sign flips between the two momenta.

## Reading the clock

Give two coherent labels equal initial amplitudes. Label zero selects $-h$ and label one selects $+h$. For normalized common input $\psi$ write $\psi_\pm=U_{\pm h}^{T}\psi$ and

$$
Z_T=\langle\psi_-,\psi_+\rangle,\qquad
\langle X\rangle=\Re Z_T,\quad \langle Y\rangle=\Im Z_T.
$$

These are the two Pauli readings of the label after tracing out position and coin. Choose $h=\alpha/(2T)$ for fixed real $\alpha$. If the initial packet is in the positive band at zero control, then

```math
Z_T=\int_{-\pi}^{\pi}\|\widehat\psi(k)\|^2 e^{i\alpha r_0(k)}
\frac{dk}{2\pi}+O_{c,\alpha}(T^{-1}).
```

Indeed the gap near zero is uniform in momentum for fixed $c$. The perturbed band projectors differ from the original ones by $O_c(|h|)$, as follows by writing the positive projector as $(U_\lambda+e^{-i\omega_\lambda}I)/(2D_\lambda)$. Thus each evolved packet differs in norm by $O_c(|h|)$ from its original Fourier amplitudes times $e^{iT\omega_{\pm h}}$. This error stays bounded by twice the initial leakage amplitude into the other band. Taylor expansion gives $T(\omega_h-\omega_{-h})=\alpha r_0+O_{c,\alpha}(T^{-2})$ uniformly.

For support within $\Delta k$ of $k_0$, the resulting reading is

$$
Z_T=e^{i\alpha\sqrt{1-v_0(k_0)^2}}+O_{c,\alpha}(T^{-1}+\Delta k).
$$

The other band gives the opposite phase. Such a reading requires preparation and repeated quadrature measurements, with the phase known modulo $2\pi$.

## Why a single-site launch loses the sign

Let $J\psi(x)=(-1)^x\psi(x)$. Exactly $JU_hJ=-U_{-h}$. If $J\psi=\eta\psi$ with $\eta=\pm1$, then

$$
\psi_+=(-1)^T\eta J\psi_-,\qquad
Z_T=1-2p_{\rm wrong},
$$

where $p_{\rm wrong}$ is either arm's probability on the sublattice opposite to the unmodified walk's parity $(-1)^T\eta$. The position distributions coincide. The $Y$ reading vanishes even conditioned on any occupied site. This includes every single-site launch.

The change in parity can survive weak control. Start with a positive-band packet $\psi$ whose momentum support misses its own translate by $\pi$. Its even projection after normalization is $(\psi+J\psi)/\sqrt2$. The cross terms vanish by the disjoint supports and translation invariance. The two diagonal terms are conjugate by the arm exchange above. Thus the even packet gives exactly $\Re Z_T(\psi)$, and in the narrowing limit $p_{\rm wrong}\to\sin^2(\alpha r_0(k_0)/2)$. One cannot transfer the original walk's fixed-parity contact calculation unchanged to this clock.

The [direct calculation](stay.py) checks 375 spectral cases and evolves both arms by site shifts and stays on a periodic line of 2048 sites. With $c=0.8$, $k_0=\pi/4$, $\alpha=1.7$ and momentum half-width $0.8/\sqrt T$, it finds $Y=0.9447566$ after 256 ticks against the limiting $0.9447830$. The even projection gives $Y=0$ and $p_{\rm wrong}=0.3363410$ against $0.3361516$. These are checks of free evolution with the specified preparation.
