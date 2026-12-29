# What finite precision can establish

**R376 · All later stationary pair predictions · [Formal core](Force.md) · [Numerical checks](near.py) · [Report](near.txt)**

In the real contraction setting, the equality theorem describes an ideal endpoint. Here is a uniform error bound for **every later stationary pair correlation** with the same sign and the same counting rule. No dimension bound or hidden mixing time is supplied. The conclusion is weaker than control of every conditional history or every hidden operator.

## Observed inputs

Write $H=(I+U)/2$, $T=HV$, $Vu=u$, $`\|u\|=1`$. Both $U,V$ are contractions. Then $`V^*u=u`$ and $c_n=\langle u,T^n u\rangle$ with $c_0=1$. Let

```math
 \epsilon=1+4c_3,\qquad
 c_n^*=\mathrm{Re}((1+i)/2)^n .
```

Here $\mathrm{Re}$ acts on the entire power. The agreement probability is $(1+c_n)/2$. The [squares](Force.md) at $x=VHu$ and $`y=V^*H^*u`$ include $r=x+y-u$ and $s=y+Ux$. Project onto $u$ to get
$$
 (2c_1-1)^2+4c_2^2\le\epsilon.
$$
In particular, a simultaneous bound on the third correlation immediately gives bounds on the first two.

A sharper variant is $c_3\ge c_1(c_1-1)+c_2^2/c_1$ for $c_1>0$. In the sum of squares replace

```math
 \|s\|^2+\|x\|^2-\|Ux\|^2
```

by the identical expression

```math
 \|s-zHu\|^2+\|x-zu/2\|^2-\|U(x-zu/2)\|^2+4zc_2-z^2c_1
```

for any real $z$. This follows from $\langle y,Hu\rangle=c_2$, $\langle u,x\rangle=c_1$ and $H=(I+U)/2$. Take $z=2c_2/c_1$ and bound $`\|r\|^2`$ by its projection from below.

## A recurrence that does not accumulate error indefinitely

With $v=Uu$ and $h=Vv$, put $q(z)=z^2-z+1/2$. Define
$$
 R=\sqrt{8\epsilon},\qquad B=\tfrac12\left(\sqrt{R^2+2R}+R/2\right).
$$
The two final [Lean estimates](Force.lean) give $`\|Uh-(h-v-u)\|\le R`$ and $`\|h-v\|^2\le R^2+2R`$. Since $Tu=(u+v)/2$ and $Tv=(h+Uh)/2$, these imply $`\|q(T)u\|\le B`$. The adjoints $`U^*,V^*`$ give the same real correlations. Their associated transfer is $`H^*V^*`$ and $`V^*q(H^*V^*)u=q(T^*)u`$. Thus $`\|q(T^*)u\|\le B`$ also.

For every $n\ge0$, Cauchy–Schwarz bounds $|\langle u,T^n q(T)^2u\rangle|\le B^2$. The ideal sequence satisfies the same fourth-order recurrence with zero residual. With $`d_j=c_j-c_j^*`$ the generating coefficients of
$$
 (1-z+z^2/2)^2 \sum_{j\ge0}d_j z^j
$$
are $0,d_1,d_2-2d_1,d_3-2d_2+2d_1$, followed by residuals bounded by $B^2$. The first four have magnitudes at most $2\sqrt{\epsilon}+\epsilon/4$ by projection. The reciprocal of $1-z+z^2/2$ has coefficients starting $1,1,1/2,0$ with each subsequent block of four multiplied by $-1/4$. Their absolute sum is $10/3$. Convolution therefore proves

```math
 \sup_{n\ge0}|c_n-c_n^*|\le
 \min\left(2,\frac{100}{9}\max\{B^2,2\sqrt\epsilon+\epsilon/4\}\right).
```

For an individual $n$, using just the first $n+1$ inverse coefficients and any measured $d_j$ in the first four positions gives a tighter result. The uniform estimate is conservative. It can be vacuous for modest precision and it controls unconditioned pairs only. A confidence interval for a mean at a typical event requires an independent sampling justification. Exact extremality cannot be certified from a finite count alone.

## Which hidden parts can still vary?

[The two-label example](Sharing.md) with arbitrarily fast hidden transitions shows that arbitrarily accurate pair predictions can coexist with nonvanishing operator differences in the rates. If an unvisited component can be arbitrarily small in stationary weight, its conditional predictions can also differ by order one. These observations explain why the record bound avoids an unconditional claim about the entire apparatus.
