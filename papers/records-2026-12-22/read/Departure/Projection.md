[All studies](../../ORDER.md) · [Original source](../../collection/Departure/Projection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Projecting the finite closed hierarchy onto the sky

[Guide](README.md) · [Angular conventions](../Imprint/Angular.md) · [Projection code](../../collection/Departure/radial.py) · [Independent checks](../../collection/Departure/radial_check.py) · [Output](../../collection/Departure/radial_check.txt)

**The four projection kernels agree with direct free streaming.** In 77 finite-sphere tests all absolute discrepancies were below $2\cdot10^{-11}$. An independent check through angular order 2,300 gave errors below $10^{-12}$ in seven larger examples. The flat limit gives the spherical Bessel kernels with the same normalization. A near-zero-distance failure was found, corrected and retested in 63 additional cases.

These checks cover propagation of unit temperature and polarization inputs. They do not validate the physical signs assigned to those inputs, their evolution, numerical time integration or the conversion of mode power to a sky spectrum. For the underlying projection method see [Hu et al., §III and Appendix B](https://arxiv.org/pdf/astro-ph/9709066#page=7) and [Lesgourgues and Tram on hyperspherical functions](https://arxiv.org/pdf/1312.2697#page=4).

## 1. What a kernel entry means

Use spatial degree $n\ge2$ and angular order $l$. Take $w>0$ in inverse ruler length squared, propagation distance $D$, $\chi=\sqrt w D$, $S=\sin\chi/\sqrt w$ and $c=S'/S$ with primes denoting $D$ derivatives. Put

```math
 b^2=wn(n+2),\qquad \lambda_l=\sqrt{w[(n+1)^2-l^2]},\qquad
 d_l=\frac{l\lambda_l}{\sqrt{4l^2-1}},\qquad
 e_l=\frac{\sqrt{l^2-4}\,\lambda_l}{\sqrt{4l^2-1}}.
```

Use $d_l$ from $l=1$ and $e_l$ from $l=2$. In particular $e_2=0$ and $\lambda_{n+1}=0$. For scalar temperature take the skew tridiagonal matrix $M$ on orders $0,\ldots,n$ with
$`(Mv)_l=d_l v_{l-1}-d_{l+1}v_{l+1}`$, omitting missing neighbours. For scalar E polarization use $M_E$ on $2,\ldots,n$ with the $e_l$ couplings. This uses the odd-order sign convention of [the evolution calculation](../../collection/Departure/evolve.py).

In this orthonormal basis an impulse in order $j$ propagates to order $l$ by a matrix entry. The scalar transfer convention divides that entry by $\sqrt{2l+1}$. In particular a kernel for a unit quadrupole tends to $1/\sqrt5$ in order two at zero distance. The sought columns are

```math
 K_{lj}=\frac{[\exp(DM)]_{lj}}{\sqrt{2l+1}}\quad(j=0,1,2),\qquad
 K^E_{l2}=\frac{[\exp(DM_E)]_{l2}}{\sqrt{2l+1}}. \tag{1}
```

Here $2\le l\le n$ for the common output range. Output at $l>n$ is zero. The matrices preserve the squared norm in the orthonormal convention. Thus in transfer variables the weight in that sum is $2l+1$.

## 2. One radial function generates all four columns

Start with the normalized spherical average

```math
 f_0=\frac{\sin(\lambda_0D)}{\lambda_0 S}
 =\frac{\sin((n+1)\chi)}{(n+1)\sin\chi},\qquad
 f_{l+1}=\frac{lc f_l-f_l'}{\lambda_{l+1}}\quad (l<n).
```

At the upper endpoint $f_n$ is proportional to $S^n$. Indeed $f_0$ is a polynomial of degree $n$ in $\cos\chi$ by the sine addition formula. Raising the order differentiates this polynomial and introduces another factor of $S$, since $(\cos\chi)'=-wS$. The chain terminates exactly.

Direct differentiation gives

$$
 f_l''+2cf_l'+(b^2-l(l+1)/S^2)f_l=0,\qquad
 f_l'=\lambda_l f_{l-1}-(l+1)c f_l\quad(l\ge1).
$$

For example the first equation at zero follows by applying two derivatives to $Sf_0$. Inserting the raising relation into the derivative for the next order gives the second equation using $c'=-1/S^2$, $c^2=1/S^2-w$. Differentiating once more gives the first equation at the next order. Consequently

$$
 (2l+1)c f_l=\lambda_l f_{l-1}+\lambda_{l+1} f_{l+1},\qquad
 (2l+1) f_l'=l\lambda_l f_{l-1}-(l+1)\lambda_{l+1}f_{l+1}.
$$

The first recursion here applies from $l=1$. In the derivative at zero order use $f_0'=-b f_1$. Therefore $\sqrt{2l+1}f_l$ evolves by $M$ with unit monopole data. As $M$ commutes with its exponential, differentiation inserts $M$ on the initial column. Applying $M$ to a unit monopole gives $d_1$ times the unit dipole. Applying it twice gives $-d_1^2$ times the monopole plus $d_1d_2$ times the unit quadrupole. This proves the three temperature formulas,

$$
 K_{l0}=f_l,\qquad K_{l1}=f_l'/d_1,\qquad
 K_{l2}=(f_l''+d_1^2 f_l)/(d_1d_2). \tag{2}
$$

For polarization put $L_l=\sqrt{(l-1)l(l+1)(l+2)}$. The same recursion gives

$$
 (2l+1)(f_l/S^2)'=\big[(l-2)\lambda_l f_{l-1}
 -(l+3)\lambda_{l+1}f_{l+1}\big]/S^2 .
$$

Multiplying by $L_l$ turns the lower and upper integer factors into $\sqrt{l^2-4}$ and $\sqrt{(l+1)^2-4}$ in the respective neighbouring variables. The lower term vanishes at $l=2$. The resulting equations are precisely the $M_E$ system after reinstating $\sqrt{2l+1}$. Since $f_2=b\lambda_2 D^2/15+O(D^4)$ and $f_l=O(D^l)$, the unit normalization in (1) fixes

```math
 K^E_{l2}=\sqrt{\frac{15}{8}}\,
 \frac{L_l f_l}{b\lambda_2 S^2}. \tag{3}
```

As a boundary check, at $n=2$ there is only one E order. Its projected kernel remains exactly $1/\sqrt5$ at all distances.

## 3. Tests independent of the radial recursion

Run `python radial_check.py` in this folder with NumPy, SciPy and Numba. The script sends one pulse down each column of [the implementation](../../collection/Departure/radial.py). It constructs both matrices separately and uses `scipy.linalg.expm` for spatial degrees 2, 3, 4, 5, 7, 9, 16, 30, 60, 90 and 160, each at seven angles from 0.0001 to 3.14 including $\pi/2$. It compares every common output order and checks three orders above the finite endpoint.

A second method handles large spatial degrees without a dense matrix. For either streaming matrix $M$, $`\|M\|\le b`$. For temperature the streaming frequencies [on a great circle](../Imprint/Angular.md) are $\sqrt w(-n,-n+2,\ldots,n)$. The order-zero vector is cyclic since every subdiagonal inside the chain is positive. For polarization, diagonal unitary phases make $iM_E$ real symmetric with nonnegative couplings, each bounded by the corresponding temperature coupling. Comparing absolute Rayleigh quotients gives the same norm bound.

Write $X=bD$. The ordinary Bessel generating function gives the Chebyshev expansion of $\exp(-iXz)$ on $[-1,1]$. Apply it at $z=iM/b$ to each starting vector $v$. With $U_0=v$, $U_1=Mv/b$ and $U_{j+1}=2MU_j/b+U_{j-1}$, the result is

$$
 e^{DM}v=J_0(X)U_0+2\sum_{j=1}^\infty J_j(X)U_j .
$$

Here $U_j=(-i)^j T_j(iM/b)v$ for the Chebyshev polynomial $T_j$, so $`\|U_j\|\le1`$. An order-$`J`$ polynomial cannot reach beyond row $J+2$ from these inputs. No boundary approximation is needed for its retained entries. On the circle $|t|=e^s$ the generating function $\exp[X(t-t^{-1})/2]$ has modulus at most $\exp(X\sinh s)$. Bounding its Laurent coefficients gives the tail estimate

$$
 2\sum_{j>J}|J_j(X)|\le
 \frac{2\exp[X\sinh s-(J+1)s]}{1-e^{-s}},\qquad
 s=\mathrm{arcosh}((J+1)/X).
$$

The chosen truncations bound this analytic tail below $10^{-18}$. This does not include floating-point error. The script first checks the polynomial route against dense exponentials in 21 cases. The larger comparisons use $w=10^{-7}$ and $D=93$ rulers, including degrees up to 110,000. At $n=32600$ the two requested upper orders 930 and 940 put the same wave on opposite sides of the code's recurrence switch. Both pass.

## 4. Flat limit and numerical scope

Take $n\to\infty$ with $w=b^2/[n(n+2)]$ at fixed $b,D,l$. Then $S\to D$, $c\to1/D$, $\lambda_l\to b$, and $f_0\to\sin(bD)/(bD)$. The recursion gives $f_l\to j_l(x)$ for $x=bD$. Equations (2)–(3) tend to

```math
 j_l(x),\quad \sqrt3\,j_l'(x),\quad
 \frac{\sqrt{45}}2[j_l''(x)+j_l(x)/3],\quad
 \sqrt{15/8}\,L_l j_l(x)/x^2 ,
```

with derivatives now in $x$. At fixed order and nonzero distance the coefficients are analytic in $w$ near zero, giving an $O(n^{-2})$ error. In the [Bessel comparison](../../collection/Departure/radial_check.txt) increasing $n$ tenfold reduces the maximum error about a hundredfold in all four columns.

The radial code assumes $n\ge2$, $w>0$ and an interior ray with $0<\chi<\pi$. It uses upward recursion for $bS$ more than 25 beyond the highest requested order and downward recursion with an approximate high-order cutoff otherwise. Agreement on the tested grid provides no uniform error theorem.

### Near-zero-distance correction

Originally, at $n=100$, $b=1$, $D=10^{-8}$ the two unit quadrupoles gave zero in row two. At $10^{-9}$ nonfinite values appeared. The downward recurrence overflowed before its final normalization. It is homogeneous, so whenever a newly computed coefficient exceeds $10^{120}$ in magnitude, the implementation now divides **all** computed coefficients by that magnitude. This keeps both the next recurrence step and previously stored output orders on the same scale. For $bS<10^{-4}$ it normalizes against $f_0$, avoiding cancellation in the order-one formula.

The new regression compares all four columns with dense matrix exponentials at $n=2,35,100$ and $b=0.4,1,50$ over seven distances per case, down to $bD=10^{-40}$. All absolute errors were below $10^{-12}$. A separate before-and-after comparison on the same machine gave byte-identical kernels at 1,683 points in the main range. It used $w=10^{-7}$, the nearest degrees to 99 equally spaced frequencies from 0.4 to 50, 17 equally spaced distances from 85 to 100, and output orders 2 through 2,500. Exact zero distance and the antipode still require separate endpoint limits.
