[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R139/Packets/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# From an exact clock to a finite transfer measurement

[Direct field calculation](../../../../papers/signal-2026-12-25/Inside-R139/Packets/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R139/Packets/check.txt) · [Envelope theorem](../Gain/README.md) · [Cost of a conjugate response](../Readout/README.md)

## 1. Which clock?

Use real fields $r,a,h$ on a line with canonical time and spatial kinetic terms of unit coefficient. Take

$$
V=2(a+gr^2)^2+8[1-\cos(h+g(r^2+ar))]+\tfrac12\kappa r^2(1-\cos h).
$$

At the chosen zero vacuum the squared frequencies at rest are $0,4,8$. The two relevant third derivatives are $\lambda=V_{hrr}=16g$ and $\mu=V_{har}=8g$. The R138 value $g=1/8$ was a choice in a construction. The frequencies and incidence of the resonances leave its magnitude open.

For $0<\alpha<\sqrt8$ put $\Omega=\sqrt{8-\alpha^2}$. On $r=a=0$ the sine-Gordon breather is

$$
h_0=4\arctan\left[\frac{\alpha}{\Omega}\mathrm{sech}(\alpha x)\sin(\Omega t)\right].
$$

Its rest energy is $16\alpha$ by the integral of $h_t^2/2$ at zero time. The [original finite clock](../Floquet/README.md) has $\alpha=2$. Here we investigate weak, broad clocks with $\alpha\to0$. The decreasing amplitude and increasing width compete. Oscillon radiation and the importance of crossing time in parametric amplification have precedents in [Hertzberg](https://arxiv.org/abs/1003.3459) and [Levkov, Panin and Tkachev](https://arxiv.org/abs/2004.05179).

For $\Box=\partial_t^2-\partial_x^2$, the exact transverse **first variation** is

```math
\begin{aligned}
\Box r+[\lambda\sin h_0+\kappa(1-\cos h_0)]r+\mu\sin h_0\,a&=0,\\
(\Box+4)a+\mu\sin h_0\,r&=0 .
\end{aligned}
```

The clock is prescribed only in this first variation, which follows by differentiation of the autonomous solution. Backreaction on $h$ starts at quadratic order in the transverse amplitudes.

## 2. Two normalized couplings

Let $X=\alpha x$, $T=\alpha t$, $`s=\mathrm{sech}\,X`$. Then $\sin h_0=4\alpha s\sin(\Omega t)/\Omega+O(\alpha^3)$ and $1-\cos h_0=O(\alpha^2)$ uniformly. For $\Omega>2$ choose

$$
k=(\Omega^2-4)/(2\Omega),\qquad w=\Omega-k,\qquad w^2=k^2+4.
$$

The two carriers are $`r=\sqrt\alpha\,A(T,X)e^{ikx-ikt}`$ and $`a=\sqrt\alpha\,B(T,X)e^{ikx+iwt}`$. The second is the conjugate of a positive-frequency wave moving to the left. Use complex data by linearity. In the first equation the resonant coefficients after division by $\alpha^{3/2}$ are $-2ik(A_T+A_X)$ and $2i\mu s B/\Omega$. In the second they are $2i(wB_T-kB_X)$ and $-2i\mu s A/\Omega$. Thus the limiting equations have the form

$$
A_T+A_X=\rho s B,\qquad 3B_T-B_X=\rho s A,
\qquad \rho=\lim_{\alpha\to0}\frac{\mu}{\Omega k}=4g .
$$

The two exact ratios differ from $3$ and $4g$ by $O(\alpha^2)$. For two $r$ waves, the positive and conjugate carriers instead use $k=\Omega/2$, opposite group speeds of magnitude one, and coefficient $\lambda/(\Omega k)\to4g$ as well. At this carrier the $a$ frequencies $k$ and $3k$ are separated from $\sqrt{k^2+4}$ in the limit. The stationary rotation angle in either case is $\pi\rho$.

**Both channels are marginal at the chosen coupling.** An early calculation used $2\mu/(\Omega k)$ in the mixed channel. That overcounts the sum harmonic of the sine. It predicted a factor $e$ for specially chosen packets at $T=4$. In the direct test at $\alpha=1/32$, the two responses are 1.181 and 1.245. They reach 2.716 each when the coupling is actually doubled. The failed prediction is included in the replay.

## 3. Why a fixed-time envelope estimate survives the massless mode

Here is a continuum estimate for the **mixed** projection. For each fixed $`T_*>0`$, take compact $C^3$ initial envelopes as in the [finite-packet proof](../Gain/README.md), with bounded derivatives through order three. Along the limiting transport evolution these bounds remain finite on $`[0,T_*]`$ by the characteristic equations and differentiation. Constants below may depend on $`T_*`$ and the fixed couplings. The argument also allows any bounded matrix of extra coefficients of order $\alpha^2$ multiplying $(r,a)$ in the first variation. It does not cover new leading couplings, derivative interactions or a change to the clock.

**Cancel nonresonant harmonics.** Insert the two carriers into the field equations. At order $\alpha^{3/2}$, apart from the resonant terms already treated, there are four terms. For a harmonic $e^{ikx-i\nu t}$ the free symbol is $k^2+m^2-\nu^2$.

| Field | Frequency | Symbol |
|---|---|---|
| $r$ from $r$ | $k-\Omega$ | $-4$ |
| $r$ from $r$ | $k+\Omega$ | $4-2\Omega^2$ |
| $r$ from $a$ | $k-2\Omega$ | $-2(\Omega^2+4)$ |
| $a$ from $r$ | $k+\Omega$ | $8-2\Omega^2$ |

Each stays away from zero for small $\alpha$. Add the negative of each term divided by its symbol to the approximate field. A derivative hitting a slow factor contributes another $\alpha$. The resulting residual has $L^2(dx)$ norm $`O_{T_*}(\alpha^2)`$, since the packet length is of order $1/\alpha$. The correction itself and its first derivatives have $L^2$ norm $`O_{T_*}(\alpha)`$.

**Bound the error for time $`T_*/\alpha`$`.** In a massless channel the ordinary energy misses the field value. A direct bound on the order-`$`\alpha`$ potential would lose uniformity. For the error equations with forcing given by the residual change variables to

$$
r=(1+U)R,\quad a=D+W R,\quad
U=\frac{4\lambda\alpha}{\Omega^3}s\sin(\Omega t),\quad
W=\frac{4\mu\alpha}{\Omega(\Omega^2-4)}s\sin(\Omega t).
$$

These coefficients and their first derivatives are $O(\alpha)$, with $1+U$ separated from zero. The terms $\Box U$ and $(\Box+4)W$ cancel the two order-$`\alpha`$ multiples of undifferentiated $R$ up to $O(\alpha^3)$. The products of small coefficients are $O(\alpha^2)$. Solve the first transformed equation for $\Box R$, then substitute it in the second to remove $W\Box R$. Both transformed forces are bounded in $L^2$ by a constant times

```math
\alpha(\|R_t\|+\|R_x\|+\|D\|)+\alpha^2\|R\|+\|\text{residual}\|.
```

Here $`\|\cdot\|`$ means $L^2(dx)$. Use the sum of squared norms of $R_t,R_x,\alpha R,D_t,D_x,2D$ as $E$. Integration by parts and Cauchy–Schwarz give

```math
\frac{d}{dt}\sqrt E\le C\alpha\sqrt E+C\|\text{residual}\| .
```

One may use $\sqrt{E+\varepsilon}$ before taking the zero limit. The change of variables and its inverse preserve equivalence of these weighted norms uniformly in small $\alpha$, by the same derivative bounds. Thus for $O(\alpha)$ initial error in this norm, integration to $`T_*/\alpha`$ gives $`O_{T_*}(\alpha)`$ error. There is no uniform-in-$`T_*`$ assertion.

**Select genuine free packets.** Prepare only negative-frequency $a$ data with the $B$ window, projecting its spectrum to $|p-k|\le0.32$. For the bare scaled envelope the norm of the removed tail, including one spatial derivative, is $O(\alpha)$ by the Fourier derivative bound about $k$. The exact free initial time derivative differs from $iw$ times the packet by $O(\alpha)$ because the dispersion is Lipschitz. The slow initial derivatives and the corrector also cost $O(\alpha)$. The selected positive-frequency $r$ readout is on the same hard band, bounded away from zero for small $\alpha$. Its projection is continuous in the error norm since $`\|r_x\|`$ controls $`\|r\|`$ there.

Canonical amplitudes use $`(\sqrt{\omega}\,\hat q\pm i\hat p/\sqrt{\omega})/\sqrt2`$. Their leading carrier normalizations are $\sqrt{2k}$ and $\sqrt{2w}$, with $w/k\to3$. Approximating these smooth weights on the band by their centre values costs $O(\alpha)$ by the derivative estimate. Therefore the full normalized conjugating coefficient, after removing free carrier phase, obeys

$$
\beta_\alpha(T)=\beta(T)+O_T(\alpha)
$$

for the mixed packets in the theorem. This is a statement about the classical linearized initial value problem. In particular no uniform bound on these coefficients can hold jointly over all small amplitudes and observation times. Taking $\alpha\to0$ first at each fixed $T$ matters.

## 4. Numerical challenge

The replay solves the transverse equations directly using a periodic spectral grid. Free waves evolve by their exact Fourier rotation. The potential applies symmetric endpoint half kicks and interior full kicks. The input in the main test has no $r$ component. A separate run uses both exponential-mode profiles at twice the coupling. The grid's $p=0$ massless component propagates as a free drift between kicks. It is excluded from the selected input and output windows.

| Slow time | $\alpha$ | $\kappa=0$, magnitude | $\kappa=2$, magnitude | Envelope |
|---:|---:|---:|---:|---:|
| 8 | 1/4 | 0.7981 | 0.7978 | 0.7555 |
| 8 | 1/32 | 0.7557 | 0.7556 | 0.7555 |
| 24 | 1/4 | 1.5473 | 1.5680 | 1.4446 |
| 24 | 1/32 | 1.4456 | 1.4457 | 1.4446 |

The complex phases also converge, more slowly. The transcript includes box and resolution checks. The periodic finite-grid example uses a different evolution algorithm from the envelope transport replay. It checks the asymptotic result without establishing a rigorous rate constant.

The apparatus preparing the phases and resolving broad wave packets still has a cost. Treating the oscillation as a classical background for arbitrarily many emitted quanta would ignore its finite energy. That is the [next consistency test](../Readout/README.md).
