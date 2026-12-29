# R374 · What can three counts tell us?

[Lean proof](Pencil.lean) · [Axiom report](Pencil-log.txt)

For count $k$, write $t=k-1$. The probe list consists of a fixed vector $A$ and $x_i(t)=u_i+t v_i$. Compare two such lists, $X$ and $Y$, with shared labels and possibly different real inner product spaces. The Gram matrix at one count records all pairwise inner products within that list.

## What the same-count measurements identify

Equality at counts $1,2,3$ is equivalent to equality at every positive integer count, and even at every real shift. Agreement is equivalent to equality of the following quantities, where $C_{ij}=\langle u_i,v_j\rangle$.

$$
\langle A,A\rangle,\quad \langle A,u_i\rangle,\quad \langle A,v_i\rangle,\quad
\langle u_i,u_j\rangle,\quad \langle v_i,v_j\rangle,\quad C_{ij}+C_{ji}.
$$

The diagonal-count entries are quadratic in $t$. Two counts do not suffice in general. With $A=0$, the real probes $1$ and $1-2t$ agree in squared norm at shifts 0 and 1, then give 1 and 9 at shift 2.

## What mixing counts adds

Let $M_{ij}(t,s)=\langle x_i(t),x_j(s)\rangle$ and let $\Delta$ denote the value for $X$ minus that for $Y$. Once the three same-count matrices agree, the remaining discrepancy is skew-symmetric and

```math
\Delta M_{ij}(t,s)=(s-t)\,\Delta C_{ij}.
```

Hence at any two distinct counts, **one mixed reading per unordered pair** in a chosen orientation suffices for the full Gram matrix of $A,u,v$. The absolute discrepancy in $C_{ij}$ equals that in the mixed entry divided by $|s-t|$. This error identity assumes exact agreement of the three same-count matrices.

Alternatively, if the complete ordered mixed block is accessible at counts 1 and 2, those two same-count matrices and that mixed block already determine the full Gram matrix. In particular $\langle u_i,u_j+v_j\rangle-\langle u_i,u_j\rangle=C_{ij}$.

The formal counterexample uses the real plane with $A=0$, $u=(e_1,e_2)$ and $v=(e_2,-e_1)$ versus its negative. Every same-count Gram matrix agrees, while the mixed entry from label 1 at count 1 to label 2 at count 2 is $-1$ versus $+1$.

## Scope and verification

These are algebraic conclusions conditional on the affine probe form and on access to the stated inner products. A mixed comparison requires a common inner product space across counts within each candidate. The proof alone gives no physical procedure for aligning independent sectors or reading across them. Identifying the full Gram matrix still leaves the choice of coordinates free.

The 15 theorems in `Pencil374` were checked from the pinned formal project with `lake env lean -j3 -DwarningAsError=true` followed by the absolute path to `Pencil.lean`. The axiom report lists the dependencies of each theorem.
