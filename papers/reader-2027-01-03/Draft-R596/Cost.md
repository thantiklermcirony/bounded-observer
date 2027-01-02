# The part no common phase correction can remove

**R596 · A sharp bound on the disturbance of one material record**

[Nonlinear limit](Limit.md) · [Integer enclosures](bounds.txt) · [Numerical comparison](echo.txt) · [Supporting identities in Lean](Cost.lean)

## 1. What is being optimized?

Keep the 31-level R595 midpoint apparatus fixed. For preparation $j$ compare a designated cell with the pure waveform $r_j$ written by its classical history. The cost $F_j=1-\langle r_j|\rho_j|r_j\rangle$ is the probability of failing that particular ideal projection. This is a fidelity criterion. The polar measurement distinguishes all six labels with a small additional calibration error. A fully general decision procedure can use different measurements and has a different optimization problem.

Use the positive quantization in [Limit](Limit.md), and allow two resources.

* The initial shape and gas packet has any **fixed centered Gaussian covariance** $hR/2$ in the canonical coordinates, the same translated preparation in all six cases. Cells start independently of it.
* After writing, apply any one common unitary diagonal in the internal level strings, possibly depending on $N$. This preserves populations. It has no access to the case label or to the gas or metric.

Let $\nu=\mathbb E x^2$, $`T_j=\sqrt{\Omega/4}\,\ell_j^T`$, $\Lambda_j=-\Omega K_j/2$ as in [Canonical](Canonical.md). Use subscripts $-,+$ for the two pure directional preparations. Define

```math
 d=T_- J T_+^T,\qquad
 B_* =2\nu|d|+\nu^2(\Lambda_+-\Lambda_-)^2.
```

**Result.** For every allowed choice,

```math
 \liminf_{N\to\infty} N\max_j F_j\ \ge B_* .
```

One common Gaussian and one quadratic phase attain a limit equal to $`B_*`$. From [directed integer arithmetic](bounds.py),

```math
 0.012510445637\le B_*\le0.012510445639 .
```

This value is specific to the code and the six preparations. It is independent of linear canonical changes of coordinates applied to the entire problem with states and ordering transported accordingly. The comparison prescribes how to translate the same preparation between different centers. A separate change of packet for each unknown label would change the question.

## 2. Upper cost for a quadratic correction

Write $C_j=T_j R T_j^T$, let $t$ be the common strength in $\exp(-itY^2/N)$ and put $L=\Lambda_j-t$. For two independent levels $x,x'$ and the sum $Y_0$ of $N-1$ other levels let
$$
 \Delta=x-x',\quad Z=((x+Y_0)^2-(x'+Y_0)^2)/N .
$$
The exact tangent error is $F_{2,j}=\mathbb E[1-e^{-C_j\Delta^2/N}\cos(LZ)]$. Centering and independence give

```math
 \mathbb E\Delta^2=2\nu,\qquad
 \mathbb E Z^2=\frac{2\,\mathrm{Var}(x^2)+8(N-1)\nu^2}{N^2}.
```

Use $1-e^{-u}\cos z\le u+z^2/2$ for $u\ge0$. Since $\mathrm{Var}(x^2)<4\nu^2$ for this code, one obtains
$$
 F_{2,j}\le \frac{2\nu C_j+4\nu^2 L^2}{N},\qquad
 F_j=\frac{2\nu C_j+4\nu^2 L^2}{N}+O(N^{-3/2}).
$$
For the asymptotic statement, Taylor's formula in the tangent model costs $O(N^{-2})$ since $\mathbb E Z^4=O(N^{-2})$. Then use the nonlinear projection estimate. The finite upper bound here is for the tangent model. A separate [finite nonlinear proof](Nonlinear.md) uses a simpler packet and its own bounds.

## 3. Why even an arbitrary diagonal phase cannot do better

Fix $(x,x',\mathbf b)$ where $\mathbf b$ specifies all other levels. Define
$$
 a=e^{-C_-\Delta^2/N+i\Lambda_- Z},\qquad
 b=e^{-C_+\Delta^2/N+i\Lambda_+ Z}.
$$
The ideal linear phase has divided out. Every allowed correction gives the same unit phase $z$ in both comparisons. The average tangent error integrand has the exact decomposition
$$
 1-\Re[z(a+b)/2]=\frac{2-|a|^2-|b|^2}4+
 \frac{|a-b|^2}8+\frac12|1-z(a+b)/2|^2 .
$$
Drop the last square. On averaging, the first term is $\nu(C_-+C_+)/N+O(N^{-2})$. In the second, use

```math
 |a-b|^2=(|a|-|b|)^2+2|a||b|\,[1-\cos((\Lambda_+-\Lambda_-)Z)] .
```

It contributes $\nu^2(\Lambda_+-\Lambda_-)^2/N+O(N^{-2})$ including the factor $1/8$. The covariance uncertainty inequality is $R+iJ\ge0$. Restrict to the two endpoint rows. The determinant gives $C_- C_+\ge d^2$, hence $C_-+C_+\ge 2|d|$. The worst error dominates the average. On any subsequence with bounded scaled worst cost, [the nonlinear estimate](Limit.md#4-projection-onto-one-record) transfers this lower bound with $o(1/N)$ error. This proves the claim for every sequence of diagonal phases.

## 4. A simultaneous preparation reaching the bound

Let $A=T_-$, $B=T_+$ and write columns $U=JB^T/d$, $V=-JA^T/d$, $G=I-UA-VB$. Thus $AU=BV=1$, $AV=BU=0$ and $AG=BG=0$. Use
$$
 R=|d|(UU^T+VV^T)+G R_0 G^T .
$$
Here $R_0$ has independent shape pairs with both variances scaled by one, and each stream pair has scale 100 on position and $1/100$ on momentum. In particular $R_0+iJ\ge0$. To see directly that this is a physical Gaussian, combine modes of covariance $R_0/2$ through $G$ with an independent vacuum pair of coefficients $\sqrt{|d|}U,\mathrm{sign}(d)\sqrt{|d|}V$. The resulting canonical observables have the required commutators because
$$
 GJG^T+d(UV^T-VU^T)=J .
$$
These canonical pairs can be completed to a symplectic basis by taking their symplectic orthogonal complement. Tracing out the unused pair produces the stated Gaussian. This construction generally costs ancillary preparation and squeezing. The largest eigenvalue of $R$ is about 2131.45.

At the endpoints $C_-=C_+=|d|$. For a general row $T$, put $a=TU$, $b=TV$ and $Z=T-aA-bB$. Then
$$
 T R T^T=|d|(a^2+b^2)+Z R_0 Z^T.
$$
[The interval check](bounds.txt) uses unscaled gradients and the factor $\Omega/4$ in bilinear forms. It gives $10.3319625<|d|<10.3319627$, all four interior costs $C_j<8$ and all interior $\Lambda_j$ between the endpoints. The check is unchanged by permutations of the streams because the endpoint rows and $R_0$ are invariant under those permutations. Taking $t=(\Lambda_-+\Lambda_+)/2\simeq51033.9440471$ attains the bound simultaneously.
