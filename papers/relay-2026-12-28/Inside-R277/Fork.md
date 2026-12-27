# How well can a wrong first prediction hide?

[Guide](README.md) · [Interactive experiment](index.html) · [Calibration](Test.md) · [Derivation by finite tables](Tables.md) · [Exact-form tests](least.txt)

Suppose two paths leave a starting site. The candidate predicts equal chances. Once on a branch the device stays there until a marked return to the start, with probability $q$ per step. Can we check the first split by testing every rule for continuing a history?

## The setting

There is one setting, three memory states $0,1,2$ and six recorded transitions. The operators are

$$
K_{0i}=|i\rangle\langle0|/\sqrt2,\qquad
K_{ii}=\sqrt{1-q}|i\rangle\langle i|,\qquad
K_{i0}=\sqrt q |0\rangle\langle i|,\quad i=1,2.
$$

Keep all six labels, even where their coefficients vanish. Subscripts here denote source and destination. Take the empty history and each initial branch as the [calibration basis](Test.md). Its columns are $e_0,e_1/\sqrt2,e_2/\sqrt2$. Pool all eighteen residual tests by the specified rule, without merging redundant terms. Their normalization is

$$
Z=20+2(1+\sqrt{1-q})^2+2(1+\sqrt{q/2})^2.
$$

There are twelve zero candidate extensions, two with coefficient one, two stays and two returns. At $q=0$ the two absorbing sites retain independent weights. The additional reading needed is just the probability of the first branch. Any $q>0$ leaves one closed class.

## Sharp minimum over arbitrary hidden dimensions

Let $x=(1+t)/2$ be the actual first probability for mark $01$ with $-1\le t\le1$. Allow every complete repeatable rival with the same six labels. In particular it may give extra initial outcomes, change its return probabilities and retain hidden memory. Define

$$
f_q(z)=(\sqrt z-\sqrt{(1-q)z+q})^2.
$$

**The minimum possible click probability for this particular diagnostic is exactly**

$$
p_{\min}(q,t)=\frac{f_q(1+t)+f_q(1-t)}{2Z}.
$$

For $q>0$ this increases strictly with $|t|$. On $z>0$ the second derivative of $f_q$ is $q^2/(2[z((1-q)z+q)]^{3/2})$. Convexity and continuity give the claim including the endpoints.

**Lower bound.** Let $y$ be the other marked first probability for $02$. The empty history contributes $1-x-y$ to the numerator, since the two chosen first paths reproduce themselves exactly. Call their vectors $w_1,w_2$, with squared norms $x,y$. For $w_1$, the actual tuple of six next vectors has length $\sqrt x$ by completeness. Its predicted tuple has a stay vector $\sqrt{1-q}w_1$ and a differently marked return vector $\sqrt{q/2}f$, with $f$ the actual unit source. Its length is $\sqrt{(1-q)x+q/2}$. The reverse triangle inequality gives a squared discrepancy at least $f_q(2x)/2$, regardless of the angle between $w_1,w_2$. The same argument applies to the other tuple.

Now $f_q(v)-f_q(u)\le v-u$ for $v\ge u\ge0$. For instance expand the square and use that $\sqrt{z((1-q)z+q)}$ grows by at least $(1-q)(v-u)$ on this interval, by squaring both sides. [Lean](Record.lean) checks this inequality including the endpoints, the norm bound and the following elimination of the unwanted first outcomes.

$$
 Zp\ \ge\ 1-x-y+\tfrac12(f_q(2x)+f_q(2y))
 \ \ge\ \tfrac12(f_q(2x)+f_q(2-2x)).
$$

**Attainment.** Give the first two jumps probabilities $(1+t)/2$ and $(1-t)/2$. On the respective sites set $z=1+t,1-t$ and change the probability of return to

```math
q'_i=\frac{q}{(1-q)z+q}.
```

Use zero if both numerator and denominator vanish. Take positive square roots of the probabilities as amplitudes and keep the distinct marks. On each occupied branch the actual tuple is parallel to the predicted one. If a branch is empty the bound holds with equality anyway. The construction is complete, has no other initial outputs, and needs only three sites. Thus no larger hidden device can do better. [Sixty constructions and 200 arbitrary devices](least.py) check the formula numerically. An independent [semidefinite calculation](gram.py) allowed all consistent tables, including overlapping branch vectors.

## Why the return rate matters

For fixed $0<|t|<1$ and small positive $q$, rationalizing the roots gives $p_{\min}\sim q^2 t^2/(4Z(0)(1-t^2))$. If the rival changes the split alone and keeps the returns unchanged, the numerator instead equals $q[(\sqrt{1+t}-1)^2+(\sqrt{1-t}-1)^2]/2$. The ability to change an unmeasured rate costs an entire power of $q$ in detectability.

For a first probability of 80% versus 50%, these are the trial counts needed for a one-sided 95% exclusion by **zero clicks**. Each trial must be independent with a fresh source. The count is $\lceil\log(0.05)/\log(1-p_{\min})\rceil$. The formula tests either direction of a deviation of 30 percentage points or more. Values are calculated illustrations.

| Return probability | Smallest click probability | Required zero-click trials |
|---|---:|---:|
| 100% | 0.00368808 | 811 |
| 20% | 0.000166406 | 18,002 |
| 1% | 0.000000462245 | 6,480,835 |
| 0.1% | 0.00000000467141 | 641,291,388 |
| 0 | 0 | No finite count |

For contrast, when the first label is directly available, **20 first outcomes with 10 of each** have one-sided binomial tail about 0.00259 at $x=0.8$, and the reflected tail agrees at $0.2$. This illustrative dataset would already exclude either extreme. The acquisition cost depends on the actual data. No universal sample lower bound for other instruments follows from the table. An observer who can count that label should count it.

The result concerns which questions a bounded measurement can settle. The parameters and the physical implementation of the comparisons are supplied. There are no measured rates of nature in this example.
