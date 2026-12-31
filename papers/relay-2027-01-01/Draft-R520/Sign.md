# A quantitative test of orientation

[Return theorem](Return.md) · [Lean geometric steps](Orientation.lean) · [Tensor checks](tensors.py)

Let $V$ be the real space of traceless Hermitian $d$ by $d$ matrices with ordinary trace pairing and orthonormal basis $T_i$, $d\ge2$. Write

$$
D_{ijk}+iF_{ijk}=\mathrm{Tr}(T_iT_jT_k).
$$

Thus $D$ is symmetric, $F$ alternating. For an orthogonal transformation $O$ of $V$, let $D'=O^{\otimes3}D$, $F'=O^{\otimes3}F$. Use Frobenius norms, $`h=\|D'-D\|`$, $`f=\|F\|^2`$ and $\alpha=\langle F,F'\rangle/f$.

**Lemma.** The real triple product determines the imaginary one approximately up to a sign, in the sense that

```math
\|F'-\alpha F\|^2=f(1-\alpha^2)
\le12(1-4/d^2)h^2 .
```

Transposing all matrices simultaneously fixes $D$ and reverses $F$. A further hypothesis, such as the odd cycle of the [return theorem](Return.md), is needed to select a sign.

## 1. A projection on pairs

Flatten the first two indices together. The basic product is

$$
T_aT_b=\delta_{ab}I/d+\sum_m(D_{abm}+iF_{abm})T_m .
$$

The completeness identities $\sum_i T_i X T_i=\mathrm{Tr}(X)I-X/d$ and $\sum_i T_i\otimes T_i=S-I\otimes I/d$ follow by including $I/\sqrt d$ in the basis, where $S$ swaps the two matrix factors. These give

$$
F^T F=cI,\quad D^T D=eI,\qquad c=d/2,\quad e=(d^2-4)/(2d).
$$

Indeed, for traceless Hermitian $X$ sum $`\|[T_i,X]/(2i)\|^2`$ over $i$ to get $`d\|X\|^2/2`$. Replacing the commutator by the half anticommutator gives $`(d/2-1/d)\|X\|^2`$ before removing the scalar components, whose summed square is $`\|X\|^2/d`$. Polarization proves the identities. In particular $f=(d^2-1)c$.

Expanding a trace of two commutators and regrouping the four cyclic traces gives

```math
(FF^T)_{ab,kl}=
(\delta_{ak}\delta_{bl}-\delta_{al}\delta_{bk})/d+
(DD^T)_{ak,bl}-(DD^T)_{al,bk}.
```

The same identity holds after rotating all indices by $O$. Therefore
$`\|F'F'^T-FF^T\|\le2\|D'D'^T-DD^T\|`$.
For $X=D',Y=D$, expanding the Gram difference gives $`\|XX^T-YY^T\|^2=2ne^2-2\|X^T Y\|^2\le2e\|X-Y\|^2`$, where $n=d^2-1$. The inequality follows from $`\|X^T Y-eI\|^2\ge0`$.

Set $P=FF^T/c$, an orthogonal projection acting on the first two slots. The identical-norm columns of $F'$ are orthogonal as well. Hence

```math
\|(1-P)F'\|^2=\|F'F'^T-FF^T\|^2/(2c)\le(4e/c)h^2.
```

## 2. The cyclic contraction

Write $z=F'-\alpha F$ and $p=Pz$. The tensor $z$ is invariant under cyclic permutation $R$ of its indices. Write $p_{abc}=\sum_i F_{abi}L_{ic}$ for a real matrix $L$. We have $`\|p\|^2=c\|L\|^2`$ and $`\mathrm{tr}\,L=0`$ since $p$ is perpendicular to $F$.

We show $`\langle p,Rp\rangle\le\|p\|^2/2`$. Identify $L$ with $\sum_{i,c}L_{ic}T_i\otimes T_c$, and write $J_0$ for interchange of its two tensor indices. Put $G_b(X)=[T_b,X]/(2i)$ and $K_0=\sum_b G_b\otimes G_b$. The $G_b$ are skew-adjoint, so $K_0$ is self-adjoint and commutes with $J_0$. In indices the pairing of $p_{abc}$ with $p_{bca}$ has coefficient $\sum_b F_{abi}F_{bcj}$ on $L_{ic}L_{ja}$. Consequently

$$
\langle p,Rp\rangle=\langle L,K_0 J_0 L\rangle .
$$

Here is a direct bound on $K_0$ on the complement of the scalar tensor $\sum_i T_i\otimes T_i$. Complexify and let $m(A\otimes B)=AB$, $m'(A\otimes B)=BA$. On traceless factors completeness gives

```math
m(K_0 L)=\tfrac14[d\,m(L)+\mathrm{Tr}(m(L))I],
```

with the same formula for $m'$. For instance expand $-\sum_b[T_b,A][T_b,B]/4$. On the stated complement both product traces vanish. Take an eigenvector of $K_0$ there. The complement is invariant by the trace formula. If either product is nonzero the eigenvalue is $d/4$. If both vanish, use the full matrix identity

```math
K_0 L=-\tfrac14\{S L+L S-[m(L)\otimes I+I\otimes m'(L)]S\}.
```

Here $L$ denotes its matrix on the doubled space. The formula follows by expanding the two commutators with the scalar basis element restored. For example $\sum_b (T_b A)\otimes(B T_b)=(I\otimes BA)S$ when the sum includes that element. If both products vanish, the operator norm on this subspace is at most $1/2$ since left and right multiplication by $S$ are isometries. As $1/2\le d/4$, the full complement has norm at most $d/4=c/2$. Its invariance under $J_0$ proves the needed bound.

## 3. Put the slots back together

Every pair among $p,Rp,R^2p$ has inner product at most $`\|p\|^2/2`$. Their sum has squared norm at most $`6\|p\|^2`$ and inner product $`3\|p\|^2`$ with $z$. Cauchy–Schwarz yields $`\|p\|^2\le2\|z\|^2/3`$, including $p=0$. Thus

```math
\|z\|^2\le3\|z-p\|^2=3\|(1-P)F'\|^2\le(12e/c)h^2.
```

This proves the lemma. The cyclic estimate and the odd-step obstruction are formalized separately. The matrix contractions are written arguments.

## Independent arithmetic check at four levels

In the normalized tensor-Pauli basis, $2D,2F$ have entries $0,\pm1$. For $K=K_0J_0$, the [integer check](tensors.py) constructs $4K$ directly by pairing indices. It verifies that diagonal coordinates do not mix with off-diagonal ones. The diagonal block squares to $4I+4\mathbf1\mathbf1^T$, while each off-diagonal row has absolute sum four. This independently gives $`\|K\|\le1`$ on traceless coefficients. It also checks a degree-five polynomial identity. All intermediate integer matrix products fit in signed 64-bit arithmetic by the maximum absolute row sum bound. The choice of Pauli coordinates here serves the check. The proof uses no physical division of the system.
