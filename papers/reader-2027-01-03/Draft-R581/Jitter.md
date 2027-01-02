# How accurately must the observer set the angle?

**R581 · Daniel John Murray · Research draft**  
[R577 walk](../Draft-R577/Range.md) · [R578 decision rule](../Draft-R578/Angles.md) · [Calculation](jitter.py) · [Recorded results](jitter.txt)

Agent 3 proposed aiming half the trials at four special angles of the R577 quantum walk. The proposal keeps a large signal at every depth of that particular family. Here we find exactly when an apparently reasonable alternative loses the signal.

**At depth six**, uniform random settings with the angles discarded give a hit stream whose entire distribution is allowed by the reference error model. Additional trials cannot resolve that ambiguity. The same apparatus at $67.5^\circ$ has hit probability $0.72855339$ for every depth. The angular tolerance shrinks as $1/\sqrt n$. The best point for known depth drifts away from $67.5^\circ$ on a different scale, $n^{-2/3}$.

These statements refer to the specified ideal two-step interference experiment and a hypothetical reference error ceiling. They are predictions for a controlled phase scan. No experimental counts or measured noise levels enter the calculation.

## 1. The whole calculation in one real number

Take $X,Y,Z$ to be Pauli matrices, $n\ge1$, $\theta=\pi/2^{n-1}$ and

$$
 A=e^{4iyX},\qquad D_1=Ae^{-4iy(\cos\theta X+\sin\theta Y)},\qquad
 D_{j+1}=AD_j A^\dagger D_j^\dagger.
$$

The same angle $y$ is used throughout one trial. The R578 return onto the initial site and internal launch has probability

```math
 p_n(y)=\frac{\sin^4 y}{4}\left|1-\tfrac12\mathrm{tr}\,D_n\right|^2.
```

Write $D_j=aI+i(v_xX+v_yY+v_zZ)$ with real coefficients and $a^2+|v|^2=1$. Put $q=\sin^2(4y)$ and $t_j=v_y^2+v_z^2$. Then

```math
 t_1=q\sin^2\theta,\qquad
 t_{j+1}=4q\,t_j(1-t_j),\qquad
 p_n(y)=\sin^4 y\,g_n(q),
```

$$
 g_1(q)=q^2,\qquad g_n(q)=q^2t_{n-1}^2\quad(n\ge2).
 \tag{1}
$$

Left multiplication by $A$ preserves transverse weight, giving $t_1$. Conjugation by $A$ rotates $w=(v_y,v_z)$ through an angle of magnitude $8y$. For this rotation $R$, $|Rw-w|^2=4qt_j$. Multiplication by $D_j^\dagger$ gives scalar part $1-2qt_j$. Its transverse vector is $a(Rw-w)$ plus a right-angle rotation of $Rw-w$ scaled by $\pm v_x$. Squaring gives the recurrence since $a^2+v_x^2=1-t_j$. For $n=1$ the scalar part is $1-2q$ directly.

**Two monotonicities.** For $n\ge2$ set $b_j=2^{j-1}\theta$. Through $j=n-1$,

$$
 0\le t_j\le\sin^2 b_j .
$$

At $q=1$ this is the doubling formula. Every input to the recurrence before the final output is at most $1/2$. Hence the recurrence up to that output is increasing in the input and in $q$. This proves the bound and strict increase of $g_n$ on $[0,1]$.

At a fixed $`0<q<1`$, $g_n$ strictly **decreases** with depth. For the comparison of $n+1$ with $n\ge2$, put $s=\sin^2(\theta/2)\le1/2$. Its second iterate satisfies

$$
 t_2^{(n+1)}=4q^2s(1-qs)<4qs(1-s)=t_1^{(n)}
$$

because $q(1-qs)$ increases up to $q=1$. Apply the common remaining increasing steps. The first two depths give $q^2$ and $q^4$. At $q=1$ all $g_n$ equal one.

## 2. The exact loss on discarding the settings

Let $\mu_n$ be the uniform circular mean of $p_n$. Shifting $y$ by multiples of $\pi/4$ keeps $g_n$ unchanged and averages $\sin^4 y$ to $3/8$. Consequently

$$
 \mu_n=\frac38\mathbb E[g_n(q)],\qquad
 \mathbb E[q^k]=4^{-k}\binom{2k}{k}.
 \tag{2}
$$

The second identity follows by taking the constant Fourier coefficient of $\sin^{2k}(4y)$. The means decrease strictly. Rational enclosures from (2) give

$$
 0.0861101235\le\mu_5\le0.0861101236,\qquad
 0.0811620158\le\mu_6\le0.0811620159 .
$$

For reproducibility the [calculation](jitter.py) bisects $s_0=\sin^2\theta$ for 48 steps on the increasing inverse branch of $f(t)=4t(1-t)$. Its $`(n-3)`$rd iterate equals $1/2$. A candidate reaching $1/2$ early lies above $s_0$. Substitute the interval midpoint in (1), expand as a polynomial in $q$ with rational coefficients and apply (2) exactly. An error $\eta$ in $s_0$ changes the mean by at most $(3/4)4^{n-2}\eta$, since each update is 4-Lipschitz on $[0,1]$ and squaring is 2-Lipschitz there.

Suppose the null allows every process with conditional hit probability at most $p_0=0.084$ given the past. Take fresh uniform settings and independent, identical preparations of this alternative. With the settings discarded the observations are independent Bernoulli trials of mean $\mu_n$. **For every $n\ge6$ this law itself belongs to the null.** Every test of size $\alpha$ using only this hit stream has power at most $\alpha$ at that alternative, including sequential tests. For $n\le5$ the mean exceeds the cap. Then an empirical mean threshold strictly between the two has vanishing false alarm and miss probabilities with sufficiently many trials, by binary domination under the null and the law of large numbers under the alternative.

This is a loss due to the recorded observable. Retaining the angles and analyzing the hits conditional on them changes the experiment. A claim of low false alarm at a specified angle requires a null bound applicable there. A cap averaged over the circle cannot supply it.

| Depth | Uniform mean | Agent 3 half-target mean | Exact target | Mean trials to first uniform hit |
|---:|---:|---:|---:|---:|
| 1 | 0.140625 | 0.434589 | 0.728553 | 7.11 |
| 5 | 0.086110 | 0.407332 | 0.728553 | 11.61 |
| 6 | 0.081162 | 0.404858 | 0.728553 | 12.32 |
| 16 | 0.054696 | 0.391625 | 0.728553 | 18.28 |
| 64 | 0.028478 | 0.378516 | 0.728553 | 35.12 |
| 256 | 0.014380 | 0.371467 | 0.728553 | 69.54 |
| 4096 | 0.003606 | 0.366080 | 0.728553 | 277.31 |

The target is $`y_*=3\pi/8`$ or one of the three equivalent bright angles in R578, with $`p_*=\sin^4 y_*=(3+2\sqrt2)/8`$. The mixed mean is $`(p_*+\mu_n)/2`$. A first hit is a waiting-time statistic. It provides no specified false alarm control by itself.

## 3. A limiting shape and the integrated signal

At any center $y_c=(2\ell+1)\pi/8$ let $y=y_c+x/(4\sqrt n)$. For bounded $x$, uniformly on compact intervals,

$$
 t_{n-1}\longrightarrow\sin^2\left(\frac{\pi}{2}e^{-x^2/2}\right),
 \qquad
 g_n(q)\longrightarrow F(x)=\sin^4\left(\frac{\pi}{2}e^{-x^2/2}\right).
 \tag{3}
$$

In particular the peak shape is quartically flat at its center, $F(x)=1-\pi^2 x^4/8+O(x^6)$.

**Error estimate.** Put $r=\sqrt q$ and $u_j=\sin^2(b_jr^j)$. Then

$$
 0\le u_{n-1}-t_{n-1}
 \le\frac{\pi^4}{36}(1-r^2)r^{2n-2}.
 \tag{4}
$$

Indeed, the defect of $u_j$ under (1), including initialization, is $\sin^2(rv)-r^2\sin^2 v$ with $v=b_jr^{j-1}$. For $0\le v\le\pi/2$ it lies between zero and $r^2(1-r^2)v^4/3$. To see this, use $`\mathrm{sinc}\, v=\int_0^1\cos(tv)\,dt`$. The difference $`\mathrm{sinc}(rv)-\mathrm{sinc}\,v`$ is nonnegative and at most $(1-r^2)v^2/6$ by integration of $\sin t\le t$ for $t\ge0$. The sum of the two sinc factors is at most two. Propagate the positive defects by monotonicity and the Lipschitz factor $4r^2$. Writing $m=n-1$, their sum is bounded by

$$
 \frac{(1-r^2)r^{2m}}3\sum_{j=1}^{m}4^{m-j}b_j^4
 \le\frac{(1-r^2)r^{2m}}3\left(\frac\pi2\right)^4\frac43.
$$

This proves (4). Here $r=|\cos(x/\sqrt n)|$, so $r^{n-1}=e^{-x^2/2}+O(1/n)$ on each compact interval. Equations (3) follow with errors $O(1/n)$ for the displayed functions.

**Integral.** Throughout one cell $|x|\le\pi\sqrt n/2$, $t_{n-1}\le(\pi^2/4)q^{n-1}$ by dropping the factors $1-t_j$. Hence

$$
 g_n(q)\le \frac{\pi^4}{16}q^{2n}\le\frac{\pi^4}{16}e^{-2x^2}.
$$

The last inequality follows by integrating $\tan u\ge u$ on the positive half-cell. Extend the scaled function by zero outside this interval. Applying dominated convergence to (2) gives

```math
 \boxed{\displaystyle
 \lim_{n\to\infty}\sqrt n\,\mu_n=
 \frac{3}{8\pi}\int_{-\infty}^{\infty} F(x)\,dx
 \simeq 0.2308348177.}
```

As a result, uniform independent trials take about $4.332\sqrt n$ draws to reach the first hit at large depth. The mixed strategy approaches $`2/p_*`$ and the targeted strategy stays at $`1/p_*`$. These are trial counts. Each deeper member can require many more underlying operations.

## 4. What tolerance keeps the ten-trial decision?

Take the R578 threshold of four or more returns in ten trials. Under the conditional null cap $0.084$ the worst false alarm probability is $0.006910415\ldots$. For power at least 99%, a sufficient conditional alternative lower bound $p_{\rm req}=0.7028835277\ldots$ is obtained by solving

$$
 \sum_{k=4}^{10}\binom{10}{k}p_{\rm req}^k(1-p_{\rm req})^{10-k}=0.99.
$$

At a constant hit probability this threshold is exact. With conditional bounds one can couple the sequence to independent endpoint trials. Suppose the actual setting differs from $`y_*`$ by at most $d\le\pi/8$ on each trial, with the same deviation throughout that trial and the ideal conditional response (1). The smallest hit probability is $`p_n(y_*-d)`$ because the envelope is even about $`y_*`$, decreases with absolute deviation, and $\sin^4 y$ increases throughout the cell. The largest symmetric tolerance $d_n$ thus solves

```math
 p_n(y_*-d_n)=p_{\rm req}.
```

The endpoint itself realizes the worst case. By strict decrease and (3),

```math
 4\sqrt n\,d_n\longrightarrow
 \sqrt{-2\log\left(\frac2\pi\arcsin\left((p_{\rm req}/p_*)^{1/4}\right)\right)}
 =0.421835731\ldots .
```

In degrees the limiting half-width is approximately $6.04235^\circ/\sqrt n$. Convergence is slow. Use finite-depth values for instrument design.

| Depth | Symmetric half-width | Timing half-width if one cycle takes 1 µs | Best point in this cell, numerical |
|---:|---:|---:|---:|
| 1 | 0.92834° | 2.579 ns | 68.87902° |
| 3 | 0.79631° | 2.212 ns | 68.21331° |
| 16 | 0.76347° | 2.121 ns | 68.09310° |
| 64 | 0.58031° | 1.612 ns | 67.82785° |
| 256 | 0.34022° | 0.945 ns | 67.64576° |
| 1024 | 0.18039° | 0.501 ns | 67.56028° |
| 4096 | 0.09242° | 0.257 ns | 67.52430° |

Values are rounded. For a phase ramp $y=2\pi f t$ divide $d_n$ in radians by $2\pi f$. The 1 MHz ramp is illustrative. These tolerances concern a common angular offset within each trial. Fluctuations between the individual factors of $D_n$, readout errors or imperfect state preparation can change the result.

More generally, a random offset $\Delta_n$ with $`4\sqrt n\,\Delta_n`$ converging in distribution to $X$ gives mean hit probability tending to $`p_*\,\mathbb E F(X)`$ by compact convergence, tightness and boundedness. For a fixed continuous jitter distribution with no atoms at any of the eight centers the mean tends to zero by pointwise convergence away from the centers. Angular resolution is a real resource even with exact knowledge of the family.

## 5. Why the best point drifts

The derivative at $`y_*`$ is positive for every finite $n$. The envelope has zero slope there and the return prefactor is increasing. For any maximizer $`y_*+\delta_n`$ in this cell,

```math
 \delta_n=u_* n^{-2/3}+o(n^{-2/3}),\qquad
 u_*=\left(\frac{\cot y_*}{32\pi^2}\right)^{1/3}=0.109460694\ldots
```

in radians, and the gain relative to $`p_*`$ is

```math
 \frac{p_n(y_*+\delta_n)}{p_*}-1=
 3u_*\cot y_*\,n^{-2/3}+o(n^{-2/3}).
```

**Proof.** The preferred side is positive by reflection. The Gaussian envelope bound forces $\delta_n\to0$. By (4), $g_n\le\sin^4((\pi/2)r^{n-1})$. Consequently

$$
 1-g_n\ge(1-r^{n-1})^2\ge(1-e^{-8(n-1)\delta_n^2})^2.
$$

The first inequality uses $\sin(\pi z/2)\ge z$ on $[0,1]$. Beating the central value requires $1-g_n=O(\delta_n)$ by smoothness of the prefactor. Thus $n\delta_n^2\to0$ and $n^2\delta_n^4=O(\delta_n)$, giving $\delta_n=O(n^{-2/3})$.

Now set $\delta=u n^{-2/3}$ for bounded $u$. We have $1-r^{n-1}=8u^2 n^{-1/3}+O(n^{-2/3})$. The error in (4) and $1-q^2$ are both $O(n^{-4/3})$. Taylor expansion gives, uniformly for bounded $u$,

```math
 \frac{p_n(y_*+\delta)}{p_*}
 =1+n^{-2/3}\left(4u\cot y_*-32\pi^2u^4\right)+o(n^{-2/3}).
```

The quartic has a unique maximum at $`u_*`$. Compactness of the rescaled maximizers gives both assertions. The drift is smaller than the width. For an unknown and potentially very large depth, any fixed nonzero offset in this cell eventually loses the signal, while the center retains its exact value.

## 6. Reproduce and try to break it

Use `python -B jitter.py` with Python 3 and NumPy. The script checks (1) against 12,288 matrix evaluations, verifies the two rational enclosures, and compares two resolutions of numerical quadrature. It scales $t_j$ by $b_j^2$ to avoid losing the tiny launch angle at large depth. In these variables initialization is $q\mathrm{sinc}^2\theta$ and the update is $s_{j+1}=q s_j(1-b_j^2s_j)$. The integral constant, finite tolerances and optimized angles are numerical values. Proofs here are on paper. The [transcript](jitter.txt) contains the full table.

A direct experimental challenge is to randomize the depth and scan offsets proportional to $1/\sqrt n$ while preserving the angle records. Divide out the known launch prefactor and compare the measured curves with (1) and (3). A persistent discrepancy beyond independently measured calibration and readout uncertainty would challenge this apparatus model. The different completion $D(y)=e^{16iyX}$ in [R578](../Draft-R578/Angles.md) is invisible at all four targeted settings. The result addresses the designated family alone.

