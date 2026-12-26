# Counting the response of a fixed pulse

[Guide](README.md) · [Pulse theorem](Pulse.md) · [Check the sums](samples.py)

The [tuned test](Lab.md) chooses its own pulse strength. What if the shape and strength are fixed? In the faster case there is an exact sampling formula, plus a guaranteed lower bound that can be small. This argument concerns a massless receiver in three spatial dimensions, with $[0,T]$ the interval of support in the frame of (1) of [Pulse](Pulse.md). Assume $V\ge0$ nonzero and of bounded variation on the line after extension by zero. Put $M=\int V$ and let $D$ be its total variation including boundary jumps.

## 1 · A time-limited transform

Center the entire amplitude by defining $H(z)=e^{izT}B(z)$, where $B(k)=-2ik\beta(k)$. For $b=\Im z\ge0$, the sine kernel at separation $r\ge0$ is bounded in modulus by $r e^{br}$. The Volterra series gives $|f_z(t)|\le e^{bt+TM}$. Hence $|H(z)|\le M e^{Tb+TM}$. For $b<0$ the same estimate on $f_z$ with $|b|$ is multiplied by a decaying $|e^{-izt}|=e^{bt}$ in $B$. Therefore

$$
 |H(z)|\le M e^{T|\Im z|+TM}.
$$

At real $k\ne0$ use the better sine kernel estimate $1/|k|$. The first term of $B$ has modulus at most $D/(2|k|)$ by integration by parts against the variation measure. The error after that term is at most $M(e^{M/|k|}-1)$ by the ordered Volterra series. Thus $H\in L^2(\mathbb R)$.

There is an elementary Fourier support proof. Expand $f_z$ by iteration. Each sine kernel on an interval of length $r$ is the transform of half the indicator of $[-r,r]$. For ordered times $0\le t_j\le\cdots\le t_1\le t_0\le T$, the end phases in $B$ shift the transform by $t_0+t_j$, while the kernel widths sum to $t_0-t_j$. The support is contained in $[2t_j,2t_0]$ before centering. The variation norms sum absolutely, bounded by $M e^{TM}$. Consequently $H$ is the Fourier transform of a finite measure supported in $[-T,T]$. Plancherel and Fourier uniqueness give it an $L^2$ density $h$ with

```math
 H(k)=\int_{-T}^T e^{-ikt} h(t)\,dt .
```

## 2 · Positive samples only

Set $k_j=(j+1/2)\pi/T$ for $j=0,1,\ldots$. The half-step avoids a potentially singular zero-frequency coefficient. Parseval on the interval with the shifted Fourier basis, together with $H(-k)=\overline{H(k)}$, gives

```math
 \int_0^\infty |H(k)|^2\,dk=\frac{\pi}{T}\sum_{j\ge0}|H(k_j)|^2 .
```

For a quantized **linear** real receiver on the specified background the expected outgoing number per spatial volume in incoming vacuum is

```math
 \mathcal N=\int\frac{d^3\mathbf k}{(2\pi)^3}|\beta(k)|^2
 =\frac1{8\pi^2}\int_0^\infty |H(k)|^2\,dk
 =\frac1{8\pi T}\sum_{j\ge0}|H(k_j)|^2 .
```

This counts quanta, twice the pair count. It is also a convenient integrated classical response measure. The homogeneous background has infinite spatial extent. The density is the continuum limit of independent oscillator counts, without assuming global finite particle number or a unitary scattering operator in infinite volume. The energy integral needs stronger ultraviolet regularity than this number calculation. Sharp steps can have infinite energy density in the continuum idealization.

## 3 · A lower bound and a stopping rule

Reversing $V$ within $[0,T]$ preserves $|\beta|$ at real frequency. Indeed on the two exterior coefficients it swaps the positive and negative basis, inverts the transfer, then swaps back up to diagonal phases. The transfer has columns $(\alpha,\beta)^T$ and $(\bar\beta,\bar\alpha)^T$ with determinant one. This proves the equality. Choose the orientation whose mean pulse time $\int t V(t)dt/M$ is at least $T/2$. It suffices that one orientation gives the bound since the measured moduli agree.

For $\kappa>M/2$, [the imaginary-frequency estimate](Pulse.md) and Jensen's inequality yield

```math
 |H(i\kappa)|\ge(1-M/(2\kappa))\int e^{2\kappa(t-T/2)}V(t)\,dt
 \ge M(1-M/(2\kappa)).
```

Cauchy–Schwarz bounds its square above by $`\|h\|_2^2\sinh(2\kappa T)/\kappa`$. Thus the sample sum satisfies

```math
 \sum_{j\ge0}|H(k_j)|^2\ge
 A_\kappa=\frac{T\kappa\,M^2(1-M/(2\kappa))^2}{\sinh(2\kappa T)} .
```

One may always take $\kappa=M$. For an integer $N\ge1$, the tail starting at $j=N$ is bounded above by

$$
 U_N=\left(D/2+M^2 e^{M/k_N}\right)^2 \frac{T^2}{\pi^2 N}.
$$

Indeed $e^x-1\le xe^x$ for $x\ge0$ and the sum of $(j+1/2)^{-2}$ on this tail is bounded by the integral from $N$ by convexity. Increase $N$ until $`U_N<A_\kappa`$. Then at least one of the first $N$ settings has

$$
 |\beta(k_j)|\ge\frac1{2k_{N-1}}\sqrt{\frac{A_\kappa-U_N}{N}}>0 .
$$

A simultaneous upper bound below this value would refute the stated pulse parameters or faster-case dynamics. Long pulses can make the guarantee very weak. Removing compact support entirely permits the exactly transparent example in [Pulse](Pulse.md). [Numerical comparison](samples.txt) uses a rectangular effective potential and does not assume access to complex frequencies.
