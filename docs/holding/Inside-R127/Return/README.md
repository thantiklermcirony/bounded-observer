[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R127/Return/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Keeping the first result through a return

**Daniel John Murray · Bounded Observer R127 · 25 December 2026 · Research draft**

[Exact budgets and matrix checks](../../../../papers/records-2026-12-25/Inside-R127/Return/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R127/Return/check.txt) · [Formal steps](../../../../papers/records-2026-12-25/Inside-R127/Return/Return.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R127/Return/Return-log.txt)

A wave hits a counter, reflects from a wall and hits the same counter again. A single toggle can erase the very fact of arrival on that second encounter. We give a detector that remembers the **first** of seventeen possible answers through a prescribed number of visits. Once the first write finishes, the answer remains readable even while subsequent pulses are acting. The detector uses only a time-independent interaction in the scale coordinate. Its lifetime and preparation cost are explicit.

In the model below one can design for 10,000 visits with a memory of dimension 170,001. For a deterministic input the probability of a missing or incorrect first answer at **any one** inspection in the guaranteed holding interval is below $4.78\times10^{-9}$ under ideal calibration. The bound includes reflections and imperfect propagation. It concerns one unmeasured evolution and an eventual inspection. Repeated destructive checks, an infinite lifetime and uniform sampling of an entire stationary history are different experiments.

## 1. The physical clock and comparator

Use the same positive-volume experiment as R126. The scale $`0<a<L=128`$ has hard Dirichlet walls and the radiation time variable is $T$. Take $P=2^{40}$ and
$$
 H=\partial_a^2/(4P)+P G(a),\qquad i\partial_T\psi=H\psi,\qquad v_0=\sqrt2.
$$
The negative kinetic energy has the sign of the gravitational term in the assumed constraint $q+H=0$. The matrix $G=2I$ where no pulse acts. Launch
$$
 e^{-2iPv_0 a}h(a-1)\xi,\qquad
 h(x)=C\cos^{20}(\pi x)\ {\rm for}\ |x|\le 1/2,
$$
zero elsewhere, with both factors normalized. The physical launch is its normalized projection onto $|H|\le1024$. The input contains a clean meter and a blank detector. If a physical filter is used for this projection, its rejection probability is accounted for in section 5.

For clarity the internal programme is specified here. All switches use the scale, equivalently a material number density $a^{-3}$. Every ordinary slot $[l,l+w]$ of width $w\ge1/2$ implementing $e^{-iK}$ with $K$ Hermitian and $`\|K\|\le\pi`$ uses
$$
 b(t)=64t^3(1-t)^3,\quad
 f(a)=\frac{35}{16w}b((a-l)/w),\qquad
 G=2I+\frac{\sqrt2}{P}f(a)K
$$
with the shape extended by zero off the slot. Then $\int f=1$. The ordinary controls are optional bank preparation on $[2,2.5]$, meter preparation on $[2.5,3]$, optional bank-side source flip on $[3,4]$, meter analysis on $[64,66]$ and the trigger on $[99,101]$. There is no other copying or completion flag. The ordinary controls, including clean memory, available logarithms and phase calibration, are assumptions.

For a word of sixteen bits let $j$ be its count of zeros minus eight. The meter basis is indexed by $\ell=-8,\ldots,8$. Prepare the uniform superposition from its clean zero level by the positive discrete Fourier transform. Between scales 4 and 64 use two consecutive bumps of width 30, first positive then negative. Write their signed profile as $s$ and set
$$
 \epsilon=2^{-20},\qquad J=\int s^2=\frac{20480}{1001},\qquad
 \lambda=\frac{16\pi\sqrt2}{17P\epsilon J},\qquad
 G=2[1+s(a)(\epsilon j/8+\lambda\ell)]
$$
on each basis component. Define $`\Phi(x)=2Pv_0\int_4^{64}(\sqrt{1+s x}-1)\,da`$. The forward unitary has phase $-\Phi$. Correct the meter-only phase by $+\Phi(\lambda\ell)$ and apply the negative Fourier transform in the analysis slot. The ideal mixed phase is $+2\pi j\ell/17$, so the meter basis label after analysis is $j$. Bank-only phases may remain. Section 5 bounds the errors. The fixed logical label, whenever needed for the first decision, refers to the bank as it passed this first comparison. Later banks and meter readings need not agree with it.

## 2. A finite memory that survives the return pulse

Set a horizon $N\ge1$. The memory has one blank $|\varnothing\rangle$ and orthogonal slots $|z,k\rangle$ for each answer $z$ and $k=0,\ldots,N-1$. Only $z$ needs to be readable. A coherent rotation among ages of one answer does not change that answer.

* Let $S$ shift each age cyclically by one and fix the blank. Choose a square root $A$ by taking half the eigenphases within each answer separately and zero phase on the blank. Use a Hermitian logarithm with norm at most $\pi/2$.
* Let $B$ act in the meter basis, preserving the meter. For current value $y$, $B_y$ swaps the blank and $|y,0\rangle$ and fixes all other slots. Choose $K_{B_y}=\pi(I-B_y)/2$. Its exponential is $B_y$. All partial pulses fix all positive ages.
* Divide $[99,101]$ into three equal subslots implementing $A,B,A$ in order. Each obeys the same material law as any ordinary slot. The ideal full operation for a meter value $y$ is $W_y=A B_y A$. The reversed order is identical. Alternatively a **single** slot with the principal logarithm of the controlled $W$ gives the same complete operation. Its partially applied action need not preserve a previously written label. The three-slot version is used for the continuous guarantee.

At the first visit the output memory is $A|z,0\rangle$ for input $z$. Suppose it is $A|z,k\rangle$, $`k+1<N`$, before a new encounter. The first half shift produces $|z,k+1\rangle$. Whatever the current meter reports, the central swap fixes this slot, including during the pulse. The last half shift produces $A|z,k+1\rangle$. During either half shift every component stays inside the same answer space. The argument extends by linearity to a superposition or an entangled, changing meter. No meter control reaches the age label outside this interaction.

**Why use a half shift twice?** It keeps the raw age-zero slot available during every central exchange. There is no need for an extra hidden waiting slot. On visit $N+1$, with the original meter value repeated, the first half shift reaches age zero and the swap restores the blank. Thus the device is reversible. For the special case $N=1$, a wave that reflects at the right wall without encountering another interaction brings back exactly the same ideal meter value and erases the first answer on its second visit.

For a device acting only on this memory, preserving and repeatedly receiving the same classical meter symbol, $1+17N$ is minimal for perfect endpoint retention. Indeed the $N$ states $W_z^k|\varnothing\rangle$, $1\le k\le N$, must all be orthogonal to the blank. Unitarity makes their pairwise inner products equal to overlaps with earlier powers against the blank, hence zero. Different answers require orthogonal supports. This resource statement counts the whole hidden persistent workspace of such a reusable symbol-controlled unitary. It does not lower-bound the visible display when other systems can store a visit index.

## 3. Why a reflected wave applies the same gates in reverse order

Extend $G$ to an even function on the unfolded coordinate $y$ and repeat it with period $2L$. The profile is constant near the walls. The coordinate always increases on this auxiliary line. The physical scale runs first from 0 to $L$ and then back to zero. A reflected pulse is integrated with positive path length. If an eigenchannel has positive local speed $v=\sqrt{G}$, its phase above the free carrier is $`-2P\int(v-v_0)\,dy`$. Substitution $a=2L-y$ on the returning branch reverses both the limits and the differential. There is **no sign change** in the phase integral. The same holds for the envelope delay. A list of gates thus returns with the order reversed and each unitary unchanged. This is generally different from the inverse of the outward operation. A hard-wall minus sign is common to all internal labels.

An explicit solution comparison justifies this rule through the wall itself. On each unfolded slot with left endpoint $l$, use its own fixed eigenbasis and define

```math
 \beta=v_0/v,\qquad A_0=\sqrt{\beta},\qquad
 D(y)=\int_l^y(\beta-1)\,db,\quad S_0(y)=2P\int_l^y(v-v_0)\,db.
```

For each component of the incoming envelope $F$, take the trial field
$$
 u(y,T)=e^{-2iPv_0 y-iS_0(y)} A_0(y)F(y-1-v_0 T+D(y)).
$$
At the end $r$ of the slot pass the envelope $e^{-iS_0(r)}F(\cdot+D(r))$ to the next slot, changing basis there by a constant unitary. Begin with $h\xi$ and set the wave to zero on the negative half-line for $T\ge0$. Its support never reaches zero on the unfolded line. The pulse joins are flat through two derivatives.

Let $p(y,T)=\sum_{k\in\mathbb Z} u(y+2kL,T)$. The physical trial field is
$$
 u_{\rm box}(a,T)=p(a,T)-p(-a,T).
$$
It vanishes at both walls, has the correct launch, and is in the Dirichlet domain. Time differentiation, the second space derivative and multiplication by the even periodic matrix commute with this operation. Thus **the same folding operation applies to the residual** of the differential equation. The periodized field has at most one sheet at each unfolded position modulo $2L$ since the support diameter is below 1.002 through the specified horizon. It has the same norm over one period as the unwrapped field on the line. For any such residual $f$ after periodization,

```math
 \int_0^L\|f(a)-f(-a)\|^2\,da\le2\int_{-L}^{L}\|f(y)\|^2\,dy .
```

This factor of two in squared norm permits coherent overlap during a reflection. There is no assumption that different passes are measured independently.

## 4. Timing and holding statements

Let $c(T)=1+v_0T$, $T_n=nL/v_0$ and $1\le n\le N\le10,000$. We count a traversal by the completion of a path of unfolded length $L$. At $T_n$ the packet is centered one unit from a wall on the next leg. Each such path visits the trigger exactly once. Define
$$
 T_-=(100-1/3-0.501-1)/v_0,\qquad
 T_+=(100+1/3+0.501-1)/v_0 .
$$
The central swap occupies $100-1/3\le a\le100+1/3$. The following bounds refer to the stated launch, deterministic first count $z$, exact controls, and the unmonitored evolution at the indicated reading.

* **Before $T_-$.** The blank is preserved by the trial field, since even the leading edge has not reached the first swap. The false-positive probability before that time is below $(5\times10^{-9})^2$.
* **Through the first swap.** Let $b_0(y)$ be the integrated normalized shape of that swap from its left edge to $y$, extended as zero before the slot and one after it. The marked probability at $T_-\le T\le T_+$ differs by less than $2\times10^{-8}$ from

```math
 \int_{\mathbb R}|h(x)|^2\sin^2\!\left(\frac\pi2 b_0(c(T)+x)\right)\,dx .
```

This monotone function follows from the two eigenvalues of $K_{B_z}$. It describes a detector with finite width. It is not the distribution of an infinitely sharp first crossing, and the small probability bound does not imply exact monotonicity of the true dynamics.
* **After the write.** For every $T_+\le T\le T_n$, a test of the answer alone fails, including a blank, with probability at most $(7.1\times10^{-9} n)^2$. The tighter rational numbers are below. The arrival of a new symbol does not reset the label.
* **At $T_n$.** The entire state, including the carrier, is within $6.2\times10^{-9}n$ in norm of the ideal sequence of gates acting on a rigidly moving packet with its hard-wall phases. The ideal stored age is $A|z,n-1\rangle$. The deterministic label error at these endpoints is at most the square of the state bound. For general output distributions one must instead use the state norm as a total variation bound.

| Traversals | Complete shift sum below | Endpoint state error below | Worst missing or wrong during hold below |
|---:|---:|---:|---:|
| 2 | $1.14\times10^{-10}$ | $1.21\times10^{-8}$ | $1.93\times10^{-16}$ |
| 100 | $5.66\times10^{-9}$ | $6.01\times10^{-7}$ | $4.78\times10^{-13}$ |
| 10,000 | $5.66\times10^{-7}$ | $6.01\times10^{-5}$ | $4.78\times10^{-9}$ |

These bounds permit any probability distribution of one inspection time supported in the holding interval. If the time is uniformly distributed over **all** $[0,T_N]$, charge the entire startup as a failure. The total probability of a missing or wrong record is at most
$$
 T_+/T_N+(7.1\times10^{-9}N)^2
 < 0.781/N+(7.1\times10^{-9}N)^2 .
$$
At 10,000 traversals this is below $0.00007811$. This sampling rule is a finite run with a specified start. It cannot be substituted for the marginal distribution of a stationary history. The difference is important for an observer who has no external launch reference. The physical write itself requires neither a timed observer nor an external reset during the run.

## 5. Quantitative proof

### Uniform line control and stress

Write $G=2(1+z)$ on each eigenline, using $z$ here for the fractional shift. There are at most eight ordinary controls per traversal. The ordinary shift is bounded by $`g_*=35\pi/(8\sqrt2 P)`$ and the echo shift by $\delta=\epsilon+8\lambda$. Put $`d=\max(g_*,\delta)`$, $m=1-d-1024/(2P)$ and

```math
 d_1=\max(24g_*,12\delta/30),\qquad
 d_2=\max(480g_*,120\delta/900).
```

These bound $|z'|,|z''|$ in either direction by the polynomial shape. The check uses $|\partial_{\log a}z|\le128d_1$, $|\partial_{\log a}^2z|\le128d_1+128^2d_2$. With $g=1+z+q/(2P)$, the assumed constitutive line gives $\rho=2Pg/a^4$ and $p=2P(g-\dot g)/(3a^4)$. The certificate verifies $g>|\dot g|$, $4g>5|\dot g|+|\ddot g|$ and $8g>2|\dot g|+|\ddot g|$. Thus $`0<p<\rho`$, density decreases in $a$ and the derivative ratio satisfies $`0<dp/d\rho<1`$. These are constitutive checks between the boundaries. The reflecting walls are mathematical boundary conditions. No model of a physical bounce through a singularity or of stresses on a literal wall is claimed.

### Propagation error including both reflections

The bump has $`\|h'\|<B_1=10.1`$, $`\|h''\|<B_2=175`$ by integrating the cosine powers. Through order 20, $`\|h^{(i)}\|\le(20\pi)^i`$ by finite Fourier expansion on its support and vanishing boundary derivatives through order 19. The free launch is in the domain of $H^{10}$. Removing its carrier leaves $-iv_0\partial_a+\partial_a^2/(4P)$ there. The spectral theorem bounds the norm outside the band by

```math
 b_*=\left[\frac{v_0(20\pi)+(20\pi)^2/(4P)}{1024}\right]^{10}.
```

Rejection probability is at most $`b_*^2`$ and normalizing the projection changes the input by at most $`2b_*<5\times10^{-11}`$.

Put $W=A_0 F(y-1-v_0T+D(y))$. The unfolded trial residual $(i\partial_T-H)u$ is exactly $-e^{-2iPv_0 y-iS_0}W''/(4P)$ since $v\beta=v_0$ and $2vA_0'+v'A_0=0$. The envelope second derivative divides by $A_0$ into the sum of $F,F',F''$ times
$$
 -z''/[4(1+z)]+5(z')^2/[16(1+z)^2],\qquad
 -\beta z'/(1+z),\qquad \beta^2
$$
respectively. Their weighted norms telescope. Indeed on a slot $[l,r]$, in each component set $`dx=\beta\,dy=A_0^2dy`$. The integral of $|A_0 F^{(i)}|^2$ becomes the output cumulative squared profile norm up to $r-c(T)$ minus the input cumulative norm up to $l-c(T)$. Basis changes and constant phases preserve these cumulative norms. Summing intervals leaves $`\|h^{(i)}\|^2`$ for the full line. On any subchain the same computation bounds the output restricted to that stretch by the full incoming profile norm, also for an error profile.

Consequently the unfolded residual norm is at most
$$
 R=\frac{d_2/(4m)+5d_1^2/(16m^2)+d_1B_1/m^2+B_2/m}{4P}
 <4\times10^{-11}.
$$
Folding and Duhamel's inequality in the interaction picture bound the box state error relative to its folded trial through $T_n$ by

```math
 2b_*+\sqrt2 R T_n=2b_*+128nR .
```

### Drift and complete-gate errors

On an ordinary slot the first Taylor term in $2P\sqrt2(\sqrt{1+z}-1)$ is $fK$. The integral of $|z|$ is at most $\pi/(\sqrt2 P)$. The integrated remainder is bounded by $`\pi g_*/[4(1-g_*)^2]`$. For the echo, $\Phi''(x)=-(P/\sqrt2)\int s^2(1+sx)^{-3/2}$. The two opposite lobes remove the linear correction. Integrating this derivative over the rectangle spanned by $\epsilon j/8$ and $\lambda\ell$ gives the mixed action $-2\pi j\ell/17$ with remainder at most $(128\pi/17)(15/8)\delta^2/(1-\delta)^4$. Thus the phase error per traversal is at most

```math
 E_\phi=\frac{8\pi g_*}{4(1-g_*)^2}+\frac{128\pi}{17}\frac{15\delta^2}{8(1-\delta)^4}.
```

Similarly Taylor expansion of $\beta=(1+z)^{-1/2}$ gives a sum of maximal complete shifts

```math
 D_*=\frac{8\pi}{2\sqrt2 P(1-g_*)^2}+\frac{3J\delta^2}{8(1-\delta)^3}.
```

The echo uses a single basis and its opposite lobes cancel the first-order shift in either order. For the unfinished portion of a traversal a crude sum over absolute shifts is at most $128d/m^2$. Even adding $`10,001D_*`$ keeps the accumulated shift below 0.001. This proves the support and sheet claims above, since every branch moves on $|y-c(T)|\le0.501$.

Each completed profile translation by at most $D$ costs at most $`D\|h'\|`$ in norm, integrating the translation derivative and summing component squares. Ordered phases and translations preserve the derivative norms of the incoming profiles. Therefore replacing completed operations through traversal $n$ by ideal matrices on the untranslated envelope costs at most $ne$ with

```math
 e=E_\phi+B_1D_*<9.5\times10^{-10}.
```

At the endpoint the whole support is on one sheet and beyond every gate encountered. There is no overlap factor on the profile error there. This gives the endpoint bound $`2b_*+128nR+ne`$.

### Holding through a pulse

Split the unfolded run into consecutive stretches. The first starts at the end of the first central swap and stops at the beginning of the second. Each later stretch starts at the beginning of a central swap and stops just before the next central swap. Stop the last stretch after the required endpoint. At a stretch entrance replace the incoming profile by its ideal one, at cost at most $ne$. From that entrance through the stretch, propagate the replacement with the actual trial translations and phases. The first stretch preserves the answer because the swap is already complete. On a later stretch the replacement enters the central swap in a strictly positive raw age. The swap logarithm annihilates that subspace for **every** meter value, so its trial propagation there is free. All remaining gates of the stretch preserve the answer space even during their action. Thus the projected wrong or blank component on one stretch is bounded by $ne$ by the subchain norm inequality. The packet intersects at most two stretches at once, since neighboring central swaps are more than 50 units apart on the unfolded line. Squared norms add on the line and the folding norm costs at most $\sqrt2$. This gives the simultaneous-in-time upper bound $`2b_*+128nR+2ne`$ on the wrong component norm. Squaring proves the hold estimate. It is not a joint probability for observations at many different times.

### First switch profile

Before $T_-$ the folded trial has no mark. Near the switch the whole wave is in the interior far from either wall. Compare its incoming profile at each of the three trigger subslots to the ideal untranslated one, at cost at most $e$ in norm on each subslot. For the portion inside one subslot use additionally

```math
 d_g=\pi/[2\sqrt2 P(1-g_*)^2],\qquad
 E_g=\frac{g_*}{4(1-g_*)^2}+\frac{\pi g_*}{4(1-g_*)^2}+
 \frac{d_g B_1}{1-g_*}<3\times10^{-11}.
```

The three terms bound the amplitude $A_0-1$, integrated phase remainder and variable translation. For the last, integrate the derivative of $h(u+\theta D)$ over $0\le\theta\le1$ and use the change of variable with Jacobian $`1+\theta D'\ge1-g_*`$ on each component. Before and after the trigger, the free pieces need only the completed-profile bound. Across these five disjoint pieces the error is at most $\sqrt5(e+E_g)$. Adding $`2b_*+72\sqrt2 R`$ gives state error below $10^{-8}$. The displayed switch probability follows from the norm difference of the projected amplitudes. A material first mark has a finite response time. No positive first-arrival observable was inferred from the sign of a probability current.

## 6. Verification and scope

[Return.lean](../../../../papers/records-2026-12-25/Inside-R127/Return/Return.lean) checks 26 statements including the odd wall values, spatial derivatives, fold norm, sheet separation, pulse reversal, the half-shift memory recursion, its eventual reset, intermediate label conservation under the stated slot rules, and propagation and error inequalities. The finite interval Hamiltonian, spectral filtering, matrix logarithms, function-space domains, localized profile comparison and connection of the finite algebra to the physical device are written arguments. The [replay](../../../../papers/records-2026-12-25/Inside-R127/Return/check.py) uses exact rational budgets and a separate matrix implementation for small horizons. Its final four-visit example deliberately uses a synthetic local meter phase to show that a returning wave need not restore the meter. No simulation is substituted for integration of the large physical wave equation.

The hard walls, material control strengths, timing, phase convention and clean inputs are model assumptions. Storage grows with the guaranteed lifetime. The calculation resolves a finite-horizon record in this device. It does not construct an absorbing memory in a finite stationary universe.
