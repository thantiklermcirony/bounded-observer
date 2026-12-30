# The scalar threshold for a finite warning budget

**Daniel John Murray · Bounded Observer R442 · Written theorem for review**

[Guide](README.md) · [Device theorem](Main.md)

Let $\rho$ range over density matrices on a fixed finite input space. Assume $H(\rho)\ge0$ is continuous and concave, and $d(\rho)=\mathrm{Tr}(A\rho)/\ln 2$ with $A\succeq0$. Both are in bits. Set $L=\max H$. For $0<\epsilon<1$ put $B=-\log_2\epsilon$ and define

```math
R_\epsilon=\max_{\rho,\,0\le x\le1}\{xH(\rho):xd(\rho)\le B\},
\qquad
G(u)=\max\bigl(0,\max_\rho[uH(\rho)-d(\rho)]\bigr).
```

The variable $x$ is the fraction of visits in a tested prefix. The zero in $G$ comes from allowing $x=0$.

**Threshold.** For every $R>R_\epsilon$ there is a finite $u>0$ with $uR-G(u)>B$. No such $u$ exists at or below the threshold. Equivalently,
$$
R_\epsilon=\inf_{u>0}\frac{B+G(u)}u.
$$
For every $`0\le R<R_\epsilon`$ there is one input and one fraction with $xH(\rho)>R$ and $`xd(\rho)<B`$. Indeed, scale down the maximizing fraction slightly, using $B>0$.

## Minimum cost

Define $`C(r)=\min\{xd(\rho):xH(\rho)\ge r,\ 0\le x\le1\}`$ with value $+\infty$ for an empty set. Then for all $r\ge0$

```math
\boxed{C(r)=\sup_{u\ge0}\{ur-G(u)\}.}
```

At $`0<r<L`$ the supremum is a maximum at a finite slope. To prove this, first note that compactness gives minimizers on $[0,L]$ and lower semicontinuity by taking convergent subsequences. The function is nondecreasing and convex. Indeed, for two feasible choices with weights $\alpha_i$ summing to one take $x=\sum_i\alpha_i x_i$. If $x>0$ use $\rho=\sum_i\alpha_i x_i\rho_i/x$. This preserves the weighted cost and concavity gives $xH(\rho)\ge\sum_i\alpha_i x_iH(\rho_i)$. If $x=0$ both weighted quantities are zero.

For $u\ge0$,

```math
G(u)=\max_{x,\rho}x(uH(\rho)-d(\rho))
     =\max_{0\le s\le L}\{us-C(s)\}.
```

For one direction put $s=xH(\rho)$. For the reverse use a cost minimizer for $s$ and $u\ge0$. This proves $ur-G(u)\le C(r)$. At any interior $r$, the supremum of the left secant slopes is at most the infimum of the right ones by convexity. Choose $u$ between them. It is finite and nonnegative and $C(s)\ge C(r)+u(s-r)$ throughout the interval, giving equality.

At zero, $u=0$ suffices. For $L>0$, monotonicity and lower semicontinuity give $C(L)=\lim_{r\uparrow L}C(r)$. The dual supremum is nondecreasing, so equality extends to $L$. For $r>L$, the bound $G(u)\le uL$ gives an infinite supremum. This includes the degenerate case $L=0$.

Finally $R>R_\epsilon$ exactly when $C(R)>B$. The dual supremum then exceeds $B$ at some finite $u$, necessarily positive since $G(0)=0$. This proves the strict threshold even when the endpoint supremum is unattained.

## Endpoint caution

For a qubit dephasing channel with basis projectors as Kraus maps, $H(\rho)=h_2(p)$ with $p=\rho_{11}$ and $h_2$ the binary entropy. Take $A=(\ln 2)|1\rangle\langle1|$, so $d=p$. Then $L=1$ and $C(1)=1/2$. For every finite $u$, the derivative of $u h_2(p)-p$ at $p=1/2$ is $-1$. A slight shift left gives $G(u)>u-1/2$. Thus $u-G(u)$ approaches the endpoint cost only in the limit. The strict threshold gives no finite-horizon guarantee at equality.
