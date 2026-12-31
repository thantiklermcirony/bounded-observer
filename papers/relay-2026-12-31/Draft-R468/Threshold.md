# Recovering the winding above the threshold

**R468 · [Theorem](Main.md) · [The other side](Concentration.md) · [Grid checks](levels.txt)**

## 1. A physical moment

Use normalized Haar measure for the Fourier coefficients. Parseval gives $\sum p_n=1$ from unitarity. In the cover experiment translations separate the outgoing spatial labels. In a fixed momentum convention, one localized wave with unit internal vector $\psi$ has probabilities $`\|U_n\psi\|^2`$. Changing the sign convention exchanges $n$ and $-n$.

A special fact for $SU(2)$ is that if $U_n$ has rows $(a,b)$ and $(c,d)$ then $U_{-n}$ has rows $(\bar d,-\bar c)$ and $(-\bar b,\bar a)$. Thus

```math
 U_n^*U_n+U_{-n}^*U_{-n}=\|U_n\|_F^2 I .
```

The [formal proof](Twist.lean) expands this identity on an arbitrary input. Any cost symmetric in $n$ is independent of the input polarization. This does not make a bound on rare excursions free. A room with aliased shifts need not reveal the distribution on the full cover. [Folded examples](propagate.txt)

## 2. Stable finite reconstruction

Use matrix norm $`\|M\|_0=\|M\|_F/\sqrt2`$, the Euclidean four-vector norm on quaternion matrices. There are $(2r+1)^3-(2r-1)^3=24r^2+2$ labels of maximum norm $r\ge1$. Define
$$
 S(m)=\sum_{r>m}(24r^2+2)/w(r).
$$
Grouping into dyadic shells and using monotonicity and doubling gives convergence exactly under the [stated series condition](Main.md). Cauchy–Schwarz then bounds the uniform tail outside the cube of radius $m$ by $t=\sqrt{B S(m)}$.

For integer $m\ge1$, use a uniform grid of side $N\ge4m$, choosing a power of two if desired. Define the Fejér and de la Vallée Poussin kernels
$$
 F_m(x)=\frac1m\left|\sum_{j=0}^{m-1}e^{ijx}\right|^2,\qquad
 V_m(x)=2F_{2m}(x)-F_m(x).
$$
The coefficients of $F_m$ are $`(1-|s|/m)_+`$. Those of $V_m$ equal one through frequency $m$ and vanish from $2m$ onwards. Interpolate the grid data $Y_\ell$ by

```math
 I_m Y(k)=N^{-3}\sum_{\ell\in\{0,\ldots,N-1\}^3}
 Y_\ell\prod_{j=1}^3 V_m(k_j-2\pi\ell_j/N).
```

Geometric summation shows that the low cube is reproduced exactly, since no index difference of nonzero magnitude less than $3m$ aliases to zero. Each nonnegative Fejér kernel has discrete mean one at these spacings for every translate. Thus the absolute one-coordinate weight sum is at most three and the three-coordinate sum is at most 27. Unlike direct nearest-point estimates, this retains the power of the tail bound for high moments.

If all grid errors are at most $a$ in the four-vector norm, then

```math
 \|U-I_mY\|_{\infty,0}\le t+27(t+a).
```

Choose $t\le1/112$, $a\le1/108$. The bound is at most one half. Project data to the real quaternion subspace if necessary, a contraction for that norm. Straight interpolation to the true map never reaches zero, so normalizing the reconstruction preserves its degree.

To compute the integer from finitely stored data, approximate the interpolant by a rational piecewise affine map on a periodic triangulation to uniform error below $1/4$, using the coefficient derivative bound of the finite polynomial. The new map is nonzero everywhere. Choose a rational ray avoiding faces and degenerate cells, then count signed intersections of the affine tetrahedra with the positive ray. The sign is the orientation of the outward ray followed by the three domain derivatives at an interior crossing. Avoiding a finite union of proper subspaces suffices. These are finite determinant tests and give the degree after radial normalization. This is an existence algorithm. [The sample code](propagate.py) instead evaluates a numerical degree integral as a check on the examples.

The simplest readout assumption is a calibrated coherent comparison to a known reference. With a normalized entangled pair the overlap against each of the four prescribed quaternion basis operations is the corresponding real coefficient, by the normalized trace identity. A balanced interference measurement yields a score in $[-1,1]$. With $\lceil 8a^{-2}\log(8N^3/\delta)\rceil$ independent shots per coefficient, the bounded-variable tail bound and a union bound give all four-vector errors at most $a$ together with probability at least $1-\delta$. Finite arithmetic can be accommodated by splitting the error tolerance. This is an upper bound, independent of any claim of optimal shot counts. [A smaller test of a specified map](Tests.md) dispenses with the phase reference.

## 3. The power of the cost bound

For $w(r)=r^\alpha$, $\alpha>3$, $S(m)\le26m^{3-\alpha}/(\alpha-3)$ by comparison with an integral. Thus $O_\alpha(B^{3/(\alpha-3)})$ grid settings suffice at large $B$. A matching lower power holds for ordinary point queries, even if each query gives exact data and finite derivatives. This lower bound counts settings chosen individually. It does not price coherent superpositions of many momenta as one such query.

Take a smooth unit quaternion map on the unit ball constant at the identity near its boundary, of degree of magnitude one after identifying the boundary to a point. Explicitly take $(\cos f(r),\sin f(r)\hat x)$, with $f$ decreasing from $\pi$ to zero, equal to $\pi-r$ near zero and identically zero near the boundary, strictly decreasing in between. The sine quotient extends smoothly at zero and a regular intermediate value has one preimage. Reflect one coordinate if needed. Insert a scaled copy in a ball of radius $\rho$ in the control torus and take identity outside.

For every fixed integer $K$ the Fourier coefficients of the departure from identity are bounded by $`C_K\rho^3(1+\rho |n|_\infty)^{-K}`$ by rescaling and integrating by parts. Squaring, counting shells and choosing $2K>\alpha+3$ gives cost at most $C_\alpha\rho^{3-\alpha}$. Choose $\rho=(C_\alpha/B)^{1/(\alpha-3)}$ and pack order $\rho^{-3}$ disjoint balls. The identity is a finite product. The alternative is a smooth degree-one law in a uniformly chosen ball. Until the ball is hit the entire transcript agrees with identity. For any random seed the first $q$ settings along the identity history touch at most $q$ balls. Averaging shows that success probability at least $2/3$ on every world requires queries to at least one third of the number of candidate balls. This proves the lower order for deciding degree in the smooth class.

## 4. Fixed radius versus moment

For a finite product supported inside a Fourier cube of radius $R$, even a small critical moment has a price. If two settings differ by $c$ in normalized matrix norm then
$$
 c^2\le4 B_3\sum_{r=1}^R (24r^2+2)/r^3
 \le4B_3[24(1+\log R)+3]
$$
for $R\ge1$. This follows by subtracting the Fourier sums, canceling the constant and applying the same weighted bound. Maintaining a fixed contrast while reducing $B_3$ forces the support radius to grow at least exponentially in $1/B_3$. This scale helps explain the apparent tension with [the exact imitation result](Concentration.md).
