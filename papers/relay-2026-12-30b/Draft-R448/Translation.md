# Translating a sampled clock

**Daniel John Murray · Bounded Observer R448 · Written lemma for review**

[Main result](Main.md)

The continuum clock can move by any fraction of a grid spacing. A finite clock can use one fixed Fourier generator to do the same on its resolved frequencies. The error comes from unresolved frequencies that agree on the original grid and acquire different phases after the move.

## Statement

Let $j\ge1$ be fixed and $h>j$ an integer. Use the torus $[-2,2)^j$ with normalized measure $4^{-j}dx$ and an arbitrary finite-dimensional complex Hilbert space $\mathcal H$ for the values. Let $F$ be periodic and $C^h$. For $w>0$ suppose

```math
 \|\partial_a^h F\|_{L^2}\le C_h w^{-h},
 \qquad 1\le a\le j .
```

The same pointwise derivative bounds suffice. No mixed derivative estimate is needed.

For odd $M\ge1$ sample at $x_r=-2\mathbf 1+4r/M$ with $`r\in\{0,\ldots,M-1\}^j`$. Write $S_M F$ for these samples and use $`\|f\|_M^2=M^{-j}\sum_r\|f(r)\|^2`$. Let $T_t F(x)=F(x+t\mathbf 1)$. Define $T^M_t$ on grid vectors by translating their trigonometric interpolant with frequencies in

```math
 Q_M=\{-(M-1)/2,\ldots,(M-1)/2\}^j
```

and sampling again. Then, uniformly in real $t$,

```math
 \boxed{\displaystyle
 \|T^M_t S_M F-S_M T_t F\|_M
 \le C_{h,j}(Mw)^{-h}\min\{1,M\,\mathrm{dist}(t,(4/M)\mathbb Z)\}.} \tag{1}
```

The constant includes $C_h$ and is independent of the dimension of $\mathcal H$. In particular the translation is exact for grid shifts. Any common offset of the grid works by translating the origin in the proof.

## Proof

Use characters $e_n(x)=\exp(i\pi n\cdot(x+2\mathbf 1)/2)$ for $n\in\mathbb Z^j$. Denote the vector Fourier coefficients by $\widehat F_n$. Continuum Parseval gives

```math
 \sum_n \|n\|_\infty^{2h}\|\widehat F_n\|^2
 \le (2/\pi)^{2h}\sum_{a=1}^j\|\partial_a^h F\|_{L^2}^2
 \le (2/\pi)^{2h} j C_h^2 w^{-2h}. \tag{2}
```

This follows by summing scalar Parseval over an orthonormal basis of $\mathcal H$. Put

```math
 D_{p,j}=\sum_{\ell\in\mathbb Z^j\setminus\{0\}}\|\ell\|_\infty^{-p}.
```

It is finite for $p>j$ since the number of points on shell $r\ge1$ is $(2r+1)^j-(2r-1)^j$. Cauchy–Schwarz with $D_{2h,j}$ and (2) gives absolute uniform convergence of the Fourier series, whose continuous sum agrees with $F$. We may therefore group frequencies at the sample points.

For $q\in Q_M$ all characters with indices $q+M\ell$ agree on the grid. The sampled characters indexed by $Q_M$ form an orthonormal basis for the scalar grid with its mean inner product. Translation of the interpolant multiplies the coefficient at $q$ by $e^{i\pi t q\cdot\mathbf 1/2}$. After removal of this common unit phase the coefficient of the difference in (1) is

```math
 d_q=\sum_{\ell\ne0}
 \left(1-e^{i\pi Mt\,\ell\cdot\mathbf 1/2}\right)\widehat F_{q+M\ell}.
```

Let $\rho=\mathrm{dist}(t,(4/M)\mathbb Z)$. The scalar factor has magnitude at most $`\min(2,(\pi/2)Mj\rho\,\|\ell\|_\infty)`$. Moreover $`\|q+M\ell\|_\infty\ge(M/2)\|\ell\|_\infty`$ for $\ell\ne0$. Applying Cauchy–Schwarz within this class gives

```math
 \|d_q\|^2
 \le (2/M)^{2h}
 \min\!\left\{4D_{2h,j},\,(\pi Mj\rho/2)^2D_{2h-2,j}\right\}
 \sum_{\ell\ne0}\|q+M\ell\|_\infty^{2h}\|\widehat F_{q+M\ell}\|^2 .
```

Both sums defining the constants converge because $h\ge j+1$ gives $2h-2>j$. The classes are disjoint. Summing over $q$, using grid Parseval and then (2), proves (1) with

```math
 C_{h,j}=(4/\pi)^h\sqrt j\, C_h
 \max\!\left\{2\sqrt{D_{2h,j}},\,(\pi j/2)\sqrt{D_{2h-2,j}}\right\}.
```

## A single generator and many visits

In the grid Fourier basis $T^M_t=e^{-itH_M}$ with eigenvalues of $H_M$ given by $-(\pi/2)q\cdot\mathbf 1$, acting identically on the value space. Thus

```math
 \|H_M\|=\frac{\pi j(M-1)}4 .
```

Translation is unitary, and repeating the step $T^M_{1/N}$ exactly implements this fixed generator over a unit duration. Its norm is independent of the number of visits for fixed $M,j$.

If other operations intervene, suppose each continuum input to a translation obeys the same derivative bound, and intervening grid operations propagate errors contractively. Summing just these translation errors at shifts $t_i$ costs at most
$$
 C_{h,j}(Mw)^{-h} M\sum_i|t_i| .
$$
In particular $N$ shifts by $1/N$ cost at most $C_{h,j}M(Mw)^{-h}$. With no intervening operations the group law allows a single application of (1) to the total shift. Any sampling error in the launch, or in implementing other operations, must be controlled separately.
