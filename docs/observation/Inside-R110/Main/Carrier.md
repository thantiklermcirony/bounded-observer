[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R110/Main/Carrier.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A passing two-state memory

[Model](README.md) · [Calibration and controls](../../../../papers/observation-2026-12-24/Inside-R110/Main/spin.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R110/Main/spin.txt) · [Different clock](../Through/README.md)

This is the moving readout of Main. It couples directly to the secondary field. The separate stationary experiment reads the geometry. We do not include the two readers simultaneously.

## 1. Specify the hybrid dynamics

Use a classical ensemble of affinely propagating massless particles moving to the right. Each carrier has one internal quantum spin with no free level splitting. The longitudinal position and momentum are classical. The source in gravity is the smooth kinetic stress of the ensemble. The spin acts on the classical variables by the expectation of its force. This is an explicit semiclassical choice. The particle orbits are not quantum wave packets.

For a ray with tangent $\dot x^a$ and einbein $e$, use the reparametrization invariant action along the ray

```math
\int\left[\frac{g_{ab}\dot x^a\dot x^b}{2e}
+i\zeta^\dagger\dot\zeta-\lambda\zeta^\dagger\sigma_z\zeta\,F(Z)\frac{dw}{ds}\right]ds .
```

Here $s$ is a worldline parameter and $`\|\zeta\|=1`$. This section's $\lambda,F$ are the spin coupling and contact function, distinct from the clock load and seed step. The contact depends only on local fields. Its line integral has no explicit metric factor. It is a derivative coupling. Its one-form has exterior derivative $F'(Z)dZ\wedge dw$, so it cannot in general be removed from the full theory by a change of phase. The initial and terminal spin bases are calibrated where the contact is zero.

The operator $\sigma_z$ commutes with all spin evolution. Prepare $+X$ so each carrier has **exactly zero** mean $\sigma_z$ throughout transit. Variations of this term with respect to the orbit, $Z$ and $w$ then vanish, including terms containing the derivative of this expectation. Variation of $e$ gives a null orbit. The internal state acquires a phase and the orbit follows a null geodesic. This cancellation relies on balanced states and the expectation prescription.

Use $u=T-1-x$ with centre $`u_*=2.54`$ and a nonnegative smooth density $p(u)$ of unit integral supported on $`|u-u_*|\le10^{-4}`$. At $T=1$ the rays start near $x=-2.54$. Distribute them uniformly over the transverse torus. Let the covector momentum of each be $-E_0 du$, $E_0>0$. This is affinely geodesic because $du$ is null and exact. Its contravariant momentum is $E_0 e^{-2B}(1,1,0,0)$. The number current with temporal and longitudinal components $p(u)/(\mathcal A T e^{2B})$ is conserved. Multiplication by the covector momentum after lowering the current index yields

```math
T^{\rm ray}_{ab}=\frac{E_0 p(u)}{\mathcal A T}(du)_a(du)_b.
```

The pulse therefore has $\rho=E_0p/\mathcal A$ in Main. Its contribution $N$ to $B$ increases by $\kappa E_0/\mathcal A$ across it. For instance take $E_0=1000$, $\mathcal A=1.5\cdot10^6$, giving an increment of 0.001. The energy on the initial slice is $`E_0\int e^{-B}p\,dx`$, positive and finite. This is a real gravitational loading. A continuous distribution normalized to one describes a mean source and a representative ray, not the field of a point mass in an individual realization.

## 2. One contact window for all rays

Let $\chi(Z)$ be a smooth nonnegative function of unit integral supported in $[1.40,1.44]$, and take $F(Z)=(Z+3.54)\chi(Z)$. Before the contact the carrier is untouched. In the relevant diamond $Z=x$, so its trajectory through this window satisfies $T=Z+3.54+\delta$, $|\delta|\le10^{-4}$. The lowest possible contact time is 4.9399, after the last possible probe completion. The latest is 4.9801, before 5. All of these events satisfy $|x|+T-4<3$. The ray's earlier path stays inside the complete preparation region where $Z=x$.

During this period $`dw=P\,dT/T`$ and the response is

```math
I=\int F(Z)dw
= P\int\chi(x)\frac{x+3.54}{x+3.54+\delta}\,dx ,
\qquad |I-P|\le |P|\,10^{-4}/4.9399 .
```

The transport timing is tied to a material position. Nothing measures $T$ to trigger the read. At $T=5$ all carriers have left the contact with a frozen relative phase. There is at least a further interval through $T=5.15$ inside the diamond where $Z$ continues to increase along each ray. The spin remains unchanged there. Longer retention would require preventing a later contact. At the fixed station $x=1.5$ through $T=5$, $u\le2.5$ is strictly below the carrier support. Hence $N=0$ throughout that measurement as required for the duration quoted in Main.

## 3. Decode once

Take $p_+=0.009206600$, $p_-=0.012291827$, for which Main gives $|P-p_\sigma|<10^{-9}$. Put $\lambda=\pi/[2(p_--p_+)]$. The relative phase accumulated from the action is $2\lambda I$. Read the positive outcome of the equatorial Pauli operator at angle $2\lambda p_+$ as a plus record, and its negative outcome as minus. The two calibrated phases differ by $\pi$. The conditional error in either branch obeys

```math
P_{\rm error}\le
\lambda^2\left(10^{-9}+0.0123\,10^{-4}/4.9399\right)^2<2\cdot10^{-8}.
```

This bound holds for every supported ray. No shot selection, orbital timing estimate or averaging over labels is required to obtain it. If the measured state loses coherence or the phase convention drifts, this probability no longer follows.

**Boundary of the result.** Energy is carried here by the null motion. The spin uses a geometric phase and the contact has no separate rest energy. We have not supplied a microscopic implementation, quantum fluctuations of the source, quantized orbital recoil, a final absorbing station or a receiver memory after absorption. The [stationary alternative](../Through/README.md) involves a different stress and interaction and avoids an orbital readout.
