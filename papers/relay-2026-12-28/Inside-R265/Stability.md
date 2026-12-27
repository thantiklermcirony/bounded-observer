# From one small loop to the whole record

**R265 · A finite-time stability bound for coherent transport**

[Guide](README.md) · [Calculation](stability.py) · [Output](stability.txt)

If the two routes around each elementary diamond differ by at most $\epsilon$ in operator norm, how far can the complete record drift? After aligning memory frames, the worst error in amplitude by tick $T$ is at most $\epsilon\lfloor T^2/4\rfloor$. The number of paths never enters. Even two internal levels can give quadratic growth in the small-error regime.

## What is compared

Launch two distinguishable walkers at fixed sites $-L,+L$ on a line with $L\ge1$. Each has a binary coin followed by the right or left shift. After each shift, transfer the first meeting into its own permanent tag indexed by tick and site. The only incoming coin pair at such a meeting is right, left. Include all tags through $T$ and the entire surviving pair in the output. This gives an isometry.

The first walker carries a $d$-dimensional memory. Its right and left steps apply unitaries $A_{r,l}$ and $B_{r,l}$, where $r,l$ count its right and left steps **before** the move. These counts are fixed by the tick $r+l$ and position $-L+r-l$. The tag keeps the memory. The second walker is plain. The two systems compared have the same memory-independent coins, shifts and contact rule. In the ideal system all links are identities.

Assume on the first walker's entire forward cone through the deadline that

```math
\|B_{r+1,l}A_{r,l}-A_{r,l+1}B_{r,l}\|_{\rm op}\le\epsilon
\qquad (r+l+2\le T).
```

This measures the two **unitaries** including their relative phase. A comparison of the channels on memory alone could miss a scalar phase on one path.

Let $G_{r,l}$ transport the memory along the canonical path of $r$ right moves followed by $l$ left moves, starting with $G_{0,0}=I$. At each survivor or tag, undo its own $G_{r,l}$ using the endpoint where its motion stopped. Write $V$ for the resulting aligned isometry and $V_0$ for the ideal one. Then

```math
\boxed{\ \|V-V_0\|_{\rm op}\le
\min\{2,\epsilon\lfloor T^2/4\rfloor\}.\ }
```

This holds for arbitrary joint input coins and memory, including an untouched entangled reference. The probability of any event on the aligned outputs differs by at most this bound, by the pure-state trace distance inequality and purification. For tag times and positions alone the alignment is immaterial. No lower bound on the probability of a particular tag is assumed, so the estimate need not control its normalized conditional state.

## A weighted proof

Use the same alignment at intermediate sites. The left link becomes the identity. Appending a right step to the canonical path and moving it past the $l$ left steps makes $l$ adjacent exchanges, each changing the unitary by at most $\epsilon$. The aligned right link therefore differs from the identity by at most $l\epsilon$.

Assign a weight $W=rl$ to each active position and freeze it at the time of each tag. Its increase $\Delta$ is $l$ on a right move and $r$ on a left move. The aligned link $E$ in either direction satisfies $`\|E-I\|_{\rm op}\le\epsilon\Delta`$. At a single directed edge let $v$ be the ideal incident amplitude and $e$ the incident error. The outgoing error is $Ee+(E-I)v$. Weighted Cauchy–Schwarz gives

```math
\frac{\|Ee+(E-I)v\|^2}{W+\Delta}
\le \frac{\|e\|^2}{W}+\epsilon^2\Delta\|v\|^2.
```

At weight zero the error vanishes because only one route of the first walker exists. Its quotient is defined as zero. For $\Delta=0$ the link is exact.

Sum over directions and positions. Each coin preserves both squared norms at a common weight, the shifts keep the directed output channels distinct, and contact moves a channel to a blank tag with the same new weight. The last term sums over ticks to the increase of the ideal expectation of $W$. Since the initial weight vanishes, for every unit input $\xi$ one obtains

```math
\sum_{z:W_z>0}\frac{\|[(V-V_0)\xi]_z\|^2}{W_z}
\le\epsilon^2\sum_z W_z\|[V_0\xi]_z\|^2 .
```

Here $z$ ranges over the final orthogonal output blocks. The right side can also use the actual expectation by writing the edge error as $e+(E-I)(v+e)$. Both expectations are at most $\lfloor T^2/4\rfloor$ since $r+l\le T$. Multiplication by the largest weight proves the bound. The proof requires a common launch site for the alternatives of the first walker and a line without wraparound. The canonical paths need only be defined on the first cone, even if a joint path would have stopped earlier.

## Why the quadratic order matters

Take homogeneous two-level links $A=e^{i\delta X}$ and $B=e^{i\delta Z}$ with the usual Pauli matrices. Their defect is $\epsilon=2\sin^2\delta$. Two controls distinguish the time dependence from the best possible prefactor.

**Fixed coin.** Use $`C=\left(\begin{smallmatrix}c&s\\s&-c\end{smallmatrix}\right)`$, $`0<c<1`$ and $s=\sqrt{1-c^2}$. Take $L>T$, so no meeting is possible. This tests the survivor part of the isometry. Launch the first coin in $(1,i)/\sqrt2$ with memory $|0\rangle$. The second walk factors out. In the joint limit $T\to\infty$ and $0<\delta T\to0$, the aligned error on this input is at least

$$
\epsilon T^2\big(s/8+o(1)\big).
$$

Indeed the aligned right link satisfies

$$
E-I=A^{-r-1}B^{-l}[A,B^l]A^r
=2i\sin\delta\sin(l\delta)A^{-r-1}B^{-l}Y A^r
=2i\delta^2 lY+O(T^2\delta^3).
$$

Expand the product of steps to first order in the link deviations. The summed Taylor remainder is $O(T^3\delta^3)$, and terms with two or more insertions have total norm $O(T^4\delta^4)$ since the sum of the step deviation norms is $O(T^2\delta^2)$. Project the final error onto the ideal evolved spatial and coin state with memory $|1\rangle$. Propagating that test backwards through each remaining ideal step gives first-order amplitude $-2\delta^2 H_T$, where $H_T$ sums $l$ times the ideal right-moving probability over the incident channels at all ticks.

Reflection of space about the launch site combined with $iY$ exchanges right and left, conjugates $C$ to $-C$, and preserves the launch coin up to phase. Thus $H_T$ also equals the sum of $r$ times the left-moving probability. Their sum is the expected final $rl$. For displacement $D_T=r-l$ this gives $H_T=(T^2-\mathbb E D_T^2)/8$.

For completeness, the free Fourier step $\mathrm{diag}(e^{ik},e^{-ik})C$ has smooth spectral projectors and eigenvalues $e^{i\omega}$ and $-e^{-i\omega}$ with $\sin\omega=c\sin k$ and $\cos\omega>0$. Parseval applied to the derivative of its $`T`$th power on the constant launch vector gives

$$
\frac{\mathbb E D_T^2}{T^2}
=\int_{-\pi}^{\pi}\frac{c^2\cos^2 k}{1-c^2\sin^2 k}\frac{dk}{2\pi}
+O(T^{-1})=1-s+O(T^{-1}).
$$

The phase derivatives have orthogonal ranges and the projector derivatives are bounded. The integral follows by writing the integrand as $1-s^2/(1-c^2\sin^2 k)$ and using the tangent substitution. This proves the stated lower bound with an orthogonal memory component, so a global phase cannot account for it.

**Scheduled control.** If deterministic time-dependent coins are also allowed, the prefactor can be reached in the limit. Take $l=\lfloor T/2\rfloor$, $r=T-l$, $L=r$. Send both walkers left for $l$ ticks and turn only the first to the right for the remaining $r$ ticks. The first meeting is at $T$. Diagonal coins and one exchange implement this schedule. The tag has actual transport $A^r B^l$ and canonical transport $B^l A^r$. Their difference has norm $2|\sin(r\delta)\sin(l\delta)|$. Dividing by $\epsilon rl$ gives a ratio tending to one as $\delta T\to0$. This control uses a prescribed turn outside the fixed interior coin family.

## Checks and limits

The [script](stability.py) propagates every input column through a monitored pair. It checks the weighted matrix inequality for varying noncommuting links, including a flat example with strongly rotated endpoint frames. It then tests the fixed-coin projection and the scheduled turn. The [numbers](stability.txt) check finite cases. The sharpness examples concern the aligned coherent map. They give no matching lower bound for changes in the probabilities of contact times or places alone.
