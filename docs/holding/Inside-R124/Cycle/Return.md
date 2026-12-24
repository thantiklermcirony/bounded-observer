[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Cycle/Return.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Which histories survive a compact clock?

[Clock, local gates and one active passage](README.md) · [Finite tests](../../../../papers/records-2026-12-25/Inside-R124/Cycle/check.py) · [Lean arithmetic](../../../../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean)

A compact clock can have an unbounded positive spectrum. Cutting that spectrum to a finite set changes what exact data can say about the material history. Here are two opposite results and a construction of **exact clock return** in a finite code. A revival of source interference requires less.

Throughout use the same reduced Einstein branch and gate dressing as in the [main paper](README.md). For a fixed positive kinetic momentum $P$, scale interval $[a_i,a_f]$, and nonnegative bounded material load $\mu(a)$ the real phase is

```math
 \Phi_\mu(P)=C\int_{a_i}^{a_f}\sqrt{P+\mu(a)}\,da,\qquad C=2\sqrt{3/\kappa}.
```

A scalar phase common to the entire code is immaterial. A comparison of different laws requires the same boundary unitary, kinetic operator, clock representation and interval.

## 1. An infinite ladder of phases suffices, even after phase wrapping

If two endpoint propagators coincide up to a scalar on **any unbounded sequence** of positive kinetic eigenvalues, their load distributions under $da$ coincide. The converse holds for every momentum. In particular one eigenphase ladder of a compact clock is enough. No continuum of momenta or measured derivative is required.

Indeed the phase difference is $O(P^{-1/2})$ by rationalization. Therefore the scalar ratio is 1 and all sufficiently high samples of the real phase difference are exactly zero. Divide by $C\sqrt P$ and write $z=1/P$. The difference now has the power series at zero

```math
 \sum_{k=1}^\infty {1/2\choose k} z^k
   \int (\mu^k-\widetilde\mu^k)\,da .
```

Bounded loads ensure convergence in a neighborhood of zero. The zeros accumulate there, so every moment agrees. The zeroth moments are the common interval length. Polynomial approximation on a common compact range gives equality of the two pushforward measures. Conversely all integrals of continuous functions of the load agree. For continuous spectral support, use the same reasoning at support points because both phase functions are continuous.

This result needs arbitrarily accurate data arbitrarily far out in the spectrum. With fixed absolute uncertainty the phase difference itself eventually falls below the error. No stable reconstruction procedure with finite resources follows.

## 2. Finite spectral data can hide different distributions exactly

Fix $N$ distinct positive momenta $P_i$. On an interval where a smooth positive baseline $\mu$ increases strictly, the differential of the vector of $N$ phases in a direction $b$ has components

```math
 \int g_i(a)b(a)\,da,\qquad g_i(a)=\frac{C}{2\sqrt{P_i+\mu(a)}} .
```

These gradients are linearly independent there. A vanishing combination on the range of $\mu$ extends by real analyticity to all positive load values. Expanding at infinity gives a Vandermonde system in the distinct $P_i$, with nonzero binomial coefficients. Hence the combination was trivial.

Choose a nonnegative smooth cutoff $\chi$ supported strictly within that interval, positive on an open part. Take perturbations $b_i=\chi g_i$. Their phase Jacobian is the positive definite Gram matrix. Add an independent smooth bump $b_{N+1}$ there. The implicit function theorem produces a nonconstant one-parameter curve of arbitrarily small perturbations with **all $N$ real phases unchanged**, before exponentiation. Choose support where the baseline slope is bounded below by a positive constant. Small perturbations preserve strict increase there. Two distinct increasing profiles with fixed orientation cannot have identical distributions on that interval because their ordered quantiles would agree. The rest of the profiles are identical, so their total distributions differ. Strict pressure and sound margins, when initially present, survive small changes in two derivatives.

## 3. Constructing an exact return for any finite spectral code

Suppose a first operation leaves arbitrary real phases $\phi_i$ on a finite list of kinetic levels, with a common material endpoint load $`P_*>0`$ and zero first and second derivatives. This includes either reflected history at the end of the example in the main paper. Can a further, positive material load undo those phases even though expansion never reverses?

**Yes on the selected finite code, with arbitrarily long additional expansion allowed.** For $N=1$ there is nothing to do. For $N>1$ choose an added interval $a=A+Lt$ with $t\in[0,1]$, $L\ge A>0$. Let

```math
 \mu(a)=P_* v(t),\qquad v_0(t)=1+10^{-3}t^3(1-t)^3 .
```

All perturbations below are supported inside a closed subinterval of $(0,1/2)$ where $v_0$ increases strictly. Define the vector of *relative* phase rates, components $i=2,\ldots,N$,

```math
 G_i(v)=C\int_0^1\left(\sqrt{P_i+P_*v(t)}-\sqrt{P_1+P_*v(t)}\right)\,dt.
```

The added relative phase vector is $L G(v)$. The gradients are differences of the preceding independent functions, now with a factor $`P_*`$. Choose $N-1$ smooth directions $b_j$ by the same Gram construction on this subinterval. Write $v=v_0+b(t)\cdot x$ and $J=DG(0)$ in these coordinates. Its smallest singular value $\sigma$ is positive.

### Material check

For the density $\rho(a)=a^{-4}\mu(a)$ with conserved number density $a^{-3}$, put $`r=a\mu'/P_*`$ and $`s=a^2\mu''/P_*`$. The pressure is proportional to $(v-r)/3$ and the frozen squared sound speed is
$$
 c_s^2=\frac{4v-4r+s}{3(4v-r)} .
$$
For $L\ge A$ we have $a/L\le2$. The baseline has $v_0\ge1$, $`2\|v_0'\|_\infty<1/2`$ and $`4\|v_0''\|_\infty<1/2`$ by differentiation. Choose the parameter ball small enough to retain $v\ge1$, $`2\|v'\|_\infty\le1/2`$ and $`4\|v''\|_\infty\le1/2`$. There is positive value slack on the compact support. These bounds imply $`0<p<\rho`$ and $`0<c_s^2<1`$ by [elementary inequalities](../../../../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean). They persist under stretching the interval. The appended law matches the two endpoint derivatives and extends as a constant load after the interval.

### One sufficient length

On that ball take an upper bound $H$ on the norm of the second differential of $G$. For example, with the Euclidean norm on the finite parameter and output spaces,

```math
 H=\frac{C P_*^2\sqrt{N-1}\sup_t\|b(t)\|^2}{2(\min_i P_i+P_*)^{3/2}}
```

suffices by twice differentiating. Take any parameter radius $\eta>0$ inside the material bounds with $H\eta\le\sigma/2$. Then the image contains the ball of radius $\sigma\eta/2$ about $G(0)$. Indeed for any target $y$ in that ball the iteration $x\mapsto x+J^{-1}(y-G(x))$ maps the closed parameter ball into itself with Lipschitz constant at most one half.

Choose
$$
 L\ge\max\left(A,\frac{2\pi\sqrt{N-1}}{\sigma\eta}\right).
$$
Round each coordinate of $`L G(0)+(\phi_i-\phi_1)_{i>1}`$ to a nearest multiple of $2\pi$. The rounding error has norm at most $\pi\sqrt{N-1}$. Dividing that correction by $L$ puts the required phase-rate target inside the guaranteed ball. The resulting smooth matter profile therefore makes the whole propagator scalar on the chosen code, including all degeneracies and any inert reference. The two reflected histories need a single common appendage because their phases already coincide.

The length can be extremely large. Nearby momenta can make this Gram matrix very poorly conditioned. The profile depends on the code and desired phases. An error $\epsilon$ in the relative rates incurs an error $L\epsilon$ in the final relative phases. This construction does not promise that the clock avoids additional passages on its way back, that a separate permanent record can remain while its entire complement is restored, or that an unknown material law naturally performs this tuning.

### An explicit length that corrects any two-line phase

Take the four-lap clock, $P_1=\pi/2$, $P_2=\pi$, $\kappa=3$ and $`P_*=1`$. Choose $v=1+x t^3(1-t)^3$ with $0\le x\le1/10$. For $u=t(1-t)\in[0,1/4]$ the bump derivatives are $3u^2(1-2t)$ and $6u-30u^2$. Their magnitudes are at most $3/16$ and $3/8$, respectively, so the same pressure and sound conditions hold. With $R_i=\sqrt{P_i+v}<3$ the positive magnitude of the rate derivative is

```math
 -G'(x)=\int_0^1 t^3(1-t)^3\,\frac{P_2-P_1}{R_1R_2(R_1+R_2)}\,dt
 >\frac{1}{140\cdot36}.
```

Here $P_2-P_1>3/2$, the denominator is less than 54 and the bump integral is $1/140$. At any $L\ge\max(A,320000)$ the range of total phase corrections therefore exceeds $L/50400>2\pi$. One knob suffices to return the entire two-line code for any preexisting relative phase. A monotone bisection finds the needed $x$ to arbitrary accuracy. This length is a sufficient bound only.

## 4. A short exact arithmetic example

Take the four-lap dressing of the main paper, $\kappa=3$, and three consecutive positive lines $P_n=\pi n/2$, $n=1,2,3$. Use a constant load $\mu=(\pi/2)(241/720)$. Set $c=\sqrt{\pi/1440}$. Then

```math
 \sqrt{P_n+\mu}=c\,(31,41,49)_n .
```

After $\Delta a=\pi/(2c)$ each line acquires an odd multiple of $\pi$ and the full state returns with a minus sign. The arithmetic $720n+241=31^2,41^2,49^2$ respectively is checked in [Lean](../../../../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean) and [Python](../../../../papers/records-2026-12-25/Inside-R124/Cycle/check.py). This small code has poor time resolution. It is a separate example of an exact return.

An infinite unbounded code cannot have such a return for a complete arithmetic ladder on any interval of positive length with bounded nonnegative load. The phase is strictly increasing in $P$, while its increment between adjacent ladder sites is positive and eventually less than $2\pi$. Thus two successive high sites cannot both equal the same scalar after exponentiation.
