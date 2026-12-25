# Three tests of one hidden spectrum

**Daniel John Murray · Bounded Observer · R178 · Working paper**

[Guide](README.md) · [Numerical check](scan.py) · [Results](scan.txt) · [Formal statements](PulseLaw.lean) · [Replay](Checks.md)

In a class of models the clock and metric can follow exactly the same classical history with or without extra fields. A sufficiently long movie would never tell the difference. Can the observer learn more by deliberately varying the clock and keeping track of the energy returned?

Take a family of smooth changes of rate. Change **only the duration** from run to run at fixed background and waveform. Under the stated quantum and control assumptions, three weighted integrals of the work give a test for more than one propagation speed among the coupled fields. They also give quantitative predictions for [visible scattering](Scattering.md), the [vacuum mixing spectrum](Expansion.md) and a [two-path echo](Pulse.md). The work measurement requires energy accounting. The interference measurement requires coherence. Neither requires resolving the final state of each field.

The core test uses just three numbers $H,J,D$,

$$
 \boxed{J^2\le HD .}                                               \tag{1}
$$

For a positive signal, equality holds precisely when all active fields have a common speed at the chosen background rate. A strict inequality implies at least two distinct speeds in this model. A reversed inequality outside justified errors rejects the combined assumptions. The inequality is a variance identity. The substantive question is why three physical comparisons would produce those particular moments.

For unknown or unequal spatial lists, see [Blind](Blind.md) for the exact ambiguity and an adaptive resolution, and [Short](Short.md) for a finite-duration alternative.

## 1. How the clock enters

The R177 example adds $n$ real fields $U_i$ to a real scalar clock $T$. Use signature $(-,+,+,+)$ and the usual kinetic terms, with a derivative interaction

$$
 \tfrac12 Z^T B Z,\quad Z_i=g^{-1}(dT,dU_i),\quad B=B^T\ge0.
$$

When $dU=0$, the extra classical currents and stress vanish identically. Work in an eigenbasis of $B$, retaining each eigenvalue $b$ with its multiplicity. About a homogeneous clock background with $p=\partial_\perp T>0$ and squared rate $h=p^2$, the quadratic mode inertia, frequency and speed relative to the tensor cone are

$$
 m=1+b h,\qquad \omega=k/\sqrt m,\qquad v_b=1/\sqrt m.
$$

Here $k>0$ is the mode wave number, and the tensor speed defines the length and time conversion. An extra field with $b=0$ is invisible to this particular rate experiment. It may respond to a varying geometry.

For the work scan assume an ultrastatic cavity with a stationary spatial operator with a calibrated, finite list of real modes $k_\ell>0$, identical for each field. The list is part of the physical model. It can describe a finite oscillator system. A theoretical cutoff alone is insufficient to assure that a real detector has that bandwidth. The clock background is prescribed or driven in a regime of negligible depletion, with the **same** initial and final quadratic Hamiltonian. Each run begins in the corresponding ground state. Use the same canonical coordinates for the entire protocol,

$$
 H_{\ell b}=\frac{P^2}{2m}+\frac{k_\ell^2 Q^2}{2}.
$$

One needs a calibrated work meter on the controller. Assume that its net energy debit, after correcting for the visible return path, loss and recoil, is the sum of excess energies of these modes. If another unobserved device can take arbitrary energy, this assumption fails. The autonomous model in [Budget](Budget.md) illustrates why it is costly. [Meter](Meter.md) addresses the separate square plateau protocol. Its different position-dependent interaction is not a derivation of this meter.

**What enters the meter.** With unit-normalized spatial modes in a static volume $\mathcal U$, the conjugate clock momentum in this reduction is $\Pi_T=\mathcal U p+\sum b p\dot Q^2$. Suppose $F_{\rm ext}=\dot\Pi_T$ supplies the whole clock force and $p$ has equal endpoint value $p_0$. Along a prescribed smooth path, $d\langle H_{\rm modes}\rangle/dt=-\sum b p\dot p\langle\dot Q^2\rangle$. Integration by parts gives

```math
 \Delta\langle H_{\rm modes}\rangle
 =\int (p-p_0)\langle F_{\rm ext}\rangle\,dt
 =\int p\langle F_{\rm ext}\rangle\,dt-p_0\Delta\langle\Pi_T\rangle .
```

Equal endpoint rates need not imply equal momenta. This correction matters even in the ideal model. Sharp switches here and in the companion papers denote limits of smooth controls in finite mode systems.

## 2. A family of pulses

For duration $L>0$, vary $p(t)^2=h+\epsilon f(t/L)$. The real function $f$ is zero outside $[0,1]$ and takes the value $\sin^4(\pi x)$ inside. Write $`F(z)=\int_0^1 f(x)e^{-izx}\,dx`$. Let $W(L)$ be the coefficient of $\epsilon^2$ in the mean energy left in the other fields at the end. We subtract the starting energy. No absolute vacuum energy is read.

The perturbation of a single oscillator is $-\epsilon b f P^2/(2m^2)$. Between the initial vacuum and the two-quantum state the squared matrix element of $P^2$ is $m^2\hbar^2\omega^2/2$. Up to a phase, the other action on the vacuum stays in the vacuum. The leading transition probability has coefficient $b^2\omega^2 L^2 |F(2\omega L)|^2/(8m^2)$. Multiply by the energy $2\hbar\omega$ and sum over the independent real modes,

```math
 W(L)=\frac{\hbar}{4}\sum_{\ell,b}
       \frac{b^2}{m^2}\,\omega^3 L^2 |F(2\omega L)|^2.             \tag{2}
```

The factor $2\omega$ is important. The induced pairs have zero mean field. The loss can be positive even when every first moment vanishes. The same coefficient follows by linearizing the oscillator equations of [Expansion §1](Expansion.md). See also [work in parametric oscillators](https://arxiv.org/abs/1001.3055).

## 3. Recovering speed moments

Put $K_a=\sum_\ell k_\ell^a$ and $`C_j=\int_0^\infty z^j |F(z)|^2\,dz`$. For $0\le j\le 6$ define the normalized integral over pulse durations,

```math
 M_j=\frac{2^{j+3}}{\hbar C_j K_{2-j}}
                 \int_0^\infty L^{j-2} W(L)\,dL .
```

Substituting $z=2\omega L$ in each term of (2) gives the sum rule

```math
 \boxed{M_j=\sum_b b^2(1+b h)^{(j-6)/2}
                =\sum_b b^2 v_b^{\,6-j}.}                        \tag{3}
```

All terms are nonnegative. The spatial spectrum cancels separately for every $j$. The Fourier tail bounds below justify the integrations. Three moments carry a particularly simple interpretation.

| Quantity | From the work scan | From another comparison under the same coupling convention |
|---|---|---|
| $H=M_6$ | $\sum b^2$ | Leading cross section divided by its kinematic coefficient |
| $J=M_3$ | $\sum b^2 v_b^3$ | Local weak-pulse coefficient of the continuum mixing trace |
| $D=M_0$ | $\sum b^2 v_b^6$ | Coincident-rate limit of the short-pulse echo response |

For $H>0$ weight each active channel by $b^2/H$. Then $J/H$ is the mean of the cubes of their speeds and $D/H$ their second moment. The full identity is

$$
 2(HD-J^2)=\sum_{i,j}b_i^2 b_j^2(v_i^3-v_j^3)^2 .
$$

In particular $`0<D\le J\le H`$, and the spread obeys

$$
 \max v_i^3-\min v_i^3\ \ge\ 2\sqrt{HD-J^2}/H                    \tag{4}
$$

over the active labels. Expand the nonnegative weighted mean of $(x-\min x)(\max x-x)$ for $x=v^3$ and complete a square. [Lean](PulseLaw.lean) checks the weighted identities, equality condition and spread bound for arbitrary finite sets. The map from physical measurements to those sums is a written derivation.

The ratio $J^2/(HD)$ survives an unknown common positive work gain and a constant dilation of the duration axis. If a duration $L$ is recorded as $\alpha L$ and the work coefficient as $gW(L)$, the three uncorrected moments acquire factors $g\alpha^{j-1}$. They cancel in the ratio. This does not correct a change of gain with duration, a biased mode list or different clock calibrations within a scan. Multiplicity is invisible to the equality test when every speed agrees.

## 4. Crossing between experiments

**Scattering.** In the flat constant-field scattering vacuum, let $\mathfrak s$ denote squared center-of-mass energy, in natural units. The leading inclusive production cross section in [Scattering §2](Scattering.md) gives

$$
 H=\frac{7680\pi}{7\mathfrak s^3}\sigma_{TT\to UU}.
$$

This uses the leading term of precisely the stated action. The comparison requires the same canonically normalized couplings across a constant-field scattering vacuum and a running background. Effective operators that become important on a running background, gravity, unrelated missing energy and higher orders are real alternatives. Nothing requires two experiments on different backgrounds to share parameters without a physical matching argument.

**Mixing trace.** In [Expansion](Expansion.md) take unit scale factor and write $R(t)=p(t)^2$ for this paragraph only. For one channel the propagation coordinate and normalized amplitude are $d\xi=dt/\sqrt{1+bR}$, $z=(1+bR)^{1/4}$. Consequently $d\log z/d\xi=b\dot R/(4\sqrt{1+bR})$. The trace identity there gives

```math
 \sum_b\int_0^\infty\log(1+n_b(k))\,dk
   =\frac{\pi}{32}\int\dot R(t)^2 J(R(t))\,dt .                    \tag{5}
```

For $R=h+\epsilon f(t/L)$ the leading coefficient is $`(\pi/32L)J(h)\int_0^1 f'(x)^2\,dx`$. This is the **one-dimensional spectral trace**, with no three-dimensional density of states. It is not the total energy. An experiment that sees only a finite band needs the missing tail bounded. This is a comparison between a finite-mode work result and a separate continuum identity under a shared quadratic law. No continuum limit of a sudden quench was used.

**Interference.** For the delayed-order experiment of [Pulse §3](Pulse.md), $G(s;h)=\sum_b b^2/[(1+bs)(1+bh)^2]$. Thus $D(h)=\lim_{s\to h}G(s;h)$. The raw contrast loss goes to zero in that limit. The order of normalization and extrapolation matters. More generally,

```math
 J(h)=\frac8\pi\int_0^1\sqrt{u(1-u)}\,D(uh)\,du.                   \tag{6}
```

To verify (6), substitute $v=u(1+bh)/(1+bhu)$ in the integral for each eigenvalue. The factor remaining outside the integral is $(1+bh)^{-3/2}$ and $`\int_0^1\sqrt{v(1-v)}\,dv=\pi/8`$. This predicts a whole function of the clock setting using only the other comparison. The weak-sweep trace and the echo have different measurement requirements.

The equality in (6) requires calibrating the relative rates and kernels, unlike the common-gain cancellation for (1). The three calculations are mathematically dependent once the action and the common spectrum are fixed. Testing them independently requires separately acquired data.

## 5. What else can the duration scan determine?

With ideal access to the function $W$ one may use a finer grid of powers. Suppose a candidate spectrum has $r\ge1$ distinct positive couplings. Set $\delta=3/r$ and measure $M_{6-j\delta}$ for $j=0,\ldots,2r$. By (3) these are ordinary power moments of the positive atoms $x_i=v_i^\delta$, weighted by $b_i^2$ with multiplicity. For any competitor giving those numbers, the weighted integral of $\prod_i(x-x_i)^2$ must be zero. It follows that the competitor is supported on those same points. Interpolation of degree $r-1$ then recovers the individual weights. Since $h>0$, recover $b_i=(x_i^{-2/\delta}-1)/h$ and divide each weight by $b_i^2$ to infer its count. This last step needs absolute calibration.

This version uses $2r+1$ **integrals of the duration curve**, not $2r+1$ shots. With no bound on $r$ a search over increasing candidate sizes is possible with ideal data. The case $H=0$ has no positive coupling. Any number of zero-coupled fields can be added. Degenerate or nearly degenerate speeds make counting with noise difficult. Unrelated dynamics can also have the same work spectrum. The inference concerns the stipulated class.

## 6. From infinite integrals to a finite duration window

The pulse has

$$
 |F(z)|=\left|\frac{48\pi^4\sin(z/2)}
 {z(4\pi^2-z^2)(16\pi^2-z^2)}\right|
$$

with removable limits at $0,2\pi,4\pi$. Use $|F|\le3/8$ everywhere and $|F|\le96\pi^4/z^5$ for $z\ge8\pi$. Parseval gives $C_0=35\pi/128$ and $C_6=40\pi^7$ by integrating $f^2$ and $(f''')^2$. For $C_3$ one simple lower bound is $9/64$, since the real part after centering the phase is at least $3/16$ for $0\le z\le2$.

If every retained frequency obeys $2\omega L_{\min}\le A$ and $2\omega L_{\max}\ge B\ge8\pi$, the fraction missing from $M_j$ is at most

$$
 \rho_j=\frac{1}{C_j}\left(\frac{9 A^{j+1}}{64(j+1)}
           +\frac{(96\pi^4)^2 B^{j-9}}{9-j}\right).                 \tag{7}
$$

This uses the same bound on each nonnegative summand. It needs a lower frequency floor for the late tail. It does not bound experimental noise, finite pulse amplitude errors or numerical quadrature.

**Finite amplitudes.** Write $\delta_b=\epsilon b/m\ge0$ and $\mathcal V=\log(1+\delta_b)/2$. For the single hump, the instantaneous mixing generator $g=\partial_t\log(m(t)^{1/4})$ satisfies $\int |g|=\mathcal V$. Its linearization $g_1=\delta_b\partial_t f(t/L)/4$ has absolute integral $\delta_b/2$ and $\int|g-g_1|=\delta_b/2-\mathcal V$. The running frequency changes the doubled phase by at most $3\delta_b\omega L/8$. Expand the two-component mode equation in [Expansion §2](Expansion.md) in time order. The odd terms beyond the first have absolute sum at most $\sinh\mathcal V-\mathcal V$. Thus, putting $`\beta_1=\int g_1 e^{-2i\omega t}\,dt`$,

$$
 |\beta-\beta_1|\le R_b=\sinh\mathcal V-\mathcal V+
 \delta_b/2-\mathcal V+\mathcal V\min(2,3\delta_b\omega L/8).
$$

Overall phases use the same rotating-frame convention. Integration by parts gives $\hbar\omega|\beta_1|^2/\epsilon^2$ equal to the single summand of (2). An absolute bound on its difference from the exact energy divided by $\epsilon^2$ is

$$
 \frac{\hbar\omega}{\epsilon^2}(\sinh\mathcal V+\delta_b/2)R_b .
$$

It tends to zero for any fixed finite window. It can be very loose on long sweeps. It is important to define the weak response at each duration before using (3).

## 7. An example with room for error

Use $\hbar=h=1$, $b=1,3$, real spatial mode list $k=1,2$ for both fields. Directly from the spectrum,

$$
 H=10,\qquad J=2^{-3/2}+9/8,\qquad D=17/64 .
$$

The gap $HD-J^2$ is about 0.47013. The minimum spread of speed cubed required by (4) is 0.13713. The actual spread is 0.22855. Even the adverse comparison $0.97^2 HD>1.03^2 J^2$ still gives a strict separation from a common speed.

For durations $0.005$ through $120$ one may take $A=0.015$, $B=120$. Equation (7) bounds each of the three tail fractions below 0.003. [The replay](scan.txt) integrates the predicted work, checks the response against direct oscillator propagation, and compares the integral in (6). The resulting finite-window moments in the order $H,J,D$ are about $9.99984,1.47855,0.26516$. The 3% example specifies a tolerance on the inferred moments. Achieving that accuracy with a detector remains an open problem.

This is a consistency test for the specified model. Even ideal agreement would leave open the physical existence and identity of the fields, the controller and its dynamics, the extension to quantum gravity and the origin of the assumed canonical law.
