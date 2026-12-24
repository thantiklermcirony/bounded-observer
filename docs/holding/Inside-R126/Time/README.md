[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R126/Time/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# One record and two readings of time

**Daniel John Murray · Bounded Observer R126 · Research draft · 25 December 2026**

[Scattering estimates](../Scattering/README.md) · [Positive-volume version](../Packet/README.md) · [Rational checks](../../../../papers/records-2026-12-25/Inside-R126/Time/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R126/Time/check.txt)

Suppose a counter finishes writing by scale 100. At a specified reading of a second clock, has the counter reached the free region beyond 100 with the correct answer? One calculation uses the wave occupying that region. The other adds up arrivals across its edge. These comparisons must count reflected, early and missing reports. Selecting only arrivals during a short time slot can give the opposite impression.

For the incoming scattering preparation below, **the two probabilities agree to within $2.8\times10^{-20}$** for every deadline and permanent binary test. This number bounds the difference between two readout conventions on a narrow band. It says nothing by itself about the accuracy of the mechanism writing the report.

## 1. Sign, preparation and hypotheses

In model units set $P=2^{40}$, $Q=2^{10}$ and
$$
 C=P_T+H,\qquad H=-p_a^2/(4P)+P G(a).
$$
The matrix $G$ equals $2I$ outside $1\le a\le100$. Take the full-line scattering extension, one normalized incoming channel from the left, no incidence from the right, no bound component and a free, stable report outside the interaction. The line extension specifies a scattering boundary condition. Negative scale has no cosmological interpretation here. A separate positive-volume initial-value problem needs its own error estimate.

With $P_T=-i\partial_T$ we have $i\partial_T\psi=H\psi$. For clock momentum $|q|\le Q$ the expanding mode is $e^{iqT-ik(q)a}$, where
$$
 v(q)=\sqrt{2+q/P},\qquad k(q)=2P v(q),\qquad k'(q)=1/v(q).
$$
Its energy is $-q$ and its velocity $\partial H/\partial p_a=-p_a/(2P)=v>0$. The offset $q$ can have either sign while the total background coefficient $2P+q$ is positive. The clock has a continuous band. We never assume a self-adjoint time operator conjugate to a bounded momentum.

At the left reference plane $a=1$ specify real amplitude and internal unit vector $\chi$,
$$
 f(q)=\frac{1+\cos(\pi q/Q)}{\sqrt{3Q}}\quad (|q|\le Q),\qquad f=0\text{ elsewhere}.
$$
Write $S(q)$ for flux-normalized transmission to $a=100$ and $R(q)$ for reflection. Let $U$ denote the fixed ideal isometry including calibrated local phases. With $L=99$ the **input estimates** on this prepared space are

```math
 S^\dagger S+R^\dagger R=I,\quad
 \|S-e^{-ik L}U\|\le\varepsilon=10^{-4},\qquad \|R\|\le\rho=4\times10^{-6}.
```

The clock argument does not derive these scattering estimates. We give both a conservative tolerance above and the sharper input $\varepsilon=5\times10^{-8}$ in Section 3. A bound uniform only up to an unknown momentum-dependent phase would need a new timing calibration. A mixed input can be purified with an inert reference.

## 2. A positive timestamp and a signed current

Let $E$ be a permanent report effect, $0\le E\le I$, and put $h(q)=E^{1/2}S(q)f(q)\chi$. In the right exterior the corresponding wave component is

```math
 \psi_E(a,T)=\frac{1}{\sqrt{2\pi}}\int \frac{h(q)}{\sqrt{v(q)}} e^{iqT-ik(q)(a-100)}\,dq.
```

The factor $v^{-1/2}$ converts energy normalization to position normalization, since $`dq=v\,dk`$. Denote Fourier transformation with kernel $e^{iqT}/\sqrt{2\pi}$ by $\mathcal F$.

* **Fixed radiation reading.** At deadline $D$ take $`P_E(D)=\int_{100}^\infty\|\psi_E(a,D)\|^2 da`$. The current at the boundary is $`J_E=-\mathrm{Im}\,\langle\psi_E,\partial_a\psi_E\rangle/(2P)`$, with conjugation in the first argument. The local continuity equation gives $P_E(D)=\int_{-\infty}^D J_E(T)dT$. At very early times the right exterior has vanishing mass. For smooth spectral data this follows by integrating the phase by parts using $T-(a-100)/v<0$ for $T<0$. General square-integrable data follow by norm approximation and Plancherel.
* **Fixed scale.** Use the positive timestamp density $`A_E(T)=\|\mathcal F h(T)\|^2`$ at 100. Integration over finite bins defines a positive operator-valued measure on the transmitted channel. Integrating over the whole line gives $`\|h\|_2^2`$. Include reflection as a separate outcome. This is a chosen covariant free-channel readout. A detector model would have to implement or approximate it. For context see [Anastopoulos and Savvidou on time-of-arrival probabilities](https://arxiv.org/abs/quant-ph/0509020) and [quantum backflow and detectors](https://arxiv.org/abs/quant-ph/9803087).

The two densities can differ. Put $v_0=\sqrt2$ and $r=\sqrt{v/v_0}$. Differentiation at 100 gives

```math
 J_E(T)=\mathrm{Re}\,\langle\mathcal F(h/r),\mathcal F(rh)\rangle.
```

For example take a scalar transmitted packet constant on $[-Q,-Q/2]$, equal to $-c$ times that constant on $[Q/2,Q]$, zero elsewhere and normalized, with $c=1-5\times10^{-11}$. At $T=0$ its unweighted transform is positive. The $r$-weighted one is negative since $`1-Q/(4P)<c^4(1+Q/(4P))`$, and the reciprocal-weighted one is positive. Thus even in this band a right-moving wave can have negative current.

**Uniform estimate.** Both $|r-1|$ and $|r^{-1}-1|$ are below $b=1.17\times10^{-10}$. Expand the two factors in the current about $\mathcal F h$. The linear terms combine using $r+1/r-2=(r-1)^2/r$. Cauchy–Schwarz in time and Plancherel give

```math
 \int |J_E-A_E|\,dT\le
 \left(\frac{b^2}{1-b}+b^2\right)\|h\|_2^2
 \le\eta\|h\|_2^2,\quad \eta=2.8\times10^{-20}.
```

This bounds the integrated negative current too. For every deadline $D$, cumulative arrivals up to $D$ differ from $P_E(D)$ by at most $\eta$. The bound survives any common mixture of deadlines, including a finite-resolution clock bin. Other preparations with a comparable velocity band obey this comparison even if their writing dynamics differ. The cancellation is second order in relative velocity spread.

## 3. What time is enough?

The ideal transmitted clock has spectral envelope $f(q)e^{-ik(q)L}$. The nominal crossing is at $\tau=L/v_0=70.00357\ldots$. Measuring time about $\tau$ amounts to using the envelope $g=f e^{-iL(k-k(0)-q/v_0)}$. Direct integration gives $`\|f\|=1`$,

```math
 D_1=\|f'\|=\pi/(\sqrt3 Q),\qquad D_2=\|f''\|=\pi^2/(\sqrt3 Q^2).
```

Both $f$ and $f'$ vanish at the band edges. Put $v_-=1.414$, $d=LQ/(2P v_-^3)$ and $e=L/(2P v_-^3)$. These bound the first and second derivatives of the residual phase in magnitude. The root mean square time difference from $\tau$ is at most $D_1+d<0.00178$. Its fourth moment is $`\|g''\|^2`$, hence
$$
 B=D_2+2dD_1+d^2+e<5.44\times10^{-6},\qquad
 \Pr_{\rm ideal}(|T-\tau|\ge t)\le B^2/t^4.
$$
Finite bandwidth helps set an actual limit. For any normalized envelope supported on this band with finite temporal variance, its RMS about any chosen center is at least $\pi/(2Q)$ by the Dirichlet inequality on $[-Q,Q]$ after removing the center phase. Indeed the envelope has zero boundary traces and the first eigenvalue of $-\partial_q^2$ is $(\pi/(2Q))^2$. The chosen packet spends a little extra width to control late tails.

Choose any $D$ in $[74,76]$. The ideal probability of being late is below $1.3\times10^{-13}$. Let $\delta=B/(74-\tau)^2$ bound the norm of the late amplitude. The actual transmitted temporal envelope differs in norm by at most $\varepsilon$ from the ideal one. For a report certain under $U$, project this difference onto the union of wrong reports and late arrivals. The actual projected norm is at most $\varepsilon+\delta$. Adding reflection and the cumulative current correction yields
$$
 \boxed{\Pr(\text{wrong or missing at deadline})\le
 (\varepsilon+\delta)^2+\rho^2+\eta <1.009\times10^{-8}.}
$$
For general readout distributions take any event excluding the missing category, with effect $M$ on the transmitted time and label space including the deadline cut. The actual and ideal transmitted vectors $s,t$ have norms at most one and $`\|s-t\|\le\varepsilon`$. Subtracting $I/2$ from $M$ gives

```math
 |\langle s,Ms\rangle-\langle t,Mt\rangle|
 \le \|s+t\|\,\|M-I/2\|\,\|s-t\|+\tfrac12|\|s\|^2-\|t\|^2|
 \le\varepsilon+\rho^2/2 .
```

The norm deficit is exactly the reflected probability. Add $\delta^2$ for ideal lateness and $\eta$ for the corresponding cumulative current correction. Events containing the missing category follow by complementation. This proves a total variation bound. Both columns below count every trial.

| Transmission amplitude tolerance | Certain-target failure below | General report total variation below |
|---:|---:|---:|
| $10^{-4}$ | $1.009\times10^{-8}$ | $1.001\times10^{-4}$ |
| $5\times10^{-8}$ | $1.616\times10^{-11}$ | $5.001\times10^{-8}$ |

The tighter row uses the same conservative reflection bound. Neither row bounds uncontrolled hardware errors.

## 4. How localized is the incoming preparation?

At $T_i=-1/(2v_0)$ the freely extended incoming packet is centered nominally at $a=1/2$. In $k$ its amplitude is $\sqrt v f(q)e^{iqT_i}$ with spatial phase $e^{-ik(a-1)}$. Under the unitary change of measure, differentiation in $k$ acting on $\sqrt v f$ corresponds to $\mathcal D=v\partial_q+1/(4Pv)$ acting on $f$. Thus
$$
 \mathcal D^2 f=v^2 f''+P^{-1}f'-f/(16P^2v^2).
$$
Put $v_+=1.415$ and $u=Q/(2Pv_-)$. The square root of the fourth position moment about $1/2$ equals $`\|(\mathcal D+iT_i(v-v_0))^2 f\|`$. With $|v-v_0|\le u$ this is at most
$$
 X=v_+^2D_2+D_1/P+1/(16P^2v_-^2)
 +2|T_i|u(v_+D_1+1/(4Pv_-))+|T_i|/(2P)+(T_i u)^2.
$$
The norm outside $[0.1,0.9]$ for the free incoming packet is at most $x=X/0.4^2$. On the interval itself the scattering state equals the sum of the incoming and reflected free extensions. Those extensions are orthogonal on the full line because their momentum supports have opposite signs. The magnitude of their overlap restricted to the interval is therefore at most $x\rho$ by taking the complement. The normalized scattering state has probability at least $1-x^2-2x\rho>1-5.2\times10^{-9}$ inside this positive interval. This is concentration of an asymptotic scattering preparation. It does not impose a boundary condition at zero or prepare a compactly supported state.

## 5. Why a selected time slot can reverse the result

As a stress test of the estimates alone, send a single ideal input to two orthogonal labels with amplitudes
$$
 e^{-ikL}(\sqrt{1-z^2},\ z e^{-4.5iq}),\qquad z=9\times10^{-5}.
$$
This column is normalized and extends to a unitary at each $q$. Its distance from the ideal column is at most $\sqrt{z^2+z^4}<10^{-4}$. Only $8.1\times10^{-9}$ of all trials have the wrong label. Select just the timestamp window $[\tau+4,\tau+5]$. The right mass there is at most $B^2/4^4$ and the delayed wrong mass is at least $z^2(1-B^2/0.5^4)$. **More than 99.998% of selected arrivals are wrong.** For the tighter row, choose $z=4\times10^{-8}$, delay 300.5 and window $[\tau+300,\tau+301]$. The same calculation gives more than 99.9997% wrong among selected arrivals. These examples test what a uniform transmission bound can guarantee. They do not claim the proposed matter pulses realize such delays. Fixing a different experimental event can overwhelm the accuracy of a comparison between clocks.
