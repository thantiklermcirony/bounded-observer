[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Lines/Window.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Is the apparent forgetting time really proportional to the size of a clock?

[Finite matter model and notation](README.md) · [Bounds](../../../../papers/records-2026-12-25/Inside-R124/Lines/window.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R124/Lines/window.txt)

In an evenly spaced example the first return is easy to predict. Relax that spacing and the answer changes qualitatively. A clock with a modest number of levels can hide a spin sign through an exponentially long window, provided its frequencies are set very precisely. That same device need not be able to tell its user which part of the window they are in.

Fix the writing and storage laws of the [finite register](README.md). For a horizon $T\ge4$ let $`N_*(T)`$ be the fewest distinct register levels in the stated band, with weights and locations chosen before the experiment, such that **every** $4\le A\le T$ has spin-only optimal success $\le0.51$. The observer may choose its axis knowing $A$.

```math
 \boxed{N_*(T)=\Theta(\log T)\quad (T\to\infty).}
```

The constants below are conservative. The statement fixes the error target and the band, and counts occupied levels. It does not price analog calibration, the time to prepare the state or the cost of external knowledge of $A$.

## 1. The real ramp almost supplies the missing first tick

Let $\Omega(x)=2P_0(\sqrt{r+b}-\sqrt{r-b})$ be the plateau frequency and $R(x)=\omega_4(x)-\Omega(x)$. Then
$$
 \omega_A(x)=(A-3)\Omega(x)+R(x),\qquad
 \sup_x|R(x)-R(0)|<0.001703 .
$$
This small bound is important. Recurrence on the plateau alone would ordinarily return us to the state at the end of the ramp, which already looks dephased. Here the integral of $h$ on the ramp is exactly one. In the derivative of $R$ the first-order term in $b$ cancels. Expand the two inverse roots in powers of $bh/r$. Only odd powers remain. Since $b/r<1/500$ and $\int h^n da\le1$ for $n\ge1$, the residual derivative is bounded by
$$
 2\delta\left[\frac5{16}\frac{1-\int_2^4 h^3 da}{500^3}+\frac{500^{-5}}{1-500^{-2}}\right] .
$$
The [exact calculation](../../../../papers/records-2026-12-25/Inside-R124/Lines/check.py) gives less than 0.001703. We use the slightly looser 0.001704 below to include the write-amplitude error.

## 2. Why a finite apparatus must give some contrast back

Remove the constant phase and put $F(t)=\sum_i p_i e^{it\Omega(x_i)}$. Then $\big|C(A)-|F(A-3)|\big|<0.001704$. Partition the torus of the $N-1$ relative phases into $Q^{N-1}$ boxes of side $2\pi/Q$. Two of the first $Q^{N-1}+1$ integer times fall in the same box. The positive difference $t\le Q^{N-1}$ aligns all phases to within $2\pi/Q$ of the first. Consequently
$$
 C(3+t)\ge\cos(2\pi/Q)-0.001704
$$
for $Q\ge 2$. In particular $Q=8$ proves the logarithmic lower bound. For $N=1$ the contrast is already high. This is an elementary simultaneous recurrence argument. See also [finite-system recurrence bounds](https://arxiv.org/abs/2604.14995). A return of this spin contrast makes no assertion of a simultaneous return of every degree of freedom.

**A stronger finite lower bound.** Take $M=1+\lfloor T-3\rfloor$ and the $M$ unit vectors with entries $`\sqrt{p_i}\,e^{in\Omega(x_i)}`$, $`0\le n<M`$. If the requested suppression holds, all distinct pair overlaps have modulus at most $\eta=0.021704$. The $`k`$th tensor powers live in the symmetric subspace of dimension $\binom{N+k-1}k$. Their Gram matrix has trace $M$ and squared Hilbert–Schmidt norm at most $M+M(M-1)\eta^{2k}$. Cauchy–Schwarz on its nonzero eigenvalues yields the Welch bound
$$
 \binom{N+k-1}k\ \ge\ \frac{M}{1+(M-1)\eta^{2k}} . \tag{1}
$$
This argument imposes no equal weighting or minimum level spacing.

## 3. How to hide it for a long finite interval

For the reverse bound independently draw $N$ levels from the normalized density $w(x)=\cos^2(\pi x/2)$ and put equal mass on the chosen levels. The result is a finite pure preparation with amplitudes $1/\sqrt N$. No further randomness in time is required.

The signed slope satisfies

```math
 1440(A-3)\le -\omega'_A(x)\le1450(A-3)
```

by the ramp and plateau bounds in the [uniform calculation](README.md), applied separately, and its magnitude decreases with $x$. The continuous contrast $\big|\int w y e^{i\omega_A}dx\big|$ is at most $5/[1440(A-3)]$. Indeed $w$ vanishes at the ends, has variation 2 and supremum one. The variation of $y$ is at most 2 by monotonicity of $D$ and its small band. Integration by parts moves one derivative to $`wy/\omega'_A`$. The product has variation at most $5/[1440(A-3)]$ including the reciprocal slope term.

Remove the central phase $\omega_A(0)$ before taking the empirical average and its expectation. Each summand then has absolute value at most one and is Lipschitz in $A$ with constant 1450 since $|\Omega(x)-\Omega(0)|\le1450$. Lay down
$$
 L=1+\left\lceil4\cdot1450(T-4)/\epsilon\right\rceil
$$
grid points including the endpoints, using one point if $T=4$. At each point the chance that either the real or imaginary part of the average differs from its mean by more than $\epsilon/(2\sqrt2)$ is at most $4e^{-N\epsilon^2/16}$ by Hoeffding's inequality for variables in $[-1,1]$. The grid union bound and the two Lipschitz estimates show that
$$
 N\ge \left\lceil16\epsilon^{-2}\log(8L)\right\rceil
$$
suffices with probability at least one half for a complex error at most $\epsilon$ **throughout** the interval. For $\epsilon=0.015$ this leaves room even for another 0.001 of contrast error. The proof gives existence and a sampling method. The specific long-horizon systems below have not been fabricated or searched exhaustively.

| Final scale | Necessary by (1), using $k=1$ to 6 | Sufficient by sampling |
|---|---:|---:|
| 25 | 23 | 1,279,238 |
| 10,000 | 1,752 | 1,717,668 |
| $10^{12}$ | 3,845 | 3,027,612 |
| $10^{60}$ | 6,353 | 10,887,102 |

There is a large gap in the constants. For 25 the evenly spaced design already improves the sufficient bound to 10,144. The logarithmic theorem concerns the best achievable order as the horizon increases.

## 4. A price hidden in the energy specification

Keep the weights fixed, but allow every line to move independently by up to $\xi$ in the dimensionless variable $x$, staying inside the band. To preserve the sampled guarantee it suffices that
$$
 \xi\le0.001/[1450(T-3)] .
$$
The slope bound controls each phase displacement, and either write amplitude differs from unity by at most $7.2\times10^{-13}$. Coincident rounded levels can be combined. Conversely, if $0<\xi\le1$ and $1440(T-3)\xi\ge2\pi$, every permitted interval has phase range at least one turn at $T$, even at a band edge. Every line can be moved to the **same phase** modulo a turn. One can approximate that alignment with distinct lines. Robust suppression then fails. Thus the scale of permissible worst-case independent detuning is inverse in the horizon. A common calibration shift or random drifting frequency is a different error model.

At $T=10^{12}$ a rounding radius of $6.89\times10^{-19}$ suffices in the sampled construction and $4.37\times10^{-15}$ already permits forced alignment. The register size alone hides an analog precision requirement. Describing each location to this accuracy on an ordinary uniform grid uses order $\log T$ bits. This is no lower bound on the description length of a law generating the levels.

## 5. A record of silence is not a calendar

If $M$ equally likely time labels must be identified on one preparation of an $N$-dimensional clock, the best success is at most $\min(1,N/M)$. For any states $\rho_j$ and effects $E_j$ summing to the identity, $`\sum\mathrm{tr}(\rho_j E_j)\le\sum\mathrm{tr}\, E_j=N`$. Estimating the time to one of $M$ disjoint tolerances gives the same bound. Fixed reliability over a growing number of ticks costs linearly many dimensions even when merely suppressing the spin could cost logarithmically many.

For an explicit benchmark use an evenly spaced spectrum and its $N$ mutually Fourier-related time labels with level probabilities $p_i$. The orbit has phases $e^{2\pi i j k/N}$ on level $k$ in state $j$. The best success is $(\sum_i\sqrt{p_i})^2/N$. Averaging the reader over cyclic shifts preserves success. Its seed has diagonal $1/N$, hence off-diagonal magnitudes at most $1/N$ by positivity. A rank-one phase-matched seed attains this. With one time label success is one. For the midpoint cosine weights with $N\ge2$ the sum of amplitudes gives $2/[N^2\sin^2(\pi/(2N))]$ as the probability, approaching $8/\pi^2$. Uniform amplitudes would give unit success. This benchmark concerns the phase orbit. A nonlinear constraint need not advance this orbit at a uniform rate in cosmic scale.

One should therefore ask what the clock must do. Suppressing a single phase, telling time, revealing an old sign and making an independent new copy demand different resources. [The cost of reading a phase](../Move/README.md) quantifies one of these differences without relying on large waiting times.
