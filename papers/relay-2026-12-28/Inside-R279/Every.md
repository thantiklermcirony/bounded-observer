# Fifteen choices suffice for the optimal guarantee over all Bell bases

**R278 background.** Reproduced for [the energy argument](Energy.md). Links to supporting materials outside this extract refer to the R278 archive.

[Guide](README.md) · [Setup](Reader.md) · [Solving the bound](Optimum.md) · [Numerics](frames.txt) · Formal steps (R278 Record.lean)

**Theorem.** In the two-qubit experiment of [Reader](Reader.md), specify the initial Bell probability $p$ and a minimum untouched success probability. The optimal worst-case success over all unannounced complete Bell measurements is exactly the optimal worst case over the fifteen settings below. This holds with arbitrary finite hidden and accessible memory. It is a statement about the optimum. A particular poorly chosen device can perform worse on some sixteenth setting than on all fifteen.

The value follows from two small positive matrices. In particular, with perfect untouched success and $p=0.95$, the guarantee is approximately **0.29832621**. No assumption that the earlier and later partners are disjoint enters this result. The same stored qubit can be reused.

## 1. The fifteen settings

Use the axes in [Reader](Reader.md). Write $\tau=(1+\sqrt5)/2$ and take the columns of

```math
 L=\frac12\begin{pmatrix}
 \tau-1&-\tau&1\\ \tau&1&\tau-1\\ -1&\tau-1&\tau
 \end{pmatrix}.
```

Use five orthogonal frames, the coordinate axes and the four matrices $DL$ where $D$ is a diagonal sign matrix of determinant one. In each frame take three Bell measurements. Pair each axis on the first qubit with the same axis on the second, or cycle the second axes forward, or cycle them backward. This gives **five aligned** and **ten crossed** settings. The geometric axes are coordinates on the assumed qubits. No claim about physical space is made.

For the fifteen individual directions $u$ of the five frames,

$$
 \sum_u(u\cdot x)^4=3(x\cdot x)^2 .
$$

To verify it use the four sign choices on each column. Odd powers disappear, while the sums of the pure fourth and mixed second powers reduce with $\tau^2=\tau+1$. The Lean proof (R278 Record.lean) checks the orthogonality identity and the entire polynomial. [Exact rational arithmetic in the golden field](frames.py) also verifies every fourth moment. By coefficient comparison the average of $u_i u_j u_k u_l$ is the sum of the three Kronecker pairings divided by 15. Its contraction gives $\mathbb E u_i u_j=\delta_{ij}/3$.

For an ordered crossed pair $(u,v)$, average over the other two axes in its frame. The conditional average of $vv^T$ is $(I-uu^T)/2$. These identities imply that both averaged tests are invariant under a simultaneous rotation of the axes. Indeed the nonidentity intervention is linear in $u_i v_j$ and a probability is quadratic in these products. No higher moments are needed.

## 2. Two small matrices

Average success separately on the five and the ten settings. The lower of these two means bounds any worst-case score from above. By their rotation invariance we can use the [source reduction](Reader.md) without changing either mean or the untouched probability. Write

$$
 e=|\Phi\rangle|0\rangle,\quad
 f=\frac{1}{\sqrt3}\sum_{i=1}^3|\Phi_i\rangle|i\rangle,\quad
 S=[e,f],\quad s=(\sqrt p,\sqrt{1-p})^T,\quad \psi=Ss.
$$

The last label is in a four-level accessible register $R$. Put $B_i=\bar\sigma_i$ on $B$ and $D_j=\sigma_j$ on $D$, with identities elsewhere. For cyclic $(i,j,k)$ set

$$
 t_k=\frac{3}{\sqrt2}\left[\frac{i_{\rm c}}{2}(B_iD_j-B_jD_i)f+\frac13 B_k f\right],
 \quad T_k=[B_k e,B_k f,t_k],
$$

where $i_{\rm c}=\sqrt{-1}$. Let $P_2$ project onto the remaining five dimensions after the columns of $S,T_1,T_2,T_3$.

For a decoder's pulled-back Bell effect $Q$ set

$$
 H=S^\dagger QS,\qquad J=\frac13\sum_k T_k^\dagger Q T_k,\qquad
 c=\mathrm{tr}(P_2Q)/5 .
$$

The complete constraints for the two means and untouched score are

$$
 H,J\succeq0,\quad c\ge0,\qquad H+3J_{1:2,1:2}=I_2,\qquad 3J_{33}+5c=2.
$$

Here the first block of $J$ is the leading two-by-two block. The orthogonality and compression identities used here are derived below. For necessity, averaging conjugation by the four Paulis on $B$ gives $\sum_{i=0}^3 B_i^\dagger Q B_i=I$ since $`\mathrm{tr}_B Q=I/2`$. Compress this to $S$. Finally $`\mathrm{tr}\, Q=4`$, giving the second constraint.

Define $z=1-p$, $k=(\sqrt p,-\sqrt z/3)^T$, $l=(k^T,\sqrt{2z}/3)^T$. With $F_0$ the untouched score, the **nonidentity** aligned and crossed means $A,C$ satisfy

$$
 F_0=s^\dagger Hs,\qquad
 A=k^\dagger Hk+\frac{8z}{9}c,\qquad
 C=l^\dagger Jl+\frac{2z}{3}c .
$$

The full means including the identity term are $(F_0+3A)/4$ and $(F_0+3C)/4$. Maximize the lower one subject to the displayed constraints and the requested floor on $F_0$. This is a semidefinite programme with only a three-by-three matrix variable, since $H,c$ follow from $J$. Complex conjugation preserves feasibility and the objectives, so real matrices suffice.

## 3. Derivation of the averages

For a real matrix $M$ write $\mathcal V(M)=\sum_{ij} M_{ij} B_i D_j\psi$. The following decomposition uses the Frobenius inner product on the nine real coefficients, extended to complex scalars when forming amplitudes. For real $M,N$, Pauli multiplication and the maximally mixed one-qubit marginals give

$$
 \langle\mathcal V(M),\mathcal V(N)\rangle
 =\mathrm{tr}(M^TN)+h[\mathrm{tr}(M)\mathrm{tr}(N)-\mathrm{tr}(MN)],
 \qquad h=(4p-1)/3.
$$

In fact $\langle B_iD_j\rangle=h\delta_{ij}$. In the product of two Paulis the imaginary cross terms have opposite signs on conjugate and ordinary axes. Contracting the two alternating tensors gives exactly the bracket. Thus scalar, antisymmetric and traceless symmetric coefficient matrices have orthogonal images. On traceless symmetric matrices the squared norm multiplier is $1-h=4z/3$.

The scalar component of $\mathcal V(uu^T)$ is $Sk$. For perpendicular $u,v$, its analogue is zero. For a cyclic coordinate pair the antisymmetric component multiplied by $i_{\rm c}$ is $T_k l$, by the definition of $t_k$ and $i_{\rm c}(B_iD_j-B_jD_i)e/2=B_k e$. For general $u,v$ take the same combination with coefficients $u\times v$.

For clarity, the orthogonality here can be checked without invoking angular momentum theory. For $`a,b\in\{e,f\}`$ one has $\langle a,B_i b\rangle=0$ and $\langle a,B_iD_j b\rangle=\delta_{ab}\delta_{ij} h_a$ with $h_e=1,h_f=-1/3$. Hence the two columns of $S$ and the six columns $B_kS$ are orthonormal. The antisymmetric images of $f$ after multiplying by $i_{\rm c}$ have squared norms $1/3$ and overlaps $-1/3$ with their corresponding $B_k f$ only. Subtracting these overlaps yields the three orthonormal $t_k$. Traceless symmetric images of $e$ vanish. Those of $f$ are perpendicular to all eleven columns by the same products and have rank five, so their span is exactly $P_2$.

For aligned pairs, $uu^T-I/3$ has squared norm $2/3$, mean zero and isotropic second moment on that five-dimensional space by section 1. Its image therefore contributes $(8z/9)c$. For perpendicular pairs, $(uv^T+vu^T)/2$ has squared norm $1/2$ and isotropic second moment by the crossed identity. Swapping the two axes cancels cross terms with the antisymmetric component. The latter has direction $u\times v$ with second moment $I/3$. These give precisely the formulas for $A,C$.

## 4. Why the upper bound is attained for every orientation

For any feasible $H,J,c$ construct

$$
 Q'=SHS^\dagger+\sum_k T_kJT_k^\dagger+cP_2 .
$$

This is positive. To check its partial trace, put $S_\alpha=e,f$ for $\alpha=1,2$, and $`L_{\alpha\beta}=\mathrm{tr}_B |S_\alpha\rangle\langle S_\beta|`$. The corresponding sum over $B_kS_\alpha,B_kS_\beta$ gives $3 L_{\alpha\beta}$. Write $\Pi$ for the rank-four projector on $DR$ complementary to the two Schmidt supports of $e,f$, each of rank two. Each reduction of $e,f$ is half its support projector. The other required identities are

```math
 \mathrm{tr}_B\sum_k|t_k\rangle\langle B_kS_\alpha|=0,\quad
 \mathrm{tr}_B\sum_k|t_k\rangle\langle t_k|=3\Pi/4,\quad
 \mathrm{tr}_B P_2=5\Pi/4.
```

One way to verify them is by simultaneous rotations. The $R$ labels transform as a scalar plus the ordinary vector. Coupling $D$ to those labels gives spin $1/2$ twice and spin $3/2$ once. The Schmidt supports above are the two spin-$`1/2`$ copies since $e,f$ are invariant. The $t_k$ transform as a vector and lie in $B\otimes\Pi$, since the eight columns formed from $S$ and $B_kS$ already fill the other summand. The sums after partial trace intertwine the rotations. Between inequivalent irreducible spaces they vanish, and on the single spin-$`3/2`$ copy they are scalar with the indicated trace. An exact matrix expansion (R278 symbol.py) checks the identities separately. Substitution now gives $`\mathrm{tr}_B Q'=I/2`$. [The channel construction](Reader.md) turns it into a single allowed decoder.

For any unit axes $u,v$ let $d=(u\cdot v)^2$. The three components above have orthogonal output blocks in $Q'$. The scalar weight is $d$, the squared antisymmetric direction length is $1-d$, and the traceless symmetric squared norm is $1/2+d/6$. Thus the nonidentity response is **exactly** $d A+(1-d)C$. Every orientation gives a convex combination, and both endpoints occur in the fifteen settings. This proves attainment and the stated equivalence.

The distinction is important. A random sample of fifteen settings would not establish this result. The chosen fourth moments give an upper bound and the explicit common decoder supplies the matching lower bound. Neither argument implies that a physical observer can implement every setting.
