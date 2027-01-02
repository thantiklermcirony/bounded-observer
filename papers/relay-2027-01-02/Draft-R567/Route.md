# Two finite records with unknown doors

**R567 · Operational supplement to the paper**  
[Optimal unrestricted error](Records.md) · [Pulse compiler](Pulse.md) · [Finite check](route.py) · [Output](route.txt)

The sharp coefficient on page 8 of the paper uses a matrix-dependent apparatus. This addendum recovers the **order of the error** without that calibration on two real, transverse, orthogonal unit tests in a fixed annulus. It uses two finite Fourier registers and coherent pulse controls. We make no optimality claim on the number of calls used by this scheme.

## 1. A finite pointer

Use the $n$ equal slots of [Records](Records.md) with $X=B_f$, $Y=B_g$, $A=n^{-1/2}\sum X_j$, $B=n^{-1/2}\sum Y_j$, $h=n^{-1/4}$. With high probability $`\|X\|,\|Y\|\le3`$ by the [matrix edge](Matrix.md). Set $\alpha=\pi/(6\sqrt n)$ so both scaled spectra are inside $[-\pi/2,\pi/2]$. Let $M$ be the first power of two at least $12\sqrt n/h$. Make the pointer

$$
 c_k=\sqrt{2/M}\sin(\pi k/M),\quad k=0,\ldots,M-1.
$$

Use controlled $e^{i k\alpha A}$, then the inverse discrete Fourier transform. Interpret outcome $l$ as $z_l/\alpha$ with $z_l=2\pi l/M$ wrapped to $[-\pi,\pi)$. For an eigenvalue with scaled angle $\theta$ the expected squared chord between the true and reported phases is

$$
 2-2\sum_{k=0}^{M-2}c_{k+1}c_k=2-2\cos(\pi/M)\le \pi^2/M^2 .
$$

Indeed the first Fourier moment pairs neighbors, with no wrap term since $c_0=0$. The sine recursion gives the sum. The angle error is at most $3\pi/2$ in absolute value and hence at most four times its chord. By spectral resolution the RMS error is at most $4\pi/(\alpha M)$ on every input. For related sine states see [Berry and Wiseman](https://arxiv.org/abs/quant-ph/0009117).

Repeat on $B$ with a new pointer while retaining the first. This preserves the first pointer error. The second error relative to the original $B$ is bounded by

```math
 \frac{4\pi}{\alpha M}+\alpha M\|[A,B]\|_2.
```

Indeed, in the first control basis the RMS change of $B$ is bounded by the largest normalized Frobenius difference $`\|e^{-ik\alpha A} B e^{ik\alpha A}-B\|_2`$, by undoing the first Fourier transform in this estimate. Integrating its derivative gives the stated bound. On the product trace, $`\|[A,B]\|_2=\|[X,Y]\|_2/\sqrt n`$. Both errors are therefore $O(h)$. Together with [the witness lower bound](Records.md), the achievable order is $\Theta(n^{-1/4})$. This concerns the optimal error, without claiming the sharp coefficient for this particular apparatus.

## 2. Implementing the powers

Each binary digit $2^j$ of $k$ uses $n$ controlled single-slot exposures $s_j=\alpha 2^j/\sqrt n$. The largest exposure is bounded by a constant times $n^{-1/4}$ and the sum of the absolute exposures across slots is $O(n^{3/4})$. Thus [Pulse §5](Pulse.md) costs

$$
 O_{f,g}(n^{3/4}D/a)
$$

door calls for the two readings, plus at most $`O(n\log M\,q^2 P_m)`$ for inexact rounding if needed. This latter term is negligible on the paths here for $n\le q^{1/3}$. Here $D=\sqrt{\beta/q}$, $a=m^{-1/10}$, and $P_m$ is polynomial in the Fourier cutoff. These symbols differ from the single-slot commutator of Records. The control bits require idle routes of matching length. The two Fourier registers use $2\log_2 M$ qubits, beyond the $n$ mixed carriers, routing and controller. Access to the same carriers is needed for both readings. The one-bit fringe experiment's reset trick cannot be substituted.

The pulse error is $q^{-1+o(1)}$ uniformly over these exposures. Telescoping gives total isometry error at most $`n\log M\,q^{-1+o(1)}`$. The two output tables and targets have norms $O(\sqrt n)$. Thus by the triangle inequality the additive change in either RMS error is at most $`n^{3/2}\log M\,q^{-1+o(1)}=o(h)`$ for $n\le q^{1/3}$. The argument works also under [the alternative schedules](Scale.md) with the bounds of [Transfer](Transfer.md) or Scale §8. We assume exact Fourier controls and sine preparation, or approximations whose total isometry error is $o(h/\sqrt n)$. The number of operations, coherent duration, control overhead and known register dimension remain serious physical inputs.

## 3. What has been tested

The [script](route.py) checks the chord identity over 645 cases, including both ends of the spectral interval. It also builds the actual sequential positive operator valued measurement for up to five spins and sums its errors over every pair of outcomes. It uses ideal matrix powers. The [route compiler tests](pulse.txt) are separate. This is not a simulation of the full equilibrium, calibration errors or an actual apparatus.
