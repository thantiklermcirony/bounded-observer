[All studies](../../ORDER.md) · [Original source](../../collection/Correction/Quantum.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a small receiver read the surviving sign?

[Guide](README.md) · [Classical geometry](Geometry.md) · [Propagation](Kernel.md) · [Earlier aperture argument](../Local-Record/Aperture.md)

**The classical signed mean can survive while every late local measurement of these quantum currents loses the bit.** For the preparation below, fixed coordinate width gives a signal to noise ratio of order $t^{-1/2}$. An average over a fixed fraction of the causal interval retains nonzero contrast. This comparison concerns one preparation per trial and fixed quantum scale $\eta>0$.

## 1. Preparation and infrared condition

Quantize the two commuting signal channels of [Geometry](Geometry.md) on the line in a fixed real lift. For each channel, dividing out the common coupling and transverse cell factor gives

```math
 S=\tfrac12\int t(\phi_t^2-\phi_x^2)\,dx\,dt,\quad
 \Pi=t\phi_t,\quad
 H(t)=\tfrac12\int(\Pi^2/t+t\phi_x^2)\,dx,\quad
 [\phi(x),\Pi(y)]=i\eta\delta(x-y).
```

Thus $\Pi=tD$, whereas the signed spatial readout is $tB=t\phi_x$. Use the instantaneous oscillator vacuum at $t=1$. With $`\widehat u(k)=\int e^{-ikx}u(x)\,dx`$, $q=|k|$ and measure $dk/(2\pi)$, the two symmetrized initial spectra are $\eta/(2q)$ and $\eta q/2$, with zero cross covariance. Use only derivatives or zero-integral tests of $\phi$ to avoid the massless zero mode. Propagate observables by the linear canonical equations. No common unitary implementer for all times is assumed. For related representation issues on a circle see [Corichi, Cortez and Mena Marugán](https://arxiv.org/abs/gr-qc/0603006).

Take coherent means $`\phi(1,x)=\int_0^x h(y)\,dy`$, $\Pi(1,x)=0$. Let $f,g$ be smooth nonnegative even pulses supported in $1\le |x|\le2$ and $4\le |x|\le5$ respectively, each of mass $\pi/2$ on the positive side. Compare
$$
 h=e_1(f-g),\qquad -e_1(f+g),\qquad \pm e_2 f-e_1g .
$$
All have the same initial stress shift because the supports are disjoint. Their respective $M=\int h$ are $0,-2\pi e_1,\pi(\pm e_2-e_1)$. For the diagonal generators in Geometry, $\exp(i\sum M_jH_j)=I$ in every case. Compact closure still permits different lifted increments. The last pair has identical classical stress throughout by internal reflection. Reading its sign requires a calibrated second axis and spatial orientation.

The initial excess energy is $\frac12\int |h|^2 dx$. A vacuum displacement with data $(u,v)$ has squared coherent amplitude
$$
 N=\frac1{2\eta}\int\left(q|\widehat u|^2+|\widehat v|^2/q\right)\frac{dk}{2\pi}.
$$
For $u'=h,v=0$, nonzero $M$ makes this diverge logarithmically at zero. Such a sector can be specified by its local current means and vacuum covariance. For an actual finite experiment choose $L$ large enough to put both copies in
$$
 h_L(x)=h(x)-[h(x-L)+h(x+L)]/2
$$
outside the receiver's entire past footprint at time one. This even profile has zero integral, so $u=\int_0^x h_L$ is compact and $`\exp(-i\int u\cdot\Pi\,dx/\eta)`$ prepares the shift. With disjoint copies the initial excess energy grows by a factor $3/2$ and equal stress is preserved. Finite propagation gives the identical local test. Taking later deadlines needs more space. For fixed $L$ the ultimate signed mean vanishes.

## 2. An explicit readout

Let $w$ be a nonzero real smooth test supported in $[-1,1]$, $w_R(x)=w(x/R)/R$. Measure $`X=t\int w_R\phi_x\,dx`$ in one channel. A calibrated Gaussian pointer with $[Q,P]=i\eta$ coupled by $\exp(-i\lambda XP/\eta)$ reads $Q+\lambda X$. Independent centered pointer noise adds $\mathrm{Var}(Q)/\lambda^2$ after calibration. The momentum kick $\lambda t w_R'P$ costs mean field energy $`\lambda^2t\langle P^2\rangle\|w'\|_2^2/(2R^3)`$. This ideal coupling assumes access across the aperture and subsequent comparison of readings.

By the [kernel](Kernel.md), for $R=o(t)$ the vector mean tends to $(M/\pi)\int w$. A zero-integral test cancels the leading signal. For $R=\rho t$ with $0<\rho<1$ the limit is

```math
 \frac M\pi\int\frac{w(y)}{\sqrt{1-\rho^2y^2}}\,dy .
```

Indeed for $r/t\to z$ strictly inside the cone the same kernel substitution gives $tk(t,r)\to1/(\pi\sqrt{1-z^2})$, uniformly bounded away from the fronts.

For the variance write $\widehat\phi(t)=F\widehat\phi(1)+G\widehat\Pi(1)$. The mode equation $y''+y'/t+q^2 y=0$ and the [Bessel Wronskian](https://dlmf.nist.gov/10.5) give
$$
 F=\tfrac{\pi q}2[J_1(q)Y_0(qt)-Y_1(q)J_0(qt)],\quad
 G=\tfrac\pi2[J_0(q)Y_0(qt)-Y_0(q)J_0(qt)].
$$
Set $S_q=F^2+q^2G^2$. The Gaussian variance is

```math
 V=\frac{\eta t^2}{2\pi}\int_0^\infty q|\widehat w(Rq)|^2 S_q\,dq .
```

Writing $W(q)=\sum_{\nu=0,1}(J_\nu(q)^2+Y_\nu(q)^2)$ gives

```math
 \begin{aligned}
 R\text{ fixed}\quad & V/t\longrightarrow
   \frac{\eta}{8}\int_0^\infty q^2 W(q)|\widehat w(Rq)|^2\,dq,\\
 R\to\infty,\ R/t\to0\quad & V\sim\frac{\eta t}{2\pi R}\|w\|_2^2,\\
 R=\rho t\quad & V\longrightarrow
 \frac{\eta}{2\pi}\int_0^\infty pJ_0(p)^2|\widehat w(\rho p)|^2\,dp .
 \end{aligned}
```

All coefficients are positive. To verify the limits use

```math
 S_q+(F_t^2+q^2G_t^2)/q^2\le C\min\{1,(1+q)/(tq)\}.
```

The first bound follows by differentiating $y^2+y'^2/q^2$ for $F,qG$. For $qt\ge1$ use the [small](https://dlmf.nist.gov/10.7) and [large](https://dlmf.nist.gov/10.17) argument bounds, giving $Cq^2 W(q)/(qt)$. For fixed $q>0$, averaging the large-$`qt`$ sine and cosine squares in $tS_q$ gives $\pi qW(q)/4$. In the second limit put $p=Rq$. On compact positive $p$ intervals, $qt S_q=(2/\pi)\cos^2(qt-\pi/4)+o(1)$ since $qY_1(q)\to-2/\pi$. Oscillatory terms integrate to zero. The bound controls both tails and Parseval gives the coefficient. In the third limit put $p=qt$ and use $S_{p/t}\to J_0(p)^2$.

For the last pair and nonnegative unit-integral $w$, a sign test in channel two succeeds with probability $\Phi(|\mathbb EX|/\sqrt{V+\mathrm{Var}(Q)/\lambda^2})$ for equal priors, where $\Phi$ is the standard normal distribution function. At fixed width even the ideal pointer approaches chance. Choosing $\lambda\propto t^{-1/2}$ keeps the kick energy bounded there with the same scaling of the advantage. For width $\rho t$ a fixed coupling retains an advantage.

## 3. Could a different local measurement recover the sign?

For these preparations any effect in the two current algebras of the diamond $`|x|+|s-t|<R`$ has probability difference at most

```math
 \boxed{\min\{1,C\sqrt{R^3/(\eta t)}\}},\qquad 1\le R=o(t).
```

Here $s$ denotes area time inside the diamond. This upper bound need not be sharp for growing $R$. It applies to joint tests with independent ancillary systems.

To prove it, cut the difference of the two classical Cauchy data at time $t$ by a smooth even cutoff equal to one on $[-R,R]$ and zero outside $[-2R,2R]$, with slope $O(1/R)$. Call the result $(u,v)$ in field and canonical momentum units. In this region the kernel gives $B=O(t^{-1})$, $B_t=O(t^{-2})$ by differentiating its interior integrand. Both field and momentum are odd. Integrating from zero gives
$$
 |u|+|v|=O(R/t),\qquad |u_x|=O(1/t),\qquad \int v=0 .
$$
Backpropagate the cutoff data to time one. The inverse mode matrix has rows $(tG_t,-G)$ and $(-tF_t,F)$ since $t(FG_t-GF_t)=1$. The preceding mode bound and Parseval yield

```math
 \eta N\le C\left[t(\|u\|_2^2+\|u_x\|_2^2)
 +t^{-1}(\|v\|_2^2+\|\partial_x^{-1}v\|_2^2)\right]\le C R^3/t .
```

The primitive of $v$ vanishes outside the cutoff and has size $O(R^2/t)$. By causality this displacement applied to the first preparation gives exactly the second one's means in the diamond, with identical covariance. Use the finite compensators above for both states. Their local probability difference is bounded by the global pure-state trace distance to the cutoff replacement, $\sqrt{1-e^{-N}}\le\sqrt N$, from the [coherent-state overlap](https://arxiv.org/pdf/1110.3234#page=7). This adapts the [earlier aperture argument](../Local-Record/Aperture.md) to the time-dependent line problem.

The classical constraint gives $\sigma(t,x)\ge-\log(t)/4$ for zero initial $\sigma$. Thus a fixed longitudinal proper length centred on the observer fits inside coordinate radius $O(t^{1/4})$, covered by the bound. This uses a common field algebra and classical calibration. Access to the metric itself, a message-dependent apparatus, stored early readings, noncommuting channels, compact phase operators and a quantum theory of the constraints all lie outside the test. In particular the variance of a smeared gradient does not determine a renormalized local stress.
