# How one quiet result changes the next

**Daniel John Murray · Bounded Observer R436 · 30 December 2026 · Written proof**

[Guide](README.md) · [Sharp test](One.md) · [Background and another proof](Context.md) · [Exact scope of Lean](Mixing.lean) · [Numerics](refresh.py) · [Output](refresh.txt)

Here we prove the survival bound for the Bell test on a single hidden system. We then extend the argument to the [finite detector](../Draft-R435/Cell.md), whose unchanged outcome may occur in several distinct ways.

## 1. Single matrix

Use the notation of [One](One.md). On hidden matrices set $`\langle X,Y\rangle=\mathrm{Re}\,\tau(X^\dagger Y)`$. The identity $e=I$ has norm one. Write the polar decomposition $M=V|M|$, extending $V$ to a unitary, and
$$
 J(X)=|M|^{1/2}X|M|^{1/2},\qquad T_i=\Phi_i\circ\mathrm{Ad}(V).
$$
Then $\mathcal B=\mathrm{Ad}(V)J^2$, $J$ is a self-adjoint contraction and $`\|Je\|^2=q`$. Each $T_i$ fixes $e$, preserves its inner product and contracts the perpendicular subspace by at most $\lambda$. The survival probability is
$$
 \langle Je,(JT_{N-1}J)\cdots(JT_1J)Je\rangle .
$$
Indeed the final conjugation disappears against identity, and the adjacent factors of $J$ join to form $J^2$.

For unit vectors $u,v$ put $x=Ju,y=Jv$. Their parallel components have magnitudes $A,B$ at most $\sqrt q$, by self-adjointness and Cauchy–Schwarz. Their perpendicular lengths $C,D$ obey $A^2+C^2,B^2+D^2\le1$. Therefore
$$
 |\langle x,T_i y\rangle|\le AB+\lambda CD
 =(1-\lambda)AB+\lambda(AB+CD)\le(1-\lambda)q+\lambda.
$$
This bounds each sandwiched operator norm. The two endpoint norms supply $q$, proving $s_N\le q[\lambda+(1-\lambda)q]^{N-1}$. [Mixing.lean](Mixing.lean) formalizes this Hilbert space argument given the indicated compression and norm hypotheses.

## 2. Several ways to stay quiet

Fix the schedule in advance. At visit $i$ let the quiet map on hidden matrices be

```math
 \mathcal B_i(Y)=\sum_a K_{ia}Y K_{ia}^\dagger,\quad
 A_i=\mathcal B_i(I)\le I,\quad D_i=\mathcal B_i^*(I)\le I,\quad
 q_i=\tau(A_i)=\tau(D_i).
```

Here $`*`$ denotes the adjoint map. The two operator inequalities are important. A filter that actively concentrates hidden states need not satisfy both.

Map into a direct sum of matrix spaces with the sum inner product, using

```math
 L_i X=(K_{ia}^\dagger X)_a,\qquad R_i Y=(Y K_{ia}^\dagger)_a .
```

Then $`\mathcal B_i=L_i^*R_i`$ by taking the inner product. Both maps are contractions since the squared lengths are $\tau(X^\dagger A_i X)$ and $\tau(Y^\dagger Y D_i)$. Also $L_i e=R_i e$ has squared length $q_i$.

The factors between these endpoint vectors are $`R_{i+1}\Phi_i L_i^*`$. Set $\Pi X=\tau(X)I$. For $0<\lambda\le1$, write $\Phi_i=(1-\lambda)\Pi+\lambda S_i$ with $S_i$ a Hilbert-space contraction. It is identity on complex scalar matrices and equals $\Phi_i/\lambda$ on the complex traceless subspace. At zero simply use $\Phi_i=\Pi$. The map through $\Pi$ has norm $\sqrt{q_i q_{i+1}}$ since these maps are complex linear and it is a single outer product on the complex matrix space. Thus
$$
 s_N\le \sqrt{q_1q_N}\prod_{i=1}^{N-1}
 \left[\lambda+(1-\lambda)\sqrt{q_iq_{i+1}}\right].
$$
For $g_i=\lambda+(1-\lambda)q_i$ each bracket is at most $\sqrt{g_i g_{i+1}}$ by Cauchy–Schwarz. Using $q_i\le g_i$ for the endpoints gives the convenient estimate
$$
 s_N\le\prod_i g_i\le
 \exp\left(-(1-\lambda)\sum_i(1-q_i)\right).
$$
This also holds for one visit. For identical $q_i$ the first estimate retains the sharper endpoint $q_1$. The [numerical check](reuse.py) uses randomly generated quantum instruments, unequal filters and an intervening mixture of a unitary rotation and full replacement. [All 1,296 prefixes](reuse.txt) obeyed the two estimates.

## 3. What the contraction measures

A small largest eigenvalue magnitude on the traceless part is insufficient. The [two-bit example](Context.md) loses every nonconstant component after two steps and still transmits one distinction perfectly for one step. The bound concerns the **largest singular value** on the traceless subspace. The Hilbert space of matrices here comes with a trace from the assumed finite quantum model. No spatial distance is assumed.
