# Positive average covariance through population ratio 68

**R359 · Supplement for exact local tables**

Use the simultaneous model, signs and uniform settings of [the pooled score](Pool.md). Require the eight exact local tables with visibility $q=5/6$, keeping the actual input states unknown. For a supply ratio at most 68 at least one of the sixteen route pairs satisfies

```math
27\,\mathrm{Cov}(M_1,M_2)\ \ge\ \frac{557}{1376352}>0 .
```

Here $M_1,M_2$ are the match bits, pooled over the independent settings. The number 68 is a sufficient limit. The [example at 80](Joint.md) remains outside this result.

## Proof

Choose the two minority routes as in Pool. Write $r$ for the smallest singular value of the first input matrix $A$ and prime symbols for the second position. Then $r\ge q$ by $TA=qO$ and $`\|T\|_{\rm op}\le1`$. Also $r\le1$ by $`\|A\|_F^2\le3`$. Write $`u=(3-\|A\|_*)/2`$ and $`\tau=\|A^{-1}\|_*-3`$. The positive score operator of Pool satisfies $\mathcal L\ge uI+r(I-F)$ and its mean is $1/4$. The favourable probability $s$ obeys

```math
1+2s\ge\|T\|_*=q(3+\tau).
```

Use the other position's corresponding bounds. For $n$ the chance of neither favourable flag, [Batch](Batch.md) gives

$$
n\ge\frac9{59}\left[\frac12+\frac q2(\tau+\tau')\right].
$$

Both positions act on separate registers. Multiply the positive inequalities for $\mathcal L-uI$ and $\mathcal L'-u'I$, then subtract the product of their means. With the arithmetic–geometric mean inequality this yields

```math
27\,\mathrm{Cov}(M_1,M_2)\ge
\sqrt{ZZ'}-vv',\qquad
Z=\frac9{59}r^2(1/2+q\tau),\qquad v=1/4-u\ge0 .
```

It suffices to bound $Z-v^2$ below at each position. Indeed for any $c\ge0$ we have $(v^2+c)(v'^2+c)\ge(vv'+c)^2$.

Write $t=1-r\in[0,1/6]$ and $b=\sqrt{(3-r^2)/2}$. The other two singular values have squared sum at most $2b^2$. Their sum is at most $2b$ and their reciprocals sum to at least $2/b$. In particular

$$
u\ge u_0=1+t/2-b=\frac{3t^2/4}{1+t/2+b}\ge\frac9{26}t^2\ge t^2/3.
$$

Here $1\le b\le1+t/2\le13/12$. Also $b-1=t(1-t/2)/(1+b)\ge11t/25$. Therefore

$$
\tau\ge1/r+2/b-3
=t^2/r+2u_0+2(b-1)^2/b
\ge(1/r+1)t^2 ,
$$

since $9/13+2(11/25)^2(12/13)>1$.

Consequently $Z-v^2$ is at least the polynomial

$$
P(t)=\frac9{59}\left[\frac{(1-t)^2}{2}
+\frac56 t^2(1-t)(2-t)\right]-(1/4-t^2/3)^2.
$$

For an integer check expand $P(x/6)$ in the five nonnegative polynomials $\binom4j x^j(1-x)^{4-j}$, $0\le j\le4$. The coefficients in ascending order are

$$
\frac{13}{944},\quad \frac7{944},\quad
\frac{257}{76464},\quad\frac{119}{101952},\quad
\frac{557}{1376352}.
$$

The five basis functions sum to one for $x\in[0,1]$. Their weighted sum is at least the smallest coefficient. This proves the claim without estimating the individual joint cells. Exact local calibration is an assumption here. The more tolerant [pooled score](Pool.md) serves a different experimental purpose.
