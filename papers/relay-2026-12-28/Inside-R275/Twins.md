# What can escape a short calibration?

[Guide](README.md) · [Interactive example](index.html) · [Code](pairs.py) · [Saved results](pairs.txt)

All examples start from a maximally mixed state. The preparations are finite repeated contractions. They test what can be inferred from the specified data. Their availability in a particular spacetime remains an extra question.

## 1 · Same full first response, opposite signs

In dimension three use one label for the first coordinate and one for the other two. Then $`Q=(\log2)\,\mathrm{diag}(2,-1,-1)/3`$. Let $u=\ell^2$, $v=u^2/3$ and

```math
A_+=2u|1\rangle\langle2|+v\,\mathrm{diag}(1,-1,0)-(u+v)I,\qquad A_-=A_+^\top.
```

Both have the same symmetric part, with largest eigenvalue $\sqrt{u^2+v^2}-(u+v)\le0$. Therefore $K_\pm(t)=e^{tA_\pm}$ contract for positive time. They are transposes. Their traces, singular values and survival agree for every $t$. The derivative of the whole output matrix at zero is common since it is $A+A^\dagger$. So are the derivative of its normalized version and the clock slope $q=2(\log 2)\ell^4/9$.

Put $a=tv$, $b=2tu\sinh(a)/a$ by continuity, $Z=1+2\cosh(2a)+b^2$. Factoring out $e^{-t(u+v)}$ leaves diagonal entries $e^a,e^{-a},1$ and one off-diagonal entry $b$. The two first-label probabilities are

$$
p_+(t)=\frac{e^{2a}+b^2}{Z},\qquad p_-(t)=\frac{e^{2a}}{Z},\qquad
S(t)=Ze^{-2t(u+v)}/3 .
$$

The clock increase is $(\log2)(p-1/3)$. At $t=1$, $e^{2a}=1+2u^2/3+O(u^4)$ and $Z=3+4u^2+O(u^4)$. Hence

$$
\lim_{\ell\to0}C_+(1)/q=5,\qquad \lim_{\ell\to0}C_-(1)/q=-1.
$$

Both absolute signals vanish. Their discrepancy survives **at the order used by the small-ball argument**. Here $`\|A\|_2`$ is of order $\ell^2$, so replacing little-o by big-O in the [simple sufficient bound](Step.md) fails. A rotated component changed where the surviving weight arrived. [The finite test](Counts.md) sees the difference before full strength. At $\ell=0.15$ it puts the two raw scores divided by $q$ in intervals centered at 4.8434 and −0.9887, with radii below 0.113. The exact raw results are 4.7784 and −0.9556.

## 2 · Any fixed finite list of marginal times can miss rare modes

Give labels $P$ and $I-P$ ranks $N$ and $2N$. Use a diagonal generator with survival factors $e^{-\lambda_j t}$, so its amplitude rates are $-\lambda_j/2$. All unused directions have zero loss. Let $s$ distinct prescribed positive sample times $t_i$ exclude 1. Choose $m=s+2$ and $\lambda_j=cj$ for $1\le j\le m$, $c>0$. Consider the map

```math
x\longmapsto\left(\sum_j x_j,\ \left(\sum_j e^{-t_i x_j}\right)_{i=1}^s,\ \sum_j e^{-x_j}\right).
```

Its Jacobian at $\lambda$ is a row-scaled Vandermonde with powers 1 through $m$ on distinct positive nodes $1,e^{-ct_i},e^{-c}$. It is invertible. The inverse function theorem gives nearby positive $\mu$ with just the last output changed by a fixed small $\delta\ne0$. For $N\ge m$ put the $\lambda$ list in $P$ and $\mu$ in its complement, then exchange the lists for the second experiment.

* A single permutation relates the entire unlabeled dynamics. Every trace of products of filters and adjoints agrees at all times, as does survival.
* Label probabilities agree at all sampled times and through first derivative at zero. This time the entire state derivative need not agree.
* At one the conditional clocks differ in magnitude of their separation by $(\log2)|\delta|/[3NS(1)]$. With $\ell=N^{-1/4}$ this is order $\ell^4$. The normalized squared generator norm is also order $\ell^4$. A few strong modes survive refinement at precisely the scale of interest.

For a rational example take one survival factor $2^{-4jt}$ per copy of index $j$. The coefficients of

$$
(1-z)^2(2z-1)(4z-1)=1-8z+21z^2-22z^3+8z^4
$$

give the difference in multiplicities of two lists of 30 directions. Put positive coefficients in one list and negative magnitudes in the other. The double root fixes count and slope. The other roots match quarter and half strength. At one, the unnormalized first-label trace gap is exactly $4725/8192$. [Exact arithmetic](pairs.py) also tests every interior point of grids with denominators 2 through 10.

## 3 · Adaptive marginal queries

Even if the spectrum is known, consider a deterministic procedure with at most $s$ marginal probability queries. Form $s+2$ pairs, each with one basis vector of each label. Assign one eigenvector in pair $j$ rate $cj$ with the orthogonal one lossless. Begin with equal label weights for the active direction. Run the procedure and record the distinct positive times $t_i\ne1$ it asks for. Form

$$
P_0(z)=(1-z)^2\prod_i(z-e^{-ct_i})=\sum_j b_jz^j.
$$

Pad coefficients with zeros. Choose $C>\max_j|b_j|$. In each pair tilt the active eigenvector's first-label probability to $(1\pm b_j/C)/2$ for $j\ge1$. The complementary vector takes the remaining probability. Relative to the baseline each label trace shifts by $\pm P_0(e^{-ct})/(2C)$ since $P_0(1)=0$. The transcript and slope stay fixed, the unit response changes. This version permits noncommuting labels and filters. For time choices approaching 1 with increasing $N$ the coefficient of the separation can vanish. The construction asserts exact nonidentification, with an order-$`1/N`$ gap for a fixed list.

These statements concern marginal label probabilities and unlabeled traces. Sequential measurements with label insertions, full state tomography and coherent complementary preparations can reveal more. In the diagonal examples the third difference is negative semidefinite. Its trace norm equals the magnitude of its normalized trace. A survival check can therefore flag a large error budget even though survival alone cannot decide which sign the hidden label difference takes.
