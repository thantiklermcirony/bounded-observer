# An exact moving record above the energy floor

**Daniel John Murray · Bounded Observer · R196 · Classical counterexample**

[Guide](README.md) · [Replay](protection.py) · [Saved results](protection.txt)

Two distinguishable pulses travel together. Which one leads stores one bit. Their total energy density, total momentum and charges are identical for the two answers. A slower field can read their order through a local interaction. Left alone, the pulses travel forever, even at a speed where the slower field has a resonant radiation mode and a cheaper way to carry their momentum.

This example tests a possible shortcut in R195. Local coupling, an available radiation channel and persistence of an exact signal **can coexist with a linear excess over the energy minimum**. The cancellation below holds for a family of classical solutions. Its sensitivity to preparation is part of the result.

## 1 · A positive energy with two propagation speeds

Use dimensionless fields on the line, two fast real fields $\phi_i$ and one slow real field $\psi$. Write

$$
 K_i=\tfrac12(\phi_{i,t}^2-4\phi_{i,x}^2),\quad
 V(\phi)=4(1-\cos\phi),\quad
 A_i(\psi)=\exp(\lambda_i\tanh\psi),\quad
 \lambda_1=\tfrac12,\quad \lambda_2=1.
$$

Take the autonomous Lagrangian density

$$
 \mathcal L=\tfrac12(\psi_t^2-\psi_x^2-\psi^2)
       +\sum_i\big[A_i K_i-V(\phi_i)/A_i\big].
$$

All kinetic coefficients are positive and bounded above and away from zero. The leading wave speeds are 2 and 1. The vacuum frequencies obey $\omega_f^2=4+4k^2$ and $\omega_s^2=1+k^2$. With $b_i=A_i'/A_i$, variation gives

$$
 \phi_{i,tt}-4\phi_{i,xx}
 =-V'(\phi_i)/A_i^2-b_i(\psi_t\phi_{i,t}-4\psi_x\phi_{i,x}),
$$

$$
 \psi_{tt}-\psi_{xx}+\psi
 =\sum_i b_i\big[A_i K_i+V(\phi_i)/A_i\big].
$$

The reciprocal potential is deliberate. Related kinetic weights and reciprocal terms appear in the static first-order construction of [Bazeia, Liao and Marques, Eqs. (1)–(5)](https://arxiv.org/pdf/1908.01085#page=2). A separate precedent for solitary waves in resonance with a radiation continuum is [Champneys and collaborators](https://arxiv.org/abs/nlin/0005056). The calculation below concerns a particular two-speed model. No priority claim is made.

**The coupling can actually drive a resonant wave.** In one fast field near vacuum take the linear input $a\cos(\sqrt3 x-4t)+b\cos(2t)$. At second order the cross term driving the slow field contains $6\lambda_i ab\cos(\sqrt3 x-2t)$. Its frequency and momentum obey the slow dispersion exactly. This local perturbative source calculation with plane waves supplies no finite-energy decay rate.

## 2 · The whole traveling family

Set $\psi=0$. For each active field take one wall between consecutive vacua,

```math
 \phi_i(x,t)=4\arctan\exp\!\left(\frac{2(x-X_i-v_i t)}{d_i}\right),
 \qquad d_i=\sqrt{4-v_i^2},\qquad |v_i|<2.
```

An inactive field may remain in a vacuum. With $z_i=2(x-X_i-v_i t)/d_i$ one has

```math
 \phi_{i,x}=\frac{4}{d_i}\mathrm{sech}\,z_i,\qquad
 d_i^2\phi_{i,xx}=V'(\phi_i),\qquad
 \tfrac12 d_i^2\phi_{i,x}^2=V(\phi_i).
```

Consequently the fast equation holds and each slow source cancels point by point, $K_i+V(\phi_i)=0$. This is exact at arbitrary relative positions, including overlap, and even at different velocities. For $1<|v_i|<2$ there are slow waves with $k^2=1/(v_i^2-1)$ and $\omega_s=v_i k>0$. The source vanishes despite this resonance. Arbitrary smooth positive $A_i$ with $A_i(0)=1$ retain these solutions when the potential weight remains its reciprocal. Changing the two weights independently can destroy the cancellation.

The conserved energy and signed momentum are

$$
 E=\int\left[\tfrac12(\psi_t^2+\psi_x^2+\psi^2)
   +\sum_i\left(\tfrac{A_i}2(\phi_{i,t}^2+4\phi_{i,x}^2)
                          +V(\phi_i)/A_i\right)\right]dx,
 \qquad
 P=-\int\left[\psi_t\psi_x+\sum_i A_i\phi_{i,t}\phi_{i,x}\right]dx.
$$

A single wall carries $E=64/d$, $P=16v/d$. Its rest energy is 32. For two walls at common velocity put $T=32$ and obtain $E=4T/d$, $P=Tv/d$, hence $E^2=4T^2+4P^2$. There is no spectator memory. Both walls carry momentum.

## 3 · Compute the actual infimum including competitors

Take smooth finite-energy initial data approaching fast vacua at both ends and slow vacuum at infinity. Define $n_i=[\phi_i(+\infty)-\phi_i(-\infty)]/(2\pi)$, $T=16\sum_i|n_i|$. Minimize over initial data at fixed $(n_1,n_2,P)$ with the same asymptotic vacua. For any $|u|\le1$, complete the squares in $E-uP$. The slow terms are nonnegative. Each fast field contributes

```math
 \tfrac12 A_i(\phi_{i,t}+u\phi_{i,x})^2
 +\tfrac12 A_i(4-u^2)\phi_{i,x}^2+V(\phi_i)/A_i
 \ \ge\ \sqrt{4-u^2}\,|\phi_{i,x}|\sqrt{2V(\phi_i)}.
```

The integral of $\sqrt{2V}$ over one period is 16. Thus $E\ge uP+T\sqrt{4-u^2}$. Maximizing gives the exact infimum

```math
 F_n(P)=
 \begin{cases}
  \sqrt{4T^2+4P^2}, & |P|\le T/\sqrt3,\\
  |P|+\sqrt3\,T, & |P|\ge T/\sqrt3.
 \end{cases}
```

For the matching upper bound in the first interval, take walls of the required signs at a common velocity $v$ with $P=Tv/\sqrt{4-v^2}$. For multiple walls of the same field use widely separated copies. Outside this interval take those walls at $v=\mathrm{sign}(P)$, then give the remaining momentum $q$ to a distant neutral slow packet. With $\psi_t=-\mathrm{sign}(q)\psi_x$ and $\int\psi_x^2dx=|q|$ the packet costs $|q|+\tfrac12\int\psi^2dx$. Shrink its width by replacing $\psi(x)$ with $k^{-1/2}\psi(kx)$. Momentum stays fixed and the second term falls as $k^{-2}$. For $T=0$ the packet alone suffices. These are admissible Cauchy data. Smoothly cut the wall tails to vacuum before separating the pieces, incurring errors tending to zero by exponential decay. Adjust their initial velocity coefficients or the packet amplitude by a vanishing amount to restore exact momentum. The limiting value need not be attained.

In the two-wall sector $n=(1,1)$ the exact traveling branch lies strictly above this infimum whenever $1<|v|<2$. As $|P|\to\infty$ its excess divided by $|P|$ tends to **one**. No subsequence has the vanishing relative gap needed by R195. Both the faster branch and the cheaper competitors have the same total topological charges.

## 4 · Read the bit through the slow field

Choose a common $v>1$ below 2. Prepare the centers at $(-a,a)$ for one bit value and $(a,-a)$ for the other, with $a>0$. For $\psi=0$ even the pointwise total energy and momentum densities agree between the preparations. Only the assignment of the two fast profiles differs. The states can be connected continuously by exchanging the centers. Their charges do not distinguish the bit.

For a readout experiment at time zero, keep the same fast Cauchy data and set $\psi=0$, $\psi_t=h(x)$ in both states. This localized probe costs exactly $\int h^2 dx/2$ and adds zero momentum. It disturbs the walls. The initial change in each fast acceleration is $-\lambda_i h\phi_{i,t}$. The slow acceleration is initially zero. Differentiating its equation once gives

$$
 \psi_{ttt}(0,x)=h''-h-4h\sum_i\lambda_i^2\phi_{i,x}^2 .
$$

Indeed the derivative of the source bracket adds $\lambda_i h(K_i-V_i)$ and the change in the fast acceleration adds $-\lambda_i h\phi_{i,t}^2$. Their sum is $-4\lambda_i h\phi_{i,x}^2$ before the outer factor $b_i(0)$. Terms differentiating $b_i$ multiply a vanishing bracket.

Let $L,R$ be the initial wall gradients centered at $-a,a$ and let $\Delta$ mean first preparation minus second. Then

```math
 \lim_{t\to0}\frac{\int h\,\Delta\psi_t(t,x)\,dx}{t^2}
 =-2(\lambda_1^2-\lambda_2^2)\int h^2(L^2-R^2)\,dx.
```

A nonzero smooth probe supported strictly on the left gives a definite sign. It uses the slow field alone for the final reading. Equal couplings make this comparison blind. Finite readout resolution and how to autonomously prepare the probes remain separate questions.

The [numerical integration](protection.py) evolves both coupled Cauchy problems with fourth-order spatial differences and Runge–Kutta time steps. It uses $v=a=1.5$, mesh spacing 0.008, time step 0.001 and a smooth bump of height 0.1 and radius one at $-a$. The normalized contrast is 0.10775 at time 0.04 and 0.10874 at 0.02, approaching the analytical 0.10907. This checks the early response. The indefinite propagation result follows from direct substitution.

## 5 · Where the protection ends

* **No robust permanent memory follows.** The independent-velocity solutions give an exact failure mode. Give the two walls momenta $P/2+\eta$ and $P/2-\eta$ with the left wall slightly faster. Total momentum and charges agree with the original. The energy changes by order $\eta^2$. However small the perturbation, the left wall eventually overtakes the other and the order flips. Equal velocity is a preparation condition.
* **Local coupling is weaker than unavoidable leakage.** The special cancellation prevents a nonzero radiative source on this family. A weaker assumption such as nonzero coupling somewhere, or an allowed reaction between vacuum waves, does not exclude it. A proof of unavoidable decay needs control of the actual states used as records, their perturbations and their accessible channels.
* **Scope.** This is a classical nonlinear continuum in one spatial dimension with a supplied laboratory time, an unbounded momentum range and specified interactions. The record is an exact field solution. Its quantization and the existence of a sharp particle pole are open here. The example does not decide radiative corrections, long-time stability under noise, or the fate of a generic quantum emitter.
