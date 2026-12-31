# Six directions test a common wave cone. A seventh tests the lattice.

**Daniel John Murray · The Bounded Observer · R464 · Mathematical draft for review**

[Numerical checks](finite.py) · [Transcript](finite.txt) · [Earlier wave network](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R404/Transport.md) · [Four-sign criterion](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-26/Inside-R225/Signs.md)

Two waves can agree on the geometry of long journeys and still disagree sharply on short journeys. In the family below an observer can test the distinction in one finite room, without recording the elapsed time on each launch. **The conclusion about long journeys depends on a rule for extending the room.** We give two extensions that are indistinguishable inside it if that rule is dropped.

## 1. What is given

Use three independent periodic labels with periods divisible by four. The allowed positive steps are the seven vectors $`s\in S=\{0,1\}^3\setminus\{0\}`$. At each vertex and on each positive edge let there be $d$ components. Fix real $d\times d$ matrices $B_s$ independent of position and room size. In tick units take

```math
 (Cf)_{x,s}=B_s(f_x-f_{x+s}),\qquad
 D=\begin{pmatrix}0&C^*\\ C&0\end{pmatrix},\qquad U=e^{-iD}.
```

Only the vertex-to-vertex response is tested. At an allowed momentum $k$ it is $\cos(j\sqrt{M(k)})$ after $j$ ticks, by the power series, where

```math
 A_s=B_s^*B_s,\qquad M(k)=2\sum_s(1-\cos(k\cdot s))A_s,\qquad
 Q(p)=\sum_s(p\cdot s)^2A_s .
```

The dot denotes the pairing of a phase label with a translation. Assume $Q(p)>0$ for every nonzero real $p$ and that the frequencies at the tested momenta lie in $[0,\Omega]$ for known $\Omega<\pi$. Internal matrices need not commute or have common eigenvectors. For the scalar example in R404 take $A_s=n_s/72$.

**Exchange implementation.** Every row sum of $D$ vanishes. This follows from constant vertex inputs and cancellation of the incoming and outgoing terms for constant edge inputs. On the natural permutation representation of the individual amplitude labels, write $S_{ij}$ for a swap. Then

```math
 \sum_{i<j}D_{ij}(S_{ij}-I)=D .
```

This uses signed couplings. The tested nonzero vertex momenta lie in the zero-sum subspace. A stationary reference in the same subspace is a normalized edge vector constant over positions with opposite values on two edge types. It is in $`\ker C^*`$. An unknown common shift of all pair coefficients in [R462](../Draft-R462/First.md) adds a scalar on this subspace, leaving the relative phase unchanged.

For each launch choose one internal basis label uniformly and prepare an equal superposition of that vertex plane wave and the reference. Read the symmetric and antisymmetric recombinations as $+1,-1$, and all other outcomes as zero. Subtracting the two output probabilities gives the real return amplitude. Averaging the label gives $`d^{-1}\mathrm{tr}\,\cos(j\sqrt{M(k)})`$. The reference is part of the wave system. Preparation and recombination of delocalized modes, uniform component coverage, the tick and independent fresh trials are additional resources. The local detector of [R404 Site](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R404/Site.md) alone has no such guarantee.

## 2. How to decide if a mode has split

At each momentum we need a test whose population value vanishes precisely when $M(k)$ is scalar. Here is one version using [R462's positive geometric count](../Draft-R462/Ticks.md). Use fresh launches with either one wait $K$ or a sum $K+K'$ of two independent waits. There is no intermediate measurement. Write $X,Y$ for the respective mean scores, with $\Pr(K=j)=(1-r)r^{j-1}$ for $j\ge1$ and $`0<r<1`$.

Choose an eigenfrequency $\omega$ uniformly with multiplicity and put $h=(1-r)e^{i\omega}/(1-re^{i\omega})$. Then $`X=\mathbb E\mathrm{Re}\,h`$ and $Y=\mathbb E\mathrm{Re}(h^2)$. Since $`|h|^2=(1-r+2r\mathrm{Re}\,h)/(1+r)`$,

```math
 V=\frac12\left(Y+\frac{1-r+2rX}{1+r}\right)-X^2
   =\mathrm{Var}(\mathrm{Re}\,h).
```

In particular $V\ge0$. The function

```math
 f(u)=\mathrm{Re}\,h(\sqrt u)=
 \frac{(1-r)(\cos\sqrt u-r)}{1-2r\cos\sqrt u+r^2}
```

is strictly decreasing on $[0,\Omega^2]$. Thus $V=0$ exactly when all eigenvalues of $M(k)$ coincide. In this case their value is $f^{-1}(X)$. A single missing component or a phase outside the specified band can invalidate the inference.

**Finite accuracy.** For a Hermitian $H$ put $`H^\circ=H-(\mathrm{tr}\,H/d)I`$ and $`\|H\|_{\rm av}^2=\mathrm{tr}(H^*H)/d`$. Differentiation gives $|f'|\ge\kappa=(1-r)^2\mathrm{sinc}(\Omega)/(2(1+r)^3)$, with $\mathrm{sinc}(t)=\sin(t)/t$ extended at zero. Pairwise eigenvalue differences therefore give

```math
 \|M(k)^\circ\|_{\rm av}\le \sqrt V/\kappa .
```

If both measured means stay in $[-1,1]$ with absolute errors bounded by $\delta_X,\delta_Y$, the score error is at most $(2+r/(1+r))\delta_X+\delta_Y/2$. The [closed clock of R463](../Draft-R463/First.md) can cap each count at $L$, giving clock errors at most $2r^L,4r^L$ respectively by coupling. Two independent $L$-level clocks and the means to switch between stages suffice for this capped version. Sampling and preparation errors are additional. A capped score can be slightly negative even for an exact common mode. The geometric identity concerns the ideal law. The direction theorem below also works with any exact test of scalarity. [The binary detector](Return.md) gives one at finite cap without a stationary reference.

## 3. Which directions suffice?

Use the six momenta $k=\pi q/2$ for
$$
 q=e_1,e_2,e_3,e_1-e_2,e_1-e_3,e_2-e_3 .
$$

**Theorem.** Zero splitting at those six settings is equivalent to
$$
 Q(p)=(p^\mathsf{T}Gp)I_d\quad\text{for all }p\in\mathbb R^3
$$
for a single positive definite symmetric $G$. Adding the setting $q=(1,1,1)$ makes zero splitting equivalent to every $A_s$ being scalar. For $d\ge2$, six and seven are the respective minimum numbers of individual momentum settings, even for access to the complete vertex matrix at each setting.

**Proof.** At each of the first six, $`q\cdot s\in\{-1,0,1\}`$, so $M(\pi q/2)=2Q(q)$ exactly. The diagonal coefficients of $Q$ are $Q(e_i)$ and the coefficient of $p_i p_j$ for $`i<j`$ is $Q(e_i)+Q(e_j)-Q(e_i-e_j)$. This proves the first equivalence and recovers $G$ from the scalar readings. If instead the six variances are at most $v$, this same expansion and $`\sum_{i<j}|p_i p_j|\le\sum_i p_i^2`$ give

```math
 \|Q(p)^\circ\|_{\rm av}\le (2\sqrt v/\kappa)\sum_i p_i^2 .
```

This is a mean-square statement. The operator norm can cost a further factor $\sqrt d$.

For a scalar coefficient list $(a_s)$, the map to $\sum_s a_s ss^\mathsf{T}$ has rank six. The three singletons and three pairs already span the symmetric matrices. Its kernel is generated by $\eta_s=(-1)^{|s|+1}$, where $|s|$ counts ones. Each diagonal and each off-diagonal sum cancels. Consequently the first six tests leave precisely $A_s^\circ=\eta_s H$ for one traceless symmetric $H$. At the seventh setting the multipliers of the singletons, pairs and triple are $2,4,2$. The resulting traceless signal is $(3\cdot2-3\cdot4+2)H=-4H$. This proves the second equivalence.

Each single momentum gives at most one real linear constraint on scalar lists. With fewer than six settings the kernel has dimension at least two, so some invisible list changes the acoustic tensor. With fewer than seven some nonzero list is invisible. In either case add that list times a small nonzero traceless symmetric matrix to strictly positive scalar $A_s$ with strict bandwidth slack. All measured $M(k)$ stay unchanged. Small perturbations preserve positivity and the bandwidth. This argument also applies along the answers of a deterministic adaptive procedure on the scalar model. It does not count experiments accessing many momenta at once or the full edge sector.

## 4. Why this tests the four signs in the scaling limit

Take a **family** of cubic rooms with the same seven matrices, side $N$ divisible by four, scaling parameter $a\downarrow0$ and $aN\to\infty$. Give each label spacing $a$ in the rescaled coordinates and each tick duration $a$. These are definitions of the limit. At physical momentum $p$ put $k=ap$ and $j=\lfloor|\tau|/a\rfloor$. The even time extension uses only positive tick observations. The limiting normalized vertex trace is

```math
 g(\tau,p)=d^{-1}\mathrm{tr}\,\cos(\tau\sqrt{Q(p)}).
```

Indeed $`\|a^{-2}M(ap)-Q(p)\|\le a^2\sum_s\|A_s\|(p\cdot s)^4/12`$ in operator norm by Taylor's bound. Ordered eigenvalues move by at most this amount by the variational principle. The function $\cos(\tau\sqrt u)$ has absolute derivative at most $\tau^2/2$ for $u\ge0$. Rounding the time costs at most $`a\sqrt{\|Q(p)\|}`$ after the matrix comparison. Thus convergence is uniform on every compact time and momentum set.

More precisely, let $p$ run over $2\pi\mathbb Z^3/(aN)$ inside $[-\pi/a,\pi/a)^3$. Form the interpolated spatial kernel

```math
 F_{a,N}(\tau,x)=\frac{1}{(aN)^3}\sum_p e^{ip\cdot x}
 d^{-1}\mathrm{tr}\,\cos(j\sqrt{M(ap)}).
```

It converges as a tempered distribution to $F$, the inverse spatial Fourier transform of $g$ with measure $d^3p/(2\pi)^3$. Pair against a Schwartz test, Fourier transformed in space. On compact sets the sums converge by the uniform estimate and vanishing mesh. Outside a large box the multipliers have modulus at most one and the test has bounds $C_b(1+|\tau|+|p|)^{-b}$ for every $b$. Comparing grid cells of side at most one with their integrals makes the tails uniformly small for $b>4$. This proves the assertion without claiming pointwise convergence of a sharp front.

**Equivalence.** For this limiting $F$, the four-sign condition of R225 holds exactly when the first six tests pass. With $`X_F=\mathrm{supp}\,F`$ and $`Y_F=\mathrm{supp}\,\widehat F`$, the condition is
$$
 u(x)u(z)v(x)v(z)\ge0\qquad (x,z\in X_F,\ u,v\in Y_F).
$$
Here the phase pairing is $(\omega,p)(\tau,y)=\omega\tau+p\cdot y$.

To see why the support argument works, at fixed time the spatial kernel has compact support. The matrix wave equation is $\partial_\tau^2 w=\sum_s A_s(s\cdot\nabla)^2w$. For smooth compact initial data its energy density and flux are

```math
 e=\tfrac12(\|\dot w\|^2+\sum_s\|B_s\partial_s w\|^2),\qquad
 J=\sum_s s\,\mathrm{Re}\,\langle\dot w,A_s\partial_s w\rangle ,
 \qquad \partial_\tau e=\nabla\cdot J,
```

where $\partial_s=s\cdot\nabla$. Cauchy–Schwarz gives $`|n\cdot J|\le\sqrt{\|Q(n)\|}e`$ for each unit normal $n$. Integrating on a half-space moving outward at this speed shows its exterior energy cannot increase. There the initial field is zero and the time derivative stays zero. Applying this to smooth approximate point displacements with zero initial velocity and taking the distributional limit gives the support bound

```math
 |n\cdot y|\le|\tau|\sqrt{\|Q(n)\|}.
```

The auxiliary normalization of $n$ cancels by homogeneity. The cosine solution is continuous in time against spatial tests by dominated convergence.

If $Q(p)=(p^\mathsf{T}Gp)I$, the bound for all $n$ gives $y^\mathsf{T}G^{-1}y\le\tau^2$. Fourier support has $\omega^2=p^\mathsf{T}Gp$. Each pairing has the sign of $\omega\tau$ or is zero, so every rectangle passes.

Otherwise choose $n$ with two different speeds $`0<c_-<c_+`$ among the square roots of the eigenvalues of $Q(n)$. The space-time Fourier measure is a positive sum over both signs of each speed at each momentum, by transforming the cosines. Eigenvalue continuity places $u=(c_-,n)$ and $v=(c_+,-n)$ in its support. At time one project the compact spatial kernel onto $n\cdot y$. The Fourier transform of this projection is $g(1,\xi n)=d^{-1}\sum_j\cos(\xi c_j)$, so the projection has atoms at $\pm c_j$ with positive weights. Its support requires actual spatial support points with projections $-c_+$ and $c_-$. Continuity against spatial tests puts these points at time one in $X_F$. Their rectangle product is
$$
 (c_- -c_+)(2c_-)(2c_+)(c_+-c_-)<0.
$$
This proves necessity directly, including when different directions have different eigenvectors. The sign condition concerns the limit of the trace responses. An individual finite lattice has periodic phases and need not obey it.

## 5. Controls and boundaries

The [calculation](finite.txt) uses two internal components. With $A_s=(n_s/72)I$ the recovered $G$ is $(5/36)(I+\mathbf1\mathbf1^\mathsf{T})$. Adding $\eta_s\mathrm{diag}(1,-1)/24$ preserves all six readings but gives variance $0.001218095$ at the seventh. Perturbing just the first coordinate edge by a symmetric off-diagonal entry $1/24$ gives speeds $0.48591$ and $0.56519$ in that direction and a negative rectangle. The calculation also checks a 1,024-dimensional exchange implementation, the finite clock bias and convergence of one scaled Fourier mode. All examples are synthetic.

**Why the range assumption matters.** In a room of side $N_0$, start with two identical scalar copies. Change only the first-axis difference of the second copy to a displacement $(1+N_0)e_1$ on the covering lattice. It is the identical matrix in the given room. On larger rooms that fixed new step changes the corresponding contribution to the acoustic quadratic by a factor $(1+N_0)^2$. Even full access to the original finite matrix cannot settle this continuation. This is the obstruction in [R337, Continuation](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-29/Inside-R337/Continuation.md). A fixed finite list of sides is defeated by using their common multiple.

The tests establish a common long-wave law for the covered components under the stated continuation. They leave the number of translation directions, the incidence dynamics, bandwidth, preparation, extension rule and the participation of every other form of matter as physical questions.
