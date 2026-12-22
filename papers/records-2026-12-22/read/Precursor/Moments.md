[All studies](../../ORDER.md) · [Original source](../../collection/Precursor/Moments.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How far must the correlations extend?

[Chapter guide](README.md) · [Input law](../Forest/Domain.md) · [Earlier range test](../Forest/Preparation.md) · [Proof checker](../../collection/Precursor/moments.py) · [Results](../../collection/Precursor/moments.txt) · [From a covariance to a source](Roots.md)

Suppose one knows the Early model's covariance out to angular separation 0.082 radians on the initial three-sphere. Beyond that distance allow it to change freely. **It must still extend beyond 0.46194 radians** if its two missing lowest degrees stay absent. This follows from positivity of variances. No assumptions about a Gaussian distribution, spectral smoothness or linear preparation enter this bound.

The shorter radius 0.060 lies just inside the model's available diameter today. The longer one lies just inside the all-future diameter under its continued expansion. They specify hypothetical knowledge of an initial law. An observer does not measure that entire law by observing one sky.

| Agreement interval in radians | Global shell restriction | Required covariance support radius, radians | Required independent preparation radius, comoving rulers |
|---|---|---:|---:|
| 0 to 0.060 | $j=1,2$ absent | > 0.35195436 | > 556 |
| 0 to 0.082 | $j=1,2$ absent | > 0.46194010 | > 730 |
| 0 to 0.060 | All degrees allowed | > 0.16197899 | > 256 |
| 0 to 0.082 | All degrees allowed | > 0.21997147 | > 347 |

All four exclusions permit a uniform error of $10^{-4} A_3$ in the covariance on the specified interval. Here $A_3$ is the original Early power of shell $j=3$. The last column assumes that disjoint input regions are independent and each output depends on inputs within a radius $r$. Then the covariance must vanish at angular separations greater than $`2\sqrt{w}\,r`$, with $w=10^{-7}$. Under the [backward extrapolation](../Forest/Preparation.md), 730 rulers exceeds the available one-way distance by more than 232,000 times. A common pre-existing input could violate the independence premise. The bound does not prove that any of these radii suffices.

## 1. Two missing degrees force a reversal and a return

Measure the covariance in units of $A_3$. The [normalization](../Forest/Domain.md) is

```math
 C(t)=\sum_{j\ge1} a_j\,\frac{\sin(jt)}{j\sin t},
 \qquad a_j\ge0,\qquad \sum_j a_j<\infty.
```

We assume a continuous isotropic covariance on the three-sphere, so this positive expansion applies. The shell index is $j=n+1$ for degree $n$. In the Early reference $a_1=a_2=0$ and for $j\ge3$
$$
 a_j=\frac{3}{j}\left(\frac{8}{j^2-1}\right)^{351/20000}
 \left(\frac{3J+16w}{3J+2w(j^2-1)}\right)^2,\qquad J>400000.
$$

The reference is positive on the entire required interval. For $`0<t\le0.082`$, terms $3\le j\le12$ contribute more than 3.60 since $jt<1$, the normalized sine ratio is at least $5/6$, and $a_j\ge0.9(3/j)$ by [the earlier estimate](../Forest/Preparation.md). All remaining terms through $\lfloor\pi/t\rfloor$ are nonnegative. The absolute tail is at most $3/((\pi-t)(1-t^2/6))<1$. At zero use continuity.

For an extension preserving the two exclusions, orthogonality of the sines gives

```math
 \int_0^\pi C(t)\sin^2 t\,dt=\int_0^\pi C(t)\cos t\sin^2 t\,dt=0 .
```

The positive core must therefore have a negative region beyond it. There must also be a positive region after some negative value. Otherwise there is a separation $s$ with $C$ nonnegative before $s$ and nonpositive afterwards, so the integral against $(\cos t-\cos s)\sin^2 t$ is strictly positive. This contradicts the two zeros. To locate a bound on the outer edge, we use all the nonnegative shell variances together.

## 2. A finite test with no truncation of the unknown spectrum

Define the even periodic function

```math
 B(t)=\frac{d}{dt}(\sin t\,C(t))=\sum_{j\ge1}a_j\cos(jt).
```

The derivative series converges uniformly by summability. In particular $B$ is a positive definite circle covariance with zero constant coefficient, even in the last two rows of the table. Wherever $C$ vanishes on an interval, $B$ vanishes there too.

Use $N=3142$, $h=2\pi/N$. Smooth $B$ by six successive uniform averages over $[-h/2,h/2]$, each multiplied inside the integral by $e^{irt}$ at the **offset** $t$, once for each $r=-2,-1,0,0,1,2$. Each averaging kernel has integral of absolute value one. Together they have support radius $3h$. Their combined Fourier multiplier at integer $j$ is
$$
 W_j=\prod_{r=-2,-1,0,0,1,2}
 \frac{\sin(\pi(j+r)/N)}{\pi(j+r)/N},
$$
where the product includes both zero shifts and a factor with zero argument equals one. The multiplier is real, even and nonnegative at every integer. If a nonzero multiple of $N$ lies among the five consecutive integer arguments, the product vanishes. Otherwise all six factors have the same sign, including across the origin.

Write the smoothed samples as $F_n=\sum_{j\ge1} a_j W_j\cos(jnh)$. They satisfy $|F_n|\le F_0$. Their ordinary unnormalized discrete Fourier transform has real entries
$$
 D_\ell=F_0+2\sum_{n=1}^{N/2-1} F_n\cos(\ell n h)+(-1)^\ell F_{N/2}.
$$
Each is $N/2$ times the sum of nonnegative weights in the two congruence classes $j=\pm\ell\bmod N$, counting repetitions. Thus $D_\ell\ge0$. All aliases of zero are killed, giving $D_0=0$. When $a_1=a_2=0$, the filter also guarantees $D_1=D_2=0$. These facts hold without any upper cutoff on $j$.

For $m=27$ or 38, the interval up to $(m+3)h$ fits inside 0.060 or 0.082 respectively. Therefore $F_0,\ldots,F_m$ depend only on the specified local covariance. If this covariance differs uniformly by at most $\delta$ from Early there, then
$$
 |F_n-F_n^{\rm Early}|\le 2(n+3)\delta,\qquad 0\le n\le m.
$$
To see this, apply the unmodulated uniform average first to the derivative of $`\sin t\,(C-C_{\rm Early})`$. The average is a difference of endpoint values divided by $h$. The subsequent five averages have absolute norm at most one. Each endpoint is within $(n+3)h$ of the origin, so $|\sin t|\le(n+3)h$ suffices. This avoids assuming that close functions have close derivatives.

## 3. A separating inequality

Assume for contradiction that $C$ is supported through $(K-3)h$. Then $F_n=0$ for $K\le n\le N/2$, since smoothing extends support by at most $3h$. The following integer certificates use $K=179,234,84,113$ respectively in the table's order.

Take real multipliers $\lambda_\ell$ nonnegative except at guaranteed zeros of $D_\ell$. Write

```math
 q_n=(2-\mathbf{1}_{n=0})\sum_{\ell=0}^{N/2}\lambda_\ell\cos(\ell n h).
```

Every permitted extension would satisfy
$$
 0\le\sum_{\ell=0}^{N/2}\lambda_\ell D_\ell
 =\sum_{n=0}^m q_n F_n+\sum_{n=m+1}^{K-1} q_n F_n .
$$
The [checker](../../collection/Precursor/moments.py) lists the sparse multipliers as integer pairs of index and weight, with all weights divided by $10^{11}$. The first sum is negative. The weights make the coefficients of the unknown middle samples very small. The displayed upper bounds round toward zero.

| $m$ | $K$ | Last forced zero index | Approximate known sum | Bound on both sums including uncertainty |
|---:|---:|---:|---:|---:|
| 27 | 179 | 2 | −0.37842 | < −0.342 |
| 38 | 234 | 2 | −0.25125 | < −0.201 |
| 27 | 84 | 0 | −1.55616 | < −1.528 |
| 38 | 113 | 0 | −0.65384 | < −0.601 |

The contradictions exclude the four proposed supports. In particular the 0.082 result does not assume all positions outside the visible region follow the Early law.

**How the weights were found.** A linear program varied the middle samples freely, keeping the estimated local values fixed and the distant values at zero. It minimized the maximum violation of positivity subject to the required exact zeros. Its dual weights were rounded to the integers in the checker. No optimizer success flag, claim of optimality or choice of floating-point solver is used in the proof. The exclusions are sufficient bounds. Feasibility on a different grid would not demonstrate that a continuous extension exists.

## 4. Check the enclosures

Run `python -B moments.py` with assertions enabled. Only the Python standard library is required. See [the checked output](../../collection/Precursor/moments.txt). The script uses integer or rational inequalities throughout the certificate. Decimal printing is for readability.

* Sum the Early weights to $b=2N$, omitting the squared rational factor. Since $1-(1+x)^{-2}\le2x$ for $x\ge0$, omitting it changes each sample by at most $\sum_{j=3}^{b} j/10^{12}<0.000020$. Beyond $b$, use $|W_j|\le[N/(3(j-2))]^6$ and $a_j\le3/j$. Integral comparison bounds the tail by $\tfrac12[N/(3(b-2))]^6<0.000012$.
* Bound $\pi$ by Machin's formula and alternating arctangent sums. A sine table reduces arguments by exact symmetry to $[0,\pi/2]$. The polynomial through degree 21, using the degree-22 Taylor remainder, plus integer floors and the bound on $\pi$, has absolute error below $30/10^{18}$. Each sinc error is below $10^{-12}$. For the fractional power the script uses a floating-point guess checked on either side by outward-rounded integer powers. The resulting error is at most $2/10^{12}$. The factor $3/j$ is at most one. A telescoping product estimate plus the final integer floors gives a total Early sample error below $1/20000$ including both preceding truncation bounds.
* The table and the allowed local discrepancy at $n=0$ imply $F_0<20$, hence all $|F_n|<20$. The coefficient error from the cosine table is below $10^{-12}$ per $q_n$. Use the actual approximate coefficients $\tilde q_n$, with computed absolute error bound $e_q$, to add
$$
 \frac{1}{20000}\sum_{n=0}^m|\tilde q_n|
 +20\sum_{n=m+1}^{K-1}|\tilde q_n|+20 K e_q
 +2\delta\sum_{n=0}^{m}(n+3)|\tilde q_n|
$$
to the computed local sum. The final column of the table uses $\delta=10^{-4}$. All four upper bounds remain strictly negative.
