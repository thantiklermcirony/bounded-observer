# Twenty-two moments can agree

**Daniel John Murray · Bounded Observer · R186 · A count experiment under loss**

[Guide](README.md) · [Origin of the count law](Limit.md) · [Exact arithmetic](sample.py) · [Transcript](sample.txt)

An observer who misses a large fraction of a record can lose a simple test long before losing all the information. How costly is it to recover the difference?

Take the limiting count law of [Limit](Limit.md) and retain a fraction $`0<f\le1`$ independently of the answers. Compare this with a Poisson count whose nonnegative rate can be randomly chosen by any classical recipe. This is the large-sample limit of the identical-product mixture model for sparse counts. It allows an arbitrary distribution of common rates. An unrestricted classical source can simply draw from the target distribution and is outside this comparison.

**Result for this calibration.** The distance in total variation from the closest such mixture has order $f^{23}$ as $f\downarrow0$. At fixed nontrivial error targets the required number of independent runs has order $f^{-23}$. The first 22 factorial moments can agree exactly with a positive mixture. The 23rd precludes agreement. For every fixed positive retention, a bounded score using only counts through 23 separates the distributions. These are statements about the limiting experiment. We take the large-system limit first. There is no uniform assertion for arbitrarily small samples of a finite device.

The use of positivity of moment matrices to test count distributions has a substantial history. See [Simon, Selvadoray, Arvind and Mukunda on classicality conditions](https://arxiv.org/abs/quant-ph/9709030). The calculation here determines the critical order for a specified interval of strengths, connects it to a physical thinning limit, and bounds both directions of the statistical cost. We make no priority claim.

## 1. A signed rate with a positive probability law

Let $L_f$ have probability generating function
$$
 G_f(t)=[1+2\nu f(1-t)-\nu f^2(1-t)^2]^{-1/2},\quad
 3.9999\le\nu\le4 .
$$
The interval includes the exact strength $(2-4\chi+32\chi^2)^2$ in Limit since $0<\chi<0.000000656$. Let $T=U-V$ for independent gamma variables of shape $1/2$ with scales $\sqrt{\nu^2+\nu}+\nu$ and $\sqrt{\nu^2+\nu}-\nu$, respectively. The scales are positive and the second is less than $1/2$. The moment generating function is
$$
 M(s)=\mathbb E e^{sT}=(1-2\nu s-\nu s^2)^{-1/2}.
$$
Thus $G_f(t)=M(f(t-1))$ and

```math
 \Pr(L_f=k)=\frac{f^k}{k!}\mathbb E[e^{-fT}T^k],\qquad
 \mathbb E(L_f)_{\underline k}=f^k m_k,\qquad m_k=\mathbb E T^k .
```

The exponential moments needed for differentiation exist in neighborhoods of $-f$ and zero. The underlined exponent denotes a falling factorial. This is an integral representation with a real variable of both signs. It is not a prescription for drawing a Poisson variable with negative rate.

Differentiating $M$ gives
$$
 m_0=1,\quad m_1=\nu,\quad
 m_{j+1}=(2j+1)\nu m_j+j^2\nu m_{j-1}.
$$
Define $[P,Q]=\mathbb E[T P(T)Q(T)]$. For a nonnegative rate this form must be positive semidefinite. Ordinary moments $\mathbb E[P(T)^2]$ are strictly positive for nonzero real polynomials since $T$ has continuous full support.

## 2. Exact location of the first obstruction

The [rational certificate](sample.py) establishes two facts uniformly on the interval above.

* $[P,P]>0$ for every nonzero polynomial of degree at most 10.
* One fixed monic polynomial $`P_*`$ of degree 11 has $`[P_*,P_*]<0`$.

For a reproducible definition of $`P_*`$, compute at $\nu=4$. Start with $P_{-1}=0,P_0=1$, $h_{-1}=1$. For $j=0,\dots,10$ put
$$
 h_j=[P_j,P_j],\quad
 P_{j+1}=\left(t-\frac{[tP_j,P_j]}{h_j}\right)P_j
            -\frac{h_j}{h_{j-1}}P_{j-1}.
$$
Take $`P_*=P_{11}`$. The replay checks all entries of the degree-ten Gram matrix in this fixed basis. Its central values are diagonal with positive entries. For $s=\nu-4$ expand each entry as a polynomial in $s$. The sum of absolute nonconstant coefficients weighted by $(10^{-4})^j$ is strictly smaller than $\sqrt{h_i h_k}/11$ for entry $(i,k)$. Diagonal normalization gives a perturbation with every absolute row sum below one. The degree-eleven negative entry has perturbation below one sixtieth of its central magnitude. All comparisons are rational, including the squared off-diagonal tests.

## 3. Constructing the positive match through degree 22

Work in polynomials of degree at most ten with the positive inner product $`[\, ,\,]`$. Define $A$ by $[AP,Q]=[tP,Q]$. It is self-adjoint and strictly positive, since $[tP,P]=\mathbb E[T^2P(T)^2]>0$. The constant polynomial is cyclic because its powers under $A$ through ten give the monomials. Hence $A$ has eleven distinct positive eigenvalues $x_i$. Let $R(t)=\prod_{i=1}^{11}(t-x_i)$. Then $[R,Q]=0$ for degrees through ten. Indeed $A^{11}1$ represents the projected eleventh monomial, so this follows from $R(A)1=0$.

Use nodes zero and the eleven $x_i$. Integrating the degree-eleven interpolation polynomial defines weights on those nodes. A polynomial of degree at most 22 differs from its interpolant by $tR(t)Q(t)$ with $\deg Q\le10$, whose expectation is zero. Each weight equals the expected square of its Lagrange basis polynomial, hence is strictly positive. The weights sum to one. Denote the resulting nonnegative discrete variable by $T_+$.

A mixture with Poisson rate $fT_+$ therefore has exactly the first 22 factorial moments of $L_f$. The negative form of degree 11 in §2 involves powers only through 23. Any nonnegative rate matching through order 23 would give this same negative value after division of the rate by $f$, an impossibility.

## 4. The distance under loss

Write $`-tP_*(t)^2=\sum_{k=0}^{23}a_k t^k`$. Use the bounded score
$$
 W_f(k)=a_k k! f^{23-k}\quad(0\le k\le23),\qquad W_f(k)=0\quad(k>23).
$$
At a Poisson rate $r$ its expectation is $`-f^{23}e^{-r}(r/f)P_*(r/f)^2\le0`$. The same holds for mixtures. Under the target law the expectation is

```math
 f^{23}\mathbb E[-T e^{-fT}P_*(T)^2]\ge c f^{23},\qquad
 c=-[P_*,P_*]>0.
```

The inequality holds because the derivative of the bracketed expectation with respect to $f$ is the expectation of $`T^2 e^{-fT}P_*^2`$, which is nonnegative. Since $`\|W_f\|_\infty\le\max |a_k|k!`$ uniformly, the total variation distance is at least a positive constant times $f^{23}$.

For the upper bound use $T_+$ above. The two generating functions agree in their expansion through degree 22 in $f$. In the coefficient sum norm the polynomial $(t-1)^j$ has norm $2^j$. For sufficiently small $f$ the tails starting at 23 have combined norm at most
$$
 \sum_{j\ge23}\frac{(2f)^j}{j!}\big(\mathbb E|T|^j+\mathbb E T_+^j\big)=O(f^{23})
$$
by exponential integrability near zero. This bounds the probability differences in absolute sum. The lower and upper orders coincide.

## 5. The number of independent trials

Against the particular matching mixture, the distance of $n$ independent draws is at most $n$ times the one-draw distance by coupling. To obtain fixed type I and type II errors with sum below one requires $n=\Omega(f^{-23})$.

For sufficiency, $\mathbb E W_f^2\le C f^{23}$ under the target for a fixed finite $C$. Indeed $\Pr(L_f=k)=O(f^k)$ for each $k\le23$, and $2(23-k)+k\ge23$. Choose a constant $b>0$ so that $|bW_f|\le1/2$ and $bC\le c/2$. Under any sequence with conditional null scores of nonpositive mean, $\prod(1+bW_f)$ has expectation at most one. Reject when it reaches a fixed reciprocal significance threshold at the designated sample size. Under independent target draws the log increment has mean at least $bc f^{23}/2$ by $\log(1+y)\ge y-y^2$ for $|y|\le1/2$, and variance at most $4 b^2 C f^{23}$. Chebyshev's inequality gives any fixed desired power with a sufficiently large constant times $f^{-23}$ draws. The constants can be very unfavorable. This is a rate theorem, not a practical sample-size promise.

## 6. A finite example with half the records

For a sample of size $m$ and $-tP(t)^2=\sum a_k t^k$, use weights $w_k=a_k m^k/\binom mk$ through the polynomial degree, zero above it. Take $m$ strictly larger than that degree. At a binomial rate $p<1$ the expectation is $-(1-p)^m uP(u)^2\le0$ with $u=mp/(1-p)$, and at one it is zero. A positive rescaling preserves the bound. Substituting $`P(t)=P_*(t/f)`$ with the corresponding positive factor gives convergent versions of §4 for growing samples.

For $m=32,N=64$, choose $P(t)=17-14t+2t^2$ and normalize the weights by their maximum absolute value. We chose these coefficients using the model probabilities. No observed data informed them. The full score depends only on counts one through five. In the ideal reference of [Errors](Errors.md), the probability of $j$ changes is
$$
 \binom Nj4^{-N}\left|\sum_{i=0}^N e^{i(N-2i)^2/N}
     \sum_{\ell=0}^i(-1)^\ell\binom j\ell\binom{N-j}{i-\ell}\right|^2 .
$$
This follows by expanding a fixed output string in the $X$ basis and grouping overlaps. Use hypergeometric sampling for each $j$. The degree-240 cosine calculation bounds the total absolute probability error by $2^N 64^{241}/241!$ using the triangle inequality. The score lies between 0.00673 and 0.00674. Each physical window is included by subtracting twice the vector error in Errors §2 for a signed score of norm one. The result remains **above 0.00559** in the unperturbed five-window model. This small margin does not inherit the full-sample timing tolerance or its 24-run decision rule.
