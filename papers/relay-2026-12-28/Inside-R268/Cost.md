# How long should one watch a single moving clock?

[Guide](README.md) · [Walk and local counts](counts.py) · [Calculation](cost.py) · [Output](cost.txt)

Launch at the origin, let the wave move freely, then read one bit. Is the position on the wrong sublattice for a walk that always takes a step? This test needs neither a clock label nor a second wave. It distinguishes two settings with identical single-tick position probabilities.

## 1 · Trial cost

Fix known $`0<c<1`$, $s=\sqrt{1-c^2}$ and $\alpha>0$. Let $L$ grow, $p=\alpha/L^2$, $q=\sqrt{1-p}$, and use the [canonical walk](counts.py) with angle $\chi=0$ (bright) or $\chi=\pi/2$ (dark). Start every trial with the uniform mixture of the two directions at one site. After $t$ uninterrupted ticks record the event $x+t$ odd, of probability $P_\chi(t)$. The time $t\le T$ can depend on earlier trials. Use independent launches with classical data between trials.

**Trial theorem.** For $2\le T\le L$, the fewest trials allowing both error probabilities to be at most $\delta$, $0<\delta\le1/3$, is

```math
n_*=\Theta_{c,\alpha}\!\left(\frac{L^2}{T^2}\log\frac1\delta\right).
```

The constants are uniform in the time budget for sufficiently large $L$. For fixed $\delta$ and $T\to\infty$ with $T/L\to0$, allowing randomized decisions gives the sharp equivalent

```math
n_*\sim \frac{\log((1-\delta)/\delta)}{s\,T^2p}.
```

Thus lengthening short coherent flights by a factor of ten can save a factor of one hundred in launches. At times comparable with $L$, using every available tick can hurt the signal. The theorem counts trials, not the time or effort of preparing and reading them.

## 2 · Exact parity identity

Use Fourier convention $e^{ikx}$ and write $\langle f\rangle$ for the integral over the circle with measure $dk/(2\pi)$. Put

```math
C=\begin{pmatrix}c&s\\s&-c\end{pmatrix},\quad
D(k)=\mathrm{diag}(e^{ik},e^{-ik}),\quad
H_\chi=\begin{pmatrix}0&e^{i\chi}\\e^{-i\chi}&0\end{pmatrix}.
```

Define $`U_\pm=(qD(k)\pm i\sqrt p\,H_\chi)C`$. Only $U_+$ is run. The second matrix is $-U_+(k+\pi)$, so projection onto wrong parity gives

```math
P_\chi(t)=\frac18\left\langle\|U_+^t-U_-^t\|_{\rm HS}^2\right\rangle .
```

The factor is $1/4$ from the projection and $1/2$ from the mixture. In fact any initial direction state at that site gives the same answer. Both matrices are unitary of determinant $-1$ by multiplication. Thus $V=(U_+^t)^\dagger U_-^t$ is unitary of determinant one in two dimensions, so $V+V^\dagger$ is scalar by its conjugate eigenvalue pair. This makes the squared difference operator scalar at every $k$. Telescoping the difference of powers also gives $P_\chi(t)\le t^2p$ since $`\|U_+-U_-\|=2\sqrt p`$.

The eigenvalues of each $U_\pm$ are $e^{i\omega_\pm},-e^{-i\omega_\pm}$, where

$$
\sin\omega_\pm=qc\sin k\pm s\sqrt p\cos\chi,\qquad \cos\omega_\pm>0.
$$

For sufficiently large $L$ the cosines are uniformly bounded away from zero. Write $d=(\omega_+-\omega_-)/2$, $w=(\omega_++\omega_-)/2$ and let $a$ be the squared overlap of the positive-real-part eigenvector of $U_+$ with the negative-real-part eigenvector of $U_-$. In two dimensions both cross-band overlaps equal $a$ and both matched overlaps equal $1-a$. Expanding the trace in the two eigenbases gives

$$
P_\chi(t)=\left\langle
(1-a)\sin^2(td)+a\sin^2(t(w-\pi/2))
\right\rangle .
$$

At $t=1$ the integrand is exactly $p$ at every $k$. Consequently

$$
a=\frac{p-\sin^2d}{\cos\omega_+\cos\omega_-}=O_c(p).
$$

This controls the error in keeping only the matched phases for any duration.

## 3 · Two different accumulation laws

**Dark.** The phases agree exactly. Here $a=p/(1-q^2c^2\sin^2 k)$, hence

$$
P_D(t)\le\frac{p}{\sqrt{1-q^2c^2}}\le\frac p s .
$$

The circle average of $(1-b^2\sin^2 k)^{-1}$ is $1/\sqrt{1-b^2}$ by substituting $\tan k$ on one quadrant. In fact $P_D(t)/p\to1/(2s)$ whenever $L,t\to\infty$. In the sine squared, the oscillating cosine term averages to zero. Remove small neighbourhoods of $\pm\pi/2$. On the remainder $w'=qc\cos k/\cos w$ is uniformly separated from zero, with the amplitude and its first derivative and $w''$ uniformly bounded. Integration by parts gives a vanishing integral there, and the removed length can be arbitrarily small.

**Bright.** The half phase difference is odd in $\sqrt p$. Taylor expansion on the gapped circle gives

```math
d=\sqrt p\,r(k)+O_c(p^{3/2}),\qquad
r(k)=\frac{s}{\sqrt{1-c^2\sin^2 k}}=\sqrt{1-v(k)^2},\qquad
v(k)=\frac{c\cos k}{\sqrt{1-c^2\sin^2 k}} .
```

Since $t\sqrt p\le\sqrt\alpha$, the exact identity gives, uniformly for $t\le L$,

$$
P_B(t)=\Phi(t\sqrt p)+O_{c,\alpha}(p),\qquad
\Phi(z)=\left\langle\sin^2(zr(k))\right\rangle.
$$

The coefficient $\langle r^2\rangle=s$ follows from the same circle integral. Hence $\Phi(z)=sz^2+O(z^4)$. For growing $t=o(L)$ this proves $P_B(t)\sim s t^2p$. At $t/L\to u>0$ the limit is $\Phi(u\sqrt\alpha)$, strictly between zero and one because $r$ continuously fills $[s,1]$. Parity reads a squared interference amplitude and loses the sign of the clock phase.

## 4 · Matching trial bounds

By continuity $\Phi(z)/z^2$, extended at zero by $s$, has positive minimum on $[0,\sqrt\alpha]$. Thus for all $T$ above some fixed threshold the choice $t=T$ gives $P_B(t)-P_D(t)\ge \kappa T^2p$ with $\kappa>0$ depending only on $c,\alpha$. For smaller $T\ge2$, use the two-tick count

$$
P_\chi(2)=2p(1-p)(1+s^2\cos(2\chi)).
$$

This follows by summing the two orders of a shift and a stay at sites $\pm1$. The difference is $4p(1-p)s^2$, so shrinking $\kappa$ covers the finite remaining range. One tick never distinguishes the settings.

For these chosen times let $b=P_B(t)$ and $d_0=P_D(t)$. The overlap $H=\sqrt{bd_0}+\sqrt{(1-b)(1-d_0)}$ of square roots of the two binary laws satisfies

$$
1-H\ge\frac{(b-d_0)^2}{2(\sqrt b+\sqrt{d_0})^2}
\ge\frac{\kappa^2T^2p}{8}.
$$

Choose the more likely hypothesis after $n$ independent repetitions. The sum of its two errors is the sum of the smaller likelihoods, bounded by the sum of their geometric means, $H^n$. This gives the upper bound.

Conversely the maximum of $\Phi$ on this compact interval is strictly below one. For all sufficiently large $L$, both event probabilities are at most $1-\eta$ for some fixed $\eta>0$, as well as at most $T^2p$. Fix the strategy's random seed and follow the history with no wrong parity. Under either hypothesis its probability is at least $\exp(-nT^2p/\eta)$, since $-\log(1-x)\le x/\eta$ there. One of the two decisions is wrong on that history. Averaging over seeds gives $2\delta\ge \exp(-nT^2p/\eta)$, the required lower bound even with adaptive lengths.

For fixed error there is also a wider lower bound. The bright and dark steps differ in operator norm by $\sqrt{2p}$. After at most $T$ ticks the distance between the two output vectors from a common purified input is at most $T\sqrt{2p}$. Their squared overlap is therefore at least $1-2T^2p$. For independent product inputs with lengths fixed in advance the squared overlaps multiply, giving trace distance at most $\sqrt{2nT^2p}$ even for joint final measurements. Here the pure-state distance follows by diagonalizing the difference of two projectors on their span. This argument does not cover coherent reuse across trials.

## 5 · Sharp constant for short flights

Suppose $T\to\infty$, $T/L\to0$ and $nT^2p\to x$ finite. The largest bright probability at any allowed time is asymptotic to $sT^2p$, by the uniform estimate and $\sin^2 y\le y^2$. Taking $t=T$ achieves this to leading order. For every fixed random seed the all-quiet history has probability at least $e^{-sx}-o(1)$ under bright and $1-o(1)$ under dark, uniformly in the strategy. If the fraction of seeds calling bright on that history is $y$, the two errors are bounded below by $(1-y)e^{-sx}-o(1)$ and $y-o(1)$.

Use $T$ ticks each time and call bright upon any wrong parity. On an all-quiet history call bright with probability $e^{-sx}/(1+e^{-sx})$. The bright quiet probability tends to $e^{-sx}$ and the dark quiet probability tends to one, so the largest error tends to $1/(1+e^{sx})$. This attains the lower bound after balancing the two errors. Inverting at fixed $\delta$ gives the stated equivalent.

## 6 · Finite checks

The [replay](cost.py) compares 960 probabilities from direct spatial propagation with the paired Fourier formula. Uniform circle quadrature with more than $2t$ points is exact in exact arithmetic for the original integrand, a trigonometric polynomial of degree at most $2t$. For $c=0.6$, $\alpha=1.44$, $L=T^2$ and $T=2048$, it gives $P_B/(T^2p)=0.79999995$ against $s=0.8$. The [output](cost.txt) also shows how choosing the time matters. At $c=0.6$, $\alpha=16$, $T=L=1024$, the bright probability is $0.2184000$ at the deadline and $0.9848241$ at tick 448. The dark probability stays below $0.000020$ throughout.

These are calculations for the promised two settings with exact preparation, coherent flight and ideal detection. An unknown background of wrong-parity counts, phase noise or estimation of a continuous family would require separate sample bounds.
