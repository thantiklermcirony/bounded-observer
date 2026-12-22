[All studies](../../ORDER.md) · [Original source](../../collection/Precursor/Scalar.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A stricter range bound for radial scalar sources

[Chapter guide](README.md) · [Early law and general bounds](Moments.md) · [Filter criterion](Roots.md) · [Checker](../../collection/Precursor/scalar.py) · [Results](../../collection/Precursor/scalar.txt)

**With shells $j=1,2$ absent, a covariance matching Early through 0.082 radians and ending by 0.54 radians cannot come from the radial scalar filters considered here.** Those filters require correlations beyond 0.66191417 radians, even allowing a small change in every local covariance value. The distinction arises because the sphere tests power at integer frequencies, while a short radial scalar filter must also pass a positivity test between the integers.

## 1. Statement and scope

Use a continuous isotropic covariance $C$ on the unit three-sphere in units of the original Early shell power $A_3$. Keep the two missing shells $j=1,2$ absent globally. Allow $|C(t)-C_{\rm Early}(t)|\le10^{-4}$ on the specified interval and arbitrary changes elsewhere. The [reference law](Moments.md) uses $w=10^{-7}$ and any $J>400000$. Define support radius as the largest separation in the closed support of $C$.

| Agreement interval, radians | Required support radius, radians | Required common filter radius, comoving rulers |
|---|---:|---:|
| 0 to 0.060 | > 0.49593569 | > 784 |
| 0 to 0.082 | > 0.66191417 | > 1046 |

Here the sources are independent scalar white noises with real radial filters of summable squared $L^2$ norms supported within a common angular radius $R<\pi/2$. Independence outside overlapping input caps gives support radius at most $2R$. Divide $R$ by $\sqrt{w}$ to obtain rulers. The two bounds are necessary. Whether a scalar source attains any particular larger radius remains open in this argument.

The proof applies whenever the transform

```math
 F_C(x)=\frac{2}{\pi x}\int_0^\pi C(t)\sin t\sin(xt)\,dt
```

is nonnegative on the whole real line, with the value at zero given by continuity. The [scalar necessity argument](Roots.md) gives this property by expressing $F_C$ as a sum of squares. We need neither its imaginary-axis test nor a particular number of filters. Ordinary spherical positivity alone gives only $j^2F_C(j)=a_j\ge0$ at integers $j\ge1$. Tensor coupling or direction-dependent filters may evade the stronger condition. The first row by itself does not exclude 0.54.

## 2. Five forced roots

Extend $`\sin t\, C(|t|)`$ from $[-\pi,\pi]$ by zero on the line and let $B$ be its derivative. Under either proposed short support, $B$ is continuous, even and supported in the same closed interval about zero. Indeed on $[-\pi,\pi]$ it equals $\sum_{j\ge1}a_j\cos(jt)$, uniformly convergent since $\sum_j a_j<\infty$. Integration by parts gives

```math
 \widehat B(x)=\int B(t)e^{ixt}\,dt=\pi x^2 F_C(x).
```

Thus $\widehat B$ is nonnegative and vanishes at $0,\pm1,\pm2$.

Use $N=3142$ and $h=2\pi/N$. Smooth by convolution with ten boxes $`h^{-1}e^{irt}\mathbf{1}_{|t|\le h/2}`$, two each for $r=-2,-1,0,1,2$. This extends the support by at most $5h$. Its Fourier multiplier is
$$
 W(x)=\prod_{r=-2}^{2}\left(\frac{\sin(\pi(x+r)/N)}{\pi(x+r)/N}\right)^2
$$
with each removable value equal to one. Denote the resulting samples at $nh$ by $Y_n$. If the original support radius is at most $(K-5)h$, then $Y_n=0$ for $|n|\ge K$, including the endpoints by continuity.

The finite trigonometric polynomial
$$
 D(u)=Y_0+2\sum_{n=1}^{K-1}Y_n\cos(nu)
 =\frac1h\sum_{\ell\in\mathbb Z}
 (\widehat B W)\big((u+2\pi\ell)/h\big)
$$
is nonnegative at **every** real $u$. To check equality, the sum converges uniformly on $[-\pi,\pi]$ since $\widehat B$ is bounded and $W(x)=O(|x|^{-10})$. Its Fourier coefficients are $Y_n$ by substitution and Fourier inversion. At $u=0,\pm h,\pm2h$ the central term vanishes by the five zeros of $\widehat B$, and each other term vanishes by a zero of $W$.

By [Fejér–Riesz factorization, Dritschel and Rovnyak, p. 2](https://uva.theopenscholar.com/files/james-rovnyak/files/p71.pdf#page=2),
$$
 D(u)=\left|\sum_{a=0}^{K-1}c_a e^{iau}\right|^2.
$$
The polynomial with coefficient vector $c$ therefore has roots $1,e^{\pm ih},e^{\pm 2ih}$. Its vector is $c=Ld$, where the $K$ by $(K-5)$ matrix $L$ multiplies a polynomial by
$$
 U(z)=(1-z)\prod_{\ell=1,2}(1-2\cos(\ell h)z+z^2).
$$
This also covers $D=0$ with $c=0$.

## 3. A contradiction using local samples only

Let $T$ be the real symmetric $K$ by $K$ Toeplitz matrix with first row $(2\gamma,-v_1,\ldots,-v_m,0,\ldots,0)$. The [checker](../../collection/Precursor/scalar.py) supplies two choices of $(\gamma,v)$ as integers divided by $10000$. For both, it certifies $L^\top T L$ is positive definite. Comparing coefficients in the squared modulus above gives
$$
 0\le\tfrac12 d^\ast L^\top T L d
 =\gamma Y_0-\sum_{n=1}^m v_n Y_n .
$$
Each right side is already determined within a small error by the local data since $(m+5)h$ fits within the agreement interval. Both are strictly negative.

| $m$ | $K$ | $\gamma$ | Computed local expression | Upper bound with all errors |
|---:|---:|---:|---:|---:|
| 25 | 253 | 1.102 | −0.29210408 | < −0.2625 |
| 36 | 336 | 1.147 | −0.10566055 | < −0.0567 |

This rules out support through $248h$ and $331h$ respectively. Neither result assumes that the unknown spectrum ends at a finite shell. The witness coefficients came from numerical optimization. Their verification uses no optimizer or floating-point eigenvalue estimates.

## 4. Arithmetic verification

Run **python -B scalar.py** alongside [moments.py](../../collection/Precursor/moments.py) with assertions enabled. The [output](../../collection/Precursor/scalar.txt) reports the errors and cutoffs. Only the standard library is needed.

**Local data.** For the required samples, $Y_n^{\rm Early}=\sum_{j\ge3}a_j^{\rm Early}W(j)\cos(jnh)$ since smoothing uses only the reference interval. The [earlier enclosures](Moments.md) carry over. For $j>2N$ we can drop four sinc factors in an absolute bound, giving a tail below $0.000012$. Omitting the small squared rational correction costs less than $0.000020$. Ten sinc errors, the fractional power error, cosine error and integer floors bring the total below $1/20000$ per sample.

A change of at most $\delta=10^{-4}$ in the local covariance changes $Y_n$ by at most $2(n+5)\delta$. Apply one unmodulated box first, replacing the derivative by an endpoint difference divided by $h$. The other nine boxes each have absolute integral one and both endpoints remain within $(n+5)h$ of zero. Use $|\sin t|\le|t|$ there. Multiply these two sample error allowances by the absolute coefficients and sum to get the upper bounds.

**Positive matrix.** The matrix has small eigenvalues. We check a factorization by integer residuals. Put $M=10^{68}$, $Q=10^{144}$ and $\epsilon=10^{-40}$. Alternating arctangent bounds for Machin's formula and the cosine polynomial through degree 22 give approximations to both cosines with error below $2/M$, including the integer floor. Each version of $L$ has maximum absolute row and column sums at most 32, by multiplying the coefficient norms $2\cdot4\cdot4$. Their difference has both norms at most $64/M$ by changing the two quadratic factors in turn. The absolute row sum of $T$ is below 100. Thus the maximum absolute row sum error in $G=L^\top T L$ is at most $64^2\cdot100/M$ before rounding its entries down to multiples of $1/Q$.

The checker computes the rounded Gram matrix $\widetilde G$ from the first row since all columns of $L$ are complete shifts of the same six coefficients. It builds a lower triangular integer matrix $A$ by a rounded Cholesky calculation and directly verifies

```math
 \|\widetilde G-\epsilon I-AA^\top/Q\|_\infty<10^{-50}
```

in maximum absolute row sum. Both matrices compared have bandwidth $m+5$. With entry rounding and the preceding cosine perturbations included, the error is below
$$
 10^{-50}+(K-5)/Q+64^2\cdot100/M<\epsilon.
$$
For a symmetric error matrix, the row sum bound controls its quadratic form on unit vectors by $2|x_i x_j|\le |x_i|^2+|x_j|^2$. The explicit positive diagonal therefore dominates the entire error. This proves $G$ is positive definite and finishes the two exclusions.
