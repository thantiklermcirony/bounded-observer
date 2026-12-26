# Let the extra particle carry the setting

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026 · Research draft**

[Guide](README.md) · [Comparison lemma](Reference.md) · [Outer particle limit](Spectator.md) · [Angular mask](Mask.md)

## 1 · A stronger result, with a different cost

[OneBit](OneBit.md) leaves the rule fixed, with bounded slope but vanishing contrast. [Reconstruction](Reconstruction.md) keeps a large contrast by changing the detector pattern. A third option is to use the extra particle's momentum to tell the reader **which** pattern to apply. The same instructions can give widely different probabilities for different laws.

Use the assumptions of [Reference](Reference.md) and [Cluster](Cluster.md) in three spatial dimensions, including a calibrated massive scalar particle, coherent preparations, local quantum fields and the wave isometries. Take units with $m=1$ as well as $c=\hbar=1$. As in Reconstruction, cross-sector comparisons require permission from the charge constraints.

**Claim.** One fixed permutation-invariant and Poincaré-invariant rule for the bit suffices for all eligible blocks $S_{bn}$, $n,b\ge2$, with variable preparations. If two candidates differ by operator norm $\delta$ on such a block, the supremum of the absolute bit probability difference for that rule is at least $\delta/2$. At most one extra particle is used on either incoming alternative. The bound need not be attained.

The setting now travels in the state. On tagged events the answer is deterministic. The readout is discontinuous and the necessary resolution can increase without bound. The result is about a fixed function of the outgoing record.

## 2 · Exactly what to count

For an outgoing event of at least three particles of this species in the measured scattering space, find the unique least energetic particle in the rest frame of the whole event. Call its four-momentum $k$. Let $Q$ be the sum of the other $b$ momenta, $w=\sqrt{Q^2}$, and define

$$
 q=\sqrt{(Q\cdot k/w)^2-1},\qquad a=\lfloor1/q\rfloor .
$$

Thus $q$ is the momentum magnitude of the chosen particle in the **remaining cluster's** rest frame. Return a fair bit on the complement, ties, undefined values, $q=0$ or $a<32$. Otherwise compute one sign.

* For $b\ge3$ return $`\mathrm{sgn}\,\cos(aH_b)`$ with $H_b$ formed from the remaining cluster alone as in [Reference §1](Reference.md).
* For $b=2$ let $x$ be the cosine between a pair member and $k$ in the pair rest frame. Put $d=2a$ and return $`\mathrm{sgn}\,\sin((2d+3)\arccos x)`$ as in [Mask §1](Mask.md). This is even under exchange.

Assign either sign on zeros. Write $M$ for this multiplier on the outgoing direct sum, zero on the fair part. The ideal physical effect is $`(I+W^+ M (W^+)^*)/2`$. No chosen input setting or externally supplied direction occurs in this definition.

## 3 · Building the trial inside the tag

Take fixed active invariant mass profiles on a compact interval strictly above both thresholds. Use the common angular singlets of [Reconstruction §3](Reconstruction.md), coupling a fixed cluster spin $j$ to harmonics of the spectator direction in the cluster frame. Choose normalized multiplicity tests and the same bounded smooth squared mass density $\rho$ on the two sides. Approximation permits bounded test densities and measurable sections. In the active rest frame first keep every constituent momentum bounded away from zero. These cutoffs are permutation and rotation invariant and converge strongly to identity because the excluded configurations are null. Normalize after the cutoff, or keep the bounded radial factors and restore known norms. For a pair the condition holds on the mass interval.

For each large integer $a$ give the last particle a smooth radial packet supported strictly inside

```math
 \frac1{a+1}<q<\frac1a .
```

Take a common total velocity envelope within $a^{-2}$ of rest. In the disintegration of cluster times spectator absorb the positive phase-space Jacobian into the packets. At fixed $w$, changing from total mass $W$ to $q$ uses $W^2=w^2+1+2w\sqrt{1+q^2}$, strictly increasing for $q>0$. The radial and total velocity factors can therefore be separately normalized at every $w$. Use matching factors. Denote the resulting unit vectors before full symmetrization by $f_a,g_a$. The matrix element $\langle g_a,(S_{bn}\otimes I)f_a\rangle$ equals the desired mass average independent of $a$, by the angular contraction in Reconstruction §3.

In the total rest frame the extra particle's energy approaches one and the cluster rest boost tends to zero, uniformly on these compact supports. The active energies stay above one by a fixed positive margin. Thus the lowest-energy tag is unique on the supports for large $a$. Different assignments of the last particle are disjoint. The maps $I_{b,T}$ of [Spectator §1](Spectator.md) are exactly isometric there, for all delays $T$. Write $J_a$ for the sign before symmetrization. It preserves support and squares to one. Hence

$$
 M I_{b,T}(J_a g_a)=I_{b,T}g_a .
$$

This equality acts on test packets. Nothing assumes the spectator will be identifiable in an arbitrary scattered state.

## 4 · Why the delay still separates the particles

The local window in [Spectator §2](Spectator.md) needs a check. Here $q$ decreases with increasing setting and a common active mass interval is used. First fix $a$ and then take $T\to\infty$.

In the total rest frame the cluster momentum magnitude is $wq/W$. The radius at the cluster meeting time, in units of $T$, is $c=q/W$. The spectator speed $v$ and the cluster meeting time $\gamma T$ obey

$$
 c<\frac1{3a},\qquad v=\frac{wq}{w\sqrt{1+q^2}+1}>\frac3{5a},
 \qquad \gamma=\sqrt{1+c^2},\qquad 0\le\gamma-1<\frac1{128a}.
$$

Indeed $W>w+1$, $w\ge2$, $aq>32/33$ and $\sqrt{1+q^2}<1+1/64$. These imply the first two bounds, and $\gamma-1\le c^2/2$ gives the last. Compare on $t_\pm/T=1\pm1/(64a)$. The cluster radii are at most $1/(3a)+2/(64a)$ in the same units since each speed is at most one. The spectator radius is at least $3/(5a)-1/(64a)$. Even across the two slices and different central orientations, the radial gap exceeds the time separation by more than $1/(8a)$. [Scalar bounds in Lean](Slow.lean).

Under a total boost of size at most $a^{-2}$, the center coefficients and meeting time change by $O(a^{-2})$ uniformly on the compact mass interval, by smoothness of the boost and bounded momenta. For large $a$ the spacelike margin remains positive and the meeting time stays strictly between the slices. We can also narrow the boost envelope for each setting.

Thus [Spectator §§3–5](Spectator.md) apply with these two slices. First exclude the null sets of parallel and coincident velocities on each side. At fixed $a$ the same half-line rank bounds hold on the remaining compact supports. The crossed-shell estimate uses the common radial bounds just proved. Constants may depend on $a$. Restore cutoffs by norm density. The weak spectator limit holds for these packets, including the discontinuous signed packet.

## 5 · Removing the moving reference

Write $U_T=I_{n,T} f_a$, $V_T=I_{b,T}(J_a g_a)$, suppressing the fixed $a$. These are free packets. Put $r=b+1$. Expanding the norm and applying the spectator limit to the cross term gives

```math
 \lim_{T\to\infty}\|(W_r^- - W_r^+)V_T\|^2
 =2-2\Re\langle J_a g_a,(S_{bb}\otimes I)J_a g_a\rangle .
```

One cannot apply the comparison lemma directly to a sequence of varying packets. The following reduction removes the variation.

* For $b\ge3$, disintegrate first over $w,q$ and total velocity. Both $S_{bb}$ and $H_b$ are invariant, diagonal in cluster four-momentum and independent of the boost in rest coordinates. Integrating the normalized radial and velocity factors leaves no dependence on them. The spectator harmonics contract to the average over the $2j+1$ magnetic components. Thus the right side is exactly the average of $`\|(W_b^- - W_b^+)J_a h_\mu\|^2`$ for **fixed** active packets $h_\mu$ carrying the prescribed mass and multiplicity profiles and any fixed normalized external boost envelope. Here $`J_a=\mathrm{sgn}\,\cos(aH_b)`$ is independent of the spectator direction. Each term tends to zero by [Reference](Reference.md).
* For $b=2$ the singlet is the normalized Legendre function $F_j(x)$ with radial factors independent of the angle. Once $2a\ge j$, [Mask](Mask.md) sends it entirely to even modes above $2a$. With the angular coefficients of the masked function denoted by $c_\ell$, the right side is $`2\sum_{\ell>2a}|c_\ell|^2\int\rho(w)(1-\Re S_\ell(w))\,dw`$. The coefficients have squared sum one. The supremum of these integrals tends to zero by [Cluster §4](Cluster.md), since $\rho$ is bounded on a compact interval away from threshold.

The reference error therefore vanishes with $T$ taken large first at each fixed setting, and then $a$ large. No commutation of limits is needed.

## 6 · A single rule with large contrast

Prepare the four normalized alternatives $U_T+\lambda V_T$ for $\lambda=1,-1,-i,i$. Multiply the unconditional signed mean by the known squared norm of the unnormalized alternative. Polarizing those four numbers as in [Reconstruction §1](Reconstruction.md) gives

```math
 Z=\langle W_{n+1}^- U_T, W^+ M (W^+)^* W_r^- V_T\rangle .
```

Replacing $W_r^-$ on the right by $W_r^+$ costs at most the norm error of §5. The reader then removes the sign exactly by §3. The result is $\langle W_{n+1}^- U_T,W_r^+ I_{b,T} g_a\rangle$. By §4 it tends at fixed $a$ to the conjugate of the desired mass average. More precisely, the limsup as $T\to\infty$ of the absolute error of $Z$ is at most the square root of §5's right side, which tends to zero with $a$. This does not assume existence of the inner limit of $Z$ itself.

The allowed active mass tests and spins determine the whole block almost everywhere by [Reconstruction §§3–4](Reconstruction.md). For two laws, choose tests and a phase approaching their operator norm difference in real part. The compact restrictions above can be imposed at arbitrarily small norm cost. Choose the same large $a$ and then the same sufficiently large $T$ for both. If $D$ bounds every difference of the plus probabilities, the opposite input norms squared sum to four and the reconstructed real difference is at most $2D$. Taking the supremum proves $D\ge\delta/2$.

There is no contradiction with the vanishing contrast in [Resolution](Resolution.md). Here the test input also changes. Its extra particle is concentrated in moving, increasingly narrow intervals. It cannot approach a fixed normalizable packet at $q=0$.

## 7 · Where the cost moved

The width of the momentum interval is exactly $1/(a(a+1))$. Preparing near its middle and reading the setting reliably demands resolution on that scale or better. For the pair, a momentum direction estimated from a vector of size $q$ is also sensitive to transverse error, while the angular mask has $2a+1$ switches on the folded angle domain. The margin controlling spacelike separation is of order $T/a$ and no uniform time bound was proved. At any finite setting one must still control the band edges and the lost outcomes. The discontinuity surfaces at fixed positive $q$ are null for the smooth momentum measures. A finite approximation can discard a small neighborhood of $q=0$ and use the separate counter argument of [Rooms](Rooms.md) within each prepared window.

[Geometry and tag tests](slow.py) · [Results](slow.txt). They test boosted, unordered kinematics and a setting error control. They do not simulate the interacting field. A physical device with a fixed floor on resolvable momenta would eventually lose the setting. No autonomous source, readout precision, preferred law of nature or set of particle masses follows from this result.
