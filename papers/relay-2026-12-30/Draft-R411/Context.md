# A fourth moment suffices for the two-traveller law

**Daniel John Murray · Bounded Observer R411 · 30 December 2026 · Mathematical draft and literature comparison**

[Fixed-order classification](Weights.md) · [Sharp cutoff](Cutoff.md)

There is a shorter way to enter the two-traveller classification. It connects a scalar test on paths to an established inequality for conditional expectations. The proof below is on paper. The original Lean definition is `InsideKernel.Reconstruction.LawOfTwo` in the One Law release.

## 1. A diagonal test

Let $M$ be a unital monoid with involution, $W:M\to\mathbb C$ with $d=W(1)\ge0$, and extend $W$ linearly to $B=\mathbb C[M]$. Write $L_2$ for the two-traveller law. Then the following are equivalent.

1. $L_2$ holds.
2. For **every finite complex mixture** $x\in B$,
   $$
   W(x^*x)\ge0,\qquad W((x^*x)^2)\le W(x^*x)^2 . \tag{1}
   $$
3. Either $W=0$ or its image algebra in the cyclic representation is a finite sum of full matrix algebras, with
   $$
   W(x)=\sum_j\operatorname{Tr}(\rho_j\pi_j(x)),\qquad \rho_j\ge I_{n_j}.
   \tag{2}
   $$
   The $\pi_j$ are inequivalent unital irreducible star representations of dimension $n_j$. Traces are unnormalized.

The mixtures in (1) matter. On a group with inversion as the star, every single path has $`x^*x=1`$. Testing paths individually then sees only $d$.

Positivity also matters. On the two characters of a single involution the algebra is $\mathbb C\oplus\mathbb C$. Take $W(u,v)=2u-v$, with $d=1$. For $`x^*x=(s,t)`$ the fourth-moment test has slack $(2s-t)^2-(2s^2-t^2)=2(s-t)^2$. Yet $W(0,1)=-1$ on a projection.

**From exchanges to (1).** In the kernel, rows with the same permutation have pairing $`W(x^*u)W(y^*v)`$. The identity row $(x,y)$ against the swapped row $(u,v)$ gives $`W(y^*v x^*u)`$ under the published starting convention. All these pairings extend to algebra entries by expanding each tensor as a finite sum. For $d>0$ the same-permutation rows $(x,1)$ give positivity of $W$. For $d=0$ the swapped row $(1,1)$ has zero diagonal and hence zero cross terms, forcing $W=0$. Taking the difference of the two permutations with entries $(x,x)$ gives twice the difference of the right and left sides of the fourth-moment bound.

**From (1) to bounded operators.** Use the positive seminorm $`\|x\|_W^2=W(x^*x)`$. Cauchy–Schwarz gives $W=0$ if $d=0$. Otherwise (1) gives $`\|x^*x\|_W\le\|x\|_W^2`$. Polarize before passing to the quotient,

```math
a^*b=\tfrac14\sum_{z\in\{1,i,-1,-i\}}\overline z(a+zb)^*(a+zb).
```

The triangle inequality and cancellation of the mixed terms give

```math
\|a^*b\|_W\le\|a\|_W^2+\|b\|_W^2.
```

Replace $(a,b)$ by $(ta,b/t)$ and take the infimum over $t>0$. This gives $`\|a^*b\|_W\le2\|a\|_W\|b\|_W`$, even for null vectors. Left multiplication by $c$ therefore acts on the quotient and extends to its Hilbert completion with $`\|\pi(c)\|\le2\|c^*\|_W`$. The inner product gives $`\pi(c)^*=\pi(c^*)`$. The vector $[1]$ implements $W$.

**Remove the factor two.** Put $`a=x^*x`$. Repeated use of (1) gives $W(a^{2^m})\le W(a)^{2^m}$ for $m\ge1$. For $k=2^m$ the operator $\pi(a)$ is positive, so

```math
\|\pi(a)\|^k=\|\pi(a^k)\|\le2\sqrt{W(a^{2k})}\le2W(a)^k .
```

Take $`k`$th roots and pass to the limit. Write $A=\overline{\pi(B)}$ in operator norm and $\omega$ for the functional implemented by $[1]$ there. Approximating square roots by elements of $\pi(B)$ extends the result to
$$
0\le b\le\omega(b)I\quad\text{for every positive } b\in A . \tag{3}
$$

**Finite dimension and weights.** Each positive element of norm one costs at least one unit of $\omega$. Any finite family of pairwise orthogonal such elements sums to at most $I$, so its size is at most $\lfloor d\rfloor$. Every self-adjoint element consequently has at most that many spectral values. Otherwise continuous functions with disjoint supports near distinct spectral values would give too many orthogonal elements. Split the identity into nonzero orthogonal projections until no further splitting is possible. Each resulting corner $pAp$ equals $\mathbb C p$, since a nonscalar self-adjoint element there would split $p$ by its spectral projections. Each $pAq$ has dimension at most one. A nonzero member can be scaled to $v$ with $`v^*v=q`$ and $`vv^*=p`$, and then every $y\in pAq$ equals $`v(v^*y)`$. Hence $\dim A\le\lfloor d\rfloor^2$ and $\pi(B)=A$.

In the finite matrix decomposition of $A$, testing (3) on rank-one projections gives $\rho_j\ge I$. Conversely these inequalities give (3), since a positive matrix has norm at most its trace. They also give (1) by $b^2\le\omega(b)b$ for $b\ge0$.

**Recover all cross terms.** Diagonalize each density and use the orthonormal basis $e_{ab}/\sqrt{\lambda_b}$ in that block, where $\lambda_b$ is the $`b`$th eigenvalue. In the tensor basis the same-permutation Gram matrices are identity. The cross matrix vanishes between distinct blocks and on pairs supported on two different blocks. Within a single block its row $(ab,cd)$ has its sole nonzero entry in column $(ad,cb)$ with value $1/\lambda_b$, by $`W(y^*v x^*u)`$. This is a weighted permutation of norm at most one. The other cross matrix is its adjoint. The full two-by-two block Gram matrix is positive by Cauchy–Schwarz. This completes the equivalence.

## 2. Direct overlap with finite index

For $d>0$ the conditional expectation $E(b)=\omega(b)I/d$ maps $A$ onto the scalars. Equation (3) says exactly that its **ordinary Pimsner–Popa constant** satisfies

```math
K(E)=\inf\{K:KE-\mathrm{id}\text{ is positive}\}\le d .
```

The finite-dimensional conclusion once (3) is available has a direct precedent. [Frank and Kirchberg, Example 1.1](https://arxiv.org/pdf/math/9804074#page=5) give the eigenvalue obstruction. Their [minimal projection argument and Corollary 1.4](https://arxiv.org/pdf/math/9804074#page=7) give the squared dimension bound in the discrete von Neumann setting. The argument above avoids any prior discreteness hypothesis.

Here $K(E)=d/\min_j\lambda_{\min}(\rho_j)$ by the same rank-one tests. In a full matrix algebra the ordinary and completely positive constants for a normalized density $\sigma$ are respectively $`\|\sigma^{-1}\|`$ and $\mathrm{Tr}(\sigma^{-1})$, as stated by [Gao and Guo, Example 2.7](https://arxiv.org/pdf/2609.15902#page=7). Requiring complete positivity with the **same** $d$ would exclude even $\omega=\mathrm{Tr}$ on $M_n$ for $n>1$.

There is also a direct order interpretation. A smaller positive functional dominated by $W$ vanishes on $\ker\pi$ by Cauchy–Schwarz, so it descends to $A$. There the order is ordinary positive matrix order on the densities. The kernel of its cyclic representation is a two-sided ideal, hence omits whole matrix blocks. On each retained block (3) forces its density to be at least identity if it obeys $L_2$. Thus the minimal nonzero choices within $L_2$ are single irreducible traces. Their finite sums count irreducible multiplicities, exactly the full Law. This minimality concerns comparison **within** $L_2$. A rank-one vector state on a matrix block of size above one is smaller than its trace and fails $L_2$.

## 3. Other related representation results

* **Moments and modular theory.** [Mourrain and Schmüdgen](https://arxiv.org/pdf/1406.4975) treat positive functionals on star algebras and flat extensions via cyclic representations. [Burgdorf and Klep, Theorem 3.14](https://arxiv.org/pdf/1001.3679#page=9) use positivity and finite rank for tracial moments of real symmetric matrices. In (1) finite rank follows from the fourth-moment bound, and cyclic invariance can fail. The separate involution argument in [Weights](Weights.md) uses the map $`[x]\mapsto[x^*]`$ familiar from [Tomita–Takesaki theory](https://link.springer.com/book/10.1007/BFb0065832). Its descent and Hilbert–Schmidt bound require proof in the path setting.
* **Reflection positivity.** [Freedman, Lovász and Schrijver](https://arxiv.org/abs/math/0404468) use graph reflection positivity and exponential rank bounds. [Szegedy](https://arxiv.org/abs/math/0505035) characterizes edge-colouring models by multiplicativity and edge reflection positivity. [Schrijver, Theorem 1](https://arxiv.org/pdf/1501.04945#page=5) characterizes diagram traces by multiplicativity and annihilation of an antisymmetrizer. These explain the roles of gluing and signed permutations in the full Law. A based, noncyclic word weight at order two need not even define an unbased diagram trace.
* **Markov traces and exchangeability.** For $d>0$ with all paths idle the normalized full family gives $d^{c(\sigma)-k}$ on $S_k$, where $c$ counts cycles. This is the positive-parameter Markov trace case of [Gohm and Köstler, Propositions 9.1 and 9.4](https://arxiv.org/pdf/1005.5726#page=44), with transposition value $1/d$. For group paths with inverse involution and a finite unitary trace, the normalized cycle products occur in [Dudko and Nessonov, Proposition 8 and Theorem 9](https://mfat.imath.kiev.ua/article/2007/04/dud_ne.pdf#page=5) by taking one positive parameter $1/d$ per irreducible copy and no negative terms. Their [invariant-state classification, Theorem 18](https://arxiv.org/pdf/0903.4987#page=25) also concerns an infinite wreath product. Such extensions across all sizes impose additional structure beyond two permutations.
* **Quantum groups.** In [Banica's discussion of $`\delta`$-forms](https://arxiv.org/pdf/math/0010084#page=2), the multiplication condition $`mm^*=\delta^2 I`$ requires a common inverse trace $\mathrm{Tr}(Q_j^{-1})=\delta^2$ across the blocks of a faithful state. The two-traveller criterion bounds the smallest eigenvalue in each unnormalized block and allows different inverse traces.

The specific comparison to evaluate here is the equivalence between the based exchange kernel on an arbitrary involutive monoid, the diagonal test (1), and the order bound (3) on the resulting algebra. The sources above establish several ingredients and special cases. This is a targeted literature comparison, with no priority claim.
