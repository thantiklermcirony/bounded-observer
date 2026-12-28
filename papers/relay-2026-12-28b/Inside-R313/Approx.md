# The best coin a qubit can give

**Daniel John Murray · Bounded Observer · R313 · Mathematical construction for review**

[Guide](README.md) · [Exact comparison](Coin.md) · [Rational certificate](approx.py) · [Results](approx.txt)

A qubit and a four-label classical message have **exactly the same optimal worst-case error** in the sixteen-cell, one-query experiment. For either message the optimum $`\epsilon_*`$ satisfies

```math
 0.00000033167692359333661\ \le\ \epsilon_*
 \ \le\ 0.00000033167692359333665 .
```

Just **five preparations and four fixed queries** suffice for the displayed lower bound. The upper bound covers all nine preparations and every positive real query. This is a bound on probabilities, with no allowance for sampling noise.

## 1. Task and a five-row obstruction

The sender knows $`j\in\{0,\ldots,8\}`$, stores a message and loses access to the reader. The reader receives that message and a later choice $q>0$, then outputs one bit. Its target probability of one is

$$
 f_{W_j}(q)=\frac{q}{q+W_j},\qquad W_j=1+\frac{1489j}{27000}.
$$

Minimize the supremum of absolute error over $j,q$. Independent local randomness is free. There is no shared seed or entanglement, feedback, postselection or extra transcript. The reader is allowed to depend on $q$ arbitrarily. This is the single-message version of [the exact task](Coin.md).

Select the five weights $x_0,\ldots,x_4$ at indices $(0,1,4,7,8)$ in order. Put

$$
 Q(q)=\prod_{i=0}^4(q+x_i),\quad F_P(q)=\frac{qP(q)}{Q(q)},\quad
 c_i(P)=\frac{P(-x_i)}{Q'(-x_i)},\quad C(P)=\sum_i |c_i(P)|
$$

for real polynomials of degree at most three. Write $`C_*`$ for the maximum of $C(P)$ subject to $|F_P(q)|\le1$ for all positive $q$. This maximum exists. Bounds at any four distinct positive points bound the cubic coefficients by interpolation, and the feasible set is closed.

Every five qubit preparations are affinely dependent, since trace-one Hermitian matrices of size two form a real affine space of dimension three. Probability vectors on four labels have the same property. Thus there is a nonzero real vector $c$ with $\sum c_i=0$ annihilating the five actual output probabilities at **every** query. Partial fractions identify these zero-sum vectors exactly with the residues $c_i(P)$. Indeed $\sum_i c_i/(q+x_i)$ has denominator $Q$ and the zero sum cancels the degree-four term in its numerator. Conversely $F_P=\sum_i c_i(P)f_{x_i}$.

An error at most $\epsilon$ implies $\sup_q |F_P(q)|\le\epsilon C(P)$ for that dependence. Rescaling to supremum one gives $`\epsilon\ge 1/C_*`$. The following construction attains this value on all nine rows.

## 2. A certificate for the extremal cubic

Use the four positive rational nodes below, with the displayed decimals taken exactly.

| $\ell$ | $t_\ell$ | $F_U(t_\ell)$ |
|---:|---:|---:|
| 0 | 0.09705765700822890 | 1 |
| 1 | 0.61448406299605440 | −1 |
| 2 | 2.37491577634597384 | 1 |
| 3 | 15.03553607757336508 | −1 |

These equations define a rational cubic $U$. For Lagrange cardinal polynomials $L_\ell$ at the nodes put $U_\ell(q)=(-1)^\ell L_\ell(q)Q(t_\ell)/t_\ell$. Each $U_\ell(-x)>0$ for $x>0$ by counting negative factors, and $U=\sum_\ell U_\ell$. For any cubic $P$,

$$
 P(-x)=\sum_\ell U_\ell(-x)(-1)^\ell F_P(t_\ell).
$$

Consequently $|P(-x)|\le U(-x)$ under just the four node constraints. This gives $`C_*\le C(U)`$, and the proof in §1 gives error at least $1/C(U)$ even for the twenty selected entries alone.

The [certificate](approx.py) proves $\sup_{q>0}|F_U(q)|\le1+\eta$ with $\eta=10^{-16}$. It maps $q=y/(1-y)$ and checks positivity on $[0,1]$ of both degree-five polynomials

$$
 (1-y)^5\big[(1+\eta)Q(q)\pm qU(q)\big].
$$

If the polynomial in $q$ before substitution has coefficients $a_i$, the Bernstein coefficients after substitution are $a_i/\binom5i$. The Bernstein basis is nonnegative and sums to one. Repeatedly bisecting and averaging adjacent coefficients gives the exact Bernstein coefficients on each half by the binomial identity. Both tests end with strictly positive coefficients on every final interval. Thus

```math
 C(U)/(1+\eta)\le C_*\le C(U).
```

For the upper construction we need the actual maximizing cubic, without assuming these nodes are its exact extrema. Choose any maximizer $P$, orient it with $P(-x_0)\ge0$ and write $\zeta=10^{-10}$. The certificate checks $\eta C(U)|Q'(-x_0)|<\zeta U_\ell(-x_0)$ for each $\ell$. The nonnegative differences at the five poles sum with weights $1/|Q'(-x_i)|$ to $`C(U)-C_*\le\eta C(U)`$. Hence

$$
 \sum_\ell U_\ell(-x_0)\big[1-(-1)^\ell F_P(t_\ell)\big]
 \le\eta C(U)|Q'(-x_0)|.
$$

Each bracket lies in $[0,\zeta]$. Interpolation now gives **simultaneous enclosures**

$$
 (1-\zeta)U(-x)\le P(-x)\le U(-x) \qquad (x>0).
$$

These also hold for $U$ itself. Thus the rest of the proof can be checked for the exact optimum and for an explicit rational implementation at once.

## 3. Extending the five rows to nine

Take $P$ as above or use $U$ directly. Abbreviate $c_i=c_i(P)$, $m_i=|c_i|$, $C=\sum_i m_i$. The enclosure implies $c_i=(-1)^i m_i$. For each target weight $w$ construct signed coefficients $\lambda_i$ with

$$
 \sum_i\lambda_i=1,\qquad \sum_i(-1)^i\lambda_i=0,\qquad
 g_w(q)=\sum_i\lambda_i f_{x_i}(q).
$$

These coefficients are mathematical coordinates. The physical encodings in §4 use only positive states or probabilities.

For $w=x_a$ take $\lambda_i=\mathbf1_{i=a}-(-1)^a c_i/C$. Both constraints hold and the error is $(-1)^a F_P/C$ when subtracting actual from target.

For any remaining $w$, set

$$
 R=\frac{Q(-w)}{P(-w)},\qquad S=\sum_i\frac{m_i}{x_i-w},\qquad
 \lambda_i=c_i R\left(\frac1{x_i-w}-\frac SC\right).
$$

The constraints follow from $\sum c_i=0$ and $\sum c_i/(x_i-w)=1/R$ by partial fractions. The same identity gives

$$
 f_w(q)-g_w(q)=\frac{F_P(q)}{C}R\left(S+\frac C{q+w}\right).
$$

The last factor is affine in $1/(q+w)$, so its magnitude is bounded by the larger endpoint magnitude $|RS|$ or $|R(S+C/w)|$. Substitution of the enclosures from §2 using exact rational intervals gives upper bounds $0.237055,0.991788,0.276396,0.900123$ in order for $j=2,3,5,6$. All are below one. Thus those extra preparations do not raise the worst error.

## 4. Two physical implementations of the same probabilities

The two constraints fix the sum of the even-index coordinates and the sum of the odd-index coordinates at $1/2$ each. Write

$$
 y=(\lambda_0,\lambda_1,\lambda_4),\qquad
 b=(f_{x_2}+f_{x_3})/2,\qquad
 d=(f_{x_0}-f_{x_2},f_{x_1}-f_{x_3},f_{x_4}-f_{x_2}).
$$

Then $g_w=b+y\cdot d$. For all nine rows the rational intervals prove

```math
 \|y\|_2<0.94,\qquad y_i\ge v_i,\qquad
 \sum_i(y_i-v_i)\le2,\qquad v=(-1/4,-1/3,-3/10).
```

For every $q>0$ the difference of two fractions gives

```math
 \|d\|_2\le \frac{0.46q}{(q+1)(q+x_2)},\qquad
 b\ge\frac{q}{q+x_3},\qquad 1-b\ge\frac1{q+1}.
```

Here the norm of the three corresponding weight differences is below $0.46$. Since $x_3/x_2<1.14$ and $1.85\cdot0.46\cdot1.14<1$, even $`1.85\|d\|_2\le\min(b,1-b)`$.

* **Qubit.** Use the three Pauli matrices $\sigma$. Send $(I+y\cdot\sigma)/2$ and measure the binary effect $bI+d\cdot\sigma$. The norm bounds put the state and effect in range. The trace rule gives $g_w$.
* **Four classical labels.** The vector $y$ is a mixture of $v$ and $v+2e_i$ for the three coordinate vectors. The latter probabilities are $(y_i-v_i)/2$ and the remaining probability goes to $v$. Send the sampled vertex $z$ as a label. The reader gives one with probability $b+z\cdot d$. Every vertex has norm below $1.85$, so this is valid for every query. Averaging gives $g_w$.

For an extremal $P$ this proves equality $`\epsilon_*=1/C_*`$. Substituting the rational $U$ gives a concrete scheme attaining the exact optimum $1/C(U)$ on the twenty selected inputs and at most $(1+\eta)/C(U)$ over the full task. The [log](approx.txt) rounds these bounds outwards. No estimate here implies the same equivalence for two unknown messages, repeated questions, other weights or a device with feedback.
