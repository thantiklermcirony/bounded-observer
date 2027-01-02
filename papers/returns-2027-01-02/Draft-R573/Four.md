# A four-bit test on the same web

**R573 · Main result · Written proof with formal algebra and synthetic checks**

How can an observer test a law of scale without storing lengths, a map or a list of all the sizes it has seen? Compare two versions of the same web. Keep the winners of two kinds of races. Under a particular scaling relation, the imbalance of the winners must vanish separately for every pair. The size distribution can be arbitrary. This is a more direct route from R572 than the [interference experiment](Record.md).

[Simulated meshes](four.py) · [Results](four.txt) · [Exact checks](minimal.py) · [Lean algebra](Odds.lean) · [Common noise correction](Floor.md)

For an independent-source network that realizes the required Gaussian law, see [Terminals](Terminals.md). For a **different four-bit test that also works on bounded, non-Gaussian sources**, see [Gate](Gate.md).

## 1. What is assumed

For the geometric interpretation use flat periodic strict Delaunay meshes of dimension 3 or 4 and the [R572 covariances](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/scales-2027-01-02/Draft-R572/Contour.md). The measured variable $Z$ is the difference of the **real scale coefficients after the selected rotation** at two distinct sites of a connected finite period. At each configuration the model gives centered Gaussian draws with variance

```math
 R=\kappa^{-1} b^\top L^+ b,\qquad
 b=e_i-e_j,\qquad w_e=|e^*|/\ell_e .
```

$L$ is the weighted graph Laplacian. The coupling and the measurement gain must match within the pair. Mapping this coefficient to an actual physical sensor remains open. R572's contour is a choice. No observer access to fluctuations of physical spacetime has been established.

Take two copies $x,y$ of a shape at different scales, with matched sites and boundary conditions. Under dilation by $s$ from $x$ to $y$, a dual facet scales as $s^{d-1}$, a length as $s$, and the entire Laplacian as $s^{d-2}$. Consequently

$$
 r=W_y/W_x=s^d,\qquad t=R_x/R_y=s^{d-2}=r^\alpha,\qquad
 \alpha=(d-2)/d.
$$

$W$ is geometric volume. These ratios require no absolute calibration. More generally take any positive variances and volumes with $t=r^\alpha$. Conclusions concerning other dimensions are statements about this scaling model. Dimensions count directions in a Euclidean mesh. Equating these directions to physical spacetime or to spatial dimensions in a laboratory requires an additional model.

## 2. From two instruments to an exact balance

Each trial returns four binary comparisons. They are mutually independent conditional on the pair.

* A bit $B$ reports that $y$ won a sampling race with success odds $r$. For example, let events arrive at independent rates proportional to volume and record which region reports first. This requires a separate calibrated detector. $B'$ is a fresh repeat.
* For a fluctuation comparison form $E=Z_1^2+Z_2^2$ for each copy using independent draws. Keep $C=1$ if $E_x>E_y$. The second comparison uses fresh draws throughout. In total two such bits use eight scalar differences.

By the polar form of the two-dimensional Gaussian, $\Pr(E>v)=\exp(-v/(2R))$ for $v\ge0$. Integrating the survival function of $E_x$ against the density of $E_y$ gives $\Pr(C=1)=R_x/(R_x+R_y)$. Thus $p=\Pr(B=1)=r/(1+r)$ and $q=\Pr(C=1)=t/(1+t)$. The remainder needs only these probabilities and conditional independence. Other instruments giving the same odds work equally well.

Let $Z_0=+1$ when both $C$ bits win and $B$ loses, $-1$ when both lose and $B$ wins, and zero otherwise. Orient by the spare volume bit $T=(2B'-1)Z_0$. A direct multiplication gives

```math
 \begin{aligned}
 \mathbb E[Z_0\mid x,y]&=q^2(1-p)-(1-q)^2p
 =\frac{t^2-r}{(1+t)^2(1+r)},\\
 \mathbb E[T\mid x,y]&=\frac{(r-1)(t^2-r)}{(1+r)^2(1+t)^2}.
 \end{aligned}
```

**Result.** If $r\ne1$, the last expectation has the sign of $2\alpha-1$. Reversing the order of the two rooms leaves that sign unchanged. A distribution of pairs with a common exponent and nonzero chance of unequal volumes therefore preserves it. The zero occurs at $\alpha=1/2$, which means $d=4$ **under the geometric scaling law**. Equivalently the [matched-phase exponent](Record.md) is $k=2\alpha=1$. Only the exponent ratio is selected. Nothing in this reasoning requires a balance law in nature.

At $t^2=r$ the two nonzero signs occur equally often in the population, even conditional on the hidden pair and on $B'$. With independent trials and a fixed sample size, conditional on the count of nonzero trials, their positive count is exactly binomial with success probability $1/2$. Equal volumes give zero directed mean at every exponent. Natural variation or deliberate rescaling is essential for power. Severe size differences can reduce the fraction retained. Keep zero counts in any estimate of the unconditional mean.

## 3. What is minimal about the test

Let $m,n$ be positive coprime integers. Replace the two $C$ bits by $m$ and the one $B$ bit by $n$, keeping the two opposite unanimous outcomes. Their probability difference is

$$
 \frac{t^m-r^n}{(1+t)^m(1+r)^n}.
$$

Multiplying by the spare volume sign gives a test of $\alpha$ against any rational $n/m$ for arbitrarily ordered pairs. For $d>2$ integer, reduce $(d-2)/d$ to obtain the comparison counts.

**Lower bound.** Consider any statistic of at most $a$ fluctuation bits and $b$ volume bits per pair, with no other size information. Allow randomization independent of the pair, or stopping within those caps by pre-drawing unused bits. After multiplication by $(1+t)^a(1+r)^b$ its expected value is a polynomial of separate degrees at most $a,b$. At the null let $t=z^n,r=z^m$ for every $z>0$. Vanishing for all $z$ requires cancellation between monomials $t^ir^j$ with equal powers $ni+mj$. Distinct coincident powers require the differences in indices to be nonzero multiples of $m$ and $n$ respectively. Hence $a\ge m$ and $b\ge n$ for any test whose expectation vanishes at the null but differs somewhere else.

At the minimum the only collision is between $t^m$ and $r^n$. Every such nontrivial mean is a constant multiple of the displayed difference. Its sign reverses when $r$ crosses one at any alternative positive exponent. An extra bit is therefore necessary and sufficient for a uniformly directed sign over both orders under fixed per-channel budgets. The same lower bound holds under a total cap of $m+n$ with **fixed allocation**. We make no claim of minimal raw sensor cost, memory, sample complexity, or optimality among other instruments. See [exact rank checks](minimal.txt).

**For the half exponent even adaptive choice of channels cannot beat four bits.** With a hard total cap of three the expected statistic is a polynomial $P(p,q)$ of total degree at most three. Each conditional path contributes a product of at most three probabilities or complements. At balance $p=q^2/[q^2+(1-q)^2]$ for every $`0<q<1`$. This forces divisibility by $[q^2+(1-q)^2]p-q^2$. Indeed divide as a polynomial in $p$ over rational functions of $q$. The remainder vanishes identically and the linear divisor is primitive because its coefficients are coprime. Clearing denominators and cancelling their prime factors proves divisibility over real polynomials. The divisor already has total degree three. A constant multiple is the only possibility, and its sign reverses with the order. This proves the four-comparison minimum for this directed mean even with adaptive channel choice.

## 4. A check that catches cancellations

If different pairs have different effective exponents, signs can cancel. Use two independent copies of the original three-bit score $Z_0$ on the **same** matched pair and multiply them. Its expectation is the average of

$$
 \big[q^2(1-p)-(1-q)^2p\big]^2 .
$$

This is zero exactly when the odds identity holds almost surely, with no common exponent assumption. The signed six-bit result is fair conditional on being nonzero at the null. It has no direction of departure and may have much lower power. Repeating on a fresh pair instead would just square the pooled mean.

For example keep $r=4$ and choose fluctuation odds $t=1$ with probability $16/41$ or $t=4$ otherwise. The mean directed signal is zero but the same-pair squared signal equals $9/625$. [Exact calculation](minimal.txt). Even this test cannot detect a device that transforms both laws to satisfy the identity pointwise.

## 5. Numerical check and failures

[The simulation](four.py) uses the two nonuniform flat periodic shapes in [the inverse test](Metric.md). For each dimension it rebuilds the triangulation and angular Hessian at four dilations, using four choices of observed sites. It takes the inverse on the nonconstant sector, then generates fresh Gaussian contrasts and independent volume comparisons. It never substitutes a dimensional power for a computed variance in the two baseline runs. The variance scaling is checked separately. This tests the link to a computed geometric response within the assumed Gaussian model.

| Model | Positive | Negative | Mean of all trials |
|---|---:|---:|---:|
| 3D | 120,920 | 140,929 | −0.0166742 |
| 4D | 109,847 | 109,934 | −0.0000725 |
| 4D plus common noise variance 0.4 | 101,793 | 171,303 | −0.0579250 |
| 3D volume odds raised to power 2/3 | 137,167 | 137,646 | −0.0003992 |
| 3D variance gain drift | 124,423 | 124,477 | −0.0000450 |
| 4D variance gain drift | 117,442 | 90,617 | +0.0223542 |

There are 1,200,000 independent simulated trials per row, including zeros. Under this design simultaneous 99% coverage for the six means follows from the [bounded-mean argument](Record.md) with radius $\sqrt{2\log(1200)/1200000}<0.003438$. The displayed means are rounded. More than four fifths of the clean 4D trials yielded zero. A null-compatible result estimates a balance to limited precision.

* For the powered meter $p/(1-p)=r^{2/3}$ while $t=r^{1/3}$, a perfect counterfeit. Check pooling two equal disjoint volumes as in [Record](Record.md).
* A variance gain multiplying $R_y$ by $r^{-h}$ shifts the apparent exponent by $h$. The rows use $h=1/6$ in 3D and $h=0.20$ in 4D. An external gain check is essential.
* Adding a common independent Gaussian noise variance moves $t$ toward one. [Three sizes](Floor.md) allow an exact correction at a cost in sensitivity. Reusing the same volume bit for the direction instead gives a strictly negative mean even at balance. At $r=2.25$ it is about −0.222.
* Other Gaussian networks can be assigned precisely the same variance law. The test cannot identify a microscopic origin, distinguish all non-Gaussian models or establish gravitational dynamics. The [separate geometry check](Metric.md) rejects some networks with plausible covariance alone.

The [Lean file](Odds.lean) checks the algebra for the two odds, dimension equality, finite mixtures of squared gaps and common floor removal. The probabilistic interpretation, polynomial lower bound and R572 geometric input are written arguments. The [transcript](four.txt) is synthetic. No physical observations were supplied.
