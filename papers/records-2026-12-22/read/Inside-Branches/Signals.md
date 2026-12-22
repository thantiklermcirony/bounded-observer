[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Branches/Signals.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Two preparations that look identical until the system runs

[Guide](README.md) · [Exact rank](Rank.md) · [Fixed-coupling tests](Approximation.md) · [Calculation](../../collection/Inside-Branches/hidden.py) · [Numbers](../../collection/Inside-Branches/hidden.txt)

**The question.** A reader is given all the statistics of small groups of signs. Could it miss something large about what a single sign will do next? The following example needs 34 signs. Two initial distributions agree on every measurement of up to six of them. Run the same 16 local updates. The chance of a plus on the same final sign is 58.234% in one preparation and 41.766% in the other.

These are predictions for a prescribed dynamics. The number of signs read initially is a limit on joint order. It places no limit on how many different low-order statistics the reader can keep or how accurately they are known. Every initial marginal on up to six sites is available, including every pair at every separation.

## 1. A line with one extra neighbour at each step

Use spine signs $x_0,x_1,\ldots,x_d,B=x_{d+1}$, and a pendant $y_i$ attached to $x_i$ for $1\le i\le d$. There are $2d+2$ signs. Take the [common comparison](../Inside-Comparison/Control.md) $v=2nm/(n^2+m^2)$ from positive unequal sizes. **Choose** a zero-field Ising conditional redraw with $\tanh J=v$ on every edge. This is the bridge we test. It does not follow just from having a finite record.

~~~
      y1    y2                     yd
      |     |                      |
x0 -- x1 -- x2 -- ... -- x(d−1) -- xd -- B
~~~

The vertical line at the right denotes the pendant on $x_d$. Redraw $x_d,x_{d-1},\ldots,x_1$ in that order, measuring $x_1$ last. All other signs remain untouched. Each prescribed update uses fresh randomness. The [three-sign rule](../../collection/Inside-Branches/Fork.lean) for left sign $L$, pendant $Y$ and right sign $Z$ is

$$
f(L,Y,Z)=\alpha(L+Y)+(\alpha+\beta LY)Z,\qquad
\alpha=\frac{v(1+v^2)}{1+3v^2},\qquad \beta=\frac{-2v^3}{1+3v^2}.
$$

Substitution at neighbour sums $3,1$ and simultaneous sign reversal prove the formula. Set $\rho=(1-v^2)/(1+3v^2)$. Then $\alpha-\beta=v$ and $\alpha+\beta=v\rho$. Opposite side signs transmit the larger fraction $v$ of a change arriving from the right. Aligned signs transmit $v\rho$.

**Why order matters.** In this sweep, when $x_i$ is redrawn, $x_{i-1}$ and $y_i$ are still their original values. These $d$ pairs are disjoint and the first redraw erases the initial $x_d$. Starting with $B$, each additional step multiplies the incoming coefficient by $\alpha+\beta x_{i-1}y_i$ and adds a term independent of $B$. Thus the coefficient of the product of all signs except $x_d$ is exactly $\beta^d$. The two uniform initial laws with that product fixed to opposite signs agree through order $2d$ and yield means separated by $2|\beta|^d$. This exact separation can be tiny.

### Exponentially many short questions

Fix alternating initial spine signs through $x_d$. Encode bit $e_i$ by aligning $y_i$ with $x_{i-1}$ for one and opposing it for zero. A question $`q\in\{0,1\}^d`$ chooses which pendants to redraw once **before** the sweep. Their neighbours $x_i$ still have their original values. A refreshed pendant agrees with its left sign with probability $b=(1-v)/2$.

For each fixed question and input, take half the difference of final means at $B=+1$ and $B=-1$. This cancels the additive terms. The answer matrix, with questions indexing rows and input words indexing columns, is

```math
\begin{pmatrix}v&v\rho\\ c&c\end{pmatrix}^{\otimes d},
\qquad c=v(1-b+\rho b).
```

The factor determinant $cv(1-\rho)$ is positive. [Questions.lean](../../collection/Inside-Branches/Questions.lean) constructs an inverse and proves row independence for every $d$. The signed differences are linear functionals of the original predictions, so the latter are also independent. At most $2d$ prescribed updates per question suffice. This supplies a short-schedule exponential lower bound. The [exact maximum over all finite schedules](Rank.md) is larger.

## 2. Making the disagreement large

Choose nodes $0\le\theta_i\le1$ and signed weights with

$$
\sum_i |w_i|=1,\qquad
\sum_i w_i(2\theta_i-1)^j=0\quad(0\le j\le r).
$$

To produce one input under orientation $`H\in\{-1,1\}`$, draw index $i$ with probability $|w_i|$ and set $`B=H\,\mathrm{sign}(w_i)`$. Each left sign $x_{k-1}$ is an independent fair sign. Set each $y_k$ equal to its left sign with probability $\theta_i$, otherwise opposite, independently conditional on $i$. Give $x_d$ an independent fair initial value.

**Initial equality.** A product that omits $B$ has the same distribution under both orientations. A product including $B$ and a lone member of any pair, or the spare $x_d$, has zero mean. Otherwise a product including $B$ of order at most $2r+2$ contains $j\le r$ complete pairs. Its mean is $H\sum_i w_i(2\theta_i-1)^j=0$. Expanding the indicators $\prod_k(1+s_k x_k)/2$ shows equality of the full joint marginals. [Mask.lean](../../collection/Inside-Branches/Mask.lean) checks the pair argument and cancellation for arbitrary finite mixtures.

**Final separation.** Conditional on the index, every upcoming pair is fresh and symmetric relative to the current incoming sign. Averaging over the pair kills the additive part and multiplies the incoming mean by $g(\theta)=v(1-\theta+\rho\theta)$. The final mean is $HS$ where

$$
S=\sum_i w_i g(\theta_i)^d,\qquad
\Pr(x_1=+1\mid H)=\frac{1+HS}{2}.
$$

[Six.lean](../../collection/Inside-Branches/Six.lean) uses $n=4,m=5,d=16$, nodes $(0,1,4,8)/8$ and weights $(21,-32,14,-3)/70$. It checks positivity of the node ranges, absolute normalization, the moment identities and the strict bound $0.58233<\Pr(+\mid H=+1)<0.58234$ for the recurrence.

| Sizes | Signs | Updates | All marginals agree through | Plus under $H=+1$ | Plus under $H=-1$ |
|---|---:|---:|---:|---:|---:|
| 3, 4 | 18 | 8 | 4 | 61.618% | 38.382% |
| 4, 5 | 34 | 16 | 6 | 58.234% | 41.766% |
| 16, 17 | 514 | 256 | 10 | 61.994% | 38.006% |
| 32, 33 | 2,050 | 1,024 | 18 | 61.841% | 38.159% |

The [exact script](../../collection/Inside-Branches/hidden.py) uses $r+2$ distinct nodes and weights proportional to $1/\prod_{j\ne i}(\theta_i-\theta_j)$, oriented positive at zero. The leading coefficient of the Lagrange interpolant of any polynomial through degree $r$ vanishes, giving the cancellations. Small direct checks sum over 18,688 update histories. The larger cases use rational recurrence and moment identities. These are constructed, correlated inputs. An implementation must control unintended information about the preparation, especially through timing, and discard the preparation label before prediction.

## 3. A sharp order scale for this test family

Here the pair structure is assumed, the unknown initial law is any mixture over $(\theta,B)$, and the required error is absolute error in the final **mean**. For $m=n+1$ and $n(n+1)\ge d$, the required moment order for any fixed tolerance in $(0,0.17)$ grows as $\Theta(\sqrt d)$.

**Lower bound.** Fix $r\ge1$ and $d\ge16r^2$. Put $t=1/(4r^2)$. In addition to zero, use the $r+1$ scaled extrema of the Chebyshev polynomial on $[t,1]$,

$$
p_j=t+(1-t)(1-\cos(\pi j/r))/2,\qquad
\lambda_j=\prod_{l\ne j}\frac{-p_l}{p_j-p_l}\quad(0\le j\le r).
$$

Evaluation at zero of any degree-$`r`$ interpolant equals the linear combination with weights $\lambda_j$. Their signs alternate starting positive. Interpolating the polynomial $T_r((1+t-2p)/(1-t))$ gives

```math
L=\sum|\lambda_j|=T_r((1+t)/(1-t))=\cosh(2r\mathrm{atanh}\,\sqrt t)\le5/3.
```

The last bound follows because $\mathrm{atanh}(u)/u$ increases on $(0,1)$ by its power series and $\sqrt t\le1/2$. Use weights $(1,-\lambda_0,\dots,-\lambda_r)/(1+L)$. Here $v=1-1/(2n(n+1)+1)$ gives $v^d\ge1-d(1-v)>1/2$ and $\rho\le1/4$. On $[t,1]$ the attenuating factor $(1-(1-\rho)p)^d\le e^{-3}$. Therefore

$$
S\ge v^d\frac{1-Le^{-3}}{1+L}>0.17.
$$

The inputs agree through order $2r+2$, so any such forecast misses one of the means by at least $S$.

**Upper bound.** Write $1-2\theta=\cos x$. The gain to the power $d$ is

$$
g(\theta)^d=v^d\left(\frac{1+\rho}{2}+\frac{1-\rho}{2}\cos x\right)^d.
$$

The parenthesis is the characteristic function of one symmetric step in $`\{-1,0,1\}`$ with probability $(1+\rho)/2$ at zero. In the sum of $d$ independent steps, drop frequencies beyond $r$ in absolute value. The remaining cosines are polynomials of degree at most $r$ in $1-2\theta$. The uniform error is bounded by the discarded probability, at most $2\exp(-r^2/(2d))$ by the exponential moment bound $\cosh u\le e^{u^2/2}$. For $r\le d$ the required expectations with $B$ use at most $2r+1$ signs, by taking $r$ complete pairs. For $r>d$ simply use the full expression.

This upper bound uses the conditional independence of the pairs. At fixed $v<1$ the entire endpoint contribution in this family decays at least as fast as $v^d$. The [tree experiment](Approximation.md) exhibits a separate large effect with fixed coupling. The interpolation method is related to [dual polynomials for OR](https://arxiv.org/abs/0803.4516), [symmetric Boolean approximation](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/Paturi_1992_stoc.pdf) and [moment matching](https://arxiv.org/abs/1906.00326). The contribution here is the specified conditional contact, preparation and single-site readout. No claim of literature priority is required.
