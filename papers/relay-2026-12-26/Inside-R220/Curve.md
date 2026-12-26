# The transition between counting and comparison

**R220 · A continuous limit with a finite-support optimizer**

[Guide](README.md) · [Exact blocks](Reference.md) · [Rate theorem](Gap.md)

Use the hopping port of [Return](Return.md) with $Nd^2\to\lambda\in(0,\infty)$, $\sigma=\sqrt{Np}$, $\eta=\eta_n$, $a=\sqrt{\eta\lambda}$, $v=e^{-\lambda/2}$ and $\phi$ the standard normal density. Here $0<\eta<1$. Measure the reference number in units of the fluctuations $\sigma$.

For a probability measure $\nu$ on $[0,\infty)$ put

```math
 f=\phi*\nu,\qquad H(x)=\tfrac12[f(x-a)+f(x+a)],\qquad
 W(\nu)=\int_{\mathbb R}\sqrt{H(x)^2-v^2 f(x)^2}\,dx.
```

For a reference allowance $b\sigma$ with $0\le b<\infty$ the limiting optimum of (3) is

```math
 V(b)=\max_{\nu:\int y\,d\nu(y)\le b}W(\nu). \tag{6}
```

Every optimizer for finite $b$ is supported on a finite set, although this set can depend on $b$. Thus a fixed finite comparison on this scale can in principle be designed using a superposition of finitely many reference numbers. We do not claim a universal upper bound on the required number of atoms.

## Convergence

Consider weights with $J/\sigma$ converging weakly to $\nu$. Make each count law into a step density on bins $[(k-Np)/\sigma,(k+1-Np)/\sigma)$. For $j\le K\sigma$, the mean in these units for $j+\mathrm{Bin}(N-j,p_b)$ is $j/\sigma\pm a+o(1)$ uniformly, up to relabeling settings. The variance tends to one uniformly. For the $C$ term the shift from $p_c-p$ vanishes since $N|p_c-p|=O(1)$, and $s^{N-j}\to v$ uniformly there.

The binomial step densities converge in absolute integral to the corresponding unit Gaussians shifted by these means. In detail, for a binomial of size $L$ with probability $q$ and standard deviation $w$ in this range, both $Lq$ and $L(1-q)$ diverge uniformly. On $|k-Lq|\le Rw$, Stirling's formula gives log mass $-\log(w\sqrt{2\pi})-(k-Lq)^2/(2w^2)+o(1)$ uniformly for fixed $R$. The cubic remainder is bounded by a constant depending on $R$ times $(Lq)^{-1/2}+(L(1-q))^{-1/2}$. Outside, Chebyshev controls the mass uniformly as $R$ grows. Rescaling and replacing the bin by its endpoint on compact intervals leaves a vanishing error.

Average first on $j\le K\sigma$ and bound the remainder by tightness. Gaussian mixtures of the scaled $J$ converge pointwise by weak convergence and then in absolute integral since each density has integral one. Thus the step densities of $H_k,C_k$ converge in absolute integral to $H,vf$. Writing the square root as $\sqrt{H+vf}\sqrt{H-vf}$ gives convergence of its integral by Cauchy–Schwarz and $(\sqrt x-\sqrt y)^2\le |x-y|$ for nonnegative arguments. The same argument gives weak continuity of $W$.

The bounded-mean class is weakly compact by tightness and lower semicontinuity. Extracting subsequences of optimizers gives the upper limit in (6). Conversely for $Y$ with law $\nu$ take $J=\min(N,\lfloor\sigma Y\rfloor)$. This respects the budget and gives the required weak limit. The same result holds for varying allowances with ratio tending to $b$ by rescaling $Y$ down as necessary for $b>0$ and using $J=0$ for $b=0$.

## No reference

For $b=0$ the only distribution is a point at zero. With $Z$ standard normal,

```math
 V(0)=e^{-a^2/2}\,\mathbb E\sqrt{\cosh^2(aZ)-e^{-(1-\eta)\lambda}} .
```

It strictly exceeds the limit for counting alone, since the integrand after the prefactor strictly exceeds $|\sinh(aZ)|$ before that prefactor. The counting integral is $2\Phi(a)-1$. It is strictly below $\sqrt{1-v^2}$ by the next argument.

## Why finitely many reference numbers suffice in the limit

For any $\nu$, $H\ge e^{-a^2/2}f$ by the Gaussian shift identity and $\cosh\ge1$. Thus $vf/H\le e^{-(1-\eta)\lambda/2}<1$. The integrand is the perspective of the strictly concave function $\sqrt{1-z^2}$. Jensen bounds $W$ by $\sqrt{1-v^2}$, with equality only for $H=f$. That equality is impossible since it requires $(1-\cos(at))\widehat f(t)=0$ around $t=0$ where $\widehat f$ is continuous and nonzero. By taking $\nu$ uniform on $[0,2b]$ as $b$ grows, the absolute integral of $H-f$ tends to zero by translation of the uniform law and convolution. The cap is therefore approached.

Concavity under mixing implies $V$ is concave in $b$. It is nondecreasing and always strictly below its supremum, so every supporting slope at interior $b$ is strictly positive, and an optimizer must spend the entire budget. Fix such an optimizer and slope $\rho$. Write $L(x)=\sqrt{H(x)^2-v^2 f(x)^2}$ and

```math
 G(y)=\int_{\mathbb R}\left[
 \frac{H(x)}{L(x)}\,\frac{\phi(x-y-a)+\phi(x-y+a)}2
 -\frac{v^2 f(x)}{L(x)}\phi(x-y)\right]\,dx .
```

Mixing an infinitesimal mass at $y$ into $\nu$ gives derivative $G(y)-W(\nu)$. Differentiation under the integral follows from the uniform ratio bound above along the mixture and integrable Gaussian components. The supporting inequality gives

$$
 G(y)\le V(b)+\rho(y-b),\quad y\ge0 .
$$

Its two sides have equal integrals against $\nu$ by direct substitution. Equality therefore holds throughout the support by continuity. The two coefficient functions in the integral are bounded by the same ratio bound. Hence $G$ is bounded on the real axis and real analytic, since Gaussian convolution extends to complex arguments by domination on compact sets. The positive slope forces the equality set into a compact interval, and the difference from the line cannot vanish identically. An analytic function has only finitely many zeros there unless identically zero. This proves finite support. The argument relies on $\eta<1$ and is not asserted for the single stored mode of [Bandwidth](Bandwidth.md).

## The finite-budget optimizer is unique

Suppose two laws give equality in concavity of $W$ for a mixture with strictly positive weights. By strict concavity of the unit semicircle and positivity of the densities, equality of the integrated perspectives requires $H_1/f_1=H_2/f_2$ everywhere by continuity. The function

$$
 Q(x)=f_1(x+a)f_2(x)-f_2(x+a)f_1(x)
$$

then satisfies $Q(x)=Q(x-a)$. It vanishes at infinity, so it is identically zero. Thus $f_1/f_2$ is positive periodic. For finite Gaussian mixtures the leading term at positive infinity comes from the largest atom. A bounded periodic ratio bounded away from zero forces the largest locations to coincide. The ratio then has a limit, so it is constant. Normalization and injectivity of Gaussian convolution (its Fourier transform never vanishes) identify the same law.

Two different optimizers at the same budget would give just such an equality. Optimizers at distinct budgets have different means and force a strict inequality for any interior mixture. Hence $V$ is strictly concave. For $b>0$ there must be an atom at zero, since translating a strictly positive minimum left would preserve $W$ while underspending. There must also be a positive atom since the budget is spent. At that interior contact point every supporting slope equals $G'(y)$, proving differentiability of $V$ on $(0,\infty)$.

The discrete critical regime here holds $b=M/\sigma$ finite. [Sharp](Sharp.md) examines much larger budgets on the scale $`m_*`$. Its continuous limiting shape concerns that different scaling.
