[All studies](../../ORDER.md) · [Original source](../../collection/Population/Uniform.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can finer and finer waves rescue the amplitude?

[Guide](README.md) · [Survey variance floor](Floor.md) · [Clock and density](Cost.md) · [Checks](../../collection/Population/uniform.py) · [Output](../../collection/Population/uniform.txt)

**No, for this quadratic mechanism and this measurement model.** The response cannot grow without limit when the starting waves get shorter. The same source constructed in [Chapter 29](../Structure/Forced.md) admits an energy bound at every spatial frequency. Combining it with the finite radial bins of the galaxy survey closes a loophole in the finite-band calculation.

Allow any finite collection of pure longitudinal standing marker waves, with no upper limit on their degrees. Keep the Chapter 29 uniform phase, uniform expansion preparation and background. Use isotropic Gaussian input or the bounded moment-matched construction in [Cost §6](Cost.md). Let $P_{\rm in}$ denote the initial point variance of the linear log marker volume disturbance, including the square of the perturbation amplitude. We bound the **quadratic contribution alone**, with no assertion that a large input can be described by truncation at this order.

| Effective redshift | Required $R_{\rm total}P_{\rm in}$ | Required $R_{\rm degree}P_{\rm in}$ |
|---:|---:|---:|
| 0.38 | above 381 | above 4445 |
| 0.51 | above 361 | above 4212 |
| 0.61 | above 323 | above 3768 |

$R_{\rm total}$ bounds the rms of the structured tracer field divided by the quadratic phase rms, allowing power to move between degrees. $R_{\rm degree}$ instead bounds that gain separately within each degree. A constant linear bias is one example of the second assumption. These are requirements from the [accepted survey residual](Floor.md), not measured bias parameters. At 0.1 rms input the second column of gain requirements, for example, needs more than 444,500 at redshift 0.38. Redshift and light-propagation effects from the markers themselves would be additional signals.

## 1. A bound on every output impulse

Use the notation of [Bound](../Structure/Bound.md) and [Forced](../Structure/Forced.md). Let $k=k_0 y$ be the **output** wavenumber, $J=v^2+s^2=2e$, $J_c=3Cy^3$, $R=J/H^2$ and
$$
 b=\frac{k^4}{2m^2J_c}=\frac{k_0^4 y}{6m^2 C}.
$$
We need a bound on the first component $P$ at an endpoint after a unit impulse of the drive $S$ in expansion time $N$. The initial hatted variables immediately after the impulse are $q=v/H$, $p=\dot v/H$, $P=0$. We suppress their hats here. Equivalently $(P,W)=(0,1+3g\eta)$ by the exact change of variables. The impulse is a representation of the response kernel. No physical delta function is required in the initial data.

**When $b\le2$ at injection**, the energy and averaging estimates of [Bound §§1–3](../Structure/Bound.md) apply on this subinterval, even if the mode had larger $b$ earlier. The estimates only use $b$ on the interval in question. The slow propagator contracts the sum norm. Starting from $(0,1)$ the absolute first component has upper derivative at most $\rho-(1+\rho)|P|$ with $0<\rho\le1.5$. It stays below 0.6. The exact comparison costs less than $0.00008$ per unit initial sum norm. Including the factor $1+3g\eta$ gives
$$
 |P|<0.6001.
$$
For arbitrary initial pairs the same exact propagator has sum norm below 1.00008.

**When $b\ge2$**, use an oscillator energy before returning to the slow variables. Between impulses [Forced (2)](../Structure/Forced.md) gives
$$
 \dot q=p+vP,\quad
 \dot p=-3Hp-(k^2+m^2-2s^2-3v^2)q+\dot v P,
 \quad k^2P=-(vp-\dot v q) .
$$
Set $\Omega^2=m^2+k^2$, $d=p+3Hq/2$, $h=\dot v+3Hv/2$,
$E^2=d^2+\Omega^2q^2$. With $\dot H=-v^2$,
$$
 \dot q=d-3Hq/2+vP,\quad
 \dot d=-3Hd/2-(\Omega^2-\Gamma)q+hP,\quad
 \Gamma=2s^2+1.5v^2+2.25H^2\le8.25H^2 .
$$
Here $k^2P=hq-vd$. Differentiating $E^2/2$ gives
$$
 -1.5HE^2-Hk^2q^2+\Gamma dq+(hd+\Omega^2 vq)(hq-vd)/k^2 .
$$
The two factors in the last numerator are orthogonal projections of $(d,\Omega q)$ up to scale. More explicitly,
$$
 (hd+\Omega^2 vq)^2+\Omega^2(hq-vd)^2=(h^2+\Omega^2v^2)E^2.
$$
This supplies a factor of two in the product estimate. Put $\epsilon=4.4\cdot10^{-7}$ and $M=1+1.5\epsilon$. Since $h=-1.5Hv-s\omega$, $\omega=m\cos\alpha$, we have $\sqrt{h^2+\Omega^2v^2}\le M\Omega\sqrt J$. Thus
$$
 \frac{d\log E}{dN}\le -1.5+4.125\epsilon+
 M^2\left[\frac{Jm}{2Hk^2}+\frac{J}{2Hk}\right] . \tag{1}
$$
The zero state stays zero. All bounds are on the same compact cosmological interval as the previous chapter.

Let $N_i$ be injection and $N_s$ the earlier of the endpoint or the crossing $b=2$. On this segment $b(N)\ge2e^{N_s-N}$. Since $J/J_c$ differs from 1 by at most $8\epsilon$ and $R\in(0.89,3)$, the first bracket term in (1) is

```math
 \sqrt{\frac{R(J/J_c)}{8b}}\le0.433015\,e^{-(N_s-N)/2}.
```

The second is at most $1.5H/k$, with $H/k<0.0005$ by $k^4\ge4m^2J_c$. Integrating for less than ten expansion units costs under 0.875 beyond the $-1.5$ term. Since $E_i\le\sqrt3 M\Omega_i$, this gives
$$
 E_s\le4.16\Omega_i e^{-1.5(N_s-N_i)}\le4.16(m+k_s).
$$
Consequently $|P_s|\le M\sqrt{J_s}E_s/k_s^2<2.09$ using $\sqrt J m/k^2\le\sqrt{1+8\epsilon}/2$ and $\sqrt J/k<0.00087$.

If the evolution continues past the crossing, $k_s/m<0.0013$ there. The regular phase variable is $W=H(vq-sp/\omega)/J$. By Cauchy–Schwarz and $p=d-1.5Hq$,
$$
 |W_s|\le \frac{M}{\sqrt{1-3\epsilon^2}}\frac{E_s}{m\sqrt{R_s}}<4.43 .
$$
The remaining exact evolution costs at most a factor of 1.00008 in the sum norm. Hence the response kernel at every injection time satisfies
$$
 \boxed{|P|<7\ \text{at all degrees},\qquad |P|<0.6001\ \text{if } k_0\le7800.}
$$
The second bound follows from $7800^4Y<12m^2C$. The proof also covers a crossing precisely at an endpoint. It uses neither an imposed spatial resolution limit nor a time step resolving the phase.

## 2. Transfer the bound to the survey

For $F=a^2Q_2$ of [Cost](Cost.md), both the input energy identity and the one-point variance estimate are independent of the largest input degree. For any $y\ge1$ in the interval they imply

```math
 \int \|F-\bar F\|_2\,dN\le
 U P_{\rm in},\quad U=\sqrt{8/3}(1/4+3\cdot469\cdot10^{-7}\cdot1.6).
```

Indeed $\int z_n^2 dN\le\min(1/4,469 b_n^2)$ and $\ell_n/(\ell_n-3)\le1.6$. The spatial and ensemble rms norm of the phase contrast is bounded by the integral times $7/(a^2e)$, by the harmonic response, Parseval and the integral triangle inequality. With $\gamma=2\cdot10^{-7}/(3C(1-0.00003))$ this yields

```math
 \sigma_{\rm phase}\le 7U\gamma P_{\rm in}/y <0.000560\,P_{\rm in}/y .
```

Multiplying by the total rms gain and using the square root of the [variance floor](Floor.md) proves the first gain column. There is no requirement for new power to be independently seeded at high degree. Every input beat is included.

For the tighter bound let $h_l=\max(0,\lambda^t\langle Z_l\rangle)$ from Floor. For the approximate length conversion take $90\le D\le110$. At all degrees $h_l<1.004$. At $k_0>7800$ we have $t=100(l+1)\sqrt{10^{-7}}/D>7000$. The explicit bin integral then gives

```math
 h_l\le110\,\frac{24000}{331}\frac{2+3.1t}{t^3}
 +110[(1-0.0006^2/6)^{-1}-1]<0.00052 .
```

Here $331=11^3-10^3$ is the smallest bin denominator. The product of the relevant impulse cap and $\sqrt{h_l}$ is below 0.602 on **both** bands. Weight the output harmonics by $\sqrt{h_l}$ before applying the same norm estimate. If the tracer rms in each degree is at most $R_{\rm degree}$ times the phase rms in that degree, (1) of Floor gives

```math
 L_\lambda\le\sum_l h_l a_l
 \le\left(0.602\,U\gamma\,R_{\rm degree} P_{\rm in}/y\right)^2
 <\left(4.81\cdot10^{-5}R_{\rm degree}P_{\rm in}/y\right)^2 .
```

This proves the second gain column. The short modes are controlled by the finite bins. In the field equations every finite upper degree has been allowed. No convergence of arbitrary rough nonlinear initial data is asserted.

## 3. What if the waves are highly organized?

For an arbitrary isotropic ensemble with no Gaussian moment assumption, the step involving $U P_{\rm in}$ need not hold. There is still a deterministic test. Suppose the scaled instantaneous source lies in $0\le F\le F_{\max}$ over space, time and realizations. The spatial variance cannot exceed $F_{\max}^2/4$ since the mean minimizes squared distance and $F_{\max}/2$ is an admissible constant. Replace $U P_{\rm in}$ above by $\tfrac12\log(Y/y)F_{\max}$. At redshift 0.38 even the looser duration bound 10 implies $R_{\rm degree} F_{\max}>360$ from the same weighted measurement. The bound also applies to a fixed pattern randomly rotated. It limits concentration by assumption and does not bound $F_{\max}$ from a variance alone.

These tests concern the quadratic response to pure standing markers. Direct changes in observed velocities and photon propagation, an independently prepared phase perturbation, genuinely nonlinear dynamics, or different matter interactions would require their own calculation. The failure of a sole source is informative even when it cannot exclude a wider framework.
