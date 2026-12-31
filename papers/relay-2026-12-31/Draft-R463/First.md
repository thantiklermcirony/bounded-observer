# What physically pays for an unread bell?

**R463 · First argument for review · 30 December 2026**

[Starting result](../Draft-R462/Ticks.md) · [Finite checks](stop.py) · [Results](stop.txt)

A stop-or-continue decision with a fixed probability takes one bit as a classical rule if fresh randomness and disposal are available. Can a finite reversible controller supply the same correlations, with neither a reset nor a source of random decisions?

## 1. Closed controller for a finite number of steps

Use an unknown unitary step $U$, a clock of dimension $D$ initially in a pure vector $\psi$, and an active clock projection $P$ satisfying $P\psi=\psi$. Put $Q=I-P$. One fixed joint step is
$$
 W_U=(V\otimes I)(P\otimes U+Q\otimes I)
$$
for a fixed unitary $V$. No part is discarded or measured until inspection. This is a supplied discrete step and a controlled coupling to the unknown motion. Coherent access to that coupling is stronger than merely watching an unknown process. We charge clock dimension and require the same rule at every step. No claim about the construction of the step by a local autonomous Hamiltonian is implicit.

At every inspection time $1\le j\le L$ the target reduced channel is
$$
 \Phi_j(X)=\sum_{k=1}^{j-1}(1-r)r^{k-1}U^k X U^{-k}
     +r^{j-1}U^j X U^{-j}
$$
on density matrices, for fixed $`0<r<1`$. This is the geometric stopping law capped by the inspection time. The unlimited target differs in trace distance by at most $r^j$, including in the presence of a reference, by coupling all paths on which the count did not exceed $j$.

**Exact cost $D=L$.** For $L\ge2$ take a basis $e_0,\ldots,e_{L-1}$ with $\psi=e_0$ and $P=|\psi\rangle\langle\psi|$. Set

```math
 V e_0=\sqrt r\,e_0+\sqrt{1-r}\,e_1,\quad
 V e_i=e_{i+1}\ (1\le i<L-1),\quad
 V e_{L-1}=\sqrt{1-r}\,e_0-\sqrt r\,e_1.
```

Before the $`j`$th clock rotation, different powers of $U$ occupy orthogonal clock states. The still active vector has squared weight $r^{j-1}$. The first $j-1$ stop times have the displayed geometric weights on distinct shifted basis vectors. The last rotation leaves the reduced state unchanged, so the construction works up to and including $L$. For $L=1$ the active one-dimensional clock suffices.

For a lower bound choose $U$ a cyclic shift on more than $L$ labels and start in one basis state. The target at inspection $L$ has rank $L$. The pure joint state has reduced rank at most $D$. A second lower bound uses only a two-level system if all phase steps $\mathrm{diag}(z,w)$ are allowed. For fixed $L$ let $f(z)=[V(zP+Q)]^L\psi$. On a coherent superposition the off-diagonal channel coefficient must equal $\langle f(w),f(z)\rangle=\sum_{k=1}^L p_k z^k\bar w^k$ with all $p_k>0$. On the $`L`$th roots of unity this Gram matrix has rank $L$ by discrete Fourier orthogonality. This last argument uses access to arbitrary phases including common shifts in the controlled unitary.

The realized clock eventually recycles. At the next step beyond $L$, a component that stopped at the beginning can act again. The finite cost is compatible with an unbounded random count because this experiment only promises agreement through a specified inspection horizon.

## 2. A robust lower bound from only two inspections

Let $L\ge2$. For the shift experiment alone suppose the probability of seeing exactly one use at inspections $2,L$ is within $\epsilon$ of $1-r$. These are separate launches of the same closed rule. There is only one path with exactly one use, since the first use is certain. The probability at $j$ equals

```math
 p_j=\|(QV)^{j-1}\psi\|^2 .
```

Write $`d_Q=\mathrm{rank}\, Q`$. Put $B=QVQ$ on the inactive space and $x=QV\psi$. The matrix inequality $`xx^*\le I_Q-BB^*`$ telescopes to

```math
 \sum_{s=0}^{m-1} B^s xx^*(B^*)^s\le I_Q .
```

Hence $d_Q\ge\sum_{j=2}^L p_j\ge (L-1)(1-r-\epsilon)$. This proof only needs the final inspection and also works for an initially mixed active state by replacing $`xx^*`$ by $`QV\rho V^*Q`$.

For a pure starting vector the two inspections imply the stronger small-error estimate
$$
 d_Q\ \ge\ (L-1)\left[1-\frac{2\epsilon}{(1-\sqrt{r+\epsilon})^2}\right]\qquad (r+\epsilon<1).
$$
In particular even an exact constraint on just these two event probabilities forces the entire $L$-level cost.

**Removing the immediate return.** Put $s=\sqrt{p_2}$ and $a=\sqrt{1-p_2}$. Write $V\psi=a f+s b$ with unit vectors $f$ active, $b$ inactive. When $a=0$ any active unit vector $f$ works. Rotate the output plane by $R f=s f+a b$, $R b=-a f+s b$. Let $V'=RV$, so $V'\psi=b$. Put $B'=QV'Q$, $C'=PV'Q$ acting from the inactive space. Unitarity gives $`b^*B'=0`$ and

```math
 \|B'y\|^2+\|C'y\|^2=\|y\|^2 .
```

Since $`V=R^*V'`$, we have $`B=B'-a b f^* C'`$ and $`\|PVQy\|\ge s\|C'y\|`$.

Set $u_j=B^j b$, $v_j=(B')^j b$ for $j\ge0$ and $m=L-2$. The true loss after the first inactive step is

```math
 \delta=p_2-p_L=s^2\sum_{j=0}^{m-1}\|PVQ u_j\|^2
 \ge s^4\sum_{j=0}^{m-1}\|C'u_j\|^2 .
```

The difference $w_j=u_j-v_j$ starts at zero and evolves as

```math
 w_{j+1}=B'w_j-a b f^* C'u_j .
```

The two terms are orthogonal, so summation of the energy identity gives
$`\sum_{j<m}\|C'w_j\|^2\le a^2\sum_{j<m}\|C'u_j\|^2`$. The triangle inequality over the entire output sequence now yields

```math
 1-\|v_m\|^2=\sum_{j<m}\|C'v_j\|^2
 \le(1+a)^2\delta/s^4=\delta/(1-a)^2 .
```

Apply the first telescoping inequality to $V'$ with its initial inactive vector $b$. Every $v_j$ for $0\le j\le m$ has squared norm at least $`\|v_m\|^2`$. Substitute $\delta\le2\epsilon$ and $a\le\sqrt{r+\epsilon}$. This proves the claim.

For $L=1000$, $r=1/2$, $\epsilon=0.001$ the geometric tail beyond ten steps is below $0.001$. Nevertheless a pure clock keeping the first-stop probability accurate at both inspections needs at least 977 levels. The cost here is the durability of a previous stop in a continuing reversible system. A promise at only one known final time, an external disabling switch, fresh outputs, an uncontrolled natural evolution or a varying clock rule changes the problem.

## Follow-up

The [cumulative bound](Budget.md) strengthens the necessary cost here to **988 levels** even for mixed launches. The [first overrun](Overrun.md) determines the smallest possible loss in this event at the first inspection past the exact horizon. The [phase test](Probe.md) replaces the shift. A [fixed Hamiltonian](Static.md) under continuous coupling has different constraints. See [the literature](Context.md) for the exact precedent of the shift construction.
