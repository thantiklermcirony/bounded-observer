# Retaining a record with fewer clock levels

[Main result](README.md) · [Numerical checks](check.py)

For fixed precision, spectral width and circuit size, a logarithmic number of clock **levels** in the desired duration suffices. The lower bound below is in occupied energy levels of a closed apparatus. The gate-conjugated path of the main result has exactly as many occupied levels as sites. The upper bound is an existence proof for static coefficients chosen once. The reading can occur at any time in the guaranteed interval.

## 1. Why a fixed finite device must return

Suppose the initial pure state, including any purifying reference, occupies $d$ distinct energy levels. Suppose a fixed success effect is zero at launch and has probability at least $1-\epsilon$ throughout $[a,b]$, $`0<a<b`$ and $\epsilon<1/2$. The survival probability must then be at most $\epsilon$ throughout that interval.

Choose one occupied energy as the phase reference. At times $\ell a$, $0\le\ell\le8^{d-1}$, place the $d-1$ relative phases in boxes of side $2\pi/8$ on their torus. Two visits share a box. Their time difference is at least $a$ and at most $8^{d-1}a$. Every relative phase at that difference is within $\pi/4$ of zero. The survival amplitude, a convex combination of these phases as unit complex numbers, has modulus at least $1/\sqrt2$. Thus

$$
d>1+\log_8(b/a).
$$

A complementary bound depends on the spectral weights $p_j$. Average the survival probability against $`(1-|t|/b)_+/b`$. The off-diagonal terms have nonnegative Fourier factors $\mathrm{sinc}^2((E_j-E_k)b/2)$, with $`\mathrm{sinc}\,x=\sin(x)/x`$. The diagonal contributes $\sum_j p_j^2$. Since survival is even, at most one for $`|t|<a`$ and at most $\epsilon$ on $a\le|t|\le b$,

$$
\frac1d\le\sum_j p_j^2
\le\epsilon+(1-\epsilon)(2a/b-a^2/b^2).
$$

These statements concern distinct energies. Ancillas and work registers can contribute levels in an apparatus beyond the conjugated clock construction.

## 2. A logarithmic upper bound at fixed precision

Let $N\ge1$ be the number of gates, $\Omega>0$ the half-width budget, $0<\epsilon<1$ and $W>0$. Choose

```math
a=\frac{N\log 16+\log(16/\epsilon)}{\Omega},\quad
G=2+\left\lceil 16\Omega \sqrt{N}\, W/\sqrt{\epsilon}\right\rceil,\quad
D=\left\lceil\max\{32N^2,\ (512N/\epsilon)\log(4G)\}\right\rceil .
```

**Claim.** There exists a clock of at most $D$ sites with failure probability at most $\epsilon$ at every time in $[a,a+W]$. One can keep the smaller of this bound and the exact lattice construction at the same $a$.

Begin with the finite spectral probability measure $\mu$ of Section 4 of the [main result](README.md) using error $\epsilon/16$. Its support lies in $[-\Omega,\Omega]$. Let $v(x)$ be the real column vector of the first $N$ orthonormal polynomials, in increasing degree beginning with one. In the energy representation the initial state is the constant polynomial and the first $N$ sites correspond to these polynomials. Hence

```math
u(t)=\int v(x)e^{-itx}\,d\mu(x),\qquad
\|u(t)\|\le\sqrt{\epsilon}/4
\quad (a\le t\le a+W).
```

Put $`\ell(x)=\|v(x)\|^2`$. Its $\mu$ average is $N$. Sample $D$ independent energies $x_s$ from the probability measure

$$
d\lambda(x)=\tfrac12(1+\ell(x)/N)d\mu(x),
\qquad w(x)=\frac{2N}{N+\ell(x)}.
$$

Here $w=d\mu/d\lambda$. Write $`z(x)=\sqrt{w(x)}\,v(x)`$. Then $`\|z\|^2\le2N`$, $E_\lambda zz^\top=I$ and $`\|w v\|\le\sqrt N`$ by the arithmetic-geometric mean inequality. Form

$$
B=D^{-1}\sum_s z(x_s)z(x_s)^\top,\qquad
c(t)=D^{-1}\sum_s w(x_s)v(x_s)e^{-itx_s}.
$$

The candidate spectral law puts mass $w(x_s)/(D B_{00})$ at each sampled point, combining duplicates. When $B$ is invertible, the squared norm of its early-site projection is

$$
\widetilde q_N(t)=\frac{c(t)^\dagger B^{-1} c(t)}{B_{00}}.
$$

Indeed the polynomials in $v$ span the degree-less-than-$`N`$ space for the new measure with Gram matrix $B/B_{00}$ and inner products $c(t)/B_{00}$. The projection formula follows by solving the normal equations. Orthogonalizing under the new law then gives a tridiagonal path as before. An upper bound below one precludes a path exhausted entirely by the first $N$ sites.

### Simultaneous control

First $`E\|B-I\|_F^2\le 2N^2/D`$, using independence and $`E\|z\|^4\le2N E\|z\|^2`$. By Markov's inequality the probability of $`\|B-I\|>1/2`$ is at most $8N^2/D\le1/4$.

At a fixed $t$, $E c(t)=u(t)$ and $`E\|c(t)-u(t)\|\le\sqrt{N/D}\le\sqrt{\epsilon}/16`$ by independence. Replacing one sampled energy can change $`\|c(t)-u(t)\|`$ by at most $2\sqrt N/D$. The bounded-differences inequality therefore gives

```math
\Pr\{\|c(t)-u(t)\|>\sqrt{\epsilon}/8\}
\le \exp[-D\epsilon/(512N)] .
```

For completeness, reveal the independent samples successively and use the martingale of conditional expectations of that norm. Each centered increment has conditional range length at most $2\sqrt N/D$. A centered variable in an interval of length $r$ has log moment-generating function bounded by $s^2r^2/8$ since its second derivative is a tilted variance at most $r^2/4$. Iteration and exponential Markov optimization give the displayed bound.

Use a grid of at most $G$ points, including the two endpoints, with spacing at most $\sqrt{\epsilon}/(16\Omega\sqrt N)$. The probability of failure at any grid point is at most $1/4$. Both $c$ and $u$ have derivative norm at most $\Omega\sqrt N$ by the pointwise weighted bound. The discrepancy from the nearest grid value increases by at most $\sqrt{\epsilon}/8$ between samples. Thus with probability at least $1/2$, simultaneously over the full interval,

```math
B\succeq I/2,\quad
\|c(t)-u(t)\|\le\sqrt{\epsilon}/4,\quad
\widetilde q_N(t)\le 4\|c(t)\|^2\le\epsilon .
```

Any such realization fixes one finite time-independent Hamiltonian. Sampling is a design argument. There is no stochastic scheduling or resampling during operation. The reduced law can require nonzero diagonal clock terms. Its static coefficients can depend on the chosen horizon. This proof gives no efficient hardware synthesis or uniform tolerance to perturbations of fixed nonzero size as $W$ grows. Section 6 of the [main result](README.md) explains that limitation.
