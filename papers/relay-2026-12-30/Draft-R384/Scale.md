# How much of a world has to be within reach?

**Daniel John Murray · Bounded Observer · R384 · 29 December 2026 · Written theorem for review**

[Reader and fields](../Draft-R383/README.md) · [Contact bound](../Draft-R383/Volume.md) · [Collective rotation](../Draft-R383/Turn.md) · [Calculation](scale.py) · [Output](scale.txt) · [Selected formal steps](Scale.lean)

The two contact counts of R383 fit a single formula, including a background with **no preferred direction at all**. The answer depends on how the medium is prepared, even with the graph, couplings to the observer and time budget held to the same rules. A sensor can exploit the susceptibility of the entire orientation. That strategy is different from measuring how a spatial disturbance travels.

## 1. The theorem

Use the fast and slow media of R383 with $N=L^3$ and even $L\ge4$. The fast Hamiltonian is the nearest-neighbour isotropic antiferromagnet with spin $S=512$, $a=S(S+1)$ and staggered selection term $-h\sum_i\eta_i Z_i$. Here **any** $0\le h\le S/(64L^2)$ is allowed. Use the normalized ground projector at that value of $h$. The slow medium is the zero-total-sign exchange preparation, with port normalization $0<\gamma\le1$ as in [Parity](../Draft-R383/Parity.md). At zero pin the limiting ground ensemble must be specified. Here it is the full finite ground projector divided by its rank, without prior symmetry breaking.

Consider the common controllers in [Volume](../Draft-R383/Volume.md). They can have arbitrary internal controls and memory, start independently of the medium, and access it only through $\sum_i C_i\otimes B_i(t)$, with $C_i=\eta_i X_i$ on the fast side and $C_i=\gamma Z_i/\sqrt{2c_N}$ on the slow side. Count $M(t)$ sites where $B_i(t)\ne0$, averaged over the trial as $\bar M$. A superposition of contact sets must pay for the union of their operator supports. With the same time and strength caps as Volume,

```math
 \|B_i(t)\|\le \kappa L^{-3},\quad T\le\tau L,\qquad
 \kappa=0.1\sqrt2(2\pi)^{3/2}(12a)^{1/4},\quad
 \tau=2.62/(4\sqrt{10a}).
```

For an output event with probabilities $P_F,P_S$, require $|\sqrt{P_F}-\sqrt{P_S}|\ge0.009$ in one trial. Define

```math
 \rho=\max\{1,(hN^2/S)^{1/4}\},\qquad M_*=L^2\rho .
```

**Then every successful controller has $`\bar M\ge10^{-4}M_*`$, and one with at most $`65M_*`$ sites suffices.** The constants leave room for improvement. The powers match uniformly. The upper construction needs $L$ and the selection strength of the fast alternative as design inputs. Its actual coupling is common to both hypotheses. A universal detector for unknown $h$ is a different problem.

| Selection in the fast preparation | Order of contacts needed |
|---|---|
| Zero, or $h\le S/L^6$ | $L^2$ |
| $h=2S/L^{11/2}$ | $L^{17/8}$ |
| $h=S/L^4$ for sufficiently large $L$ | $L^{5/2}$ |
| $h=S/(64L^2)$ | $L^3$ |

The minimum in the first row is a count under explicit physical budgets. There is no assertion that it is the area of a geometric boundary. The construction can use any subset of the requisite size, even one scattered throughout the graph.

## 2. Lower bound with arbitrary memory

In the fast field let $G$ be the initial Gram matrix of the $C_i$ applied to a purification $\Omega$ of the preparation. The site means vanish by axial symmetry. Translations with a spin reversal where necessary separate constants from zero-mean patterns. On the latter $G\le231L I$ by the reflection and double commutator estimates in [Waves](../Draft-R383/Waves.md). At $h=0$ use continuity at finite temperature before taking the ground limit. The constant eigenvalue is at most $NS^2$ by the operator norm. At $h>0$ it is also at most $\sqrt{13a S/h}/2$ by the transverse susceptibility $m/h\le S/h$. Combining both gives $G_{\rm const}\le NS^2/\rho^2$. The slow Gram matrix is bounded by $I/2$.

Compare the two controller states to the uncoupled one. The nonconstant fast part and the whole slow part give at most $0.59\sqrt{\bar M/N}$ in root probability difference, as in Volume. For the fast constant part take at most $`S\|\sum B_i(t)\alpha(t)\|/\rho`$ in amplitude per time, where $\alpha$ is the free controller vector. Its integral is at most $S\kappa\tau\bar M/(\rho L^2)$. Therefore

```math
 |\sqrt{P_F}-\sqrt{P_S}|
 \le0.59\sqrt{\bar M/N}+20\bar M/M_* .
```

Here $S\kappa\tau<20$ and $`M_*/N=\rho/L\le64^{-1/4}<1`$. If $`\bar M/M_*<0.0001`$, the right side is below 0.0079. This proves the lower bound.

## 3. Upper construction

Take any $`M=\min(N,\lceil64 M_*\rceil)`$ sites and one control spin per site in the coherent two-word preparation of Parity. Use strength $`b=2.5 M_*/(ML^3)`$ at each chosen site for a time in $[0.9T_0,T_0]$ where $T_0=L/2500$. Both budgets hold. Read the product of the control $X$ signs. A negative product has probability

```math
 P_-=\|\psi_+-\psi_-\|^2/4,\qquad
 \psi_\pm(t)=e^{-it(K\mp V)}\Omega,\quad
 K=H-E_0,\quad V=b\sum_{\rm chosen} C_i .
```

The slow field obeys $\sqrt{P_-}\le T_0 b\sqrt{M/2}\le0.001/\sqrt{2L}<0.000354$, by direct comparison with the free state and $`M_*\le M`$, $\rho\le L$.

In the fast field write $X_s=\sum\eta_i X_i/\sqrt N$, $Z_s=\sum\eta_i Z_i/\sqrt N$, $Y_u=\sum Y_i/\sqrt N$. Let $\lambda=bM/\sqrt N$, $\theta=\lambda t$, and $z_\pm(t)=e^{\pm i\theta X_s}\Omega$. Define $s=0.001$. Then

$$
 0.9s\rho/\sqrt N\le\theta\le s\rho/\sqrt N .
$$

We prove that the ideal turns have half-distance at least 0.0218 and each true vector is within 0.0117 of its turn. This suffices for a fast negative probability above 0.0001. These estimates are deliberately uniform over field strengths, so the finite constants in Turn for its particular pin and coupling are much better.

## 4. Even the unbiased ground state supplies a signal

Put $m=\langle Z_s\rangle/\sqrt N$ and $`\sigma=\|Y_u\Omega\|`$. The susceptibility of $Y_u$ is at most $1/12$, and its double commutator has expectation $hm$. Thus $\sigma\le(hS/12)^{1/4}/\sqrt2$. The nonconstant staggered patterns contribute at most $3\sqrt{13a}/2$ per site to the sum of three component variances, using the inverse square root sum in Waves. Consequently, with staggered $Y_s$ defined like $X_s$,

$$
 \langle X_s^2+Y_s^2+Z_s^2\rangle/N
 \ge a-\tfrac32\sqrt{13a}>0.98 S^2 .
$$

This uses the Casimir identity for second moments. The nonconstant means vanish. Rotation around $Z$ identifies the first two second moments.

**If $hN^2/S\ge1$**, the magnetization estimate of Waves applies with $\sqrt{2S/h}/N\le\sqrt2$. Thus $m^2/a\ge1-\tfrac32\sqrt{13/a}(1+\sqrt2)$ and $m>0.98S$. Also $\sigma<8.61\rho/\sqrt N$. The rotation of $Y_u$ gives opposite means $\pm m\sqrt N\sin(\theta/\sqrt N)$. As proved in [Turn](../Draft-R383/Turn.md), the half-distance $`r=\|z_+-z_-\|/2`$ obeys

$$
 r\ge\frac{m\sqrt N\sin(\theta/\sqrt N)}
 {2\sqrt{\sigma^2+S^2\theta^2}}
 \ge\frac{0.98S(0.99)(0.9)s}{2\sqrt{8.61^2+S^2s^2}}>0.0218 .
$$

**If $hN^2/S\le1$**, the magnetization may vanish. Instead put $`x=\|X_s\Omega\|/(S\sqrt N)`$ and $`z=\|Z_s\Omega\|^2/(NS^2)`$. Then $2x^2+z>0.98$ and $\sigma\le8.61/\sqrt N$. Use the commutator of $Y_u$ with $X_s Z_s+Z_s X_s$. The modulus of its expectation is $2|\langle X_s^2-Z_s^2\rangle|/\sqrt N$, bounded by $`2\sigma\|(X_sZ_s+Z_sX_s)\Omega\|`$. Commuting $X_s$ past $Z_s$ bounds the last norm by $`2S\sqrt N\|X_s\Omega\|+\sigma/\sqrt N`$. Therefore

```math
 z-x^2\le 2\sqrt N\,\sigma x+\sigma^2/(NS^2)
 \le 17.22 x+0.001 .
```

The two scalar inequalities imply $x\ge0.05$. Here $\rho=1$ so $`\theta\|X_s\|\le0.512`$. Since $|\sin u|\ge0.95|u|$ there,

```math
 r=\|\sin(\theta X_s)\Omega\|\ge0.95\theta\|X_s\Omega\|
 \ge0.95(0.9)s(0.05)S>0.0218 .
```

This proves the signal bound without selecting a direction in the initial ground mixture. The measuring apparatus still defines axes and the spatial staggering.

## 5. Why the approximation survives all the way to the stronger pin

The remainder $W=V-\lambda X_s$ commutes with the ideal rotation, and the zero-mean covariance bound gives $`\|Wz_\pm\|\le w=b\sqrt{231LM}`$, with $w=0$ available for $M=N$. We require a sharper energy estimate than the one used in Turn. For any Hermitian $V$ and ground preparation, the finite-drive inequality of R382 gives

```math
 \langle K\rangle_{\psi_\pm(t)}\le \tfrac12\|[V,[K,V]]\|t^2.
```

Indeed nonnegativity of energy after every rotation by $V$ bounds its rate under $K\mp V$ by $`\sqrt{2\|[V,[K,V]]\|\langle K\rangle}`$. Integrate the square root from zero. The bond estimate gives $`\|[V,[K,V]]\|\le13a b^2M`$, also for a nonsmooth subset, since the largest Laplacian eigenvalue is 12. Similarly $\langle K\rangle_{z_\pm}\le13a\lambda^2t^2/2$ by Taylor expansion.

Differentiate the overlap of exact and trial vectors. At positive distance $`d=\|\psi_\pm-z_\pm\|`$, Cauchy-Schwarz for $K$ and subtraction of the real trial expectation of $W$ give

```math
 d d'\le \frac{13a}{2}\lambda b\sqrt M\, t^2+w d,
 \quad d(t)\le wt+\sqrt{13a/3}\,bM^{3/4}N^{-1/4}t^{3/2}.
```

For the comparison set $t=u^2$. Above the proposed bound $wu^2+c u^3$, the derivative in $u$ is at most $2wu+3c u^2$, where $`c=\sqrt{13a/3}\,bM^{3/4}N^{-1/4}`$. A last-crossing argument proves the inequality including zeros. The formal module checks this differential implication.

If $`M<N`$, $wT_0\le s\sqrt{231}/8<0.0019$ since $`M\ge64M_*`$ and $`M_*\le N`$. With all sites contacted the term vanishes. The other term is at most

```math
 s\sqrt{13a/3}\,(1/50)(M_*/N)^{3/4}(M_*/M)^{1/4}
 \le s\sqrt{13a/3}\,(1/50)64^{-3/16}<0.0098 .
```

Adding gives the promised error. Each of the two exact vectors incurs this error, and half their difference incurs at most the same amount. The root probabilities therefore differ by more than 0.009.

## 6. Interpretation and limits

For example, a guaranteed decision can use 50,000 independent preparations with the same known design bounds, reporting fast after any negative parity. The fast error is at most $0.9999^{50000}<0.007$ and the slow error at most $50000/(8\cdot10^6)<0.007$. These are theoretical bounds. They include no device noise or preparation failures.

This measures how readily a prepared system turns, even when the mean orientation is zero. It gives no propagation speed for a message from a remote source. The controller has coherence at all selected sites, a shared time window and a way to aggregate records. The theorem says nothing about the time required to build those resources from uncorrelated local parts. That is the next choice a theory of the observer must explain.

[Scale.lean](Scale.lean) checks four selected implications. [scale.py](scale.py) checks constants and compares trial and driven states on small rings at three pin strengths, including zero. The general derivation is a written proof and awaits independent review. No laboratory data are used.
