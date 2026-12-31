# How many preparations certify a complex memory?

Two overlapping rays can certify an untouched real two-level memory. In a complex two-level memory, **every pair** admits a basis in which both projectors are real. Transposition in that basis passes both tests and can reverse an untested phase. Three well-chosen rays close this gap.

## 1. The exact criterion

Let the active space be $\mathbb C^d$ and the memory $\mathbb C^m$, with $m\ge2$. One real-linear, positive, trace-preserving map $F$ acts on all Hermitian matrices of the joint system, including entangled inputs. We assume no complete positivity. With a fixed full-rank active density $\tau$, test each of a finite family of memory rays $P_j=p_jp_j^\dagger$ for perfect return,
$$
\mathrm{Tr}[(I\otimes P_j)F(\tau\otimes P_j)]=1.
$$
Join rays when their inner product is nonzero. On an oriented simple cycle define the Bargmann invariant
$$
B(j_1,\ldots,j_k)=\mathrm{Tr}(P_{j_1}\cdots P_{j_k})
=\prod_{\ell=1}^k\langle p_{j_\ell},p_{j_{\ell+1}}\rangle,\qquad j_{k+1}=j_1.
$$
It is independent of the individual vector phases.

**The tests force $`F=E\otimes\mathrm{id}_m`$ for every admissible law exactly when the rays span $\mathbb C^m$, the graph is connected and some cycle has $`\mathrm{Im}\, B\ne0`$.** Here $`E(X)=\mathrm{Tr}_M F(X\otimes I/m)`$. For $m\ge d$ this forces a completely positive trace-preserving active map.

With specified preparations the minimum is $\max(m,3)$. Spanning costs at least $m$ rays and a cycle costs at least three. For $m=2$ take the rays of $e_1,e_1+e_2,e_1+i e_2$. For $m\ge3$ use
$$
e_1,\quad e_1+e_2,\quad e_1+i e_2+e_3,\quad
e_1+e_j\quad(4\le j\le m).
$$
After normalization the first triangle gives $(1+i)/4$ and $(1+i)/6$ respectively.

## 2. What can evade the checks?

For a proper nonzero span, remove coherences between it and its orthogonal complement. For a disconnected spanning graph, remove coherences between its mutually orthogonal component spans. Both memory operations are channels that can accompany an idle active system. For an empty family any change of memory suffices.

If every cycle product is real, choose phases along a spanning forest so that each tree overlap is positive. Each remaining edge closes a cycle, so its overlap is real as well. Gram–Schmidt with this real Gram matrix gives an orthonormal basis in which all projectors are real. Conversely such a basis makes every product real. This is the pure-state criterion of [Wang and Guo, Proposition 1](https://arxiv.org/pdf/2612.22054#page=10).

**Full joint transposition** in a product basis using this memory basis is positive and trace preserving. It passes every test and exchanges the orthogonal memory rays of $e_1\pm i e_2$. The active system can be arbitrarily large. Even knowing that the active marginal is a channel can leave the ambiguity intact. For a fixed density $\sigma$ the positive law

```math
F(Y)=\sigma\otimes(\mathrm{Tr}_A Y)^T
```

has the same active outputs on every input as resetting the active system and leaving the memory alone.

## 3. Why the three conditions suffice

The reduced map $`T(Y)=\mathrm{Tr}_A F(\tau\otimes Y)`$ is positive and trace preserving. Perfect return forces $T(P_j)=P_j$. We show that for any connected spanning family, in a suitable orthonormal basis,
$$
T(Y)=(1-q)Y+qY^T,\qquad 0\le q\le1.
$$

**Find a fixed basis of rays.** For distinct fixed rays $P,Q$, write $P-Q=\lambda(A-B)$ with $\lambda>0$ and $A,B$ orthogonal rank-one projectors on their plane. All states on the plane are bounded above by a multiple of $P+Q$, so their images stay on the plane. Since $T(A)-T(B)=A-B$, the probabilities of $A$ on these two output states differ by one. Thus $T(A)=A$ and $T(B)=B$. The plane projection $A+B$ is fixed, as is $A+B-P$, the ray obtained by orthogonalizing $Q$ against $P$. Successive Gram–Schmidt steps on independent tested rays now give an orthonormal basis with every coordinate projector $D_a$ fixed.

**Separate the entries.** The trace adjoint satisfies $`0\le T^*(D_a)\le I`$. Its diagonal is that of $D_a$, so positivity of the effect and its complement forces $`T^*(D_a)=D_a`$. Thus diagonals are preserved. Matrices supported on a coordinate pair remain there by the same support argument. By linearity each off-diagonal entry $z=Y_{ab}$ transforms separately by a real-linear function $f_{ab}(z)$. Positivity on a two-by-two block with both diagonal entries $|z|$ gives $|f_{ab}(z)|\le |z|$.

**Align the real directions.** Make a second graph on coordinates, joining $a,b$ when some tested projector has a nonzero $ab$ entry. It is connected because each tested vector lies in one component, all coordinates occur and rays in different components are orthogonal. On each edge of a spanning tree choose one witnessing projector. Rephase the coordinate basis along the tree to make the chosen entries positive real. Since those projectors are fixed, $f_{ab}(1)=1$ on tree edges. Apply $T$ to the all-ones matrix. Its image is positive with diagonal one, hence a Gram matrix of unit vectors. Entry one makes the corresponding vectors equal. Connectivity makes the entire image all ones.

Every $f_{ab}$ now fixes $1$. Contractivity on $1+t i$ for both signs of real $t$ gives $f_{ab}(i)=i c_{ab}$ with $c_{ab}\in[-1,1]$ and $c_{ba}=c_{ab}$. For distinct $a,b,c$ apply $T$ to $vv^\dagger$ with $v_a=i$ and every other coordinate one. Entry $bc$ stays one, so columns $b,c$ coincide, giving $c_{ab}=c_{ac}$. Thus all pairs have one coefficient, also true for $m=2$. This proves the formula with $q=(1-c_{12})/2$. If $q>0$ every fixed projector is real in this basis. A non-real cycle therefore forces $T=\mathrm{id}$.

**Recover the joint law.** For every memory line $P$, $F(\tau\otimes P)$ has zero weight outside $I\otimes P$. Positivity makes all rows and columns there vanish. Every density $\rho$ is bounded by a multiple of $\tau$, so $F(\rho\otimes P)$ has the same support restriction and takes the form $E_P(\rho)\otimes P$. Summing over any orthonormal basis shows $F(\rho\otimes I)$ is block diagonal in every memory basis. Rotations of pairs of axes equate the blocks, so $E_P=E$ for all $P$. Tensor products of Hermitian matrices span the joint Hermitian space over the reals, proving the claim.

Extend $E$ complex-linearly to all matrices. When $m\ge d$, apply the joint law to the outer product of $\sum_{a=1}^d e_a\otimes e_a$. Its positive output has memory blocks $E(e_a e_b^\dagger)$. Factoring it into outer products and taking the active components of each vector as columns of a matrix $K_s$ gives $E(X)=\sum_s K_s X K_s^\dagger$. Trace preservation gives $\sum_s K_s^\dagger K_s=I$.

For $`m<d`$, take $E(X)=(m\mathrm{Tr}(X)I_d-X)/(md-1)$. On a pure joint input $\psi$ with memory marginal $\rho$, the output times $md-1$ is $mI_d\otimes\rho-\psi\psi^\dagger$. Conjugating on the support by $I_d\otimes\rho^{-1/2}$ makes the first term $mI$. The transformed vector has squared norm $`\mathrm{Tr}(\rho^{-1}\rho)=\mathrm{rank}\,\rho\le m`$, proving positivity. With a $d$-dimensional memory and a maximally entangled input the rank becomes $d>m$, so this trace-preserving active map fails complete positivity.

## 4. When only pairwise probabilities are calibrated

Suppose the dimension, purity and matching projective readouts are trusted, but the only information about the preparation geometry is the full table $|\langle p_j,p_k\rangle|^2$. Require the conclusion for **every** realization of that table in $\mathbb C^m$. The exact minimum becomes **$m+1$ distinct rays**, counting the entire family used for calibration and survival.

With $m$ rays a singular Gram matrix already misses a dimension. Starting from any positive definite Gram matrix, continuously rotate its upper-triangular entry phases to zero, keeping Hermitian symmetry and the moduli. Either the first loss of positive definiteness gives a singular positive semidefinite realization, or the endpoint gives a real one. Both permit counterexamples.

For sufficiency use the cycle construction of [Wang and Guo, equations (22)–(23)](https://arxiv.org/pdf/2612.22054#page=15). Put $n=m+1$, $\alpha=\pi/(2n)$ and $r=1/(2\cos\alpha)$. Require probability $r^2$ on neighboring pairs around an $n$-cycle and zero on other distinct pairs. A reference Gram matrix has diagonal one, forward edges $r e^{i\alpha}$, conjugate backward edges and zeros elsewhere. Its Fourier eigenvalues are

```math
1+2r\cos(2\pi k/n+\alpha),\qquad 0\le k<n.
```

Exactly one angle is closest to $\pi$ modulo $2\pi$, at distance $\alpha$. Thus one eigenvalue vanishes and the rest are positive.

Why does the table alone suffice? Every compatible Gram matrix in dimension $m$ has zero determinant. In the determinant expansion the only phase-dependent terms are the two orientations of the full cycle, contributing $`2(-1)^{n-1}\mathrm{Re}\, B`$. The reference has $B=i r^n$, so every realization has $B=\pm i r^n$. After rephasing along a tree its Gram matrix agrees with the similarly rephased reference or its conjugate. All realizations therefore span and satisfy the criterion. For $m=2$ the table uses three rays with pairwise transition probability $1/3$.

## 5. What the active system can add

An **independently certified identity active marginal** changes the answer when $d\ge2$. The joint-law argument with the systems exchanged gives $`F=\mathrm{id}_d\otimes T`$. For a connected spanning family, the formula in section 3 now forces $q=0$. On the input projector of $(e_1\otimes e_1+e_2\otimes e_2)/\sqrt2$, the antisymmetric unit vector has output expectation $-q/2$. The same argument applies after undoing a known active unitary. If complete positivity of the reduced memory map is assumed directly, connected spanning likewise suffices, as in [Mayer and Knill, Theorem 1](https://arxiv.org/pdf/1805.04491#page=3).

These are exact implications under a common law, the stated joint state space and reliable controls. Survival frequencies by themselves supply neither the preparation geometry nor an independently protected active system. Finite samples require separate error analysis.
