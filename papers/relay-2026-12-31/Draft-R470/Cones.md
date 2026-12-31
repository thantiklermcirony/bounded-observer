# Two cones in the full evolution

**Daniel John Murray · The Bounded Observer · R470 · 31 December 2026 · Written proof for review**

[Guide](README.md) · [Nine calls](Match.md) · [Full device](matched.py) · [Spectral test](flux.py)

## The claim

A translation-invariant, finite-range, eight-state unitary can display the following three properties at once.

1. A specified two-state return block is invertible at every phase. Its unitary part has winding $+1$. The remaining six-state diagonal block has winding $-1$.
2. At two distinguished points the return becomes certain. The **full** unitary has an isolated twofold eigenvalue at each of these points. The two linearizations have the same handedness and the same speed. This statement keeps every output, including the six others.
3. For a wave packet within radius $\epsilon$ of either point in control space, the error in amplitude norm after $N$ periods without measurement or resetting is at most $41N\epsilon^2$ relative to explicit two-state Weyl propagation. The one-period probability of leaving the designated pair is $O(\epsilon^4)$.

This proves coexistence in one specified dynamics. The two crossings are isolated locally. We do not claim these are the only crossings of the full eight-band system. [Compensation](Balance.md) restricts any such inference.

## Ingredients

Use $I$ for the two-dimensional identity, $X,Y,Z$ for Pauli matrices with $XY=iZ$ and $J=iY$. The integer shifts are counted along three independent control labels. Define

```math
 A=(-2+\cos x+\cos y+\cos z)I+i(\sin x\,X+\sin y\,Y+\sin z\,Z),\quad
 r^2=\tfrac12\mathrm{tr}\, A^\dagger A,\quad g=-JA/r .
```

This is the [R468 target](../Draft-R468/Pair.md) in a constant output frame. The lattice coefficients and their origin are credited in [context](Context.md). With $a_j=1-\cos k_j$ one has $`r^2=1+2\sum_{j<l}a_j a_l\in[1,25]`$. The original $A/r$ has one regular positive preimage of $I$ and degree one. Multiplication by a fixed unit quaternion preserves degree.

The only points with $g=\pm I$ are $k_s=(0,s\pi/2,0)$ for $s=\pm1$. Indeed $\sin x=\sin z=0$ and $\cos x+\cos y+\cos z=2$ imply the assertion. At $k_s$, $r=1$ and $dr=0$. Writing $q=(q_x,q_y,q_z)$, direct differentiation gives
$$
 g(k_s+q)=s(I+H_s(q))+O(|q|^2),\qquad
 H_s(q)=i(s q_z X+q_y Y-s q_x Z).
$$
The real coefficient transformation has determinant $+1$ for both signs and preserves $q_x^2+q_y^2+q_z^2$. In particular $H_s^2=-|q|^2 I$. The common speed follows here from equal input weights and the Pauli algebra. It has not been inferred from boundedness or used to select the underlying labels.

## A complete, reversible period

Let $P$ select the first pair and $Q=I_8-P$. The [matched circuit](Match.md) gives an eight-state unitary $V$ with block
$$
 PVP=\alpha(p)g,\qquad p=r^2/25,\quad \alpha(1/25)=1 ,
$$
where $\alpha$ is smooth and nonzero throughout the physical interval. We identify $PVP$ with its two-dimensional restriction. Its scalar phase depends on $p$ and is generally not constant. The amplitude on the other outputs obeys

```math
 \|QVP\|^2=1-|\alpha(p)|^2
 =\left[\frac{T_9(\tau\sqrt{1-p})}{T_9(\tau)}\right]^2
 =O((p-1/25)^2)
```

with $T_9$ the Chebyshev polynomial and $\tau=\cos(\pi/18)/\sqrt{24/25}$. This is an operator-norm statement uniform in the incoming spin. Near $k_s$, $p-1/25=O(|q|^2)$, including for directions with zero quadratic coefficient. Thus $QVP=O(|q|^2)$ and $PVQ=O(|q|^2)$ by unitarity. The full first derivative is block diagonal there. Certainty in the two-state block alone without the double zero would not prove this.

**A necessary check on the other states.** Before the following rotation the example has additional eigenvalues $+1$ at the positive node. Denote the two unitary restrictions of $QV(k_s)Q$ by $D_s$. Choose an orthonormal eigenbasis of $D_+^\dagger D_-$ with eigenvalues $\mu_j$. In that basis let $C$ be diagonal, choosing $c_j=i$ or $-i$ so $\mathrm{Re}(c_j\mu_j)\ge0$. Put $L=CD_+^\dagger$ and
$$
 U=(I_2\oplus L)V .
$$
This uses one fixed output gate. At the positive point the complement is $C$, at distance $\sqrt2$ from $+1$. At the negative point its eigenvalues are $c_j\mu_j$, at least $\sqrt2$ from $-1$. Nothing in the return changes. The twofold eigenvalues of the full device are therefore spectrally isolated from the six others at these points. This need for a separate check is visible in the [numerical comparison](flux.txt).

## Quantitative propagation

Every raw selector call, forward or reversed, has first and second directional derivative norms at most one along any Euclidean unit direction. Its three shifts sit on separate selector rails. The complete period uses nine calls separated by constant matrices. Product differentiation gives bounds nine and 81. If $\iota$ embeds the first two components, $U(k_s+q)\iota$ agrees through first order with $\iota s\exp H_s(q)$ whose second directional derivative norm is at most one. Hence

```math
 \|U(k_s+q)^N\iota-\iota s^N\exp(NH_s(q))\|
 \le N(81+1)|q|^2/2=41N|q|^2 .
```

The first step is Taylor with integral remainder, followed by telescoping between isometries. The same bound holds for normalized packets supported within $|q|\le\epsilon$ by Parseval. No observations are discarded. For $q=\epsilon p'$ with bounded $p'$ and $N\epsilon\to t$, the demodulated packet tends to the propagator $\exp(tH_s(p'))$. A fixed finite periodic room supplies discrete modes. The shrinking-packet limit requires a sequence of larger rooms or continuous phase controls.

## The crossings cannot simply be smoothed away

For a unit direction $v$ let $U_0=U(k_s)$ and $K=U_0^\dagger\partial_v U(k_s)$. It is skew Hermitian, block diagonal, with upper block $H_s(v)$ and $`\|K\|\le9`$. The unitary $U_0\exp(hK)$ is within $81h^2$ in operator norm of $U(k_s+hv)$ by the same Taylor argument. Its designated eigenvalues are $s e^{\pm ih}$. Other eigenvalues stay at distance at least $\sqrt2-9h$ from $s$ by the normal resolvent estimate.

On the sphere $h=0.006$, even adding a continuous unitary implementation error of at most $0.003$ uniformly on the ball gives
$$
 81h^2+0.003=0.005916<\sin h .
$$
On the sphere put a circle of radius $\sin h$ about each ideal eigenvalue in the complex plane, using open disks tangent at their midpoint. The resolvent bound keeps the spectral projections rank one throughout straight interpolation of the matrices. The two-band cluster stays isolated throughout the ball by the much larger complement gap. The positive-angle ideal eigenline is the positive Pauli eigenline in direction $(s v_z,v_y,-s v_x)$, a rotation of the unit sphere. Its two polar gauges differ along the equator by a phase of winding one in magnitude, with the same sign at both nodes. The actual eigenline has the same obstruction. If there were no crossing inside, each of the two eigenlines could be labeled continuously on the ball using the local angle about $s$. This would extend a nontrivial line bundle over a contractible ball. Hence a crossing survives in each ball. Perturbations may shift or split the crossing and need not preserve the exact slopes. For the ideal device the same separation for all smaller nonzero radii excludes any other crossing of this pair there.

## Scope

There is no assumed spacetime interval in the finite transition table. There are assumed translation labels, equal shift weights, complex phases, quantum composition, a prepared sector and a way to count periods. The emerging cone is a local spectral feature. Its meaning as a physical light cone, the choice of three independent labels and the universal coupling of matter are separate questions. The proof gives a way to focus the next test on those premises rather than on the ability to write down a cone.
