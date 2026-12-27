# How wide must a freely moving clock be?

**R263 · A single excitation at the fastest group speed of the critical walk**

[Guide](README.md) · [Replay](clocktest.py) · [Numerical checks](clocktest.txt)

Suppose a clock hand is a wave packet. Give it the same free dynamics as the signal and allow any coherent preparation in a window of $W$ consecutive sites. How well can it land in a window of the same width travelling half a site per tick?

For this walk the width needed for an appreciable success probability grows as the **cube root of elapsed time**. Doubling the width at that scale can change the answer substantially. We optimize over both internal components and every spatial amplitude, with just one excitation.

## The endpoint test

On the integer line each tick applies the coin

```math
C=\begin{pmatrix}c&s\\ s&-c\end{pmatrix},
\qquad c=1/2,\qquad s=\sqrt3/2,
```

then shifts the first component one site right and the second one site left. Write $U$ for this free step. No measurement, feedback, absorption or interaction takes place during the flight. At integer time $T$, read the window $D+I$, where $`I=\{0,\ldots,W-1\}`$ and $D=T/2+O(1)$ is an integer. Either internal component counts. The largest possible success probability for a unit input supported in $I$ is

```math
p(T,W,D)=\|\Pi_{D+I} U^T\Pi_I\|_{\rm op}^2 .
```

Put $h=(3T/16)^{1/3}$. Three regimes hold as $T$ grows.

* **Narrow windows.** For $W=o(h)$, parity enters the leading answer. Put $n_0=\lceil W/2\rceil$, $n_1=\lfloor W/2\rfloor$, $e=(T-D)\bmod 2$ and $B=\max_{j=0,1}n_j n_{j\oplus e}$, with $\oplus$ addition modulo two. Then

```math
p(T,W,D)=\frac{4\mathrm{Ai}(0)^2 B}{h^2}\,(1+o(1)).
```

If $B=0$ the probability is exactly zero. When $W$ also tends to infinity, the leading expression simplifies to approximately $`0.3847611\,W^2/T^{2/3}`$.

* **Critical windows.** When $W/h\to\ell$ for fixed $0<\ell<\infty$,

```math
\boxed{\,p(T,W,D)\longrightarrow\|A_\ell\|_{\rm op}^2,\qquad
(A_\ell f)(x)=\int_0^\ell \mathrm{Ai}(x-y)f(y)\,dy,\quad 0\le x\le\ell.\,}
```

The limit lies strictly between zero and one. More generally, if $(D-T/2)/h\to\eta$, the kernel is $\mathrm{Ai}(\eta+x-y)$.

* **Wide windows.** When $W/h\to\infty$, $p(T,W,D)\to1$.

| Width ratio $W/h$ | Computed at $T=589824$ | Limiting integral, numerical |
|---|---|---|
| 1 | 0.13409302 | 0.13409812 |
| 2 | 0.52429820 | 0.52429529 |
| 3 | 0.86455419 | 0.86454081 |
| 4 | 0.97211554 | 0.97211052 |

Here $h=48$ and $D=T/2$. The Airy form for free propagation at a quantum walk front is established in [Sunada and Tate, Proposition 3.1](https://arxiv.org/pdf/1108.1878#page=13). Below we derive the amplitude in our coin convention, then optimize the transfer between **two intervals**.

## A finite bound from the two tails

Use the Fourier transform with $e^{ikx}$ in the forward sum. The step matrix is $\mathrm{diag}(e^{ik},e^{-ik}) C$. Its eigenvalues are $e^{i\omega(k)}$ and $-e^{-i\omega(k)}$, with $\omega(k)=\arcsin(c\sin k)$. Let $P(k)$ be the first spectral projector. Shifting $k$ by $\pi$ interchanges the projectors and negates $\omega$. The two-by-two amplitude matrix for displacement $d$ is therefore exactly

```math
K_T(d)=\frac{1+(-1)^{T-d}}{2\pi}
\int_{-\pi}^{\pi}e^{i(T\omega(k)-dk)}P(k)\,dk .
```

The derivative $\omega'(k)=\cos k/\sqrt{3+\cos^2 k}$ decreases on $[0,\pi]$. For any $`0<r<\pi`$ with

$$
\Delta=D-W+1-T\omega'(r)>0,
$$

every displacement in the transfer matrix has phase derivative at most $-\Delta$ on both tails $r\le |k|\le\pi$. On each tail the derivative is monotone. Integration by parts in the matrix integral costs at most $(2+\pi/2)/\Delta$ per tail. Indeed, the endpoint terms plus the variation of the reciprocal phase derivative cost at most twice its largest absolute value. The remaining term is bounded by $`\int\|P'\|_{\rm op}\,dk/\Delta`$. To compute it, write

```math
2P(k)-I_2=\frac{\cos k\, C+s\sin k\,J}{\sqrt{1-c^2\sin^2 k}},
\qquad J=\begin{pmatrix}0&i\\-i&0\end{pmatrix}.
```

Since $C,J$ are anticommuting Hermitian involutions, differentiation gives $`\|P'(k)\|_{\rm op}=s/[2(1-c^2\sin^2 k)]`$. This integrates to $\pi/2$ on either half-circle. The middle arc costs at most its length $2r$.

The input sites of parity $j$ reach only the output sites whose offset from $D$ has parity $j\oplus e$. These two maps have orthogonal domains and ranges. Within either block, Cauchy–Schwarz bounds its norm by the largest matrix-entry norm times the square root of the product of its site counts. Combining the bounds gives

```math
\boxed{\quad
p(T,W,D)\le\min\left\{1,\ B\left[\frac2\pi
\left(r+\frac{2+\pi/2}{\Delta}\right)\right]^2\right\}.
\quad}
```

This is valid at finite time for each admissible split. The script samples split points. Its decimal bounds use floating-point arithmetic.

## The leading amplitude

Near zero,

$$
\omega(k)=k/2-k^3/16+O(k^5),\qquad
P(0)=P_+=(I_2+C)/2.
$$

Put $b=(d-T/2)/h$ and keep $|b|\le M$ for a fixed $M$. On $|k|\le R/h$, the substitution $p=hk$ gives phase $-p^3/3-bp+O(R^5/h^2)$ for fixed $R$. On the rest of the circle the preceding tail estimate applies to this displacement alone with

$$
d-T\omega'(R/h)=h(b+R^2+O(R^4/h^2)).
$$

After multiplication by $h$, the two tails thus cost $O((R^2-M)^{-1})$ as $T\to\infty$ with $R^2>M$. The cubic integral has the same tail control by integration by parts. Take $T$ large first, then $R$ large. The oscillatory integral for the Airy function gives, uniformly over the stated bounded offsets,

```math
K_T(d)=\mathbf{1}_{d\equiv T\pmod{2}}
\frac2h\left[\mathrm{Ai}(b)P_{+}+o(1)\right].
```

## Turning amplitudes into the best probability

For narrow windows the Airy argument tends uniformly to zero. Each allowed parity block has a constant leading matrix at every pair of sites. Since $P_+$ is a rank-one orthogonal projector, the norm of that block is $2\mathrm{Ai}(0)\sqrt{n_jn_{j\oplus e}}/h$ to relative error $o(1)$ whenever it is nonempty. The entrywise error is controlled in norm by the same site-count bound used above. This proves the parity formula. For example, with three sites, $B$ switches between four and two.

For critical windows a parity block has mesh $2/h$ in both coordinates. Identify each site amplitude with the constant on a cell of that length divided by the square root of the length. This is an isometry into a space of square-integrable functions. The kernel on each rectangle of cells is the discrete matrix entry divided by $2/h$. It converges to $\mathrm{Ai}(\eta+x-y)P_+$ in squared-integral norm. Indeed the two grid offsets vanish, the entries converge uniformly on the common region, and the lengths of the mismatched endpoint strips go to zero. Extend all kernels by zero to a common bounded square. Squared-integral convergence implies operator-norm convergence. Both parity blocks have the same limit and taking their direct sum selects the larger norm. The mesh has absorbed the factor of two in the amplitude.

On the full line the Airy convolution is unitary because its Fourier multiplier is a cubic phase of modulus one. Its compression to a finite interval is compact and nonzero. If it had norm one, a maximizing unit input would produce an output supported entirely in that interval. But convolution of the entire Airy function with a compactly supported input gives an entire function, and vanishing on an exterior interval would force it to vanish everywhere. This proves strict loss.

Finally, centre the continuum intervals at zero by translation. As $\ell$ grows the two projections converge strongly to the identity, so the compressed norms tend to one. In any sequence with $W/h\to\infty$, take subwindows of width $\lfloor\ell h\rfloor$ with the same translation $D$. The best probability for the larger windows is at least the subwindow probability. Taking the limit for each fixed $\ell$, then sending $\ell$ to infinity, proves the wide-window assertion.

## Persistence with unrestricted preparation

Now allow any unit input on the line. At tick $t$ choose any set $S_t$ of at most $w$ sites and write $p_t$ for its occupation probability under free evolution. These are separate time marginals. Operationally, one could prepare the same state repeatedly and read it once at a chosen time on each trial.

[Maeda et al., Theorem 2.1](https://arxiv.org/pdf/1801.03214#page=6) give the free dispersive estimate from $\ell^1$ to $\ell^\infty$. Their [Lemma 2.4](https://arxiv.org/pdf/1801.03214#page=8) gives the stronger time-summed estimate needed for arbitrary square-summable inputs. Reflecting the line reverses the shift convention. Multiplying our coin by $i$ gives their linear coin with $a=ic$, $b=is$, so $0<|a|<1$ and the extra phase $i^t$ preserves every probability. Thus for some fixed $K$,

```math
\sum_{t\ge0}\|U^t\psi\|_{\ell^\infty_x}^6\le K^3\|\psi\|_2^6 .
```

Since $`p_t\le w\|U^t\psi\|_{\ell^\infty_x}^2`$, Hölder's inequality gives

$$
\sum_{t\ge0}p_t^3\le K^3w^3,\qquad
\frac1T\sum_{t=1}^T p_t\le K w T^{-1/3}.
$$

For a fixed preparation the mean is $o(wT^{-1/3})$. Split off any fixed finite prefix and apply Hölder to the remaining sixth-power tail, which can be made arbitrarily small. For mixed inputs use convexity of the cube on the one-site supremum of the probability, bounded above by the mixture of the individual suprema.

For $M$ freely propagating markers, even initially entangled, the expected number in $S_t$ is the sum of the one-marker marginal probabilities. Each marginal evolves freely. Equivalently one may use a normalized one-particle density matrix and multiply its occupation by $M$. The probability of at least one marker there is bounded by this expected number. Both means are therefore at most $KMwT^{-1/3}$. This argument needs no statistical independence.

### Why the scale is sharp

Prepare a packet for the chosen horizon $T$. Take a unit vector $v$ in the range of $P_+$, put $\delta=\epsilon T^{-1/3}$ for a sufficiently small fixed $\epsilon>0$, and use a single band,

```math
\widehat\psi(k)=\sqrt{\pi/\delta}\,\mathbf{1}_{|k|\le\delta}
\frac{P(k)v}{\|P(k)v\|}.
```

This has norm one with measure $dk/(2\pi)$. For $0\le t\le T$ and $|x-t/2|\le T^{1/3}$ the absolute phase $|t\omega(k)-xk|$ on its support is bounded by $\epsilon+O(\epsilon^3)$, hence at most $\pi/3$. The band vector has real overlap $`\|P(k)v\|\ge1/2`$ with $v$. Fourier inversion along $v$ gives a real part of at least $\sqrt{\delta/\pi}/4$, so each such site has probability at least $\delta/(16\pi)$.

Taking the $w$ sites nearest $t/2$ therefore gives $p_t\ge b_0\min(wT^{-1/3},1)$ at every tick for a constant $b_0>0$. Independent copies give probability $1-(1-p_t)^M$ of at least one marker there. This attains the resource order for nonvanishing coverage. The construction uses a preparation that depends on $T$ and has spatial tails.

## What the clock would have to do

R262 studies a receiver that removes and records arrivals throughout the flight. At its critical deadline $T\sim2XL^3$ with fixed $X>0$, the scale here becomes $h\sim(3X/8)^{1/3}L$. A clock hand using this free walk with equal launch and readout widths $o(L)$ therefore has vanishing probability of landing in the readout window at that deadline. A width proportional to $L$ permits a nonzero limiting probability for a suitably prepared input.

Even with unrestricted preparation, a positive lower bound on mean coverage by free markers requires $Mw=\Omega(L)$ at that deadline. A single correct reading and reliable operation are different requirements. The time marginals give no joint success probability for repeated readings or for writing a record. Extra lanes with a different propagation rule, interactions, resets or a guided clock can change the conclusion. The estimates are for the homogeneous infinite line. A finite-time line experiment carries over to a ring when its occupied support and evolution fit without wraparound. The infinite-time sum has no such general extension.

## Reproduction

[The calculation](clocktest.py) samples the exact trigonometric polynomial for the free step raised to power $T$ on more than $2T$ Fourier nodes. Its coefficients have displacements only from $-T$ to $T$, so in exact arithmetic the samples distinguish every coefficient. A separate real-space evolution checks the two input columns at eight short times. The script then assembles the full window transfer matrices, takes their largest singular values and compares with a weighted Gauss–Legendre discretization of the Airy integral at two orders. The [results](clocktest.txt) check endpoint calculations numerically. The persistence bounds are paper deductions. There are no experimental observations.
