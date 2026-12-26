# A fixed reserve and a counted number of collisions

**Daniel John Murray · The Bounded Observer · R206 · 26 December 2026**

[Guide](README.md) · [One pass](Energy.md) · [Mean incident cost](Adaptive.md) · [Calculation](storage.py) · [Results](storage.txt)

Can one observer tell the laws apart if every outgoing particle has to come from energy the experiment already contains? There is a precise answer with an ideal reservoir and a counted number of passes.

## 1 · A different accounting

Use the two candidate scattering laws from [Energy](Energy.md). Each pass applies one complete unknown scattering unitary to the query port. The reservoir and memory bypass the collision. Count the **maximum total stored energy** $mX$ in query plus reservoir plus memory, with $X>0$. Every preparation, control and measurement must conserve total energy and momentum, and the input has support under the hard ceiling. Give the reservoir the whole future energy-momentum cone as its joint spectrum with Lebesgue measure, and allow an ideal degenerate memory. Within each fixed total energy and momentum allow arbitrary common controls and measurements. The number of calls is a positive integer $T$.

This is an explicit resource assumption. The reservoir can supply a continuum of different rest energies and store compensating momentum. It is stronger than an ordinary fixed-mass spare particle. There is no external phase comparison between different **total** energies or momenta. Control timing, routing, spatial localization, memory stability and entropy removal remain unmodeled. A pass counts an application of a scattering operator. Its physical duration is unspecified.

For particle rapidities $u_j$ define the maximum half phase

```math
 U_A(X)=\max_{\sum_j\cosh u_j\le X}
 \ 2\sum_{i<j}\arctan\!\left(\frac{\sinh|u_i-u_j|}{A}\right).
```

Include the vacuum with value zero. At most $\lfloor X\rfloor$ particles occur and each sector is compact. The score $D=2P_{\rm correct}-1$ at equal priors has the following exact supremum.

```math
 \boxed{D_T(X)=\sin(\min\{T U_A(X),\pi/2\})}.
```

## 2 · Upper bound even with intermediate controls

The query energy is at most $mX$ on each occupied configuration because the reservoir energy is nonnegative. If $T U_A(X)<\pi/2$, then for any one common input the two possible one-call outputs have overlap of magnitude at least $\cos U_A(X)$, by rotating the relative phase arc to its midpoint. Spectator systems do not change this.

The ray angle of unit vectors is $\arccos|\langle v,w\rangle|$. It obeys the triangle inequality. With a common intermediate unit vector choose phases to make both adjacent overlaps positive and decompose into parallel and perpendicular parts. Cauchy–Schwarz gives a real overlap at least $\cos\alpha\cos\beta-\sin\alpha\sin\beta=\cos(\alpha+\beta)$. For sums at least $\pi/2$ the triangle inequality is automatic.

When the incoming states differ, insert the intermediate vector obtained by applying the first world’s unitary to the second world’s input. The angle can increase by at most $U_A(X)$ per call. Common controls preserve angles in a purification. The final distinguishability is at most the sine of this accumulated angle. If $T U_A(X)\ge\pi/2$ the upper bound one suffices.

## 3 · Returning the same stored energy

Any positive half phase below the maximum can be approached by a configuration of zero total momentum and energy strictly below $mX$. To see this, boost a maximizing configuration to its center of momentum, reducing or maintaining its energy and preserving all rapidity differences. Continuously shrink all its rapidities towards zero and recenter by a common boost. The half phase varies continuously through every intermediate value and the energy strictly decreases before recentering whenever the original phase was positive.

Take a narrow normalized packet near a configuration with half phase close to $s=\min(U_A(X),\pi/(2T))$, approaching from below. Choose positive total energy $`W<mX`$ slightly above the packet energy and total momentum $P$ near zero. For every configuration in the packet, its missing energy and momentum $(W-E_{\rm packet},P-p_{\rm packet})$ lie inside the reservoir cone. Here $E_{\rm packet},p_{\rm packet}$ denote the configuration values. Positive slack makes this true throughout a small open neighborhood of $(W,P)$.

More explicitly, in the tensor product with the reservoir, change its variables to total $(W,P)$ by translation for each query configuration. The Jacobian is one. At each total in the neighborhood there is both a vacuum query with the whole total in the reservoir, and the selected packet with the balance in the reservoir. These alternatives are orthogonal. Prepare equal amplitudes on them by the same two-dimensional rotation at each total. Multiplying by any normalized square-integrable envelope across the neighborhood gives a normalizable state. All test statistics also hold for an incoherent average over totals since every operation is diagonal in the totals.

After each call undo the known first candidate on the query. This common operation commutes with energy and momentum. It leaves either identity or the relative phase multiplication. After $T$ passes on the **same** query state the overlap approaches $(1+e^{2iTs})/2$ uniformly as the packet shrinks. A binary measurement within each total sector achieves the limiting score $\sin(Ts)$. No work is drawn from a new external reservoir between calls. In this diagonal family both candidate scattering operators commute, so the inverse can also be deferred entirely to the final calibrated measurement. No active operation on the amplitudes is necessary between passes. The initial state, readout and repeated access are idealized. Without the ability to recombine these two branches the proof of attainability fails.

## 4 · Two limits an observer can check

**Fixed pass count.** By [Energy §§1 and 4](Energy.md), with $X=h\sqrt A$ and fixed $h>0$ we have $U_A(X)\to h^2$ by the upper bound and opposite-moving clusters. For each fixed $T$ the critical scaled stored energy is therefore

```math
 h_*=\sqrt{\pi/(2T)}.
```

Four passes cost half the peak stored energy of one in the large-$`A`$ limit. Sixteen cost one quarter. Every passage is counted again in the total incident-energy convention. There is no contradiction with the mean-cost bounds.

**Fixed stored energy.** If $X\le2$ there is no positive relative phase. For any fixed $X>2$ and sufficiently large $A$ the optimum actually uses just two opposite particles. In the two-particle sector the invariant mass identity gives $\cosh|u_1-u_2|\le(X^2-2)/2$, saturated at opposite rapidities. Hence

```math
 U_2=2\arctan\!\left(\frac{X\sqrt{X^2-4}}{2A}\right).
```

When $X\ge3$ every sector with at least three particles has half phase bounded by $(X^2-3)/A$. Since $X\sqrt{X^2-4}>X^2-3$ for $X\ge3$, the pair wins for all sufficiently large $A$. For $`2<X<3`$ there is no competitor. Thus the minimum passes for **arbitrarily** reliable discrimination in this regime are

$$
 T_{\min}=\left\lceil\frac{\pi}{2U_2}\right\rceil,\qquad
 \lim_{A\to\infty}\frac{T_{\min}}{A}
 =\frac{\pi}{2X\sqrt{X^2-4}} .
$$

The two limits answer different questions. With high peak energy many weak collisions can add coherently in one pass. With fixed storage the strongest signal eventually comes from two particles reused many times. If the budget counts storage alone and permits unlimited calls, **every** fixed nontrivial alternative in this family can be separated at any $X>2$ in the ideal model. A finite budget in one resource does not bound an observer’s knowledge unless the other resources are specified.

## 5 · What could defeat the construction?

The principal physical question is whether a controller made of the same stuff as the query can route and return the particles, maintain the reservoir coherence, implement the calibrated measurement and register the final record. The direct integral above conserves energy and momentum exactly. It leaves these interactions supplied by hand. A detector restricted to the diagonal effects of [Models §2](Models.md) fails already at readout. An autonomous closed-system realization remains open.
