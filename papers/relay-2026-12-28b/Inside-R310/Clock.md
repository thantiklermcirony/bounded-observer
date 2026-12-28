# Reading a rotation rate with one bounded random wait

**Daniel John Murray · R310 · Mathematical design**

[Guide](README.md) · [Long waves](Waves.md) · [Rational construction](clock_test.py) · [Checks](clock_test.txt)

The motion proof still has one angle $t_h$ per tick. When a tick is short, a direction changes very rarely on two successive readings. Long coherent waits avoid that loss of sensitivity, yet one long wait confuses different rates. Here one **average** over a finite set of waits identifies the entire angle interval. The weights are determined by the size of the clock alone. No prior estimate of the rate is required.

## Reading the spin

Use the calibrated instrument in [Rigidity](Rigidity.md) with the same all-uniform spin channel $T$ at every intervening step. Start with $I/4$ and read an axis. For $k\ge1$, make $k-1$ independent all-uniform transports without reading a direction, then read the same axis. The mean sign product is

$$
 c_k=\tau(A_i V^k A_i V^{\dagger k})=\cos(2 k t_h).
$$

The first recorded flight already contributes one rotation. Define $c_0=1$ by bookkeeping. A blind passage preserves the spin coherence required here. Recording a direction and forgetting its sign would insert a pinching and change the formula. The schedule must be independent and inaccessible to the source. The reader can choose the wait immediately after the first sign using a private register.

## A finite monotone response

For integer $M\ge2$ and $0\le x\le\pi$ put

```math
 J_M(x)=\left|\sum_{r=0}^{M-1} e^{irx}\right|^4,\qquad
 Z_M=\int_0^\pi\sin y\,J_M(y)\,dy,\qquad
 R_M(x)=Z_M^{-1}\int_x^\pi\sin y\,J_M(y)\,dy .
```

This is an integrated fourth-power trigonometric kernel. It decreases strictly from one to zero. Its derivative vanishes at isolated internal points, so strict identification does not imply uniform local precision.

Write $J_M=\sum_n C_n e^{inx}$, where $C$ is the convolution of the triangular sequence $`(M-|n|)_+`$ with itself. The coefficients are nonnegative, symmetric and decreasing away from zero. Indeed each triangular sequence is a sum of indicators of integer intervals centered at zero, and the overlap count of two such intervals decreases as their centers separate. Multiplication by $\sin x$ gives sine coefficients $d_k=C_{k-1}-C_{k+1}\ge0$ for $1\le k\le 2M-1$. Hence

$$
 Z_M=\sum_{k=1}^{2M-1}(1-(-1)^k)d_k/k,\qquad
 w_k=\frac{d_k}{k Z_M},\qquad
 w_0=1-\sum_{k\ge1}w_k .
$$

Integration yields $R_M(x)=\sum_{k=0}^{2M-1}w_k\cos(kx)$. Its constant coefficient is nonnegative because it is the mean of a nonnegative function on $[0,\pi]$. Thus the rational weights form a probability distribution. Choose $k$ with these weights. A single product of two signs, with the agreed value for $k=0$, has mean $R_M(2t_h)$. The longest trial uses $2M$ flights. This identifies $0\le t_h\le\pi/2$ up to the phase and orientation freedom described in Rigidity.

For instance $M=2$ gives the weights $5/16,15/32,3/16,1/32$ in order of increasing wait. Store one of finitely many equiprobable tickets using a common denominator of all weights, then use a deterministic map from tickets to indices. The register of waits itself has $2M$ states. The ticket count can be much larger. Exact uniform sampling, preparing the positions, maintaining coherence through the wait, reading the result and restoring the apparatus are supplied resources. A bounded fair-bit approximation with weight error of total variation $\eta$ changes the mean by at most $2\eta$.

## What forces a finite rate

Consider a family of calibrated arrays, letting $h$ be the duration of a tick in the chosen time units. Take $M h\to T_0$ with $`0<T_0<\infty`$ as $h\to0$. Then the following are equivalent.

1. The population mean $R_M(2t_h)$ converges to some $q>0$.
2. The nonnegative rate $t_h/h$ converges to a finite $m$.

In that case $q=F(2T_0m)$ where

```math
 F(z)=\frac{\int_z^\infty g(u)\,du}{\int_0^\infty g(u)\,du},\qquad
 g(u)=u\left(\frac{\sin(u/2)}{u/2}\right)^4 .
```

For the proof, change variables $y=u/M$ and divide the integral by $M^2$. The density on $0\le u\le M\pi$, zero outside, becomes

$$
 M\sin(u/M)\left|\frac{\sin(u/2)}{M\sin(u/(2M))}\right|^4 .
$$

It tends to $g$ and is bounded by $u\min(1,\pi/u)^4$, integrable on the half-line. The bounds follow from the finite sum of $M$ phases and the chord lower bound for sine. Dominated convergence gives convergence in integral norm. Thus the normalized tails converge **uniformly** over all cut points. The limit is continuous, positive at every finite argument, strictly decreasing and tends to zero. Applying it at $2 M t_h$ proves both implications, including $q=1$ giving zero rate. Convergence to zero instead forces $t_h/h\to\infty$. Oscillating rates can have no limiting mean. This derivation avoids assuming differentiability of $V$ across different arrays. It still needs an operationally matched clock scale and convergence of one measured statistic across that family.

## Finite evidence

For $N$ independently reset trials with bounded sign products, the usual exponential bound gives probability at most $2\exp(-N\epsilon^2/2)$ of a sample mean error greater than $\epsilon$. It follows by bounding the centered moment generating function by $\exp(\lambda^2/2)$ per trial. Indeed the second derivative of the log moment generating function is a variance under exponential weighting, at most one. Apply Markov's inequality at $\lambda=\epsilon$ to each tail. Intersect the resulting mean interval with $[0,1]$ and invert the decreasing finite response. An empty intersection is incompatible with the model at that error tolerance. A wide interval can occur near the flat points.

**Example.** Put $M=64$ and $h=1/64$. The rates $0.8$ and $\pi-0.8$ give exactly the same correlation after 64 rotations. The weighted means are approximately 0.62522648 and 0.02827303. In the ideal two-model test, classify by which mean is closer. The one-sided concentration bound gives at most 1% error under either rate in 104 independent trials, each using at most 128 flights. This is a sufficient trial count. [Calculation](clock_test.txt)

The calculation checks weights, monotonicity and finite waiting statistics. This is a clock design for a specified physical family. It selects no numerical value of a particle mass and assumes the very coherence and clock control that the experiment would need to check.
