[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Stencil.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How changing the grid can change the material verdict

**A constructive challenge to the [scalar selection](Scalar.md) · 21 December 2026**  
[Guide](README.md) · [Code](../../collection/Quantum-Slice/stencil.py) · [Output](../../collection/Quantum-Slice/stencil.txt) · [After reduction](Tilt.md)

The nearest-neighbour scalar calculation excludes a nonlinear example. How much of this is a property of the particular spatial derivative? The answer is large enough that any inference about nature needs a separate physical argument for the regulator.

## 1. Count the powers before taking a limit

Keep the three-dimensional centred scalar setting of [Scalar](Scalar.md) and use fixed finite radii with real weights $c_j$ on the positive side, $c_{-j}=-c_j$, $2\sum_{j>0}j c_j=1$. Do not add counterterms. In the order-$`\hbar^{2m}`$ term put $r=2m+1$. Each link brings a factor $c_j^r a^{-4r}$, where $a$ now denotes the spacing. Two cell volumes and the site count give a total scaling $a^{3-4r}=a^{-8m-1}$ before the smears and local factors are expanded at the second endpoint. The remaining functions and their spatial derivatives of any required fixed order are uniformly bounded on fixed smooth data. This follows by applying the same difference to smooth translates of the fields. The gradient values at a given site use the entire stencil, independent of the particular link under contraction.

Adding both signs of each radius kills the even powers of displacement. Thus a sufficient set of conditions for this coefficient to be $O(a^2)$ is
$$
\sum_{j>0}c_j^{2m+1} j^s=0,\qquad s=1,3,\ldots,8m+1.
$$
Taylor expand through degree $8m+2$ and bound the remainder. Forgetting the last odd moment can leave a **finite** correction. This is a claim about the scalar-scalar bracket of the sampled local density and fixed smooth inputs.

## 2. Five radii fail and six succeed at the first order

For consecutive positive radii $1,\ldots,L$ choose
$$
w_j=\frac1{j\prod_{\ell\ne j}(j^2-\ell^2)},\qquad
c_j=\frac{\sqrt[3]{w_j}}{2\sum_i i\sqrt[3]{w_i}} .
$$
Real cube roots are intended. By polynomial interpolation at the squared nodes, $\sum j^{2k+1}w_j$ vanishes for $`0\le k<L-1`$ and is one at $k=L-1$. The [code](../../collection/Quantum-Slice/stencil.py) checks the exact moments and separates both normalizations from zero using rational brackets. Five radii remove the four divergent powers. Six remove the finite term too.

Consider the square-root example on constant $q=k_1=1$, with other components zero, realised by unit winding or an affine gradient. Take $N=\cos x_1$, $M=\sin x_1$. The equal-load cubic link contraction is $3/2$, so the quantum coefficient per volume is
$$
-\frac1{16a^9}\sum_{j>0}c_j^3\sin(ja).
$$
The table uses analytic phase averages per volume. Equivalently use repeated cells with the mean over initial phase. The spacings illustrate the formula and need not divide $2\pi$.

| Spacing | Nearest | Five radii | Six radii |
|---:|---:|---:|---:|
| 1/16 | $-3.354\times10^7$ | $-7.248\times10^{-4}$ | $4.907\times10^{-5}$ |
| 1/64 | $-2.199\times10^{12}$ | $-7.261\times10^{-4}$ | $3.073\times10^{-6}$ |
| 1/256 | $-1.441\times10^{17}$ | $-7.262\times10^{-4}$ | $1.921\times10^{-7}$ |

If this example is to have zero limit for the correction, the first five odd moments must all vanish. With at most five distinct positive radii the Vandermonde matrix on their squares is invertible for the first as many equations as radii. It would force every $j c_j^3$ to vanish. Thus six are minimal for this centred axial class without counterterms. The [metric result](RodLimit.md) uses different nodes to eliminate overlapping triples.

## 3. A finite-order escape, and why a single fixed stencil eventually loses

For each required pair $(r,s)$ choose a distinct prime $p$ and an elementary stencil on positive radii. When $r\ne s$ use weights $1,-p^{-s/r}$ at $1,p$. When $r=s$ use $1,1/p,-2^{1/r}/p^2$ at $1,p,p^2$. Each has zero $(r,s)$ moment and nonzero derivative normalization. Multiply choices of radii and corresponding weights across all elementary stencils. Prime factorization makes the resulting radii distinct, so every moment factors. Normalize the final derivative. This simultaneously solves any finite list for $r>1$ odd. It is a mathematical existence construction. Already through $\hbar^4$ the particular construction in the [replay](../../collection/Quantum-Slice/stencil.txt) uses 36,864 positive radii and a maximum displacement of more than $10^{17}$ cells. It has no claim to numerical practicality or minimality.

**No fixed finite stencil of this type works at all orders for the unadjusted square root.** At the same unit load write $f(z)=\sqrt{1+z^2}$. The equal-load contraction of odd order $r$ after removing the weight is
$$
\sum_{i=0}^r\binom ri [f^{(i)}(1)f^{(r-i)}(1)]^2.
$$
This is positive for arbitrarily large odd $r$. For instance the odd part of $f(1+t)$ is not a polynomial. Its complex square-root singularity at $t=-1+i$ cannot cancel against $f(1-t)$, which is regular there. Therefore $f^{(r)}(1)$ is nonzero for arbitrarily large odd $r$, and the $i=0$ term suffices. The [check](../../collection/Quantum-Slice/stencil.py) also calculates exact values through $r=31$ by squaring the Taylor series.

For each such order the same sine smears make the moment conditions necessary, since the remaining load is constant and the sine Taylor coefficients are nonzero. Eventually there are at least as many conditions as positive radii. The same Vandermonde argument forces all weights to vanish. This excludes coefficientwise removal by one fixed finite centred stencil in this class. It leaves open other quantizations, a changing stencil as in [Tilt](Tilt.md), additional counterterms and nonperturbative definitions.
