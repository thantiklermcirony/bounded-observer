# The seven-coordinate comparator fits inside reflecting walls

[R88 overview](../README.md) · [R86 device](../../R86/Reference/README.md) · [R86 packet and residual estimates](../../R86/Spacing/README.md) · [Rational replay](check.py) · [Results](results.txt)

**Result.** The aperture in the R86 calculation can be replaced by a hard wall at $39L$ on **each** of the seven separation coordinates. For $L=10^6$, the original compactly prepared input works. One can also restrict the dynamics to a finite-dimensional invariant energy band using a slightly different, isometrically encoded input. Both versions retain the R86 accuracy for one inspection at any selected time $1.5L\le t\le 2L$.

| Quantity | Bound in the specified units |
|---|---:|
| Additional state error from all seven walls | $`<4.78\,10^{-9}`$ |
| Probability error before any energy restriction | $<0.00062801$ |
| Optional exact energy band of the box | $0\le H\le 64$ |
| Dimension bound for that band, including spin | $<10^{60}$ |
| Additional probability error for the encoded input | $`<1.65\,10^{-6}`$ |
| Combined probability error | $<0.00063$ |

For the event that at least one of the two archive pairs is a singlet, the predicted probability lies in $(0.06096,0.06223)$ for setting $+$ and $(0.73978,0.74105)$ for setting $-$. Each reconstructed quadrature has error below 0.0018 before sampling noise. These are mathematical bounds for the specified model. Seven radial intervals are an assumed configuration space. The calculation gives no embedding of the apparatus in three-dimensional space and does not select the graph or the dispersion relation.

## 1 · Box operator and boundaries

Use the eight spin halves, matrices $M_j$, input packets and ordered centres of [R86](../../R86/Spacing/README.md). In its units $\gamma=1$ and each free kinetic term is $-\partial_j^2/2$. Set $Q=(0,39L)^7$. On $L^2(Q;\mathbb C^{256})$ use the form

```math
2\mathfrak h[\psi]=\sum_j
\left(\|\partial_j\psi\|^2+\|M_j^{1/2}\psi/r_j\|^2+
\|\psi|_{r_j=0}\|^2\right).
```

Use the domain of $H^1$ vectors with the displayed terms finite and zero trace at every outer face. Interior smooth functions give density in $L^2$. The trace maps are continuous in $H^1$ and each singular multiplication operator is closed. Thus the form norm is complete. The nonnegative closed form defines a self-adjoint Hamiltonian $H$ and unitary evolution. The zero-angular sectors retain the inward-coordinate condition $\partial_j\psi=\psi$ at zero. In positive sectors a nonzero trace would give an infinite integral. At intersections the form imposes its joint domain, without assuming simultaneous diagonalization of different $M_j$.

We will compare smooth-in-time row solutions from R86 after multiplying by an outer taper. An operator-domain issue matters here. For a test vector in the box form domain, extension by zero at the outer faces belongs to the half-line form domain. Pairing the tapered row solution with this extended vector and integrating the scalar taper derivatives by parts proves the kinetic commutator formula below, with no boundary term. The taper is constant near each inner endpoint in that variable. Active coordinates satisfy their original conditions and inactive coordinates are cut away from zero. The weak second derivatives of the piecewise cubic taper are bounded because its first derivatives match at the joins. In particular the residual is an $L^2$ vector. This argument uses the form identity for the active domains, without imposing a separate global smoothness assumption at the corners.

## 2 · A wall estimate for the actual comparison states

Let $r_0=38.4L$, $\Delta=0.6L$, and use the fixed multiplier

$$
\xi(r)=1-\eta((r-r_0)/\Delta),\qquad
\eta(x)=3x^2-2x^3\quad(0\le x\le1)
$$

with $\eta$ extended by zero to the left and one to the right. Put $X=\prod_j\xi(r_j)$. The R86 prepared input and final outer-cut comparator are supported where $X=1$, because $3K_j|t-c_j|\le3(3.2)(4L)=38.4L$ at those endpoints. The taper acts only on the comparison vectors used in the proof. There is no wall motion.

On each R86 time window let $\Psi$ be the trial vector with exact packets for the active row and the inner-cut free waves for the distant coordinates. For every coordinate and every time from $-5L/2$ to the inspection,

```math
\|\Psi(r_j,\cdot)\|,\ \|\partial_j\Psi(r_j,\cdot)\|\le25/r_j^2
\quad (r_j\ge r_0).
\tag{1}
```

Norms include all other variables and any untouched auxiliary system. The following derivation covers the packet ranges of the six tabulated R86 spacings, $L\ge10^5$. The wall estimate uses no bound on the speed of propagation of the Schrödinger equation.

### Active modes on the outer strip

For one angular eigenvalue $\lambda$ use the incoming and outgoing waves normalized to unit incident amplitude, before the Fourier normalization. Their two leading terms at large $r$ are

$$
p_\pm(r)=e^{\pm ikr}\left(1\pm\frac{i\lambda}{2kr}\right).
$$

The full regular solution $u$ has asymptotes $e^{-ikr}+s_\lambda e^{ikr}$ with $|s_\lambda|=1$ as in [R86 Reference](../../R86/Reference/README.md). Its derivative has the corresponding asymptotes, by the Bessel derivative recurrence or directly by variation of constants with the integrable exterior potential. The corrected wave satisfies

$$
(\partial_r^2+k^2-\lambda/r^2)p_\pm
=\pm i\lambda(2-\lambda)e^{\pm ikr}/(2kr^3).
$$

Write $e=u-p_--s_\lambda p_+$. Both $e$ and $e'$ vanish at infinity. In the free inhomogeneous equation for $e$ the source is $\lambda e/r^2$ minus the two displayed residuals. Integrate from infinity using $\sin(k(y-r))/k$ on $y\ge r$. Since $0\le\lambda\le12$ and $|\lambda(2-\lambda)|\le120$, the bounded tail supremum $m(r)=\sup_{y\ge r}|e(y)|$ obeys

$$
m(r)\le\frac{12}{kr}m(r)+\frac{60}{k^2r^2}.
$$

For $kr\ge24$ this gives $|e|\le120/(k^2r^2)$. Differentiating the same integral gives $|e'|\le12m(r)/r+60/(kr^2)\le120/(kr^2)$. For $\lambda=0,2$ the forcing vanishes and the remainder is identically zero there. All single-link modes have these two eigenvalues. Only writer modes require the nonzero bound, and they have $k\ge2.8$. The spectral estimates hold in angular operator norm. With $`\|f\|_1\le3\sqrt d<1.35`$ and $(2\pi)^{-1/2}<2/5$, each wave packet remainder and its derivative are bounded by $23.143/r^2$.

### Travelling terms

Throughout the strip $k\in[0.27,3.2]$ and the derivative of the phase $\pm kr-(t-c_j)k^2/2$ in $k$ has absolute value at least $r/2$. Indeed $|t-c_j|\le4L$. The second derivative has magnitude at most $r$. The coefficients multiplying $e^{\pm ikr}$ in $p_\pm$ and $\partial_r p_\pm$ have $k$ derivatives of orders zero through four bounded by four. For the inverse-power correction this follows from $6i!/(r k^{i+1})$ at order $i$.

The R86 momentum amplitude $f$ has derivative $L^1$ bounds $`3\sqrt d\,(2\pi/d)^i`$, with $d\ge0.01$. A reflection multiplier is constant or has derivative bounds $2i!\le4^i$ for $1\le i\le4$, and norm one at order zero. The product rule therefore bounds the travelling amplitude and the corresponding radial derivative amplitude by $6\cdot640^i$ in derivative $L^1$ norm at order $i$. Four integrations by parts, with the [R86 coefficients](../../R86/Spacing/README.md) $C=(1,10,45,105,105)$, bound the sum of both travelling terms for either quantity by

$$
2\cdot\frac25\cdot6
\sum_{i=0}^4 C_i640^{4-i}2^{4+i}/r^4
\ \le\ 0.902/r^2
\quad (r\ge38.4\cdot10^5).
$$

An inactive coordinate has just one such travelling term without an inverse-power correction. Its inner taper equals one here. The remaining coordinate transforms are contractions or isometries, as in the R86 row construction. The estimates first hold with the other variables in spectral representation. For an active coordinate the other active angular operators in that row commute with it. For an inactive coordinate its earlier reflection occurs inside an ordered product with the other momentum-dependent spin matrices, which are independent of this momentum and have norm one. No change of order across noncommuting spin factors is needed. Combining the travelling and remainder bounds proves (1).

## 3 · Duhamel cost

In the residual of $X\Psi$ each new term is, up to sign, the product of the other tapers with

$$
\xi'(r_j)\partial_j\Psi+\tfrac12\xi''(r_j)\Psi .
$$

All old residuals and all jumps between rows are multiplied by contractions. The two derivative coefficients have bounds $3/(2\Delta)$ and $3/\Delta^2$. Integrating $r^{-4}$ from $r_0$ to infinity and using the full duration $9L/2$ bounds the additional Duhamel error by

```math
D_{\rm wall}=7\frac{9L}{2}
\left(\frac{3}{2\Delta}+\frac{3}{\Delta^2}\right)
\frac{25}{\sqrt3\,r_0^{3/2}} .
```

There is no need to compare the exact infinite-room evolution to the exact box evolution at all intermediate times. We compare the exact box evolution directly to the tapered row states. The initial normalization and final contraction estimates from R86 are unchanged. The R86 signed-effect comparison adds $D_{\rm wall}$ to the probability bound, since the factor two for expectation error cancels when converting back to a probability. At $L=10^6$ this gives

```math
6R+4O+W+D_{\rm wall}
<6(0.000097)+4(10^{-9})+0.000046+4.78\,10^{-9}
=0.00062800878.
```

Here $R,O,W$ are the integrated residual, outer packet loss and momentum spread bounds from [R86 Spacing](../../R86/Spacing/README.md). The proof preserves the original probability comparison for a **single inspection**, uniformly in the allowed time interval.

## 4 · A finite-dimensional invariant version

A finite interval still admits arbitrarily high frequencies. The following second step gives an optional finite-dimensional realization with its own preparation cost. Use **the box Hamiltonian just defined** and let $P$ be its spectral projection onto energies at most 64. The form dominates the free Neumann kinetic form on the same box. Compactness of the $H^1$ embedding on a box gives compact resolvent. Comparing the ordered eigenvalues by the variational principle with the free cosine modes gives

```math
\mathrm{rank}\, P\le256\left(1+\left\lfloor 39L\sqrt{128}/\pi\right\rfloor\right)^7 <10^{60}
\quad (L=10^6).
```

The bound includes all spin states. It is a size ceiling, not an efficient numerical representation.

**Why an energy cutoff this low suffices.** Before restriction and tapering, the seven incoming travelling waves belong to a free momentum band on $\mathbb R^7$ with wave numbers in the seven specified intervals, using the incoming signs. Let $H_0$ be the free kinetic operator on this band. Its norm is at most $\frac12\sum K_j^2<19$ for either setting. Define $C$ by restricting to the physical room and multiplying by the product of the initial inner and outer tapers of R86. This map takes the band into the box operator domain. It vanishes near every face and the product has bounded weak second derivatives.

At launch put $\sigma_j=|-5L/2-c_j|$, $A_j=v_j\sigma_j$, $B_j=K_j\sigma_j$ and $F_j=0.70\kappa_j\sigma_j$, where $v_j=0.15\kappa_j$ and $\kappa_j$ is the lower wave number. The first and second derivatives of each coordinate's taper product are bounded by

$$
c_{1j}=\tfrac32(A_j^{-1}+B_j^{-1}),\qquad
c_{2j}=6A_j^{-2}+6B_j^{-2}+\frac{9}{2A_jB_j}.
$$

By the kinetic product rule, $`\|\partial_j\|\le K_j`$ on the band, and $r_j\ge F_j$ wherever the potential contributes. Hence

```math
\|HC-CH_0\|\le\sum_j\left(K_jc_{1j}+\tfrac12c_{2j}+6/F_j^2\right)<0.000074 .
```

This is an operator norm bound on the whole incoming band. With $Y=(I-P)C$ the spectral theorem and triangle inequality give $`64\|Y\|\le\|HY\|\le19\|Y\|+0.000074`$. The prepared product of R86 is normalized by a factor of at most $(1-R-O)^{-1}$. Therefore its isometry $J$ from the eight-spin space into the box, for either fixed setting, satisfies

```math
\|(I-P)J\|\le\frac{0.000074}{45(1-R-O)} < \varepsilon=1.65\,10^{-6}.
```

Each setting has an exact linear isometric encoding in the same finite room,

$$
V=PJ(J^\dagger P J)^{-1/2}.
$$

The inverse exists since $J^\dagger P J\ge(1-\varepsilon^2)I$. The overlap operator $J^\dagger V$ is its positive square root. For any unit input, even with an unchanged auxiliary system, the overlap is at least $\sqrt{1-\varepsilon^2}$. The trace distance of the pure outputs is therefore at most $\varepsilon$. Evolution preserves it at every time. Convexity covers mixtures. Compress every box measurement effect to $P$ and restrict $H$ to this invariant band. The probability error of any one such effect increases by at most $\varepsilon$. The full budget stays below $0.00062965878$.

This spectral encoding may correlate the initial spins and motions. The compressed spin effects are generally positive operator-valued measurements. We do not show that a fixed preparation of fresh product blanks or a local readout implements these encodings and effects inside the band. The ordinary box result in sections 1–3 retains the original product launch without using that idealized spectral preparation. No projection is applied during propagation in either model.

## 5 · Where the argument stops

A compact room buys a time interval. It cannot serve indefinitely as an escape channel. In the finite spectral version there are finitely many eigenphases. Simultaneous approximation of those phases by multiples of $2\pi$ gives arbitrarily late returns arbitrarily close to the initial state, so the stored answers cannot be guaranteed for all future times. In the ordinary box, approximate any fixed initial vector by finitely many eigenvectors and use unitarity to bound the omitted tail. The same return conclusion holds for that state. No autonomous erasure, renewal of fresh blanks or sequence of unlimited measurements follows.

The [replay](check.py) checks the new scalar bounds and the propagation of the stated R86 input constants using rational arithmetic. It does not diagonalize the seven-dimensional operator or independently establish the inherited R86 estimates. The form-domain, wave and spectral arguments are written mathematics.
