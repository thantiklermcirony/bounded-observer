[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R130/Interior/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Predicting an unseen boundary response from rounded readings

**Daniel John Murray · Bounded Observer R130 · 25 December 2026 · Conditional inverse theorem**

[Probe and gap](../Probe/README.md) · [Simulated apparatus](../Probe/Example.md) · [Rational arithmetic](../../../../papers/signal-2026-12-25/Inside-R130/Interior/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R130/Interior/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R130/Interior/Interior-log.txt)

Cover one knob reading and keep the energy bin it reached. **How precisely can the other readings recover that setting without using the shape of the hidden cell?**

In the companion simulation seven readings and a certified gap force the missing fraction of the first return into **0.39999 to 0.40001**. The hidden value is 0.4. This allows arbitrarily many coupled levels. It requires the probe model and the stated precision.

The general result is a sharp interval for a new scalar response. It uses **two alternating corners** of the input error boxes even when both energy and response have errors. The two data sets must be feasible and the energy bins strictly separated. Sharpness refers to the positive response class below. Further physical constraints can shrink the interval.

## 1. What is assumed

Pick a fixed reference energy $a$ inside a certified gap. It need not be sampled. Let $h=E-a$ and $M(h)=m(a+h)$. Assume

$$
 M(h)=C-bh+\int\left(\frac{1}{a+h-t}-\frac{1}{a-t}\right)d\mu(t),
 \qquad b\ge0,\quad \mu\ge0,\quad \int(a-t)^{-2}d\mu(t)<\infty.
$$

A fixed positive gain rescales $b$ and $\mu$. A common offset changes $C$. Predictions remain in instrument units. Changing gain between observations falls outside the model.

Fold hidden locations by $z=1/(a-t)$. Enclose them in $K=[l,u]$ with $l\le0\le u$, $`l<u`$ and $1+hz>0$ throughout $K$ for every input and forecast shift. Let $\nu$ be the image of $(a-t)^{-2}d\mu(t)$ plus mass $b$ at zero. Then

```math
 M(h)=C+\int_K \frac{-h}{1+hz}\,d\nu(z).
```

Every finite positive $\nu$ gives such a response by reversing the map on $z\ne0$. The original measure can have infinite total mass and unbounded support. Keep the paired differences together. Every admissible response is nonincreasing because the kernel difference at $h,i$ equals $(i-h)/((1+hz)(1+iz))$.

For the [rotated probe](../Probe/README.md) the coefficient $b$ vanishes. Its starting pole sits at $u$ when that pole defines the lower gap edge. We allow $b\ge0$ and optional edge masses for outer bounds. A known minimum folded mass $\eta$ at $u$ can be handled by subtracting $\eta(-h)/(1+hu)$ and restoring it in the prediction. An unquantified mandatory atom can make an endpoint unattainable.

## 2. From readings to a finite moment test

Take $N=d+2$ distinct shifts $h_i$ and raw readings $M_i$. Define

$$
 D_i=\prod_{j\ne i}(h_j-h_i),\quad Q(z)=\prod_i(1+h_i z),\quad
 c_k=\sum_i\frac{(-h_i)^{d-k}M_i}{D_i},\quad 0\le k\le d.
$$

Then $`c_k=\int_K z^k\,d\sigma(z)`$ with $d\sigma=d\nu/Q$. Conversely any positive representing measure on $K$ gives a fit. Take $`d\nu=Q\,d\sigma`$ and choose $C$ to fit one reading.

**Proof.** Constants cancel by polynomial interpolation. At fixed $z$ use the distinct nodes $v_i=-h_i/(1+h_i z)$. Their difference product at $v_i$ is $D_i/((1+h_i z)^d Q(z))$. Interpolate $T^{d+1-k}(1+zT)^k$ at the nodes and equate coefficients of $T^{d+1}$. This gives

$$
 \sum_i\frac{(-h_i)^{d-k}v_i}{D_i}=\frac{z^k}{Q(z)}.
$$

Integrating proves necessity. Equal moments leave a residual in the kernel of a scaled Vandermonde matrix with $N-1$ independent rows. Constants span this kernel.

For $w(z)=\sum_k w_k z^k$ let $H_r(w)$ have entries $\sum_k w_k c_{i+j+k}$ for $0\le i,j\le r$. Take $H_{-1}$ empty. Require both matrices to be positive semidefinite.

| Degree | First block $F$ | Second block $G$ |
|---|---|---|
| $d=2r$ | $H_r(1)$ | $H_{r-1}((z-l)(u-z))$ |
| $d=2r+1$ | $H_r(z-l)$ | $H_r(u-z)$ |

This is the classical truncated Hausdorff test. See [Fritzsche, Kirstein and Mädler on Hausdorff moment sequences](https://arxiv.org/pdf/1701.04246). The scalar proof fixes the boundary cases here.

Necessity follows by integrating weighted squares. For sufficiency, if $p$ has degree at most $d$ and is nonnegative on $K$, the polynomial

```math
 (1+y^2)^d\,p\left(\frac{l+uy^2}{1+y^2}\right)
```

is nonnegative on the real line. Pair conjugate roots and halve multiplicities of real roots to express it as a sum of two squares of real polynomials of degree at most $d$. The zero case is immediate. Average over $y$ and $-y$ to split each square into even and odd parts. Substitute $y^2=(z-l)/(u-z)$ and divide by $(1+y^2)^d$. For even $d$ this yields squares of degree at most $r$ before squaring plus $(z-l)(u-z)$ times squares of degree at most $r-1$ before squaring. For odd $d$ the two weights are $z-l$ and $u-z$ with degree at most $r$ before squaring. The identities extend to the endpoints.

Thus the moment functional is nonnegative on all such $p$. The cone generated by $(1,z,\ldots,z^d)$ on $K$ is closed since its unit-mass section is compact. A vector outside it would be separated by one of these polynomials. This also proves that every feasible finite table admits a finite atomic fit.

## 3. A sharp forecast and its error corners

Insert the new shift and variable reading $s$ into the table. Recompute $d$ and the blocks. The forecast is the intersection of the inequalities that every principal minor is nonnegative. This includes singular cases. Checking only full determinants would be insufficient.

Reverse both row and column order inside each block. Write $x_i=-h_i$ and $v_j(x)=(1,x,\ldots,x^j)^T$. The contribution of reading $i$ is $M_i/D_i$ times the factor below times $v_j(x_i)v_j(x_i)^T$, with $j$ the block size minus one.

| Degree | Factor in $F$ | Factor in $G$ |
|---|---|---|
| $2r$ | $1$ | $-(1+l h_i)(1+u h_i)$ |
| $2r+1$ | $1+l h_i$ | $-(1+u h_i)$ |

This follows by expanding the preceding weights. Every principal submatrix receives a rank-at-most-one update. Determinant terms using two updated rows vanish since those rows are proportional. Each minor is affine in $s$, so evaluating at $s=0,1$ gives its entire inequality. A feasible forecast is bounded because any pair of distinct readings bounds $\nu(K)$ by the strictly signed kernel difference on compact $K$. Every endpoint and intermediate value fits by section 2.

**Two corners suffice.** Sort energies in increasing order and number positions from zero. Then $D_i$ has sign $(-1)^i$. Increasing an even reading increases $F$ in positive semidefinite order and decreases $G$. The opposite holds for odd readings. This includes a reading at the reference.

Allow independent rectangles with energy and reading intervals. Require strict separation of energy bins including the target and one common $K$ with the gap condition throughout. A **high** choice takes both the higher energy and the higher reading. A **low** choice takes both lower endpoints.

* To check whether every point of the input rectangles fits, use high at even slots and low at odd slots, then reverse all choices. It suffices and is necessary that these two data sets fit.
* To minimize the target reading, insert the target slot into the ordering. Set its energy high. Choose high for inputs of the target's parity and low for the rest. Take the lower forecast endpoint there.
* To maximize the reading, reverse the choices including the target energy and take the upper endpoint. Both forecast corners must be feasible. Otherwise the script declines this shortcut. One infeasible corner cannot exclude a feasible interior.

**Proof with uncertain energies.** To establish $F\ge0$ at any input point take a fitting model at the corner with even slots low and odd slots high. Evaluate that model at the requested energies. Its even predictions lie at or below the requested responses by monotonicity. Its odd predictions lie at or above. Moving to the requested readings at these fixed energies only increases $F$. Use the opposite corner for $G$. Positive definiteness carries over too, since changing the grid just multiplies the representing measure by a strictly positive ratio of $Q$ factors.

For the lower bound, call the block increasing with the target $A$ and the other $B$. Start with any feasible model. Evaluate it at the lower-bound corner's energies, including the highest target energy. Its new target reading $s'$ is no larger than the original. Change the input responses to the prescribed corner. Block $A$ can only increase. If $s'$ were below that corner's minimum, $B$ would also pass there because it passes at the minimum and increases when $s$ decreases. This contradicts minimality. Reverse for the maximum. Both extremes are attained in the response class. At fixed energies convexity fills the interval between them. With uncertain energies we claim sharp outermost bounds.

Common instrument correlations can narrow the answer. Independent enclosing boxes are conservative. This saves a search over input vertices. The script still enumerates all principal minors of two small matrices.

## 4. How many levels are necessary?

A weighted moment matrix is a Gram matrix. Each contributing atom adds rank at most one. A positive definite $H_r(u-z)$ forces at least $r+1$ support points away from the starting endpoint $u$. For the probe $b=0$ and each such point represents a distinct coupled level. Uncoupled levels do not contribute.

For $K=[0,u]$ an exact result holds. Even allowing an unknown linear term, **the smallest number of finite poles in any atomic fit** equals

```math
 \mathrm{rank}\, H_{\lfloor(d-1)/2\rfloor}(z).
```

A continuous fit may have no isolated poles. The rank bound then counts distinct support points. The weight $z$ removes the entire affine contribution.

**Proof of attainability.** For $d=2r+1$ compress multiplication by $z$ to the polynomials of degree at most $r$ in $L^2(\sigma)$, identifying functions of zero norm with zero. The compression $T$ is positive, bounded by $u$ and has rank equal to the displayed weighted Gram rank. With $e=1$, $T^j e=z^j$ through $j=r$. These vectors span. Splitting powers between both sides of the inner product and using one extra multiplication gives all moments through $2r+1$ from the spectral measure of $(T,e)$. Cyclicity makes each eigenvalue simple and visible. Nonzero eigenvalues give the claimed count.

For $d=2r$ with $r\ge1$ apply the odd construction to $`z\,d\sigma`$ through degree $2r-1$. Its compression is strictly positive on the quotient, with dimension $`\mathrm{rank}\, H_{r-1}(z)`$. Divide the resulting weights by their positive nodes. This matches $c_1$ through $c_{2r}$. To see that the missing mass at zero is nonnegative, integrate the square of the polynomial of degree at most $r$ vanishing at every positive node and normalized to one at zero. Its integral against $\sigma$ is exactly the missing mass. At $d=0$ place all mass at zero. Since $Q>0$, conversion to $\nu$ preserves support.

## 5. Withholding a knob setting

The [companion simulation](../../../../papers/signal-2026-12-25/Inside-R130/Probe/check.py) supplies outward enclosures at 15 decimal places in the shift with exact input knob ratios. Write $x=L(E-E_0)$ and take $a=2$ in these units. Retain rows 1, 2, 3, 5, 6, 7 and 8. Use row 9 only for its lower energy bound $x_9^-$, since the tracked turn excludes coupled levels in $(0,x_9^-)$ of the auxiliary problem. This gives $K=[-1/(x_9^--2),1/2]$. Divide the companion enclosure for $xm$ by its positive $x$ interval.

The seven rectangles pass the two-corner test. The weaker $G=H_2(u-z)$ is positive definite, so at least **three further coupled levels** are needed beyond the starting pole for this probe. The inverse calculation then uses the fourth energy bin with the fourth knob ratio withheld.

| Quantity | Certified enclosure |
|---|---|
| Fourth $x$ bin | [1.7771531741429760, 1.7771531835801600] |
| Forecast $m_4$ | [0.229734812447, 0.229776529217] |
| Required fraction of the first return | (0.39999, 0.40001) |
| Withheld $m_4$ from the simulator | [0.229752971375, 0.229752973817] |
| Withheld fraction | 0.4 |

For the last conversion use the [probe error estimate](../Probe/Errors.md). With $b_{\rm probe}=1/2$ the first-turn phase belongs to $\pi\rho-\beta b_{\rm probe}x/L+[-4D,4D]$ and $m=\beta\cot\delta$. At $\rho=0.39999$ the whole response enclosure is above the forecast. At $\rho=0.40001$ it is below. Monotonicity on this turn excludes all more distant ratios. This is a synthetic omission test using the same forward model. It supplies no independent experimental validation.

## 6. An infinite tail with a finite prediction

On a unit segment take $u''=E u$, $u(0)=0$, $u(1)=1$ and observe $M(E)=7-3u'(1)$. For positive $E$ with the limit at zero,

$$
 M(0)=4,\qquad M(E)=7-3\sqrt E\coth\sqrt E
 =4-6E\sum_{n\ge1}\frac{1}{E+\pi^2n^2}.
$$

Expand $u-x$ in the Dirichlet sine basis. Its coefficient at $n$ is the coefficient of $x$ times $-E/(E+\pi^2 n^2)$. The identity $`u'(1)-1=E\int_0^1 xu\,dx`$ gives the sum. Thus $\mu$ has infinite mass with weights $6\pi^2 n^2$ and finite folded mass. Use only $K=[0,1/9]$ for the forecasts. Taylor sums with a geometric remainder certify input and withheld numbers from the hyperbolic formula.

| Input shifts | Raw radius | Smallest finite fit | Target | Outward forecast |
|---|---|---|---|---|
| 0, 1, 9, 25, 49 | 0.001 | 2 poles | 16 | [−5.015380, −5.001159] |
| Same five | 0.001 | 2 poles | 100 | [−23.586265, −22.438231] |
| Add 81 and 121 | 0.001 | 3 poles | 100 | [−23.003309, −22.996105] |
| Add 169 and 225 | 0.0001 | 4 poles | 256 | [−41.002456, −40.997517] |

The five-reading extrapolation to 100 has a finite lower bound where plain monotonicity gives none. The smallest fits can grow with precision and additional observations even though every finite table has a finite substitute. These data do not identify the far tail or a unique spatial cell.

## Reproduction and scope

Run `python -B check.py` with Python 3.10 or later and the sibling `Probe` directory present. The [transcript](../../../../papers/signal-2026-12-25/Inside-R130/Interior/check.txt) also covers a decreasing but impossible table, mixed feasible and infeasible boxes, singular data, unknown gain and offset, two-sided spectra and full vertex comparisons.

Run `lean -j4 -DwarningAsError=true Interior.lean` with the release Mathlib environment. The [24 checked statements](../../../../papers/signal-2026-12-25/Inside-R130/Interior/Interior-log.txt) include folding, the arbitrary-degree pointwise interpolation identity, cancellation of constants, alternating signs, weighted squares, the general determinant update and the sharp fixed-energy corner argument for monotone linear tests. The measure and separation arguments, compression proof, passage to uncertain energies and physical interpretation are mathematical prose. Neither the probe law nor fundamental dynamics follows from these inverse tests.
