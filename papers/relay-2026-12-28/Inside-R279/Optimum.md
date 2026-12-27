# Solving the fifteen-setting bound

**R278 background.** Reproduced for [the energy argument](Energy.md). Links to supporting materials outside this extract refer to the R278 archive.

[Guide](README.md) · [Finite reduction](Every.md) · [Constructive calculation](sphere.py) · [Output](sphere.txt)

The [two-matrix test](Every.md) applies for any untouched success threshold. With a perfect untouched check it has an explicit solution. Let $z=1-p$ and write $W=4\sqrt p/3$.

## Perfect untouched check

Take variables $0\le w\le W$ and $0\le v\le 2/3$. The largest guarantee for the full setting family is

$$
 \frac{1+3\max_{w,v}\min(A,C)}4,
$$
$$
 A=1-z(w^2+8/15+4v^2/5),\qquad
 C=z\left((w+v)^2/3+4/15-3v^2/5\right).
$$

An optimal choice is as follows.

1. If $16p(1-p)\ge1+4p$, use $v^2=(1+4p)/(36(1-p))$ and $w=2v$. The guarantee is exactly one half. This includes $p$ between $(3-\sqrt5)/8$ and $(3+\sqrt5)/8$.
2. Otherwise set $w=W$. On $W/2\le v\le\min(2/3,5W/4)$ take the intersection $A=C$ when present. If $A$ stays above $C$, take the right endpoint. At $p=1$ the guarantee is $1/4$ for any coordinates.

This is a scalar quadratic comparison. [The implementation](sphere.py) uses monotone bisection to avoid unstable subtraction. When the right endpoint $2/3$ is selected and $A\ge C$ there, the answer simplifies to

$$
 \frac14+\frac{(1-p)(1+2\sqrt p)^2}{9}.
$$

At $p=0.95$ this gives 0.29832621. For the optimal construction the five aligned settings then score 0.90333333 each. The ten crossed ones score 0.29832621 each. These are model calculations, not observations of a gravitational system.

## Proof of reduction and attainment

Use $H,J,c,s,k,l$ as in [Every](Every.md). Let $q=(\sqrt z,-\sqrt p)^T$. Omission implies $Hs=s$ since $0\le H\le I$. Thus $H=ss^\dagger+(1-u)qq^\dagger$ with $0\le u\le1$. The leading block of $J$ is $uqq^\dagger/3$. Write $b=J_{33}$, so $0\le b\le2/3$ and $c=(2-3b)/5$. The largest crossed response at fixed $u,b$ uses the positive cross term of maximum magnitude. Indeed $q^\dagger k=4\sqrt{pz}/3$ is nonnegative and positivity gives the Cauchy–Schwarz bound. Attain it using the rank-one matrix

```math
 J=jj^\dagger,\qquad j=(\sqrt{u/3}\,q^T,\sqrt b)^T.
```

Substitution gives the displayed formulas with $w=W\sqrt u$ and $v=\sqrt{2b/3}$. This also constructs an actual channel by the reconstruction in [Every](Every.md).

## Proof of optimal coordinates

The budget is

$$
 A+2C=1-(1-p)(w-2v)^2/3 .
$$

It implies the half ceiling. For fixed $w^2+4v^2/5$, maximize $C$ by minimizing $|w-2v|$ while $A$ stays unchanged. The line $w=2v$ fits until the cap $W$ binds, because $W/2\le2/3$. Once it no longer fits, $w=W$ gives the closest point since increasing $w$ at fixed cost decreases $v$. Along the line the aligned response falls and the crossed response rises, reaching equality at the value in step 1 if feasible. The cap condition is precisely the stated quadratic inequality.

When $W$ binds first the aligned response is still at least the crossed one. Along the cap the former decreases while the latter increases up to $v=5W/4$, then decreases. This proves the intersection rule including the small-$`p`$ endpoint. Lean (R278 Record.lean) checks the budget, the balanced case, fixed-cost improvements, monotonicity and a boundary formula. The reduction from the quantum problem and construction of the decoder are paper arguments.

## Imperfect untouched checks

If the untouched check is only required to succeed with probability $f$, return to the small positive matrix programme with $s^\dagger Hs\ge f$. Its answer still bounds the least success over the measured cases. Omission is a constraint, excluded from the minimum itself. Two solvers, acting on different representations, give the following examples.

| Initial $p$ | $f=1$ | $f=0.99$ | $f=0.95$ | No untouched constraint |
|---:|---:|---:|---:|---:|
| 0.50 | 0.500000 | 0.500000 | 0.500000 | 0.500000 |
| 0.70 | 0.488221 | 0.499117 | 0.499117 | 0.499117 |
| 0.80 | 0.422838 | 0.450962 | 0.478556 | 0.483408 |
| 0.95 | 0.298326 | 0.318134 | 0.340222 | 0.382265 |

[Clarabel](noisy.py) solves the reduced problem. SCS (R278 free.py) independently uses a positive matrix $T$ on outgoing $BD$ followed by incoming $BD$, and a transposed input density $\rho$. The only channel constraint besides positivity and normalization is $`\mathrm{tr}_{B_{\rm out}}T=I_{D_{\rm out}}\otimes\rho/2`$. To see it, contract the effect $Q$ with the two preparation amplitudes while keeping the incoming indices. This produces a positive matrix and the marginal follows by tracing out the outgoing $B$. Conversely conjugate by the inverse square root of $\rho$ on its support to recover the Bell effect for the canonical purification. Extend the decoder arbitrarily on the unused complement. The intervention score is $\langle\mathrm{vec}(V)|T|\mathrm{vec}(V)\rangle$ with row-major vectorization. Since $T\le I\otimes\rho$, exact omission also gives $T\mathrm{vec}(I)=(I\otimes\rho)\mathrm{vec}(I)$. Imposing this equality avoids a nearly singular scalar constraint.

Direct comparison (R278 free.txt) includes the two-setting cases and nine imperfect comparisons over all fifteen settings at $p=0.70,0.80,0.95$. The $p=0.50$ imperfect row is checked by the reduced calculation and the analytic half ceiling. Numerical tolerance is $2\times10^{-6}$ for the solver comparison. No numerical solver establishes an exact inequality here.
