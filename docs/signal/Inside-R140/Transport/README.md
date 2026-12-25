[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R140/Transport/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# How many pairs does a critical clock create in the envelope model?

**Daniel John Murray · Bounded Observer R140 · Conditional analysis**

[Offline check](../../../../papers/signal-2026-12-25/Inside-R140/Transport/check.py) · [Numbers](../../../../papers/signal-2026-12-25/Inside-R140/Transport/check.txt)

The incident packet from R139 selects asymptotically **one eighth** of the vacuum pair count in this channel through its single conjugate coefficient. The best choice of one input and one output selects **$8/\pi^2$**, about 81%. The difference matters when estimating what the source must supply. We use a prescribed classical pump throughout. For earlier work on localized parametric thresholds see [Levkov, Panin and Tkachev](https://arxiv.org/pdf/2004.05179#page=6).

## 1. The exact coefficient on the line

Write $p=A$ and $q=\sqrt3 B$. Use the canonical equations

```math
p_T+p_X=\frac{\rho}{\sqrt3}\mathrm{sech}\,X\,q,\qquad
q_T-\frac13 q_X=\frac{\rho}{\sqrt3}\mathrm{sech}\,X\,p.
```

Let $\beta_T$ map $q(0,Y)$ to $p(T,X)$ when $p(0)=0$. In the pair interpretation $q$ is the creation component. Take $\rho=1/2$ unless indicated. Use characteristic coordinates

$$
u=(X-T)/4,\quad y=(3X+T)/4,\quad
U=Y/4,\quad w=3Y/4,\qquad X=u+y,\quad Y=U+w.
$$

Then $`A_y=\rho\mathrm{sech}\,X\,B`$ and $`B_u=-\rho\mathrm{sech}\,X\,A`$. The impulse at $Y$ can reach the output only for $u\le U$ and $y\ge w$, equivalently $X-T\le Y\le X+T/3$. In this region set

$$
r=u+w,\qquad
z=\frac{\sinh(U-u)\sinh(y-w)}{\cosh X\cosh Y},\qquad
1+z=\frac{\cosh r\cosh(X+Y-r)}{\cosh X\cosh Y}.
$$

The kernel, zero outside, is

```math
K_T(X,Y)=\frac{\sqrt3\rho}{4}\mathrm{sech}\,r\,F(z),
\qquad z(1+z)F''+(1+z)F'-\rho^2F=0,\qquad F(0)=1.
```

**Verification.** For a unit impulse of $q$ the free part of $B$ is $\delta(4y/3-Y)/\sqrt3$. Integration of $A_y$ across $y=w$ gives the factor $\sqrt3\rho/4$ times $`\mathrm{sech}\,r`$. The regular part of $B$ vanishes at $u=U$, so $A_y=0$ there for $y>w$. These data follow also by iterating along characteristics. The bounded coupling gives uniqueness on finite time intervals by the factorial bound on the time-ordered iteration. In the interior,

```math
A_{uy}+\tanh X\, A_y+\rho^2\mathrm{sech}^2X\,A=0.
```

Substitution gives the stated scalar equation since $z_u z_y=-z(1+z)\mathrm{sech}^2X$ and $z_{uy}+(\tanh X-\tanh r)z_y=-(1+z)\mathrm{sech}^2 X$. At $u=U$ the function $z$ vanishes for all $y$, giving the second boundary condition.

At criticality an elementary integral solves the scalar equation,

```math
F(z)=\frac2\pi\int_0^{\pi/2}\sqrt{1+z\sin^2 t}\,dt .
```

Applying four times the scalar differential operator to the integrand gives $-\partial_t(\sin t\cos t/\sqrt{1+z\sin^2t})$, whose integral is zero. Thus $F(z)/\sqrt{1+z}$ is at most one and tends to $2/\pi$ as $z\to\infty$ by dominated convergence.

## 2. The limit controls every mode together

Use $x=X/T$, $y'=3Y/T$ and unitary coordinate changes on the two $L^2$ spaces. The kernel of the transformed $\beta_T/T$ is $K_T(Tx,Ty'/3)/\sqrt3$. The square of the key shape factor is

```math
\mathrm{sech}^2 r\,(1+z)=
\frac{\cosh(X+Y-r)}{\cosh X\cosh Y\cosh r}=D,\qquad
r=T(x+y'-1)/4 .
```

We have $D\le4$ by the addition formula. Inside the triangle $x>0,\ y'>0,\ x+y'<1$, the three arguments $X,Y,-r$ are positive, the point lies in the characteristic region and $D\to4$. Here $z\to\infty$. Outside the triangle and away from its boundary and the coordinate axes, either the kernel is zero or the signs of $X,Y,-r$ are mixed, giving exponential decay of $D$. Three negative signs are impossible since $r=(X+3Y-T)/4$.

For a bound on the whole plane, the characteristic strip $3x-3\le y'\le3x+1$ has fixed vertical width 4. For $x>2$ within it, $r\ge T(x-1)$ and $X+Y-r>0$, so $D\le8e^{-2T(x-1)}$. For $x<-2$ we have $r\le Tx$ and $X+Y-r<0$, hence $D\le8e^{2Tx}$. Together with $D\le4$ on the bounded middle part this dominates the squared kernel by an integrable function independent of $T\ge1$. It also proves finite Hilbert–Schmidt norm at every fixed positive time by retaining the actual $T$ in the tail bounds.

Consequently the rescaled operator converges **in Hilbert–Schmidt norm** to the kernel

```math
\boxed{\displaystyle \mathcal K(x,y')=\frac{1}{2\pi}
{\bf1}_{\{x>0,\ y'>0,\ x+y'<1\}} .}
```

The triangle has area $1/2$, so

$$
\boxed{\lim_{T\to\infty}\frac{\mathrm{Tr}(\beta_T^\dagger\beta_T)}{T^2}
=\frac{1}{8\pi^2}.}
$$

The trace counts the mean quanta in the first family from vacuum. For pair creation with the conserved number difference, the other family has the same count. Adding both counts would double the number of pairs.

On $[0,1]$ the kernel integrates to $1-x$ with prefactor $1/(2\pi)$. The orthonormal cosine basis $\sqrt2\cos((j+1/2)\pi x)$ has eigenvalues $(-1)^j/[\pi^2(2j+1)]$ by integration. Completeness follows by even reflection at zero and odd reflection at one. The operator vanishes on inputs outside $[0,1]$. Hilbert–Schmidt convergence implies operator norm convergence, hence by the singular-value variational principle

$$
\lim_{T\to\infty}\frac{s_j(\beta_T)}T=\frac{1}{\pi^2(2j+1)},\qquad j=0,1,\ldots .
$$

The R139 normalized output window on $[0,T]$ tends in the scaled space to $\mathbf1_{[0,1]}$. The normalized incoming plateau on $[-1,4T/3]$ tends to $\mathbf1_{[0,4]}/2$. The fixed-width tapers and endpoint shifts shrink to zero measure. Integrating over the triangle gives the R139 matrix element divided by $T$ tending to $1/(8\pi)$. This attains the earlier lower-bound slope. Squaring it and dividing by the trace limit gives $1/8$. The leading singular pair instead gives $8/\pi^2$.

**Which number would a detector see?** Let $f$ denote that normalized output and $g$ the normalized input. The following are different quantities even when the probe is empty. Each fraction is a limit for the critical envelope on the line.

| Quantity | Fraction of total pairs |
|---|---:|
| Squared conjugate response between both specified packets, $\lvert\langle f,\beta_T g\rangle\rvert^2$ | $1/8$ |
| Response summed over output modes for the specified input, $`\|\beta_T g\|^2`$ | $1/6$ |
| Vacuum occupation in the specified receiver, $`\|\beta_T^\dagger f\|^2`$ | $2/3$ |
| Maximum vacuum occupation in any single normalized receiver | $8/\pi^2$ |

The middle two limits follow by integrating the squares of $(1-x)/(4\pi)$ and $(1-y')/(2\pi)$ on the unit interval. The specified receiver therefore sees asymptotically $16/3$ times the contribution certified by the one specified input. Occupation is a mean. It gives no click probability without a state and a measurement rule.

## 3. An independent finite model

Use a ring of length $L$ with the sum of all translated copies of $`v(X)=\mathrm{sech}\,X/(2\sqrt3)`$. Retain Fourier indices $-N,\ldots,N$ in each field. In an orthonormal real sine and cosine basis, let $D_N$ differentiate exactly on these modes and $V_N$ be the orthogonal projection of multiplication by the periodized potential. Exponentiate the time-independent matrix

```math
G_N=\begin{pmatrix}-D_N&V_N\\V_N&D_N/3\end{pmatrix},
\qquad U_N(T)=e^{TG_N}.
```

In the complex Fourier basis the multiplication entries are

```math
(V_N)_{mn}=\frac{\pi}{2\sqrt3 L}
\mathrm{sech}\!\left(\frac{\pi(k_m-k_n)}2\right),\qquad k_m=2\pi m/L .
```

To check the integral, shift the contour of $e^{-ikx}/\cosh x$ up by $i\pi$. The two horizontal contributions sum to $1+e^{\pi k}$ times the real-line integral, while the pole at $i\pi/2$ contributes $2\pi e^{\pi k/2}$. The implementation retains the actual index difference without wrapping it. Here the derivative symbol is $ik$ even at the largest retained momentum. A nearest-neighbor centred difference gives $i\sin(kh)/h$ with a second zero at the grid edge, allowing unrelated high-frequency modes to appear nearly stationary.

Since $D_N$ is skew and $V_N$ symmetric, $G_N^\dagger J+JG_N=0$ for $J=\mathrm{diag}(I,-I)$. Thus $U_N$ preserves the canonical difference. With independent bosonic columns $a,b$ and $p=a,q=b^\dagger$, write the first output as $\alpha a+\beta b^\dagger$. In the common vacuum, the contribution to the expected occupation from $a$ vanishes. The identity $\langle b_i b_j^\dagger\rangle=\delta_{ij}$ gives the sum of squared entries of $\beta$. The opposite block has the same squared norm by taking traces of the block identities for $U_N^\dagger JU_N=J=U_NJU_N^\dagger$. The replay checks this equality and a diagonal block identity.

### Order of limits

For each **fixed** $T,L$ the projected off-diagonal blocks converge in Hilbert–Schmidt norm as $N$ increases. To see this, expand the solution by successive conversions with free streaming between them. The one-conversion kernel on the ring is a finite sum over windings of the characteristic strip, each contribution bounded by $`3\|v_{\rm per}\|_\infty/4`$. Its projected version is exactly the two-sided Fourier projection since the free streaming commutes with it. The projected kernels converge in squared integral. Each further time integral applies uniformly bounded strongly convergent projected multiplications and free translations to a Hilbert–Schmidt operator. Convergence there follows by finite-rank approximation and dominated convergence. Iteration on a bounded time interval costs at most a constant times $`(T\|v_{\rm per}\|_\infty)^j/j!`$ after the first conversion. Summing gives the claim.

Then enlarge the ring at fixed $T$. In a lifted characteristic strip all conversion positions lie within $T$ of the output. For $L>4T$ there is at most one lift for each pair of endpoints. On fixed bounded windows the translated potential copies go uniformly to zero. For the tails, the first conversion is bounded by a constant times $\exp[-\max(0,|X|-T)]$ in the central cell because the distance to the nearest copy can decrease by at most $T$. The later conversions can again be summed with a uniform factorial bound. The strip width is $4T/3$. This gives integrable domination even near the seam and convergence to the line count. The large-$`T`$ result in section 2 takes these continuum and volume limits first. No long-time claim is made for a fixed ring.

## 4. Numerical comparison

Run **python -B check.py** with NumPy. The line quadrature uses $X=r+a$, $Y=r+(T-a)/3$, $`0<a<T`$, with Jacobian $4/3$. The omitted $r$ tails beyond $[-T-18,18]$ are exponentially small. It integrates the bounded factor $F(z)/\sqrt{1+z}$ directly. The replay combines two midpoint grids and refines again at $T=12$. The matrix calculation uses scaled Taylor expansion and squaring. Its normalized packet projections use the R139 seventh-degree tapers. These floating-point comparisons are checks on the argument.

| $T=12$, ring length 64 | Largest $k$ | Specified amplitude | Mean pairs | Largest singular value |
|---|---:|---:|---:|---:|
| $N=32$ | 3.142 | 0.944069 | 2.926727 | 1.663479 |
| $N=64$ | 6.283 | 0.940546 | 2.937657 | 1.663598 |
| $N=128$ | 12.566 | 0.940138 | 2.942617 | 1.663598 |
| $N=256$ | 25.133 | 0.940138 | 2.945040 | 1.663598 |
| Line kernel | Unbounded | 0.940138 | 2.947431 | — |

At the same upper momentum of 12.566, lengths 48, 64 and 80 give counts from 2.942614 to 2.942622. At $T=40$ the line count is 23.902271. At $T=128$ it is 219.046248, or 0.0133695 after division by $T^2$, against the limiting 0.0126651. Convergence of a smooth packet can hide a slower approach of the full count.

### Why a tail persists

At fixed positive $T$, the line kernel as a function of $Y$ jumps at both edges of its strip. The magnitudes are $3v(X-T)/4$ and $3v(X)/4$. Projecting **only the exact input** to $|k|\le K$ loses

```math
\frac{1}{\pi K}\,2(3/4)^2\int v(X)^2\,dX+o(K^{-1})
=\frac{3}{16\pi K}+o(K^{-1})
```

of the total count. Indeed Fourier transformation of the derivative gives the two jump terms and a square-integrable interior derivative. The latter is square-integrable because $T$ is fixed, $z$ and its derivatives are bounded on the strip, and $`\mathrm{sech}\, r`$ decays. After division by $ik$ its tail contributes $O(K^{-2})$ in squared norm. The cross term between jumps oscillates at their fixed separation $4T/3$, giving $O(K^{-2})$ by integration by parts. The displayed leading term follows from integrating the two squared jump terms with measure $dk/(2\pi)$. This is a comparison for the projected line solution. For the separate finite generator the observed products of cutoff and missing count run from 0.06504 to 0.06008, close to $3/(16\pi)=0.05968$.

There is also a short-time distinction. On the line $z\to0$ uniformly as $T\downarrow0$ since $U-u=(T-a)/3$ and $y-w=a$. Using the same Jacobian gives $\mathrm{Tr}(\beta_T^\dagger\beta_T)/T\to1/8$. Every fixed matrix instead gives a pair count of order $T^2$ at short time because its off-diagonal block starts at zero with finite derivative. An unlimited momentum range changes this limit.

## 5. A distribution for ideal vacuum counting

What if both independent input families are in vacuum, the stated linear transformation is exact and a number measurement collects every quantum in the first output family? Let $N_T$ be that random count. In a finite basis, rotate the outputs to diagonalize $\beta\beta^\dagger$. Since $\alpha\alpha^\dagger=I+\beta\beta^\dagger$, the input combinations in different rows are orthogonal within each family. After normalization each row reads

```math
c_j=\sqrt{1+s_j^2}\,a_j+s_j b_j^\dagger .
```

The rotated vacuum inputs are independent. The squared norm of $c_j^\ell$ acting on the vacuum is $\ell!s_j^{2\ell}$, the factorial moment of its output count. The resulting generating function is $1/[1+s_j^2(1-z)]$, first by the binomial expansion near $z=1$, then by continuity and analytic continuation on $`0<z<1`$. Thus the rows give independent geometric counts. The summable means allow the limit to countably many modes.

The nonnegative sequences $s_j^2/T^2$ converge in sum norm to $\mu_j=1/[\pi^4(2j+1)^2]$. Indeed each finite initial segment converges term by term, and the total converges to the sum of the limiting sequence by Hilbert–Schmidt convergence. For $s\ge0$, put $z=\exp(-s/T^2)$ and take the product over rows. The log terms are controlled by $`s\,s_j^2/T^2`$. It follows that

$$
\lim_{T\to\infty}\mathbb E e^{-s N_T/T^2}
=\prod_{j=0}^\infty(1+s\mu_j)^{-1}
=\mathrm{sech}\left(\frac{\sqrt s}{2\pi}\right).
$$

For the last identity, the even polynomial $[(1+x/(2n))^{2n}+(1-x/(2n))^{2n}]/2$ tends to $\cosh x$. Its constant term is one and its roots are $`\pm i\,2n\tan((2j+1)\pi/(4n))`$ for $`0\le j<n`$. Pair roots and pass to the limit in the logarithms using $\tan t\ge t$ on that range.

The count has persistent fluctuations. Its variance is $\sum_j(s_j^2+s_j^4)$. Dividing by $T^4$ gives the limit $\sum_j\mu_j^2=1/(96\pi^4)$, also obtained by integrating the square of the kernel $(1-\max(x,y))/(4\pi^2)$ of $\mathcal K^\dagger\mathcal K$ on the unit square. Thus **variance divided by squared mean tends to $2/3$**. A typical run need not be close to its mean. These distributional statements require the ideal vacuum and linear dynamics. The derivative inequality alone cannot supply them.

These results concern the specified mixed envelope. A physical field may have a finite validity range, a different high-frequency interaction or a depleted source. The calculation does not transfer the full count to a closed quantum clock or exchange the weak-clock and long-time limits.
