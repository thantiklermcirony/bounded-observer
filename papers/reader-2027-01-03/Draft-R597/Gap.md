# A perfectly quiet band would make the record periodic

**R597 · Finite-alphabet obstruction for a cyclic spatial array**

[Five-site construction](Five.md) · [Finite dynamics](Period.lean) · [Constant checks](protect.py)

Here is the unexpected link to prediction. If a long ring of discrete levels has sufficiently little energy in a fixed open frequency interval, a finite stretch of its past determines the next level exactly. A finite deterministic rule on a ring forces repetition. Such repetition cannot carry a fixed nonzero total as the ring gets arbitrarily long.

The argument belongs to the spectral-gap and prediction tradition. See [Borichev, Sodin and Weiss on finitely valued stationary processes](https://arxiv.org/abs/1701.03407) and [Breuer and Simon on continuation and right limits](https://arxiv.org/abs/1002.0823). Here we need a **finite cyclic inequality** with a very specific normalization, so we give the argument and constants directly. No priority claim is intended.

## 1. The finite statement

Let $y_j$ be an integer on each site of a ring of length $N$, $|y_j|\le20000$. For a fixed open arc $I$ of the unit circle let
$$
 P_n=\sum_{j=0}^{N-1}y_j e^{-ij\theta_n},\quad \theta_n=2\pi n/N,\qquad
 E_I=\frac1N\sum_{\theta_n\in I}|P_n|^2 .
$$
This is **total** squared amplitude in the arc with unitary Fourier normalization. Dividing by $N$ again would make even a single nonzero site look silent as the ring grows.

There exist $\epsilon>0$ and a fixed integer $D$ depending only on the arc and alphabet such that $E_I<\epsilon$ forces the word to have a period $t\le D$. In particular for any nonzero net sum $s$ with $`D|s|<N`$, we must have $E_I\ge\epsilon$. The statement permits a pattern that uses every site and changes with $N$.

## 2. Construct a one-sided predictor

Take the arc corresponding to $`2<l<2.001`$, with center $`\theta_*`$ and half-width $\delta=\pi/10^6$ in grid angle. The following deliberately loose constants show existence. Put
$$
 A=1024,\qquad M=10^{14},\qquad K=(AM)^2,\qquad L=K(M-1).
$$
Use the polynomial in $e^{-i\theta}$

```math
 v(\theta)=2\sum_{j=1}^{M-1}(1-j/M)e^{-ij(\theta-\theta_*)},\qquad
 H(\theta)=(1+A v(\theta)/K)^K.
```

Its constant term is one and its degree at most $L$. The global bound is $|H|\le e^{AM}$. Also $1+\Re v$ is the squared geometric sum of length $M$ divided by $M$. At angular distance at least $\delta/2$ this is at most $1/(M\sin^2(\delta/4))\le1/2$. Thus on that region
$$
 |1+A v/K|^2\le1-(A-1)/K .
$$
In particular powers $K,K-1,K-2$ of the base have magnitude below $2^{-500}$. The first two derivatives of $v$ are bounded by $M^2,M^3$.

Use a real cutoff $\chi$ equal to one inside distance $\delta/2$ and zero beyond $\delta$, with cubic transition $1-3t^2+2t^3$ in the rescaled distance. Its first and piecewise second derivatives are bounded by $10^7$ and $4\cdot10^{14}$. The function $F=(1-\chi)H$ is continuously differentiable. Its value and piecewise second derivative have suprema below $2^{-260}$ by the product rule and [the checked constants](protect.txt). Twice integrating by parts bounds every nonconstant Fourier coefficient by $2^{-260}/j^2$. Hence their absolute sum including the constant is below $9\cdot2^{-260}$. On any ring the $F$ part of the filtered word therefore has magnitude below $20000\cdot9\cdot2^{-260}<1/8$ at each site. This bound includes aliasing since the continuous Fourier series converges absolutely.

For the $\chi H$ part, Fourier inversion and Cauchy–Schwarz give the pointwise bound $e^{AM}\sqrt{E_I}$. Choose $\epsilon=e^{-2AM}/64$. Below this energy, writing $H=1+\sum_{j=1}^L h_j e^{-ij\theta}$, we have at every site
$$
 \left|y_i+\sum_{j=1}^L h_j y_{i-j}\right|<1/4 .
$$
Taking the real part and rounding uniquely predicts $y_i$. For another fixed arc increase $M$ and then $A$ so that the same derivative and cutoff estimates hold. Exponential decay in $A$ dominates the polynomial factors for fixed $M$.

## 3. Why periodicity rules out fixed net signal

There are at most $D=40001^L$ length-$`L`$ windows. Equal windows give equal next symbols. Two of the first $D+1$ windows coincide, and every following window then repeats at that separation. On a ring the period extends to all positions. If $t$ is such a period, summing the sequence over $Nt$ terms gives
$$
 t s=N\sum_{j=0}^{t-1} y_j .
$$
Consequently $N$ divides $t s$. For $`0<D|s|<N`$ this is impossible. [Lean](Period.lean) verifies rounding uniqueness, the finite-state argument, the periodic sum identity and the special case $s=1$. The Fourier estimates are on paper. The constants are much too weak to assign a practical minimum error. The proof addresses the possibility of a sequence of ever better codes, including sparse ones.

## 4. What it actually constrains

The 31 nominal level offsets are integer multiples of $`h_*=17.56406/(320\cdot10000)`$. Encode each logical level by a single string of these physical levels, preserving its total offset. Two different strings differ in units of $`h_*`$ by integers bounded by 20000 with fixed nonzero sum. In the [specified isotropic wave channel](Band.md), the dephasing exponent for the two strings is at least

```math
 2(5900000)(0.9999)\,h_*^2 E_I .
```

This gives a positive uniform lower bound for every pair at sufficiently large $N$. In particular the failure to restore the ideal waveform by diagonal phases cannot tend to zero.

There is a stronger finite-dimensional consequence. For a given preparation the matrix of spatial overlaps is a Gaussian kernel $`G_{ij}=\exp(-\|v_i-v_j\|^2)`$ on 31 real vectors of weighted Fourier coefficients, up to diagonal phases. Pairwise distances have a uniform positive minimum. This implies a uniform positive lower eigenvalue even if their ambient dimension grows. Otherwise take a subsequence with each distance tending to a finite limit or infinity. Finite distance partitions the indices into blocks. Within a block center at one vector and pass to the limiting Gram matrix by polarization. It is positive semidefinite, so the limiting distances are Euclidean and distinct points remain separated. The Gaussian kernel there is strictly positive definite by Fourier integration of squared exponential sums, or by restricting those sums to a line with distinct projected frequencies. Different blocks have zero limiting overlap. The resulting positive definite block matrix contradicts a vanishing minimum eigenvalue.

Any additional normalized overlap matrix multiplying entries preserves domination of a positive multiple of identity by the Schur product theorem. Multiplying in the code amplitudes then gives domination of a positive multiple of the same population diagonal for all six labels. Consequently even a joint measurement on all the reader cells has a positive decision floor in this encoding class with the other fields traced out. The statement survives replacing the uniform sector by the R596 unitary within the specified composition. It also applies to the exact orthogonal weights on the same nodes. It excludes general superpositions of strings per logical level, changing alphabets, shrinking bands, active monitoring of the environment or access to the gas itself. No asymptotic validity of the quadratic wave projection for arbitrary large-amplitude words is asserted.
