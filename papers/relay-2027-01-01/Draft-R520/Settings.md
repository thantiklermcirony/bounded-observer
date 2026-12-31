# How many hidden settings can the observer afford?

**R520 · A sharp finite resource law** · [Unrestricted result](Rank.md) · [Exact examples](settings.py) · [Output](settings.txt)

A fixed link can be studied one use at a time. If it might change, a collection of short records can leave an ambiguity that no quantity of additional short records will settle. Here the number of distinct settings matters in addition to the number of independent distinctions.

## The law

Use [the same access model](Rank.md), now with calibrated input and output coordinates for a real $k$ by $k$ contrast map. One channel use and a known readout can estimate any one entry using a bounded signed score. For example, randomly choose the positive or negative preparation in a contrast and multiply the readout by the input sign and the normalization factor. Hidden settings are independent across blocks and fixed for the calls within each block. We compare two promises.

* **Loss.** Each setting is singular. There are at most $a$ distinct maps.
* **Retention.** Each setting has full rank. There are at most $b$ distinct maps.

The threshold is the least number of uses in one block for which the families of possible probability laws of all experiments are disjoint. It does not count the number of blocks needed to estimate the laws. For positive integers $a,b,k$ define

$$
s=\min(2a,2b,a+b-1).
$$

Then the thresholds are

$$
\boxed{
n=\min(s,2k,k+b-1),\qquad
n_+=\min(s,k)\quad\text{if every determinant is nonnegative}.
}
$$

In particular when $a=b=m$ these reduce to $\min(2m-1,2k)$ and $\min(2m-1,k)$. With three contrasts and equal caps, the unrestricted thresholds are $1,3,5,6,6,\ldots$. With a known orientation they are $1,3,3,\ldots$.

When hidden support sizes are unequal, it matters **which possibility** has fewer settings. At $k=3$, loss on at most three settings versus retention on four can require six uses. Reversing the caps requires only five.

## Upper bound

With $l$ calls on one setting, independent conditional scores give any entry monomial of degree at most $l$ in expectation. Thus all polynomial moments up to that degree are accessible. We need to show two candidate probability measures of opposite types cannot agree on every such moment.

1. The squared determinant separates at degree $2k$. For a known nonnegative determinant use degree $k$.
2. A polynomial vanishing precisely on one finite support is the product of squared distances to its points. This costs at most $2a$ or $2b$. Equivalently, sum the squares of the coordinate differences in any chart. Only the zero set matters.
3. A scalar linear functional can separate all distinct support points because the forbidden choices are finitely many proper hyperplanes. Interpolating an indicator of one point on that line takes degree at most $a+b-1$.
4. To use the smaller support on the retention side, choose one full map and a polynomial taking value one there and zero on the other full maps. This needs degree at most $b-1$. Multiply by the determinant. The result vanishes on every singular map. Its retention expectation is the mass of one setting times a nonzero determinant, so cancellation between orientations is impossible.

These tests can depend on the candidate supports in the proof. The full finite list of entry monomials is chosen in advance and contains the information needed for any such linear combination. No knowledge of the realized settings is required to measure it.

## Matching lower bound with a single real parameter

Take the claimed threshold $l=n$ or $n_+$. Place settings at the integers $j=0,\ldots,l$. Assign one parity to loss and the other to retention. Within either parity give $j$ weight $\binom lj/2^{l-1}$. The two laws have identical expectations for every polynomial of degree less than $l$. Their signed difference on $j^l$ has magnitude $l!/2^{l-1}$. This is the $`l`$th forward difference, or follows by differentiating $(1-e^t)^l$ at zero.

The two parities have sizes $\lfloor(l+1)/2\rfloor$ and $\lceil(l+1)/2\rceil$. In the unrestricted case choose the loss size in $[l+1-b,\min(a,k)]$. Such a parity exists because $l\le2a,2b,2k,a+b-1,k+b-1$. For the oriented case choose the loss size in $[l+1-b,a]$ by $l\le s$.

Construct $k$ diagonal gains affine in the parameter $j$.

* In the unrestricted case use a separate factor $j-r$ for each loss location $r$.
* In the oriented case use two factors $j-r$ at every interior loss location. At a loss endpoint use just one factor, $j$ at zero or $l-j$ at the other end. There are exactly $l$ factors because the $l$ consecutive edges each touch one loss vertex. The interior factors are squared in the determinant and the endpoint factors are nonnegative.
* Fill any remaining slots with constants one. Divide every gain by $kl$.

The sum of absolute gains is at most one. The measure-and-prepare construction in [the unrestricted proof](Rank.md) therefore gives genuine quantum channels and also a fully classical realization. At a loss setting at least one gain is zero. At a retention setting all absolute gains are at least $1/(kl)$. In the oriented case the determinant is nonnegative throughout the list.

Any transcript from fewer than $l$ channel uses has probability polynomial in $j$ of degree less than $l$, since the channel itself is affine. Its probability is therefore identical under both laws, even for adaptive experiments with quantum memory. A single nonconstant gain raised to degree $l$ has different expectations. This proves both thresholds.

The construction uses no assumption that a continuous physical parameter exists. The parameter takes just $l+1$ integer values. It also explains a seemingly odd feature of the law. For $k=b$ and $a>b$, the cap $k+b-1$ prevents using an extra loss location that would need one more affine zero.

## A finite separation bound

Here is a conservative estimate for the idealized sampling problem. Use one common positive scalar to rescale all matrix entries to $[-1,1]$ and suppose every retained map has least singular value at least $g$, with $`0<g\le1`$ in that scale. Write $D=k^2$ and $h=g/[2(a+b)^2D^{3/2}]$. Each pair of opposite types has Frobenius distance at least $g$, by testing on a null vector of the singular map. The same bound applies to full maps of opposite determinant signs, since their line segment meets a singular matrix.

Given two finite sets of opposite labels with these cross distances, choose coefficients uniformly on $[-1,1]^D$ and divide by $D$. The resulting linear functional has coefficient sum in absolute value at most one. In each cross difference some coordinate has magnitude at least $g/\sqrt D$. Conditioning on the other coefficients bounds the probability of projected separation below $h$ by $hD^{3/2}/g$. A union bound leaves a choice with every cross separation at least $h$.

Order the points by that functional. At each change of label put a root midway across the gap. The product of the resulting linear factors, up to sign, has one sign on each label class and magnitude at least $(h/2)^r$ there, with $r$ the number of changes. Its coefficient sum in absolute value is at most $2^r$. An empty product is allowed.

Thus at least one accessible monomial expectation differs by at least the corresponding quantity below. Use the row giving the threshold, or the strongest applicable row in a tie.

| Threshold supplied by | Guaranteed difference |
|---|---:|
| $s$ | $2(h/4)^s$ using the two promises as labels, since $r\le s$ |
| $k+b-1$ | $g^k(h/4)^{b-1}/k!$ using the two determinant signs among full settings as labels, then multiplying by the determinant |
| $2k$ | $g^{2k}/(k!)^2$ by the determinant square |
| $k$ with the sign promise | $g^k/k!$ by the determinant |

The determinant has absolute coefficient sum $k!$. Each estimate divides a separation in polynomial expectations by an upper bound on the polynomial's coefficient sum. The result is uniform over the unknown supports under the stated margin.

For example if all monomial estimators are bounded by $M$ in absolute value, use fresh blocks for each of the $L=\binom{D+l}l$ moments. For a guaranteed difference $\Delta$, at least $32 M^2\log(2L/\alpha)/\Delta^2$ independent identically distributed blocks per moment put every estimate within $\Delta/4$ with probability at least $1-\alpha$ by the bounded-variable inequality. Only one promise can then fit that tolerance. This proves existence of a finite statistical test. It need not be efficient to optimize a fit or to collect the data. [The explicit qubit calculation](Power.md) gives much sharper counts for two known ensembles.

## Relationship to earlier work

The grouped-sample bound $2m-1$ for identifying arbitrary mixtures is established in [Vandermeulen and Scott](https://arxiv.org/abs/1502.06644). [Brun](https://arxiv.org/abs/quant-ph/0401067) relates polynomial expectations to repeated quantum preparations. [Sacchi](https://arxiv.org/abs/quant-ph/0506072) treats optimal Pauli-channel discrimination with an ancillary system. Here the question concerns only rank loss, including unequal support budgets, sign cancellations and a changing hidden channel. The proofs and numerical cases are supplied for scrutiny. No claim of priority is made.
