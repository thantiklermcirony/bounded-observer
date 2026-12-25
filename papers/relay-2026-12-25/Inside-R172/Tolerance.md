# What remains true at finite error?

**R172 · Quantitative tests** · [Main theorem](Record.md) · [Rational bound](tolerance.py) · [Numbers](tolerance.txt) · [Simulated early reads](chain.txt)

Suppose a device produces the right record on almost all trials, close to the claimed speed limit. Can arbitrary hidden dynamics then explain its intermediate record probabilities? The following bounds are uniform over the Hilbert space dimension for fixed $d$. They can become weak for many steps.

## 1. A directly falsifiable inequality

Keep the launch, projection and exact lower moment zeros of [the theorem](Record.md). Allow success probability $F<1$. Write $X=(H-E_0)T/(\pi\hbar)$ and suppose its active spectrum lies in $[0,d]$. For any complex polynomial $p$ of degree below $d$,

```math
 |\langle a,e^{i\pi X}p(X)a\rangle|
 \le \sqrt{1-F}\,\|p(X)a\|.
```

Indeed $p(X)a$ lies in the complement of the target. The sign witness $A_d(x)=\prod_{j=1}^{d-1}(j-x)/j$ has magnitude at most one on this interval. On $[k,k+1]$, bound the undivided factors to the left by $k!$ in product and the others by $(d-1-k)!$. Put $R_d=A_d\sin(\pi x)$. Then

$$
 0\le \langle R_d(X)\rangle_a\le\sqrt{1-F},\qquad
 F\le1-\langle R_d(X)\rangle_a^2.
$$

A measured spectrum carrying weight between the asserted grid levels can contradict a claim of perfect completion. For points at least $\rho>0$ away from all integers, the assigned probability is at most $\sqrt{1-F}/\min R_d$ over that closed region. Use actual spectral weights. A list of possible eigenvalues cannot substitute for them.

## 2. A cost for different payload energies

Use a fixed shared interval $[E_0,E_0+W]$ with $W>0$ for all launches. Rescale $X=d(H-E_0)/W$ and compare with the time $`T_*=\pi\hbar d/W`$. Suppose a normalized launch succeeds at time $T$ with probability at least $1-\eta$. Put

$$
 \delta=\sqrt{\eta}+\tfrac12|WT/\hbar-\pi d|.
$$

After subtracting the middle energy as a global phase, the norm change between $T$ and $`T_*`$ is at most the second term by the scalar exponential inequality. Thus the leakage amplitude at $`T_*`$ is at most $\delta$. The bounds in §1 hold there with $\delta$ on the right.

Construct a real polynomial $A$ interpolating $(-1)^j(j-d/2)$ at $j=0,\ldots,d$. Its degree is at most $d-1$ because the top finite difference vanishes by the binomial mean. Choose $B$ of degree at most $d-2$ with $\pi B(j)=(-1)^j-A'(j)$ at the interior integers. Use $B=0$ if there are none. Define

```math
 D(x)=x-d/2-A(x)\cos(\pi x)-B(x)\sin(\pi x),\quad
 C_d=\|A\|_\infty+\|B\|_\infty+\sup_{[0,d]}\frac{|D(x)|}{R_d(x)} .
```

Use limiting values at the zeros. $D$ vanishes at each grid point and its derivative vanishes at each interior grid point. These are precisely the orders needed to make the ratio bounded. Apply the polynomial test to $A$ and $B$ and bound the absolute residual by the last term times $R_d$. It follows that

$$
 \left|\langle H\rangle_a-E_0-W/2\right|\le (W/d)C_d\delta.
$$

For two eligible launches the difference between their mean energies is at most twice this quantity. Given $QH^kJ=0$ for $`k<d`$ and a uniform success guarantee, the same bound applies to the spectral diameter of $J^\dagger HJ$ by testing its extremal vectors.

The [rational calculation](tolerance.py) bounds the constants without a floating-point maximization. On the half-unit cell around $j$, $|\sin(\pi x)|\ge2|x-j|$. Every other numerator factor in $A_d$ is at least $|j-r|-1/2$ in magnitude. Bound $|D|$ using its first derivative on the two end cells and half its second derivative times squared distance on interior cells. The program sums absolute Taylor coefficients on each cell for the polynomials and their derivatives, with $3<\pi<22/7$. For $d=4$ a conservative $C_4\le295$ suffices. At exact nominal width and failure probability at most $10^{-8}$, a mean-energy spread greater than **1.475%** of $W$ would violate those premises. At $d=12$ the same estimate is vacuous. Sharp constants remain open.

## 3. The intermediate record also has a stability test

Let $`s=t/T_*`$, $z=e^{-i\pi s}$ and $c=((1-z)/2)^d$. Interpolate $g(x)=e^{-i\pi sx}-c e^{-i\pi x}$ at all grid points by $P$. Again the top finite difference vanishes, this time by $(z-1)^d=c(-2)^d$. Define

$$
 L_{d,s}=\sup_{[0,d]}\frac{|g(x)-P(x)|^2}{R_d(x)}.
$$

This is finite by vanishing to at least the first order before squaring. Since $QP(X)a=0$, the residual estimate gives

```math
 \|Qe^{-i\pi sX}a-cQe^{-i\pi X}a\|\le\sqrt{L_{d,s}\delta}.
```

The square root of the measured success probability differs from $|c|$ by at most $\sqrt{L_{d,s}\delta}+|c|\delta$. As in §2 the useful precision depends on $d$. This controls imperfect arrival and small width mismatch. It retains **exact** forbidden transitions. Arbitrarily weak direct writes, an unmeasured spectral tail, time-dependent drives, or an environment omitted from the Hamiltonian require separate analysis. None of these inequalities assumes a finite-dimensional implementation of an actual relativistic field.
