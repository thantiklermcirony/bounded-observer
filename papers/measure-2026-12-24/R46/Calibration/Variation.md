# When the clock speed changes between readings

[Main prediction](README.md) · [Exact checks](exact.py) · [Numerical checks](physical.py)

The clock multiplier $s$ need not be known. How long it persists matters. The conclusions below distinguish a common multiplier in a block, independent redraws across readings and unconstrained future drift. Every multiplier scales the full generator. Independent errors in the field ratio are a different problem.

## A common multiplier in a block

For fixed $q,s$, put $z=4q$, $M=4z(1-z)$, $r=\sin^2(\pi s/2)$. Each half-unit field-free reading has probabilities $A=(1-z)r$, $B=zr$ and $1-r$. The target in a matched driven run is $M r^3$. All word-score identities in the [main calculation](README.md) hold conditional on the block. Consequently a block's expected score, averaged across blocks, predicts the average target for a fresh draw from the same joint law of $q,s$. Correlation between the sector and the speed within a block is allowed. Replacing the conditional probabilities by their pooled averages generally breaks a nonlinear identity.

If only the future multiplier changes and $|s_{\rm future}-s_{\rm learn}|\le d$, the additional error in the conditional target is at most

```math
M\min\{1,(25\pi\sqrt5/72)d\}.
```

The derivative of $\sin^6(\pi s/2)$ has absolute value $3\pi|\sin(\pi s/2)|^5|\cos(\pi s/2)|$. Its maximum occurs at squared sine $5/6$. With no constraint or law for future drift, any response in $[0,M]$ is compatible with the very same past observations.

## Redrawing the multiplier for every reading

Fix one hidden sector and let every reading draw $s>0$ independently from the same unknown law, including the future driven run. We predict its **mean** probability. Write

$$
u_j=\mathbb E\sin^2(\pi js/2),\qquad j=1,2,3.
$$

These are total single-flip probabilities at the nominal field-free waits $1/2,1,3/2$. Set $A=(1-z)u_1$, $B=zu_1$. When $u_1>0$, the split still gives $z=B/u_1$. At $u_1=0$ the target is zero.

**One wait.** Even arbitrarily many independent half-unit reads determine only $A,B$. The full compatible interval for the future mean is

$$
M u_1^3\ \le\ M\mathbb E r^3\ \le\ M u_1 .
$$

Jensen's inequality and $r^3\le r$ prove the bounds. A constant $r$ attains the lower endpoint. The mixture on $r=0,1$ with mean $u_1$ attains the upper endpoint. Both laws are realizable by positive scales. Mixing the laws fills the interval while preserving every learning word probability. The widest gap is $2/(3\sqrt3)$, attained at $M=1$ and $u_1=1/\sqrt3$.

**Two harmonic waits.** The first two waits determine the first two moments of $r$ because $u_2=4\mathbb E[r(1-r)]$. The largest remaining gap over all models is exactly $1/16$. Indeed

$$
r^3=\frac{T_3(2r-1)}{32}+\text{a polynomial of degree at most two}.
$$

Since $|T_3|\le1$ on $[-1,1]$ the third moments can differ by at most $2/32$. One law gives probabilities $1/3,2/3$ to $r=0,3/4$. The other gives $2/3,1/3$ to $r=1/4,1$. Both have mean $1/2$ and second moment $3/8$. Their third moments differ by $1/16$. Use $z=1/2$ for equality in the target.

**Three harmonic waits.** The elementary identity

$$
16\sin^6 a=15\sin^2 a-6\sin^2(2a)+\sin^2(3a)
$$

gives an exact distribution-free prediction,

```math
\boxed{\mathbb E F=\frac{4AB}{(A+B)^2}\,
\frac{15u_1-6u_2+u_3}{16}}.
```

Use zero when $u_1=0$. This formula for the marginal mean needs only the same marginal law at the four settings and a fixed sector. Independence enters the claims about indistinguishable words, finite sample error and the absence of a finite unbiased score below. If the speeds are serially correlated, a marginal mean need not be the conditional prediction given a particular history.

### Why all three frequencies are required

For a fixed finite menu of field-free waits and $z=1/2$, the learning probabilities for fresh independent speed draws depend only on expectations of $f_t(s)=\sin^2(\pi st)$. If those means determine the expectation of $g(s)=\sin^6(\pi s/2)$ for every positive-scale law, $g$ must lie in the linear span of the constant and those functions. Otherwise choose an independent basis for the span and append $g$. Its evaluation vectors span the full coordinate space, since an annihilating vector would contradict functional independence. Select a basis of evaluation vectors. A linear combination of these point evaluations kills the original span but has nonzero value on $g$. It has zero total mass. Normalizing its positive and negative parts gives two finite probability laws with identical learning means and unequal targets.

Cosines of distinct positive frequencies are linearly independent together with a constant on any open interval. This follows by even derivatives at zero and the Vandermonde determinant in the squared frequencies, extending analytic identities from any interval. Each $f_t$ has only positive frequency $t$ in cycles per unit $s$. The target frequencies are $1/2,1,3/2$ since the first harmonic is $\cos(\pi s)$. Thus the three required nominal waits are $1/2,1,3/2$. An adaptive selection from a smaller fixed menu cannot bypass this indistinguishability under independent redraws.

### Stability without dividing by a small signal

For two feasible observations suppose each setting's total variation distance is at most $\eta$. It is enough to control the first setting's three-category distance and the other two total activity errors. Then

$$
|\Delta\mathbb E F|\le4\eta.
$$

Let $u=A+B$, $x=(A-B)/u$ and $G=(15u-6u_2+u_3)/16$. The constraints $0\le G\le u$ are linear and hold along the segment between the observations. Along that segment the absolute rates of change of $u,u_2,u_3,A,B$ are bounded by $\eta$. From $x=2A/u-1$ or direct differentiation,

$$
|\dot x|=2|B\dot A-A\dot B|/u^2\le2\eta/u,\qquad
|\dot G|\le(22/16)\eta .
$$

The derivative of $(1-x^2)G$ has magnitude at most $[4|x|+(22/16)(1-x^2)]\eta\le4\eta$. The predictor extends continuously to zero at $u=0$. The constant is sharp as $s=1$ and $z$ moves from zero to a small positive value. For empirical data clip $G$ to $[0,u]$ before evaluating. The clipping operation keeps the stated $G$ error bound since both moving endpoints have errors at most $\eta$. With $n$ independent readings at each setting the required five marginal errors are simultaneously at most $\eta$ except with probability at most $10e^{-2n\eta^2}$. This uses three categories at the first setting and only total activity at each of the other two.

### No finite unbiased score under independent redraws

The probability identity uses exact rates. Even with unrestricted real scores, no uniformly bounded number of independent redraws using these three waits gives an unbiased score for all sectors and speed laws. Consider a speed of one with probability $\epsilon$ and two otherwise independently on each trial. At speed two all three waits are inactive. At speed one the half-integer waits are active and the integer wait is inactive. For any finite decision tree, the term linear in $\epsilon$ in the expected score is at most affine in $z$. Only histories with at most one active outcome contribute to that term. The required target is $`\epsilon\,4z(1-z)`$ with a quadratic coefficient. This is impossible. The argument includes randomization over a fixed finite menu with finite conditional mean scores. The result concerns a prescribed maximum number of readings. It does not rule out variable-length procedures with unbounded stopping times.

### Retained mixtures with independent clock noise

If the block sector is random and the speed process is independent of it, two retained half-unit reads with nonzero joint activity recover $\mathbb E M$ as twice the conditional probability of opposite types given both active. Conditional on the sector the two active types are independent with split $z$, regardless of the speeds. Multiply this recovered mean by $G$ for the mean response under the same marginal speed law. With independent redraws joint activity is $u_1^2$. This last factorization requires independence of the sector and the speed process. The common-block score in the first section does not require that independence.
