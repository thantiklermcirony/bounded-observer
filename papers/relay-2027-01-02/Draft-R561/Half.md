# A half-or-zero test on the actual link ensemble

**R561 · Conditional prediction for simulated equilibrium · Written proof**

This is a test of the combination of the [R560 microscopic law](../Draft-R560/Microscopic.md) and a [two-block quantum walk](Walk.md). It fixes no spatial metric. It does require the paired representation, a specific port preparation and measurement, and the same passive permutation-symmetric scattering rule on both blocks. No intervening meter gates are used.

## The prediction

Fix $q\ge3$, five doors, the whole finite stack, and an equilibrium draw at ring penalty $\beta$. Hold the links fixed during a walk. Put the port in the uniform state $s$ and the internal state anywhere in the traceless matrix space, which is orthogonal to the invariant identity. After $n$ complete returns measure the binary event “port outside the uniform ray.” Average the **probabilities from independent preparations** at $n=1,\ldots,N$, or draw the read time uniformly over that window. Do not repeatedly measure the same evolving state.

Let $\epsilon=\beta^{-1/4}$, and send $\beta$ to infinity with $N\epsilon\to\infty$. The resulting conditional mean probability converges in probability over link draws, uniformly over traceless starting states, to

| Common fixed scattering rule | Window average |
|---|---:|
| Reflection about $s$ up to phase | $1/2$ |
| Every other unitary in the stated symmetric class | $0$ |

The singlet reference has probability zero of leaving $s$ in either case. If the internal state is maximally mixed on all $q^2$ modes, the reflection limit is $(1-1/q^2)/2$. For $q=6$ that is $35/72$. For $q=8$ it is $63/128$. A window with $N\epsilon\to0$ instead gives zero even with the reflection. These are asymptotic model predictions. They specify neither a finite value of the penalty at which to declare success nor a prediction for nature.

## 1. Why the scalar collapse of the links still permits a signal

Fix one link to the identity by changing the second block basis. On the scalar charts of R560 write the relative links as a scalar times $e^{i\epsilon Y_i}$, with $Y_5=0$. Phases disappear exactly on the paired signals. On vectorized matrices the generators $H_i$ act by commutators with $Y_i$. With $X=\frac15\sum_i e^{i\epsilon H_i}$, Taylor expansion gives

$$
 \epsilon^{-2}(I-XX^\dagger)=
 \frac15\sum_i(H_i-\bar H)^2+O(\epsilon)=\mathcal V+O(\epsilon)
$$

uniformly for bounded generators. In particular

```math
 \langle Z,\mathcal V Z\rangle=\frac15\sum_i\|[Y_i-\bar Y,Z]\|_F^2.
```

Its nullspace consists exactly of matrices commuting with all differences, hence with all $Y_i$ since $Y_5=0$. With probability one in the limiting law this means scalar matrices only. For example, one generic Hermitian matrix has simple spectrum and a second has all off-diagonal entries nonzero in its basis. The only common commuting diagonal matrices are scalar. These are full-measure conditions because the limiting traceless quadruple has a density.

The scaled positive widths therefore converge jointly in distribution to the positive eigenvalues of $\mathcal V$ on the traceless subspace. For any prescribed small excluded probability we can keep all these scaled widths between two strictly positive finite constants for large $\beta$. This is a statement about tightness. No common positive lower bound over all draws is assumed.

## 2. A time average removes the need to know the individual frequencies

For a reflection and width $w$, the exact probability is $\sin^2(n\omega)$ with $\omega=2\arcsin\sqrt w$. For any $`0<w<1`$,

$$
 \left|\frac1N\sum_{n=1}^N\sin^2(n\omega)-\frac12\right|
 \le\frac{1}{2N|\sin\omega|}.
$$

This follows by summing the geometric series with ratio $e^{2i\omega}$. On the high-probability set above, $|\sin\omega|=2\sqrt{w(1-w)}$ is bounded below by a constant times $\epsilon$. Averaging over any mixture of modes gives the same error bound with the smallest denominator. This proves the claimed limit. For short windows use $\sin^2(n\omega)\le n^2\omega^2$.

For a fixed common phase $\alpha\ne\pi$ up to $2\pi$, [the selection formula](Selection.md) bounds the probability at **every** time by $w/\cos^2(\alpha/2)$. The maximum width tends to zero in probability. This proves the control result. A phase that tracks $\epsilon$ toward resonance or different phases on the two sides can evade the control.

For a finite draw, measuring the smallest and largest positive widths gives a checkable timing bound in the display above. Protected extra zero modes or widths at one should be recorded and accounted for separately. A plateau estimated from multiple sampled times has ordinary sampling error beyond the deterministic time-window error.

## 3. A different experiment at a fixed scaled time

Take the maximally mixed traceless input and $n\epsilon\to T$ finite. The limiting conditional transfer is

```math
 \frac1{q^2-1}\sum_{j=1}^{q^2-1}\sin^2(2T\sqrt{v_j}),
 \qquad v_j=\lambda_j(\mathcal V|_{\rm traceless}).
```

The window criterion has a separate ensemble check. The limiting density is proportional to $e^{-P(Y)}$ with homogeneous quartic $P$ and $4(q^2-1)$ real coordinates. Along almost every ray normalize $P(Y_0)=1$. Ordinary polar integration shows that for $Y=rY_0$ the radial variable $r^4$ has Gamma law of shape $q^2-1$ and unit rate conditional on the ray. Since $v_j$ scales as $r^2$, integration against this continuous radial density sends each oscillating cosine to zero as $T$ increases. The ensemble average tends to one half in this sequential limit. No such deterministic limit at a single late time is implied for an individual link sample.

[mixing.py](mixing.py) verifies the compressed expression against full matrix evolution, then checks the finite-time and radial calculations on four fixed generic rays. [Output](mixing.txt) includes all errors. The rays were chosen for testing. They were not sampled with equilibrium angular weights. The [finite simulations](Slow.md) did not establish equilibration. [Window calculator](window.py) · [Control output](window.txt).
