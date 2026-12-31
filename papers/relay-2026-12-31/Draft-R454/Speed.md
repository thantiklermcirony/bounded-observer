# A speed measured at the contact

**Daniel John Murray · Bounded Observer R454 · 30 December 2026 · Written proof for review**

[Main theorem](Main.md) · [R453 finite approximation](../Draft-R453/Cap.md) · [Numerical check](port.py) · [Output](port.txt)

A finite port $P$ couples to a laboratory memory $L$ through a constant Hermitian matrix $C$ on $P\otimes L$. The laboratory can prepare any state, append a finite reference and ask a binary question at the end. Work in units with $\hbar=1$ and unit duration.

## 1 · What can change an accessible observable?

Define

```math
 b_P(C)=\min_{D=D^\dagger}\|C-I_P\otimes D\|,\qquad
 v_P(C)=\sup_{A,X:\|X\|\le1}\|[C\otimes I_A,X_{PA}\otimes I_L]\|.
```

Here $A$ is any finite reference. Tensor factors are reordered as needed. The norm is the operator norm. The second quantity measures the largest instantaneous change of a port and reference observable under the laboratory motion. It suffices to use Hermitian $X$. The exact equality is
$$
 \boxed{v_P(C)=2b_P(C).}
$$
This is a matrix instance of the distance-to-commutant formula. See [related work](Context.md). Here is a direct proof.

The upper bound follows by subtracting $I_P\otimes D$. A minimizer exists by finite dimensionality and coercivity. If $b=b_P(C)>0$, separation of a point from a subspace in the real space of Hermitian matrices gives a Hermitian witness $Y$ with $`\|Y\|_1=1`$, $`\mathrm{tr}_P Y=0`$ and $\mathrm{tr}(YC)=b$. Indeed a norming functional on the one-dimensional span of the quotient class extends with norm one, and the dual norm is the trace norm. Since $`\mathrm{tr}\,Y=0`$, its positive and negative parts have trace $1/2$. Twice those parts are states $\rho_+,\rho_-$ with the same memory marginal and energies differing by $2b$. For a minimizing $D$ the centered operator $C'=C-I_P\otimes D$ has norm $b$. The states are supported on its $+b$ and $-b$ eigenspaces, respectively, since their expectation difference attains the full spectral width.

Purify both states with the same sufficiently large reference. Their memory marginals agree, so Schmidt decomposition across the memory versus the rest gives a unitary on port and reference taking one purification to the other. An extra reference bit initialized in different basis states for the two purifications lets us use the Hermitian unitary with that unitary and its adjoint in opposite off-diagonal blocks. Its commutator with $C'$ has norm at least $2b$ on the first purification, and it commutes with $I_P\otimes D$. For $b=0$ the upper bound suffices.

The formula ignores an arbitrary memory-only addition to $C$ **as an instantaneous speed**. Such an addition can change later port behavior by moving information back into contact. A completely decoupled spectator has no such influence. When $C$ is a sum of local terms, $b_P(C)$ is at most the sum of the centered norms of terms touching the port. There is no factor for the number or energy range of remote components.

## 2 · Removing the full width in R453

Let $b_P(C)\le W$. Use a minimizing $D$ and write $C=D+C'$ with identities implicit. In the upper proof of [R453](../Draft-R453/Cap.md), take the interaction picture for $D$ on the laboratory memory throughout both arms of the probability expansion. All port operators, including jumps, cap coupling and centered drift $H_0$, commute with $D$. The terminal laboratory effect is conjugated by the same known unitary, preserving the set of effects. The physical source never needs to know $D$.

At depth $j$ and offset $|x|\le X$, the free part between the creation and contraction vertices becomes

```math
 B_j(s)=e^{isD}C'e^{-isD}+H_0+xS\,\mathbf1_{\{j=k\}}/2.
```

Its norm is at most $`D_*=W+\|H_0\|+XR/2`$. Here $S\le RI$ is the centered sum of squared jumps. Even if $B_j(s)$ oscillates arbitrarily rapidly, changing the endpoints of one of its propagators from $(s,t)$ to $(s',t')$ costs at most $`D_*(|s-s'|+|t-t'|)`$ by composition and integration. Hence moving the ordered vertices to the pair centers has exactly the same bound as R453 with $`D_*`$ in place of the previous generator bound. There is no derivative of $B_j$ in that calculation. The collapsed time-ordered evolution is precisely the common change of picture of the original one, including its no-jump intervals. Alternatively, the Cauchy average can be proved before changing picture.

For $`\Lambda=\sum_a\|J_a\|^2`$ and integer source resolution $M$, the error in that step is thus bounded by

```math
 3e^{2\Lambda}(8\Lambda+8\Lambda D_*+32\Lambda^2)/M .
```

With fixed positive slack above the Poisson tail, the cap discretization can be fixed once and $M=O(1+W)$ suffices. The resource upper bounds apply uniformly however large the rest of the laboratory is. The contraction estimate requires the laboratory dynamics to be the same under both hypotheses. It does not exclude remote degrees of freedom from affecting the answers.

## 3 · A finite example

For a three-level port and memory, let $P_+$ project onto the normalized vector $\sum_{j=0}^2|j,j\rangle/\sqrt3$ and let $P_-$ project onto the antisymmetric subspace. Take $C=P_+-P_-+I\otimes D$. The witness $(P_+-P_-/3)/2$ has trace norm one, zero port trace and pairing one with $C$. Subtracting the memory term attains one, so $b_P=1$ and $v_P=2$ for every $D$. The [calculation](port.txt) varies $D$ until the overall width exceeds 2,000. Its separate two-level example shows that changing a memory field that participates in later dynamics can still alter a measured probability. An independent spectator leaves that probability unchanged.

For a binary effect the maximum instantaneous probability slope in absolute value, optimized over joint states and effects at the contact with a reference, is $b_P(C)$. Indeed $X=2E-I$ maps effects to Hermitian contractions and back. The maximum absolute expectation of the Hermitian derivative $i[C,E]$ equals its norm.
