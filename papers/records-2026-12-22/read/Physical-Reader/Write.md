[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Write.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Writing two bits without changing the question

[Guide](README.md) · [Local collection](Receiver.md) · [Work limits](Budget.md) · [Storage](Memory.md) · [Redesign calculation](../../collection/Physical-Reader/redesign.py) · [Output](../../collection/Physical-Reader/redesign.txt) · [Direct write bound](../../collection/Physical-Reader/contrast.py) · [Log](../../collection/Physical-Reader/contrast.txt)

We keep the incoming signal, target averages and two desired binary decisions fixed. Changing the gain and receiving volume lowers the cost of the same phase operation by a factor of about **291**. We then ask how much more any direct write preserving a measured coordinate could save at this error rate.

## 1. A finite-duration linear phase operation

After the collector is off, take $Q=M/\sqrt C=-B\int h\chi(3)/\sqrt C$ for each free output. In the [prepared alternatives](Packets.md), $Q$ is Gaussian with mean $+1$ or $-1$ and unit variance. Use equal priors and a blank two-level cell. Apply
$$
 U=\exp[-i(\pi/4+\lambda Q)Y]
$$
where $Y$ is Pauli $Y$. Use bit 1 for the positive alternative. The error on either branch is $(1-e^{-2\lambda^2}\sin(2\lambda))/2$ from the Gaussian characteristic function. The best positive lobe is the first by exponential decay. Its maximum contrast has $x=2\lambda$ satisfying $\cot x=x$ in the first quadrant. Thus $\lambda\simeq0.43016679$ and the error is **23.8214% per bit**. The signal alternatives define the task. The periodic response would be a poor general threshold over arbitrary displacements.

One need not use a time delta function. Set $\Omega=\sqrt{-\Delta+m^2}$, $v(t)=\sin((t-3)\Omega)h/\Omega$. Let $\zeta$ rise from 0 to 1 on $[3-d,3+d]$, constant outside, with vanishing first and second derivatives at both ends. For example take $10u^3-15u^4+6u^5$ with $u=(t-3+d)/(2d)$ on the interval. The source
$$
 j=(\partial_t^2+\Omega^2)(\zeta v)
 =2\zeta'\dot v+\zeta''v
$$
has spatial support inside radius $h_0+|t-3|$ if $h$ has radius $h_0$. Pairing with the free field and integrating by parts gives $`\int j\chi\,d^4x=\int h\chi(3)\,d^3x`$. The final Wronskian is conserved during free evolution and equals the right side at time 3. We use $d=0.25$ or $1.25$, so every write starts after 1.5. [The replay](../../collection/Physical-Reader/contrast.txt) checks six frequencies at both durations.

Couple $`-B\lambda j\,\chi Y/\sqrt C`$ and supply the constant rotation about the same axis. Time ordering contributes a scalar phase because the field commutator is scalar and $Y^2=I$. The operation shifts the probe momentum in the time-3 free representation by $B\lambda hY/\sqrt C$. The blank spin has zero mean $Y$, so the cross term vanishes. The added free energy per cell is exactly

```math
 w=\lambda^2 W/2,\qquad W=B^2\|h\|_2^2/C .
```

Independent species and blank cells give additive energy changes. The pulses can differ in duration while producing the same interaction-picture operation. Their instantaneous power and the volume available to power them can differ.

**Physical qualification.** This assumes a distributed conserved spin control. For an idealized finite partition of $j$ into smooth spatial cells, use one two-level system per cell and a logical subspace spanned by all $Y$ eigenvalues positive and all negative. Prepare the equal superposition before the experiment. On the two branches each local source carries the same respective sign. Commutator phases are identical, including across cells, since products of the signs are always positive. The local linear interactions commute at spacelike separation. Decode the logical spin only in the common future. This describes the required coherence and controlled smearings. It still assumes collective coupling within each cell, prior entanglement, decoding, and lossless controls. The work in the table ends after the field pulse. The later register operations and manufacturing cost need separate accounting.

## 2. Lower the gain and enlarge the output

Use the same massive dynamics and targets as [Receiver](Receiver.md). Change $B=216\pi$ to $B=96$, and allow the spatial bump radius to grow from $1/4$ to $0.45$ by uniform dilation. Every output point at time 3 stays strictly timelike from the interaction region since $1+0.45<1.5$. The original conservative contraction estimate no longer suffices. Here is a sharper one.

For $0\le z\le2$ the alternating series for $J_1(z)/z$ bounds it below by $1/2-z^2/16+z^4/384-z^6/18432$, decreasing on this interval. Its minimum gives $v_0\ge0.978508$. On the early window the sum $\sum_j|u_j|$ is at most $0.73(0.125+0.625)$ by the massless kernel. On the later window it is at most $0.73(0.125)$. Integrate the absolute massive time kernel bound $\sinh(m\tau)/m$ over each window, using its largest delay at the beginning of the experiment. For the correction $E$ to $V^\top$ the operator bound is $`\|E(g)-E(g')\|\le L\|g-g'\|`$ with
$$
 L=\frac{0.73}{m^2}\left[
 0.75(\cosh(m/2)-1)+0.125(\cosh(1.5m)-\cosh(m))\right]<0.134.
$$
On the ball $`\|g\|\le G=0.85`$ the map norm is at most $0.73/(v_0-LG)<0.845$, and the contraction factor is at most $0.73L/(v_0-LG)^2<0.14$ using the unrounded constants. The instantaneous classical energy ratio is at most $G/(\sqrt2 m)<0.902$. The original smoothness argument applies. The larger coupling remains compatible with the same linear target response and commutators. [Cone](../../collection/Physical-Reader/Cone.lean) checks the last rational margins.

| Quantity | Original | Revised |
|---|---:|---:|
| Output radius in units of $R$ | 0.25 | 0.45 |
| Largest sampled switch coefficient | 0.08753 | 0.61647 |
| Probe preparation at noise saturation | $1.9260\times10^8$ | $6.6097\times10^5$ |
| Change during collection above switched vacuum | 2.931 | 2.937 |
| Two phase writes | 35,640,135 | 122,309 |
| One-bit error for the same alternatives | 23.82% | 23.82% |

All energies use $\hbar c/R$. Since $`\|h\|_2^2`$ scales as $h_0^{-3}$, the phase cost ratio is $(96/(216\pi))^2(0.25/0.45)^3\simeq0.003432$. In [the revised replay](../../collection/Physical-Reader/redesign.txt) we recompute the inverse switches, forward calibration, packet preparation, initial stress and response. The intermediate row with $B=96$ and radius 0.25 uses the analytic scaling for the phase work alone. No proof of optimal receiver geometry is claimed.

## 3. Can another direct write be almost free?

Consider any coordinate-preserving register write controlled by this one $Q$, with absolutely continuous amplitudes and a fixed binary output effect. Assume zero incoming current in the conjugate direction or a phase-neutral register action with $\langle\chi(q),\chi'(q)\rangle=0$ on the normalized written state. These conditions exclude paying for the write by harvesting unknown phase currents. The derivative estimate in [Memory, section 4](Memory.md) extends to the smeared field via its conjugate momentum shift. For response probability $h_{\rm bit}(q)$ put $\phi(q)=\arcsin\sqrt{h_{\rm bit}(q)}-\pi/4$. The mean energy cost satisfies

```math
 w\ge \tfrac12 W\int_{\mathbb R}r(q)|\phi'(q)|^2\,dq,
\qquad r=(f_++f_-)/2
```

where $f_\pm$ are unit Gaussian densities with means $\pm1$. The formula follows first at finite mode cutoff using the chain rule. The same estimate holds for finite-energy writes with the limiting derivative form. A real rotation has equality.

Write $\delta=f_+-f_-$, $D=1-2e$ for error $e$ and $\psi(q)=|\phi(q)-\phi(-q)|/2$ on $q>0$. The difference in success probabilities is bounded by $\sin(2\psi)$ because $h_{\rm bit}=(1+\sin(2\phi))/2$. Evenness of $r$ and the squared derivative inequality then give

```math
 D\le \int_0^\infty\delta\sin(2\psi)\,dq,\qquad
 w\ge W\int_0^\infty r|\psi'|^2\,dq.
```

For any trial function $0\le p\le\pi/4$, the tangent to the concave sine on this range bounds $\sin(2\psi)$ from above. Define

```math
 A=\int_0^\infty\delta(\sin(2p)-2p\cos(2p))\,dq,\qquad
 V(q)=\int_q^\infty\delta(x)\cos(2p(x))\,dx .
```

Integration by parts uses $\psi(0)=0$ and $V(\infty)=0$. Thus $`D\le A+2\int_0^\infty V\psi'\,dq`$. Weighted Cauchy–Schwarz yields

```math
 \boxed{w\ge W\,\frac{(D-A)_+^2}{4\int_0^\infty V(q)^2/r(q)\,dq}}
```

for positive denominator. Taking $p=0$ gives positive cost at every positive contrast. The integral is finite by the Gaussian tail.

At error at most 0.2382136704 use $p(q)=0.67\tanh(0.68812q)$. The two grids in [contrast.txt](../../collection/Physical-Reader/contrast.txt) give $A\simeq0.203094$ and integral $0.546948$. The resulting numerical lower estimate is 31,030 per revised bit. The real rotation $\theta=\pi/4+p$ extended using odd $p$ achieves 31,092 at error 0.23821354. Their numerical gap is about 0.201%. The integrals are quadratures out to 13, without rigorous rounding enclosures. Even this cheaper pair would exceed the isolated short-write allowance of 8,525 in the [2.30 mm split example](Budget.md).

This near match is for one coordinate and one bit. The nonlinear rotation needs collective access. The linear source construction in section 1 does not implement it. Destructive measurements, correlated extra inputs and joint access to several coordinates are outside the lower bound. The [four-cell code](Memory.md) can protect a bit already written against a single storage flip. It cannot undo a wrong initial decision.
