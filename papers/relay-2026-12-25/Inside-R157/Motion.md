# What a moving instrument can tell us without a shared clock

**Daniel John Murray · R157 · Conditional model and synthetic tests**

[Interactive example](index.html) · [Detector theorem](README.md) · [Propagation](motion.py) · [Output](motion.txt) · [Three-level test](shell.py) · [Results](shell.txt) · [Lean](Port.lean)

A light can tell us whether the internal paths cancel. If we also listen to the spacing of three tones in its signal, we can ask a different question. **Which changes of momentum look equally large to this device?** There is no need to give each direction a length in advance. We do need an additive system of momentum settings, a known origin and the ability to compare multiples of settings. This is geometry on the settings. An inference to space or spacetime needs further premises.

## 1. A detector inside a second generator

Let $L$ be the full finite detector Hamiltonian, optionally including its clock, with distinct eigenvalues $\lambda_j$ and spectral projections $P_j$. Let $o$ be its initial state, $Q$ the projection read as one, and $m_j=m+\lambda_j>0$. Here $m$ is a common offset chosen large enough. Embed the entire instrument in a larger affine model

$$
\mathcal D(P)=C(P)\otimes I+\beta_D\otimes(mI+L)
$$

with Hermitian $C(P)$ linear in the external momentum $P$, $C(P)^2=G(P,P)I$, $\beta_D^2=I$ and $`\{\beta_D,C(P)\}=0`$. This **assumes** a candidate law for the carrier. The number $R=G(P,P)$ here denotes the squared momentum, distinct from the defect column in the detector paper. Set $p=\sqrt R$. All internal masses in one preparation have the **same momentum**. A change of velocity common to all rest masses is a different operation. In the usual relativistic common-velocity comparison all their energies have the same multiplier, leaving normalized gaps unchanged.

For each nonzero $P$ choose a common two-dimensional spin plane with $\beta_D=Z$ and $C(P)=pX$. A positive eigenvector of $\beta_D$ and its image under $C(P)/p$ provide such a basis. Prepare the positive-energy state

$$
\sum_j u_j\otimes P_j o,\qquad
u_j=(\cos\theta_j,\sin\theta_j),\qquad
\theta_j=\tfrac12\arctan(p/m_j),\qquad E_j=\sqrt{m_j^2+R}.
$$

At rest take all $u_j$ equal to the positive spin basis vector. Read $I\otimes Q$, or its compression as an effect on the positive subspace. The alarm amplitude at time $t$ is

$$
\sum_j e^{-itE_j}u_j\otimes QP_j o .
$$

At rest this exactly reproduces the detector probabilities. Away from rest the preparation can already have a nonzero initial alarm when the internal law fails. The internal state and spin are then generally correlated. Preparing a branch coherently and reading its effect are experimental assumptions. We have not shown that changing the momentum of a laboratory automatically does this.

## 2. A mean that throws the law away

Replace $E_j$ by **any distinct real rates** $f_j$, with unit $u_j$ in the same preparation formula. Time averaging eliminates unequal frequencies. For $b_j=u_j\otimes QP_j o$,

```math
\lim_{T\to\infty}\frac1T\int_0^T\left\|\sum_j e^{-it f_j}b_j\right\|^2dt
=\sum_j\|QP_j o\|^2=:\mu.
```

Consequently the alarm stays dark exactly when each $QP_j o=0$. That condition agrees with the rest experiment. Even the entire mean is independent of the injective relabelling and of the momentum. The same conclusion holds for a normalized distribution of momenta traced out in the readout, with the same internal weights and distinct frequencies almost everywhere, by bounded convergence. Coherent recombination of different momenta is outside that argument.

There is a finite version. Sample at $t_0+U+V$ with independent uniform $U,V$ on $[0,T]$ and minimum frequency spacing $\Delta>0$. The modulus of each off-diagonal multiplier is $\mathrm{sinc}^2((f_i-f_j)T/2)$, where $\mathrm{sinc}(x)=\sin(x)/x$. In frequency order the row sum is at most $8\sum_{n\ge1}n^{-2}/(T\Delta)^2<16/(T\Delta)^2$. Use $`2\|b_i\|\|b_j\|\le\|b_i\|^2+\|b_j\|^2`$ to bound the absolute difference from the mean by $16\mu/(T\Delta)^2$. Very small gaps can make this expensive.

## 3. Three labelled levels give an order test

Take $`0<m_0<m_1<m_2`$ and let

$$
x(R)=\frac{E_2-E_0}{E_1-E_0}
=\frac{m_2^2-m_0^2}{m_1^2-m_0^2}\frac{E_1+E_0}{E_2+E_0}.
$$

Adding a common energy or multiplying all frequencies by a positive factor separately in each run leaves $x$ unchanged. The ratio **strictly increases** with $R$, because

$$
\frac{d\log x}{dR}=\frac{1/E_1-1/E_2}{2E_0}>0 .
$$

[Port.ratioGrowth](Port.lean) verifies a derivative-free proof for two ordered positive triples with the same positive squared increment at each level. The lower levels gain more, as can be seen by rationalizing the increment. Thus on a fixed momentum ray one measured decrease beyond errors refutes this combination of assumptions. No mass calibration, rest measurement or transfer of clock rate between runs is required.

The ratio requires **identified gaps**. A Fourier record contains differences, potentially many at once. Zero overlap, unresolved lines, aliases, mixing between branches, different momenta or drift within a run can invalidate the identification. A perfect dark instrument has no lines in this channel. A separate spectroscopic channel, or a calibration device that does show oscillations, is then needed. Scalar tilts cancel and cannot be recovered by this procedure.

## 4. Measuring shape and predicting a new direction

Assume $R=G(P,P)$ with a positive quadratic form. Pick a reachable target ratio $`x_*`$ strictly above the rest value. On each desired ray $v$, find the positive multiple $\lambda(v)$ with $`x(\lambda(v)^2 G(v,v))=x_*`$. Strict increase forces a common $`R_*`$ at every crossing. Thus

```math
q(v)=\frac{1}{\lambda(v)^2}=\frac{G(v,v)}{R_*},\qquad
\frac{G(e_i,e_j)}{R_*}=\frac{q(e_i+e_j)-q(e_i)-q(e_j)}{2}.
```

The $d$ basis rays and their pairwise sums determine a unique symmetric candidate. Reject if it fails positivity. Use held-out rays for predictions. For example $q(u-v)$ must be $2q(u)+2q(v)-q(u+v)$. On a second target the entire reconstructed matrix must be proportional to the first. Error intervals on positive crossing scales $[a,b]$ transfer to $[1/b^2,1/a^2]$. Observing approximate equality is only informative to the precision of the crossings.

There are two different ambiguities. A finite set of directions leaves other directions open. And even every crossing for every ray leaves a common increasing relabelling $R\mapsto f(R)$ invisible to the **shape** test. The numerical example [shell.txt](shell.txt) reconstructs the following matrix up to scale using six directions, including off-diagonal terms.

```math
G=\begin{pmatrix}2&1/2&-1/4\\1/2&3&1/4\\-1/4&1/4&1\end{pmatrix}.
```

Both $R$ and $R+R^2/360$ pass the shape test. Adding $(P_1-P_2)^4/360$ to $R$ instead gives maximum relative prediction errors of 1.54% and 5.14% on five additional directions at the two chosen targets. These are idealized calculations from three known levels.

## 5. Four levels recover a scale and five check it

For sorted labelled levels measure the normalized gaps $z_i=(m_i-m_0)/(m_1-m_0)$ at rest and $x_i=(E_i-E_0)/(E_1-E_0)$ at one nonzero momentum. The first two values in each list are 0 and 1. The **exact necessary and sufficient condition** for representation of these two lists by positive rest levels and a common squared increment $R>0$ is the existence of $0<\kappa<\beta<1$ such that for every $i\ge2$,

$$
z_i+\beta z_i(z_i-1)=x_i+\kappa x_i(x_i-1).
$$

Indeed both sides equal $(m_i^2-m_0^2)/(m_1^2-m_0^2)$ for

$$
\beta=\frac{m_1-m_0}{m_1+m_0},\qquad
\kappa=\frac{E_1-E_0}{E_1+E_0}=\frac{(E_1-E_0)^2}{m_1^2-m_0^2}.
$$

Conversely take the rest gap as one unit. Set

$$
m_0=\frac{1-\beta}{2\beta},\quad m_i=m_0+z_i,\quad
E_0=\frac{1-\kappa}{2\sqrt{\kappa\beta}},\quad
E_i=E_0+x_i\sqrt{\kappa/\beta}.
$$

The equations imply $E_i^2-m_i^2=E_0^2-m_0^2=(\beta-\kappa)(1-\beta\kappa)/(4\kappa\beta^2)>0$ for every level. These are values in rest-gap units. No absolute energy unit has been created.

With three levels the allowed interval is exactly $`z_2<x_2<z_2^2`$. Necessity follows from the increasing ratio and the displayed equation. For sufficiency choose a sufficiently small positive $\kappa$ and solve the one equation for $\beta$. There is a continuum of fits.

With four levels solve the two linear equations at indices 2 and 3. For a physical fit the determinant cannot vanish, since

$$
\frac{x_i(x_i-1)}{z_i(z_i-1)}
=\left(\frac{E_1+E_0}{m_1+m_0}\right)^2
\prod_{a=0,1}\frac{m_i+m_a}{E_i+E_a}
$$

strictly increases with $m_i$. Differentiating each factor gives a numerator proportional to $R+E_iE_a-m_i m_a>0$. Rest versus rest is singular, and nearly equal settings may be poorly conditioned. Given $z_4$, a fifth moving value must be the positive root of the same equation. Alternatively, four levels at two nonzero settings must yield the same $\beta$. Along one ray the recovered $R$ must scale as the square of the momentum multiplier. This last comparison can detect the radial distortion that the shape test missed.

## 6. Deliberately trying to fool the tests

Use the [11-level bench reduction](Bench.md) at shift $1/2$ with $m=6$. In increasing order select zero-based indices 0, 3, 7, 9, 10. Compare the square-root law and a deliberately distorted, still strictly increasing frequency rule with the same rest values and spin preparation,

```math
f_j=\sqrt{m_j^2+p^2}+0.002\,\frac{p^2}{36+p^2}(m_j-6)^3.
```

This is a spectral rival for the timing diagnostic. We do not assert that it comes from an affine model. Both infinite-time means are **0.032949278** to the displayed precision. At $p=6$ and time 21.5 the respective alarm probabilities are **0.021937778** and **0.034063907**. The [calculation](motion.py) checks that the required model lines actually appear with nonzero amplitudes and separated gaps at the designated settings. It does not fit frequencies from noisy traces.

| Test | Square root | Rival |
|---|---:|---:|
| Three levels at $p=12$ | 5.182843154 | 4.873801753 |
| Same ratio at $p=24$ | 5.445251906 | 4.765708937 |
| Fifth normalized gap predicted at $p=6$ | 6.8560714 | 6.7616729 |
| Fifth normalized gap computed | 6.8560714 | 6.7745251 |

The rival's three-level decrease survives an absolute allowance of 0.05 on **each** rounded ratio. Both four-level fits at $p=6$ satisfy the open parameter inequalities. The fifth value breaks the rival fit.

**An exact check on rounded reports.** Suppose the normalized rest value lies in $[l,h]$ and the moving one in $[u,v]$ with $l,u>1$. The scalar polynomials above increase on these intervals. For each pair the possible output intervals must overlap. This gives the half-planes

$$
l+\beta l(l-1)\le v+\kappa v(v-1),\qquad
u+\kappa u(u-1)\le h+\beta h(h-1).
$$

Intersect them with the closed triangle $0\le\kappa\le\beta\le1$. A nonempty bounded polygon, including a segment or point, has a vertex at a pair of boundary lines. The script enumerates all such intersections in rational arithmetic. Emptiness excludes a fit. A surviving boundary point alone cannot establish a strictly admissible fit. Boxes ignore correlations and can be conservative.

At $p=6$ the five-level rival is excluded at half-width 0.0001, but the closed region survives at 0.001. **Fewer levels at two settings can do better here.** Using only the first four selected levels and half-width 0.001, project each feasible polygon onto $\beta$.

| Momentum | Square root, necessary range | Rival, necessary range |
|---|---:|---:|
| 6 | 0.19237359–0.21977261 | 0.13722969–0.15793124 |
| 9 | 0.19679851–0.21471602 | 0.12378293–0.13641708 |

The rival intervals are disjoint even allowing each setting its own copy of the uncertain rest measurements. The separation check is exact on the rounded input boxes. Propagation, diagonalization and construction of those reports are numerical. These tests assess which measurements discriminate these examples. They provide no experimental preference for one law of nature.

## 7. The next physical test

Obtain three independently labelled, resolved levels with separately established common momentum, traceable changes along a ray and uncertainty estimates for the two ratios. Check the order first. For scale and geometry, add a fourth level and hold out new momenta or a fifth level. The ability to assign momenta internally, without supplying the metric or the very dispersion relation under test through calibration, is the most important remaining experimental dependency.
