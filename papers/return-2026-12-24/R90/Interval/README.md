# How much does one part in a thousand buy a clock reader?

[R90 overview](../README.md) · [R89 question](../../R89/Lens/Robust.md) · [Exact law](../../R89/Lens/README.md) · [Certificate](certificate.json) · [Verifier](check.py) · [Results](results.txt)

A clock has 16 stages. You see a single count and can reject it or report any count you choose. The accepted histogram must look like a clock with four times the odds of each stage being complete, at every possible time. How often can you guarantee a report?

**The unique optimal rule sometimes advances the reported count by one. It never moves a count backwards or advances it by two.** Allowing total variation error 0.001 raises the worst-case success probability by about **7.52%** relative to exact reporting. That still leaves only about one acceptance per four billion trials at the most expensive setting.

| Accuracy requirement | Best guaranteed acceptance divided by $4^{-16}$ |
|---|---:|
| Exact histogram at every time | 1 |
| TV at most 0.001, including at the ends | 1.0751889521979276964288… |
| Same TV tolerance, but both ends must remain exact | 1.0735770031395065640421… |

Each truncated decimal is within $10^{-22}$ of the optimum in this scale. The solution is specified by a unique root in a rational box. A computer-assisted proof below shows existence, optimality and uniqueness of the channel. There is no claim of a Lean formalization, a hardware result or an upper bound on detectors with coherent access.

## 1 · Fix the information available

Write $b_i(x)=\binom{16}{i}x^i(1-x)^{16-i}$. At an unknown $p\in[0,1]$ the input has law $b(p)$ and the target law is $b(q)$ for $q=4p/(1+3p)$. Thus $q$ ranges over the entire unit interval. A single fixed channel sees only $i$. Its 289 nonnegative entries $K_{ij}$ are probabilities to accept and report $j$ given $i$. Each row sums to at most one, with the balance going to failure. This includes private randomness independent of the hidden setting. There is no second copy, time label or other correlated input.

Maximize the minimum acceptance over $p$. Require positive acceptance and TV distance at most $e=1/1000$ between the conditional output law and the target at every $p$. The same value follows for an open interval with infimum in place of minimum. A positive guarantee makes the conditional probabilities continuous at both ends. In the stricter variant impose exact conditional outputs at the endpoints as well.

Change variables by setting

$$
W_{ij}=4^{16-i}K_{ij},\qquad w_i=\sum_j W_{ij},\qquad
P_j=\sum_i b_i(q)W_{ij},\qquad M=\sum_i b_i(q)w_i .
$$

Then $w_i\le4^{16-i}$. Since $p=q/(4-3q)$ the success probability is $M/(4-3q)^{16}$ and the accepted law is $P_j/M$. In particular, success at zero is $4^{-16}w_0$. An upper bound on $w_0$ suffices. Our maximizing channel will also have its lowest success there.

## 2 · A finite upper bound for all channels

For any output event $E$ write $b_E=\sum_{j\in E}b_j$. Set

$$
A_{ij}(q,E)=b_i(q)(b_E(q)-1_{j\in E}-e),\qquad
G(q,E;W)=\sum_{ij}A_{ij}(q,E)W_{ij}.
$$

Each $G$ is the target deficit on event $E$ times $M$, less $eM$. The TV condition is exactly $G\le0$ for every event and every $q$.

Take positive weights $\lambda_k$ on finitely many tests $(q_k,E_k)$ and set $C=\sum_k \lambda_k A(q_k,E_k)$. If for some $u>0$

```math
C_{ij} \ \ge\ 1_{i=0}-u\,1_{i=16},
```

then $0\ge C\cdot W\ge w_0-u w_{16}\ge w_0-u$ for every feasible channel. A forbidden cell needs no test. For the stricter variant we forbid only $K_{0j}$ with $j>0$ in this bound. The optimizer already preserves the far endpoint exactly.

Here is how the certificate obtains $u$. Try support $j=i$ or $j=i+1$ within the 17 allowed counts, omitting $(0,1)$ in the stricter variant. Put $W_{16,16}=1$. The remaining 32 or 31 positive entries, the 28 interior test locations and the 29 or 28 positive weights are unknowns. Only the first variant has an additional test at the fixed location zero. Use the events listed in the certificate. Solve the square system

* $G(q_k,E_k;W)=0$ at each listed test.
* $\partial_qG(q_k,E_k;W)=0$ at each interior test.
* $C_{ij}=1_{i=0}$ on the proposed support except $(16,16)$.

At a solution, summing the first equalities with weights $\lambda_k$ gives $C_{16,16}=-w_0$. Take $u=w_0$ of this candidate. The verifier checks strict slack for **every** remaining permitted cell. The trial support becomes a conclusion since any equality case must vanish outside it. All listed tests must also be tight and $w_{16}=1$.

The support and events were found by a numerical linear program on a mesh, adding tests near peaks of TV error and refining the simultaneous equations. The proof uses neither an assumption that deficit events are intervals nor an assumption that a sampled maximum captures the full curve.

## 3 · Why the exact solution exists

The [data](certificate.json) contain integer numerators with denominator $10^{48}$. In each case read the free entries in row order from `w`, followed by interior locations `q` and test weights `lambda`. Each pair in `events` denotes an inclusive range of output counts. The first test of the tolerant case uses $q=0$. Let $x_0$ be the listed center and $F$ the 89 or 87 equations above. Use the closed box of radius $\rho=10^{-24}$ in maximum norm. All locations remain ordered in $(0,1)$, all free variables stay in $(0,5)$ and each candidate row sum before the last stays in $(1/2,2)$.

Write $J=F'$ and use the maximum absolute row sum matrix norm. Decimal arithmetic proposes a rational approximate inverse $B$. The actual checks by integer arithmetic give

```math
\|F(x_0)\|_\infty<10^{-40},\quad
\|B\|_\infty<10^6,\quad
\|I-BJ(x_0)\|_\infty<1/10.
```

For clarity, the degree-32 Bernstein coefficients of each $A_{ij}$ have absolute value at most 2. The product formula below expresses each coefficient as a convex combination of products. Differencing coefficients gives $\lvert A_{ij}^{(r)}\rvert\le 2\cdot64^r$ for $r\le3$. Each equation sums at most 33 terms of the form $vA(q)$ or $vA'(q)$ plus constants, with $|v|\le5$. The sum of absolute Hessian entries per equation is at most $33(5\cdot2\cdot64^3+4\cdot64^2)<10^{11}$. Hence $J$ changes by at most $10^{11}\rho$ throughout the box relative to the center.

Consequently $x\mapsto x-BF(x)$ has Lipschitz constant below $0.11$ there and moves the center by less than $\rho/10$. It maps the box into itself. Contraction gives a unique fixed point. Both $B$ and the Jacobian there are nonsingular since $`\|I-BJ\|_\infty<1`$. The fixed point solves $F=0$. The dual inequalities off the proposed support have slack above $0.4$ at the center. The same derivative estimates bound the slack change by $(29(2+5\cdot128)+2)\rho$, preserving strictness.

## 4 · Check the whole continuum

Let $H_j=P_j-M b_j$. We need $\sum_j|H_j|\le 2eM$. The verifier encloses the degree-32 Bernstein coefficients of $H_j$ and $M$ for the entire box. To see the coefficient calculation, insert $1=\sum_r b_r$ in $P_j$ and $M$, then use

$$
b_i(q)b_r(q)=
\frac{\binom{16}i\binom{16}r}{\binom{32}{i+r}}
\binom{32}{i+r}q^{i+r}(1-q)^{32-i-r}.
$$

On each subinterval one of two checks succeeds.

1. At each coefficient index the sum of the absolute upper bounds for $H_j$ is at most $2e$ times the lower bound for $M$. The nonnegative basis sums to one, so this implies the same inequality throughout.
2. The interval contains a certified test location. Coefficient signs show $H_j\le0$ inside its deficit event and $H_j\ge0$ outside. Thus it suffices to bound $G=-\sum_{j\in E}H_j-eM$ there. At an interior test, strictly negative second differences certify strict concavity. Its value and derivative vanish at the test, proving $G\le0$ throughout. At the zero test use strictly negative first differences and $G(0)=0$.

Whenever needed, exact midpoint subdivision by repeated averaging gives both child coefficient lists, with common denominators cleared. The verifier covers the full interval with 63 pieces in the tolerant case and 61 in the stricter case.

Finally $w_i>1/2$ and $w_0<2$ imply $w_i/4^{16-i}>w_0/4^{16}$ for every $i>0$. Acceptance is a convex combination of these row probabilities, so the bound is attained at zero. The row capacities hold since $w_i<2$ before the last row.

**Uniqueness.** Any other optimum must attain the dual bound at zero. It therefore has the same support restriction, last row and tight tests. The derivative of each tight interior test vanishes by feasibility. Keeping the certified locations and weights fixed, the difference between two such channels would give a null vector of $J$ in the free channel coordinates, since the equations are affine in those entries. Nonsingularity rules this out.

Run `python -B check.py` with Python 3.10 or later, standard library only. The replay proves the statement for the root. Blind rounding can violate a tight constraint.

### An explicit rational channel for independent replication

Read the central entries as the rational matrix $W^c$ in the certificate, setting $W^c_{16,16}=1$ and all unspecified cells to zero. Replace it by $(1-10^{-20})W^c+10^{-20}I$ before converting back to $K$. Every event constraint $G$ at the center differs from its value at the root by at most $4\rho$, since each row has at most two free cells and $|A_{ij}|\le2b_i(q)$. At $I$ each $G$ equals $-e$. This mixture therefore satisfies **all** constraints with strict TV slack, also preserving any exact endpoint. Its minimum scaled success falls within $2\rho+10^{-20}$ of the optimum. This construction uses rational arithmetic only.
