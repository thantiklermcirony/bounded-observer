# Two exact matches have an unavoidable slope cost

[R85 overview](../README.md) · [Run the checks](../Checks.md)

[Overview](../README.md) · [Contact derivation](../Contact/README.md) · [How to fool a grid](../Interpolation/README.md) · [Lean](Rate.lean) · [Proof log](Lean-log.txt) · [Check](check.py) · [Results](results.txt)

Fix the triplet reflection at one. A passive contact on the singlet has real coefficient $\beta(E)$ where $E=k^2$. Its exchange rate is $p=\beta^2/(E+\beta^2)$. The following statistic can be computed from a differentiable exchange curve away from zero and one.

$$
r=\frac{d}{d\log k}\log\sqrt{\frac{1-p}p}
=1+\frac{2E m}{\beta},\qquad m=-\beta'(E).
$$

The target $`p_*=1/(1+c^2u^2)`$ with $k=\mu\sinh(u/2)$ has $`r_*=\tanh(u/2)/(u/2)`$ strictly between zero and one. In the contact model, $m\ge0$ and $\beta+Em\ge0$. Thus $r\ge1$ on the positive branch and $r\le-1$ on the negative branch. A negative coefficient makes the rate increase locally. This is a differential statement. Arbitrarily close samples still differ from a derivative when the number and widths of resonances are unbounded.

## A sharp joint cost for the R84 test

Work in units $\mu=4/3$ with $c=3/(2\log 4)$. This is the free calibration in [R84](../../R84/Pair/README.md). The distinct crossing convention is examined in [Contact](../Contact/README.md).

| Momentum | Energy | Rapidity | Target rate | Positive coefficient | Target $`r_*`$ |
|---|---|---|---:|---:|---:|
| $1$ | $1$ | $\log 4$ | $4/13$ | $2/3$ | $0.86562$ |
| $5/2$ | $25/4$ | $\log 16$ | $1/10$ | $5/6$ | $0.63648$ |

On a branch with no intervening zero or pole, the positive sign gives $p_2\le16/241$ by decreasing $\beta$, and the negative sign gives $p_2\ge25/34$ by decreasing $\beta/E$. To match both values with the rates decreasing locally, the coefficient must be positive at both samples. The contact may have any finite number of internal levels, including between the two measurements. Then

$$
(r_1-1)(r_2-1)\ge\frac{20}{441},\qquad
\max(r_1,r_2)\ge1+\frac{2\sqrt5}{21}.
$$

**Proof.** Write $a=1$, $b=25/4$, $A=2/3$, $B=5/6$, $D=(B-A)/(b-a)=2/63$. For the [contact parameters](../Contact/README.md), the real vector $v(E)$ has components $\sqrt d$ and $\sqrt{c_j t_j}/(t_j-E)$. Direct subtraction and differentiation give

```math
v(a)\cdot v(b)=-D,\qquad
\|v(E)\|^2=m(E).
```

Cauchy–Schwarz gives $m(a)m(b)\ge D^2$. Multiply by $4ab/(AB)=45$ and take the geometric mean. The [Lean statements](Rate.lean) check the sign split, the Gram bound from the dot product, the maximum, the equality slopes and the gap with no intervening feature.

**Attainment.** For any $`a<t<b`$ set

$$
\beta(E)=A+D(b-t)\frac{E-a}{E-t}.
$$

This is a single pole of residue $D(b-t)(t-a)>0$ with positive value at zero. The endpoint slopes $m$ equal $D(b-t)/(t-a)$ and $D(t-a)/(b-t)$ respectively. For $`t=(b+\sqrt5\,a)/(1+\sqrt5)`$ the two excesses coincide, giving the exact minimum of the larger slope. With either negative sign, at least one slope is already below zero and contradicts the target.

These restrictions require a fixed reference and a point contact at the chosen origin. A finite range [changes the local result](../Contact/README.md), and two moving spin channels [escape the two-point result](../Rival/README.md).
