# Can an energy ceiling manufacture the signal?

[Guide](README.md) · [Controlled inputs](Inputs.md) · [Validation](Protocol.md) · [Exact arithmetic](law.py)

**Yes.** A claim about what reached the detector need not carry back through the operation that decided what reached it. Two inequalities identify the energy filters for which this distinction matters. A third one measures the least missing probability needed by a rival source.

## The retained data

Use fermionic modes in order $A_0,A_1,B_0,B_1$. Fix a spectator pair C occupied and even total occupation on A and B. Both A modes cost 1, both B modes cost 3, both C modes cost 5. Put every event on the same denominator.

| Outcome | Empty | AA | One each | BB | Full |
|---|---:|---:|---:|---:|---:|
| Energy including C | 10 | 12 | 14 | 16 | 18 |
| Probability | $c$ | $a$ | $r$ | $b$ | $d$ |

In the one-each sector keep the positive matrix $R$ in order $A_i B_j$, with $`r=\mathrm{tr}\, R`$. Write $R=FF^\dagger$ and let $s_i$ be the decreasing singular values of $F^T(\sigma_y\otimes\sigma_y)F$, padded by zeros. Define

```math
 K(R)=\tfrac12[2s_1-\sum_i s_i]_+ .
```

For the zero matrix use zero. For a pure amplitude matrix $M$ the answer is $|\det M|$. For general $R$ this is the least sum of absolute determinants over decompositions into subnormalized pure amplitudes. Equivalently $2K/r$ is the [two-qubit concurrence](https://arxiv.org/abs/quant-ph/9709029) for $r>0$.

The R280 criterion for these data is

$$
 K(R)\le\sqrt{ab}+\sqrt{cd}.
$$

It is necessary and sufficient for compatibility with a mixture of even Gaussian states on the four modes. The pure amplitudes $(w,u,M,v,z)$ in table order obey $wz=uv-\det M$. This equation characterizes the pure Gaussian orbit, as derived in [the angle proof](phase.py) using the [four-mode result](https://arxiv.org/abs/1406.1577). Summing the triangle inequality and using Cauchy–Schwarz proves necessity. For sufficiency take a minimizing decomposition of $R$. For $K>0$ scale the four side masses used down by $K/(\sqrt{ab}+\sqrt{cd})$. Distribute them to columns in proportion to each absolute determinant. Align $uv$ and $-wz$ with that determinant. Supply unused side masses as separate occupation states. When $K=0$ use the minimizing middle columns and separate side states. This completes the measured blocks. Cross-sector coherences are free. Individual spectator occupations can be refined in a Gaussian description. See [Bravyi on fermionic linear optics](https://arxiv.org/abs/quant-ph/0404180).

## Which filters preserve compatibility?

Suppose retention multiplies each sector by a fixed probability $g_e$, with the same scalar acting throughout the measured block at that energy. This includes coherent scalar amplitudes with squared magnitudes $g_e$. It excludes selection by an unresolved label correlated with the state within a block.

**Criterion.** Every initially compatible table remains compatible after filtering exactly when

$$
 g_{14}^2\le g_{12}g_{16},\qquad g_{14}^2\le g_{10}g_{18}.
$$

Indeed $K(g_{14}R)=g_{14}K(R)$, while the two allowances scale by their respective geometric means. Common normalization cancels. For necessity use $M=I/2$ and either $u=v=1/2$ with $w=z=0$, or $w=1/2,z=-1/2$ with $u=v=0$. Each is normalized and Gaussian. Each saturates just one allowance. The test concerns compatibility of the reported blocks. It does not establish Gaussianity of unseen coherences after filtering.

For positive weights on a uniform grid, requiring this at every center and stride is discrete log convexity. Requiring the same for reciprocal weights, up to common scaling, forces an affine logarithm by equality of consecutive slopes. If testing a single stride, apply that statement separately on each arithmetic progression.

## Smooth weights, integer counts and the edge

For interior weights proportional to $\exp(\alpha(m-e)^2+\beta(m-e))$ the center divided by the geometric mean at offsets $\pm s$ equals $\exp(-\alpha s^2)$. A linear thermal term cancels exactly. Nonnegative quadratic curvature preserves compatibility in the interior. Setting all weights above 14 to zero while retaining 14 fails both tests.

Even integer rounding alone can spoil the result. Use the finite model $L=\mathrm{round}(2n\ln2)$ and $d_e=\mathrm{round}(2^{n(1-e/L)^2})$ on $0\le e\le L$. At $n=13$ the five counts are $6,3,2,1,1$. The short-stride gain is $2/\sqrt3$. Divide all counts by the same maximum to make them permissible weights. [Exact integer checks](law.txt) compare the powers with both neighboring half-integers after clearing the exponent denominator.

There is a persistent effect in a moving window. Set $j=L-e$ and let $`j_*`$ be the first integer with the unrounded value at least $3/2$. Then

```math
 j_*=\left\lceil L\sqrt{\log_2(3/2)/n}\right\rceil .
```

There is no tie here since $\log_2(3/2)$ is irrational by prime factorization. For any fixed positive integer stride $s$, eventually $`j_*>s`$ and the unrounded values at $`j_*,j_*+s`$ are below $5/2$. Indeed the log variation across these steps is of order $n^{-1/2}$. The rounded triple is then $1,2,2$, with gain $\sqrt2$. This follows the first jump as capacity grows. It makes no claim that a fixed set of six modes sees the same effect or that a physical transition probability is proportional to a count of states.

## Exactly how much can the discarded tail hide?

Suppose only the upper two sectors are removed. Let $X=a+c$ and $Y=b+d$ on the original scale. Cauchy–Schwarz gives $K^2\le XY$. For $X>0$ the least possible missing mass is

$$
 Y_{\min}=K^2/X,\qquad (b,d)=K^2(a,c)/X^2 .
$$

The split attains equality by the completion above. For $X=0$, positive $K$ is impossible for the rival at any positive overall efficiency. For $K=0$ no upper mass is needed.

With all starts counted and leftover mass allowed in an untested failure sector, the complete single-input test on $a,c,R$ is

$$
 K^2\le X(1-X-r).
$$

Use physically valid nonnegative masses with $X+r\le1$. If only the retained proportions are known, normalize $X+r=1$ and call the common retained fraction $\eta$. The greatest compatible fraction is $1/(1+K^2/X)$ for $X>0$. For example, the first Gaussian saturation control above loses its BB probability $1/4$ at the hard cutoff. The retained pair is maximally entangled conditional on AB, yet its normalized $X=1/3$ and $K=1/3$ allow exactly $3/4$ retention.

This criterion is sharp for one input. A source serving many inputs must use one consistent operation. [The next calculation](Inputs.md) tackles that constraint.
