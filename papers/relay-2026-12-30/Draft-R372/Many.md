# R372 · What pulse order can identify at fixed particle number

**Written proof with exact finite rank checks.** [Reproduce](many.py) · [Recorded results](many.txt) · [Related operator theorem](Order.md)

Suppose the available data determine the full commutator $[H,B]$ on a sector containing exactly $k$ particles. If the exterior of the unknown region can force all remaining sites by the rule below, these data determine any local number-preserving $B$ **up to a scalar on this sector**. The conclusion holds at every filling and for arbitrary diagonal interactions.

The [Lean result in Order](Order.md) treats a range restriction $PB=B$. A many-body operator acting as the identity on exterior factors need not have that range restriction. In particular a scalar identity always commutes with $H$. This proof uses exterior transitions to remove one site at a time. It is separate from the Lean proof.

## Model and assumptions

Each of $N$ sites has two states, empty and occupied. Use the tensor-product hard-core hopping rule, with $\sigma^- = |0\rangle\langle1|$ and $\sigma^+=(\sigma^-)^\dagger$. On the fixed-$`k`$ sector take

```math
H=D+\sum_{\{v,j\}\in E}
\left(t_{vj}\sigma_v^+\sigma_j^-+
\overline{t_{vj}}\sigma_j^+\sigma_v^-\right).
```

Here $D$ is any real diagonal in the occupation basis. Each edge is counted once, with a nonzero constant complex amplitude. Reversing its chosen orientation conjugates the amplitude. The proof uses this tensor-product hopping rule. Occupation-dependent hopping, multi-site exchange and additional fermionic signs require separate arguments.

Write $R$ for the unknown region and $Q$ for its exterior. Initially mark every site in $Q$. Whenever a marked vertex has exactly one unmarked neighbor, mark that neighbor. **Zero forcing** means that some such sequence marks the entire graph. The graph is defined by the nonzero hopping terms, irrespective of $D$.

Let $\mathcal H_m(R)$ denote the local space with $m$ occupations, taken to be zero outside its allowed range. A number-preserving operator supported in $R$ acts on the fixed sector as

$$
B=\bigoplus_{m=\ell}^{u} B_m\otimes I_{\mathcal H_{k-m}(Q)},
\qquad \ell=\max(0,k-|Q|),\qquad u=\min(k,|R|).
$$

The same $B_m$ acts for all exterior configurations of that size. The conclusion only concerns these feasible blocks. No assumption of Hermiticity of $B$ is needed.

## Removing a forced site

It suffices to consider $[H,B]=0$ by subtracting two candidates. If $k=0$ or $N$, the sector is one-dimensional. If $R$ is empty, locality already gives a scalar. Otherwise, at any step with $`0<k<N`$ and both regions nonempty, $`\ell<u`$. Thus every feasible block has at least one adjacent feasible block.

Take a marked site $v$ with unique unmarked neighbor $j$. For each adjacent pair $m-1,m$, choose $`F\subseteq Q\setminus\{v\}`$ of size $k-m$. This is possible since $0\le k-m\le |Q|-1$. Read the matrix block of $[H,B]$ from exterior configuration $F$ to $`F\cup\{v\}`$.

The diagonal and internal terms preserve the exterior configuration. Exterior hopping preserves its size. Among crossing terms only a hop from $j$ to $v$ produces the required change. Consequently that block, divided by $t_{vj}$, and its reverse, divided by $\overline{t_{vj}}$, give

```math
L_m B_m-B_{m-1}L_m=0,\qquad
L_m^\dagger B_{m-1}-B_m L_m^\dagger=0,
\qquad L_m=\sigma_j^-|_{\mathcal H_m(R)}.
```

Both equations come from blocks of the same commutator. The reverse equation does not require taking the adjoint of $B$.

Put $`R'=R\setminus\{j\}`$ and order the local basis by whether $j$ is empty or occupied. Then

```math
\mathcal H_m(R)=\mathcal H_m(R')\oplus\mathcal H_{m-1}(R'),
\qquad
B_m=\begin{pmatrix}A_m&U_m\\V_m&C_m\end{pmatrix},
\qquad L_m=\begin{pmatrix}0&I\\0&0\end{pmatrix}.
```

The identity in $L_m$ acts on $\mathcal H_{m-1}(R')$. The two differences above are

```math
\begin{pmatrix}V_m&C_m-A_{m-1}\\0&-V_{m-1}\end{pmatrix},
\qquad
\begin{pmatrix}-U_m&0\\A_{m-1}-C_m&U_{m-1}\end{pmatrix}.
```

Every off-diagonal block therefore vanishes, including at the ends of the feasible interval. For any occupation count $a$ on $R'$, the two possible actions are $A_a$ with $j$ empty and $C_{a+1}$ with $j$ occupied. When both are feasible they agree. When only one is feasible it defines the action unambiguously. Thus $B$ acts as a number-preserving operator on $R'$ tensored with identity on the enlarged exterior, on this sector.

Repeat along the forcing sequence. At the end $B=\lambda I$ on the entire sector. A scalar may depend on $k$ if different sectors are studied separately.

## A conditional error estimate

Use the operator norm on the fixed sector and put $`\eta=\|[H,B]\|`$. Each of the two block differences at one step has norm at most $d=\eta/|t_{vj}|$ by compression. Each off-diagonal block has norm at most $d$, as does $C_m-A_{m-1}$. Replace paired diagonal blocks by their average and keep unpaired blocks. Dropping the off-diagonal part costs at most $d$ in norm, since the norm of an off-diagonal two-by-two block matrix is the larger of its two block norms. Averaging costs at most $d/2$. The resulting operator $B'$ on the smaller region satisfies

```math
\|B-B'\|\le 3d/2,\qquad
\|[H,B']\|\le \eta+3Md,\qquad M=\|H-\mu I\|
```

for any real $\mu$. Iteration over ordered forcing edges with amplitudes $t_s$ yields

```math
\inf_\lambda\|B-\lambda I\|
\le \|[H,B]\|
\sum_s \frac{3}{2|t_s|}\prod_{a<s}\left(1+\frac{3M}{|t_a|}\right).
```

This is a conservative bound. Weak hopping and long forcing sequences can make it large. It assumes access to the commutator in operator norm. A finite set of expectation values or a single clock reading would require a separate reconstruction argument.

## A symmetry that survives at every nontrivial filling

Take two leaves in $R$, with no edge between them and equal hopping amplitudes to the same exterior hub. If the diagonal is unchanged by exchanging the leaves, their swap commutes with $H$. At $`0<k<N`$ one can occupy exactly one leaf and place $k-1$ occupations outside the pair. The swap therefore acts nonscalarly. The hub cannot force either leaf first.

The [script](many.py) builds the full local matrix-unit basis on the feasible blocks and ranks the commutator map by exact integer elimination. Its domain dimension is $\sum_{m=\ell}^{u}\binom{|R|}{m}^2$. The test matrices have integer entries, so the ranks also hold over the complex numbers.

| Graph | Fillings | Kernel dimension |
|---|---|---|
| Paths with 4, 6 and 7 sites, including diagonal interactions | All 20 sectors | 1 |
| Five sites with twin leaves | 1 through 4 | 2 |
| Same graph with an energy shift on one leaf | All 6 sectors | 1 |
| Twin leaves at empty or full filling | 0 and 5 | 1 |

All 32 sector checks passed. Breaking the leaf symmetry in this example restored uniqueness up to a scalar without changing the forcing graph. This exhibits why zero forcing is sufficient and can be stronger than necessary.

Run `python many.py` with Python 3.10 or later and the standard library. The calculations verify these finite cases. The general argument above is a written proof.
