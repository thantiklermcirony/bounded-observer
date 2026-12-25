# Two local readings without the clock phase

**Daniel John Murray · R188 · Internal records and calibration**

[Guide](README.md) · [Energy-resolved test](Witness.md) · [Backreaction](Gravity.md) · [Checks](guard.py)

The [full-size examples](Gravity.md) require a single-probe reference angle of hundreds of millions of radians. Can an observer recover the distinction without reading the apparatus energy, or knowing that angle at all?

**Yes, for the two supplied clock designs.** Repeat the same preparation with an unknown but fixed density advance in $[1.49,1.51]$ instead of exactly 1.5. Keep the probe gap at $d=+\sqrt{\pi A/1.5}$. Make two sets of local measurements on the two fresh probes and **discard the clock**. The mean rule predicts zero. Every separable two-probe state scores at most 0.5. The reduced rule predicts a score greater than 0.989. No binning by energy or outcome selection is used. The assumption of repeatability across launches is important.

## 1. What to measure

Estimate the two numbers

```math
 x=\tfrac12\langle XZ+ZX\rangle,\qquad
 y=\tfrac12\langle YZ+ZY\rangle,\qquad
 S_*=\sqrt{x^2+y^2}.
```

Adjacent letters mean operators on distinct probes. A fair coin can select which probe receives $Z$. Each run then contributes the product of the two signs in one of two groups. No two incompatible readings occur in the same run. The two transverse axes need a consistent phase convention. A fixed common rotation of those axes leaves $`S_*`$ unchanged.

The length is the maximum over a **single** angle of $x\cos\alpha-y\sin\alpha$. The [separable bound](Witness.md) applies to every angle. The maximum obeys it too. Likewise a change of the pure joint output vector by at most $\epsilon$ changes this score by at most $2\epsilon$, since each fixed-angle observable has norm at most one. A lower bound on this length certifies a property of the probe pair after the other degrees of freedom have been traced out.

## 2. Why the large hidden energy need not wash it out

Let $\tau\in[1.49,1.51]$ be the actual common advance. In the spectral comparison use the free clock from Gravity. Its energy label $h$ is now only a calculation device. Put

$$
 \alpha(h)=\tau[f_A(h+d)-f_A(h)],\quad
 \beta(h)=\tau[f_A(h+2d)-f_A(h+d)],\quad
 \theta(h)=\alpha(h)-\beta(h).
$$

At each $h$ the raw complex signal is $(e^{-i\alpha(h)}-e^{-i\beta(h)})/2$, by applying $X+iY$ to either probe. Average these complex numbers **before** taking the magnitude. From the curvature bounds in Witness,

$$
 \frac{149}{150}\frac{61}{64}\pi\le\theta(h)\le \frac{151}{150}\pi,\qquad
 |\theta(h)-\pi|<0.17 .
$$

Use $h_0=3\pi C$, the mean free clock energy from the centered momentum distribution. At $h_0$ the two signed complex contributions have angle separation below 0.17. Project on their bisector. This is a mathematical lower bound on the length. The experiment need never calculate this direction. Both phase slopes have magnitude at most $\tau d/A$. The root mean square angular deviations from the bisector, for each contribution separately, are therefore bounded by

$$
 0.085+\sigma,\qquad
 \sigma=\frac{1.51 d}{A}\sqrt{\mathbb E(h-h_0)^2}.
$$

This uses the triangle inequality in mean square. The cosine bound gives $`S_*\ge 1-(0.085+\sigma)^2/2`$ for the reference state. An arbitrary state spread over the whole energy range need not obey a useful bound. The prepared clock packets do.

## 3. The actual energy spread of the clock

Use the box convolution in [Autonomy](Autonomy.md) with $a=1/(16J)$ for the packet, $J=25600$, and $H_N=\sum_{j=1}^N 1/j$. Differentiate the base box. Its two endpoint masses, each of size $1/a$, act on the convolution of the remaining positive boxes. That convolution has $L^2$ norm at most $\sqrt{H_N/a}$ by the first remaining box and unit mass of the rest. The two translates overlap only at an endpoint. The original packet before normalization has norm at least $1/\sqrt{2a}$. Thus the normalized packet obeys $`\|\psi'\|_2^2\le4H_N/a^2`$.

The Fourier projection commutes with the derivative. The normalized projection can increase this norm by at most a factor $1/(1-10^{-6})$ since the omitted norm bound in Autonomy is smaller than $10^{-6}$ here. The centered momenta have zero mean by conjugate symmetry. The three initial packets are independent, hence

$$
 \mathbb E(h-h_0)^2\le
 \frac{12H_N}{a^2(1-10^{-6})^2}.
$$

This is a bound on the free reference state, preserved by the energy-diagonal evolution. The [arithmetic](guard.txt) gives $\sigma<0.042$ for both large designs.

**Transfer to the gravitating apparatus.** In the spectral estimate of Gravity replace $T$ by $\tau$. On the same complex neighborhood the new derivative differs from $3/2$ by at most $0.01+1.51(\sqrt{64/59}-1)<1/12$. The proof and constants are unchanged. The global phases and entanglement of the programmed source labels do not affect the reduced pair in the reference, since its unitary factors between those labels and the joint free clock and probes. The vector error bound applies to this comparison. For the less accurate of the two designs it costs at most 0.002 in score. Thus

```math
 \boxed{\displaystyle S_*\ \ge\ 1-(0.085+0.042)^2/2-0.002\ >\ 0.989.}
```

The common-rate prescription gives zero for the ideal initial probes even if the apparatus is operating. This comparison gives the same programmed label phase to high accuracy under either prescription, with opposite verdicts on untouched matter.

## 4. A finite decision and a failure mode

Use 1,000 independent launches for each signed component, with a common stable ensemble and accuracy budget. Preassign the groups independently of outcomes. Estimate $`S_*`$ from the two means. If each signed mean is within 0.14 of its own expectation, the error in the length is at most $\sqrt2(0.14)<0.20$. Allow a further 0.03 total systematic error in length toward the competing verdict. At a threshold of 0.75 both margins exceed 0.20. Hoeffding's inequality and a union bound give decision error at most $4e^{-1000(0.14)^2/2}<0.00023$ under each specified class. These are planned launches. No human or physical experiments took place.

**Timing that changes between runs is different.** Consider the reference with two equally likely advances $\tau_0\pm\Delta$ and choose $\Delta=\pi/[2(f_A(h_0+d)-f_A(h_0))]$. At the mean energy the first contribution averages exactly to zero. At nearby energies its surviving factor has magnitude bounded in root mean square by $\Delta\sigma/1.51$. The second contribution has the same bound plus $\Delta d^2/A$, since its frequency differs by at most $d^2/A$. Averaging both and adding the program discrepancy gives

```math
 S_*\le \Delta(\sigma/1.51+d^2/(2A))+2\epsilon .
```

In the two designs $\Delta<10^{-8}$, so this can erase the signal despite the tolerance to a much larger fixed offset. Maintaining a reproducible phase across runs or independently tracking fluctuations remains a physical requirement. This score cannot be used to infer which mechanism caused a null result without such control.

**What could still imitate it?** A hidden interaction or entangled preparation, an incorrect measurement model, or selection based on the apparatus record. The [interaction cost](Witness.md) still applies at the maximizing true direction. No explanation of the physical origin of the assumed shared constraint follows from these calculations alone.
