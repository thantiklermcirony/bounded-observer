# What a finite alternating cutoff can miss

**Daniel John Murray · Bounded Observer R461 · Written counterexample for review**

[Exact checks](marked.py) · [Output](marked.txt)

An exchangeable box of $N$ carriers can have last successful alternating size exactly $d$ on **all histories**, yet a one-carrier experiment can force arbitrarily large dimension in any exact mixture model. The approximation error can be calculated exactly for this family.

## 1 · Scope and result

Fix $N\ge d+1$, $d\ge2$ and a target exclusion dimension $h>d$. Use two labelled contractions $X,Y$, their adjoints, coherent combinations and routing as in R460. Compare the first $k$ carriers to any probability mixture of identical independent preparations, with a common representation within each component of dimension strictly below $h$. Representations may vary between components. This includes all mixtures with dimension at most $d$.

Use the largest total variation distance over unconditional finite measurements on these $k$ carriers. An allowed effect is a polynomial in the histories and routes lying between zero and identity for every contraction representation. Its probability is determined by raw comparisons. Physical implementation of a general effect needs additional controls. A simpler unitary interference test is described below.

For each integer $1\le r\le d-1$ there is such a box at distance exactly

$$
\boxed{p_k=1-\frac{\binom{N-k}{r}}{\binom Nr}}
$$

from the closest mixture. Use zero for an impossible binomial coefficient. For $r=1$ this is $k/N$, including $1/N$ on one carrier and $2/N$ on two. For $r=d-1$ it is $(d-1)/N$ on one carrier. This gives a lower limit on any uniform approximation theorem. It gives no upper bound for other finite boxes.

## 2 · The finite box

Put $b=d-r$. The one-carrier space is $\mathbb C^b\oplus\mathbb C^h$. A background carrier is maximally mixed in the first summand. A marked carrier is maximally mixed in the second. Choose exactly $r$ marked positions uniformly without replacement and use the product of these density matrices at the chosen positions. Average over that choice. This gives a positive relabelling-invariant state and consistent restrictions up to $N$. Its one-carrier marginal is faithful.

Both letters preserve the summands. They are identity on the background. On the marked summand let $X|j\rangle=\omega^j|j\rangle$ and $Y|j\rangle=|j+1\bmod h\rangle$, with $\omega=\exp(2\pi i/h)$. These letters are unitary. When $b=1$ all background carriers have exactly the same pure state.

All words, permutations and linear combinations preserve the subspace with exactly $r$ marked positions. In every simple tensor spanning it, any $d+1$ positions contain at least $b+1$ background vectors. Alternation annihilates them by linear dependence. Hence every comparison around the alternating projection on those positions is zero, even after histories involving the other carriers. The same holds on restrictions.

On $d$ untouched positions the alternating weight is

```math
\frac{\binom dr}{\binom Nr}\,
\frac{b!}{b^b}\,\frac{h(h-1)\cdots(h-r+1)}{h^r}\,\frac1{d!}>0.
```

Indeed all marks must occur there, then all background labels and all marked labels must be distinct within their summands. A product of $d$ orthogonal basis vectors has alternating weight $1/d!$. Thus the last successful size is exactly $d$.

## 3 · A one-carrier witness valid across representations

The detector must reject **every** smaller representation, even if it chooses completely different matrices for the two letters. Define

$$
C=\frac1{h!}\sum_{\pi\in S_h}\mathrm{sgn}(\pi)
X^{\pi(0)}Y X^{\pi(1)}Y\cdots Y X^{\pi(h-1)}.
$$

The norm is at most one by the triangle inequality. The alternating multilinear function of $I,X,\ldots,X^{h-1}$ vanishes below dimension $h$ because these powers are linearly dependent by Cayley–Hamilton. This conclusion is componentwise, so randomizing the matrices cannot remove it.

On the marked summand each term sends $|j\rangle$ to $|j+h-1\bmod h\rangle$ times a phase. The signed amplitude before division by $h!$ is the determinant of the matrix with entries $\omega^{(j+h-1-a)c}$ for $`0\le a,c<h`$. Its rows are orthogonal with squared length $h$. Thus

```math
A=C^\dagger C=\lambda\,\Pi_{\rm mark},\qquad
\lambda=\frac{h^h}{(h!)^2}.
```

This already gives a one-carrier probability separation $\lambda r/N$. The absolute coefficients of the raw words in $C^\dagger C$ sum to at most one. Hence at least one real word comparison differs by at least $\lambda r/N$ for each proposed mixture. The offending word may depend on the mixture.

In the unitary vocabulary, prepare an equal coherent superposition of the $h!$ orders and project the control onto the alternating superposition after applying the controlled words. The successful amplitude is $C$. Every branch preserves the two sectors. Repeating on a failed carrier with fresh controls therefore yields detection probability $1-(1-\lambda)^m$ on the marked sector after $m$ trials, and zero below dimension $h$. The supremum approaches perfect mark detection. This test can be expensive as $h$ grows.

There is also an exact polynomial effect in the raw comparison vocabulary. Set $l=\lceil1/\lambda\rceil$, $a=1/[(l+1)\lambda]$ and

$$
f(t)=\frac{t(1-at)^l}{\lambda(1-a\lambda)^l}.
$$

On $[0,1]$ it is nonnegative and maximized at $t=\lambda$ with value one, by differentiation. Consequently $f(A)$ is a universal effect. It is the mark projection in the box and zero in every representation of dimension below $h$. Evaluating its probability as a linear combination may amplify measurement errors.

## 4 · Exact distance

Test $`1-\prod_{i=1}^k(1-f(A)_i)`$. The factors act on separate carriers. Its success probability is $p_k$ in the box and zero in any proposed smaller mixture. Conversely, conditional on no mark among these $k$ positions, their state and every routing comparison agree with the independent background model of dimension $b$. That model is admissible. Every unconditional measurement law therefore has total variation at most $p_k$ from that background law. This proves equality, including $p_k=1$ by the trivial upper bound.

The obstruction concerns finite consistency. For example two distinct mark tests have covariance $-r(N-r)/(N^2(N-1))$, excluding any infinitely extendible mixture of independent carriers. At fixed $k,d$ this example's error vanishes with $N$. Conditioning on a rare marked outcome would change the metric.

The example imposes no repeated-success hypothesis. With one mark a single mark test can succeed even though two such tests on different carriers cannot both succeed. Thus it also identifies a particular point where extrapolating the independent proof would fail.
