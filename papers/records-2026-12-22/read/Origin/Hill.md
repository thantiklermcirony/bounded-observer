[All studies](../../ORDER.md) · [Original source](../../collection/Origin/Hill.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The neighbouring past makes the right kind of motion at the wrong scale

[Guide](README.md) · [Sensitivity proof](Basin.md) · [Absolute bound](Ceiling.md) · [Simulation](../../collection/Origin/hill.py) · [Results](../../collection/Origin/hill.txt)

**The alternative early history does generate the familiar growing relation.** On eight trial modes near the survey wavelengths the modulus of the gravitational potential divided by the surviving sum lies between 0.6000 and 0.6006 when the calculation enters the oscillating regime. The amplitude of that sum is around $10^{-47}$ in the illustrative physical conversion. Generating the right ratio has not generated the required signal.

This is a numerical continuation of the downhill solution with a late dust normalization. It is separate from the [proof that a nearby history exists](Basin.md) and the [finite-mode upper bound](Ceiling.md). We did not numerically identify the exact value of $C'$ that returns to zero phase today.

## Why the slope is steep

Near the potential maximum set $x=\pi/2-\alpha$, $h_t^2=1/3+A/m^2$. In forward time $mt$ the growing solution to the linearized equation $x''+3h_t x'-x=0$ has $x\propto a^\lambda$, with
$$
 \lambda=\nu-\tfrac32,\qquad \nu=\sqrt{\tfrac94+1/h_t^2}=2.291287847\ldots
$$
This is a fast departure, in the sense discussed in [Linde's fast-roll analysis](https://arxiv.org/abs/hep-th/0110195). In the limiting phase equation $v\to0$ and $\Omega^2\to k^2-m^2$ in the sense that the difference tends to zero. For $u=aQ$ and conformal time $\eta$ one obtains at leading order
$$
 u''+\left[\ell-\frac{\nu^2-1/4}{\eta^2}\right]u=0 .
$$
Here $\ell=n(n+2)$, $b=\sqrt\ell/a_0$, and the leading expansion is $a\sim-1/(m h_t\eta)$. Primes now denote conformal time. This does not require vanishing spatial curvature. It uses the separated phase equation and the cancellation in this particular expansion law.

The incoming solution is proportional to $`\sqrt{-\eta}\,H_\nu^{(1)}(-\sqrt\ell\eta)`$. Use the [large-argument normalization](https://dlmf.nist.gov/10.17) and [small-argument limit](https://dlmf.nist.gov/10.7). In the near-maximum approximation $Q$ grows as $a^\lambda$ outside the expansion scale. The rms per log degree of $HQ/v$ is approximately

```math
 \frac{m h_t}{2\pi}\sqrt{\frac{\hbar}{\kappa}}\,
 \frac{2^\lambda\Gamma(\nu)}{\Gamma(3/2)\lambda x_{\rm cross}}
 \left(\frac{n+1}{\sqrt\ell}\right)^{3/2}
```

where $by=H$ defines crossing. The expression uses a moving background, never the exact static maximum where $v=0$. As $x_{\rm cross}\propto b^\lambda$, the leading large-degree index, defined by power per log interval proportional to $b^{n_s-1}$, is $n_s=4-2\nu\simeq-0.582576$. A cold mapping with density amplitude proportional to $b^2$ times this variable would give dimensional density power proportional to $b^{n_s}$. That explains the red slope tested in [Power](Power.md). For context, [Planck 2018 Table 2](https://arxiv.org/pdf/1807.06209) gives $n_s=0.9649\pm0.0042$ under its standard cosmological model. The comparison here is diagnostic. Our example lacks a radiation and recombination calculation.

## Continue through the first oscillations

Integrate $x'=r$, $r'=\sin x\cos x-3hr$, $(\log a)'=h$ in $mt$, with $h^2=A/m^2+(r^2+\cos^2 x)/3$. Start with $r=h_t\lambda x$. Match to the late dust coefficient at the final integration point using
$$
 3C y_f^3/m^2=r_f^2+\cos^2 x_f-3h_f r_f\cos x_f.
$$
The last term is the energy correction of [Basin §3](Basin.md). This is a matching approximation. The refined trial gives $y_f\simeq2.62\cdot10^6$ and $y_{\rm exit}\simeq1.41636\cdot10^8$.

For each discrete degree start the canonical mode at $k/H=100$ or 200, with $U/Q=-H-ik$ and incoming amplitude as in [Ceiling §3](Ceiling.md). Integrate the two quadratures through the exact $\Omega^2$ of the numerical background. Use the nonsingular $T$ in [Vacuum (3)](../Selection/Vacuum.md) at matching. We compare with the near-maximum formula **without** its tiny sphere factor. The numerical evolution itself includes that factor.

| Numerical check | Result |
|---|---:|
| Change of relative integration tolerance from $10^{-10}$ to $2\cdot10^{-11}$ | Maximum rms change below $2\cdot10^{-9}$ in relative terms |
| Simultaneous change of starting $x$ from $10^{-6}$ to $3\cdot10^{-7}$, incoming ratio from 100 to 200, integration length from 420 to 880 and tolerance to $3\cdot10^{-11}$ | Maximum relative change 0.0112% or less |
| Two-point index across $b\simeq2.5$ to $9.5$ | $-0.58448$ |
| Largest departure from the leading rms formula on 14 samples | Below 0.3% |

These are convergence checks on a finite experiment. The displayed $T$ is at matching and is not an exact measurement of today's $A_g$. The conclusion about inadequate motion follows independently from [Stream](Stream.md) and the absolute [ceiling](Ceiling.md), which include the subsequent evolution.
