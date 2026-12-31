# What does one-loop reversal leave undecided?

**Daniel John Murray · Bounded Observer R548 · Written mathematics for review**

[Exact calculation](mixture.py) · [Transcript](mixture.txt)

The missing two-loop test has a precise meaning. Under the hypotheses below, a reader who checks one loop at a time is left with a **classical mixture of finite matrix records**. Each component has the same real trace on every single loop. The number of different real record tables needed is at most $2^{d-1}$ in dimension $d$. Both the weights and the component tables with positive weight are determined by the observed table.

## 1. The hypotheses

Take any monoid $M$ with involution $`g\mapsto g^*`$. A bag is a finite multiset of elements. Write $\bar A$ for applying star to each member. Let $S$ be real, $S(\varnothing)=1$, $S(\bar A)=S(A)$, and

```math
 S(A+\{1\})=dS(A),\qquad d\in\mathbb N,\quad d\ge2,\qquad r(A)=d^{-|A|}S(A).
```

Thus $`d=S(\{1\})`$ is the unscaled score for one idle loop. It will be the dimension of **each** component. Even if candidate models are allowed a random finite dimension $N$, their first two idle moments would give $\mathbb E N=d$ and $\mathbb E N^2=d^2$. Hence $\mathbb E(N-d)^2=0$. Varying dimension cannot repair a failed mixture.

Use the R547 integer tests at **every** traveller count. For any finite list of journeys and integers $c_i$ of sum zero, require $\sum_{ij}c_i c_j S(B_{ij})\ge0$. Here $B_{ij}$ is the bag of cycle words from returning by journey $i$ and going out by $j$. For permutations $\sigma_i,\sigma_j$ and labels $a_i,a_j$, use cycles of $\sigma_j\sigma_i^{-1}$, multiplying $`a_i(\sigma_i^{-1}t)^*a_j(\sigma_i^{-1}t)`$ in cycle order starting from the largest index. In particular $B_{ji}=\bar B_{ij}$ and disjoint blocks add bags. This test uses the unscaled scores $S$.

**Theorem.** Add the one-loop rule

```math
 r(A+\{g\})+r(A+\{g^*\})=2r(A)r(\{g\}).
```

It suffices to require this only at **$`A=\{g\}`$ for each $g$**. Under the preceding hypotheses the rule is equivalent to a representation

```math
 S(A)=\sum_\nu p_\nu\,\mathrm{Re}\,\prod_{g\in A} W_\nu(g),
 \quad W_\nu=\mathrm{Tr}\,T_\nu,\quad
 \mathrm{Re}\,W_\nu(g)=S(\{g\}),
```

where $T_\nu$ are unital star representations in dimension $d$ and $p_\nu$ are probabilities. With equal real tables combined the mixture is unique. Bags of size at most $2\lfloor d/2\rfloor$ suffice to identify it, and both bounds are sharp. Identification still uses all loop labels and exact scores.

**Without one-loop reversal.** Keep the idle rule and replace the singleton hypothesis by the condition, for each $g$,

```math
 R_g=\limsup_{n\to\infty} r(n\{g\}+n\{g^*\})^{1/(2n)}<\infty .
```

Then the same formula holds as a probability integral over trace functions with compact support in the topology of pointwise convergence. The common real singleton values and finite support are no longer required. Conversely such an integral gives all the remaining conditions. This growth test is automatic for bounded normalized scores, for unitary labels, or under one-loop reversal. Section 5 shows what can go wrong without it.

## 2. Keeping an arbitrary experiment inside the moment test

Clearing denominators and then approximating on the zero-sum hyperplane gives the real tests. Make two copies of each journey with two extra idle travellers, fixed in one copy and exchanged in the other. Give them opposite coefficients. The combined quadratic form is the original one multiplied by $2(d^2-d)$ by the idle rule. Thus we have unrestricted positivity, including complex coefficients since the matrix is real symmetric. This argument only needs real $d>1$. The representation in section 3 then forces $d$ to be an integer, so this weaker starting threshold leads to the same result.

Fix any original list at $k$ travellers. For any finite selection of pairs $(A,i)$ the following kernel is positive semidefinite:

```math
 K((A,i),(C,j))=d^{-k}S(\bar A+C+B_{ij})\,d^{-|A|-|C|}.
```

Indeed make $m$ replicas per selected pair. Give each replica its own disjoint slots carrying its bag in addition to the common $k$ slots, filling all other slots with identities and fixing all extra slots. Divide the whole matrix by $d$ raised to the total number of travellers. Every two different replicas now give the displayed entry, including two replicas of the same pair. Each self-entry may differ by a fixed amount independent of $m$. Divide each coefficient equally over its replicas. The diagonal correction is $O(1/m)$. Let $m$ increase.

Taking $k=0$ gives the Gram form $H(A,C)=r(\bar A+C)$ on formal complex vectors $[A]$. Quotient by zero norm, complete and write $e=[\varnothing]$. The shifts $`L_g[A]=[A+\{g\}]`$ commute and have formal adjoints $`L_{g^*}`$. Null vectors remain null by moving the shift to the other side of the pairing. The vector $e$ generates a dense span of monomials.

The diagonal singleton test says precisely that $`(L_g+L_{g^*})e/2-r(\{g\})e`$ has squared norm zero. Commuting through all monomials gives the scalar shift identity on the whole algebraic span. This recovers every one-loop rule before any boundedness assumption.

With one common slot let $J_g[A]$ be the vector labelled $(A,g)$ in the larger Gram form. Then $J_1$ preserves norms and

```math
 \langle J_1v,J_g w\rangle=\langle v,L_g w\rangle,\qquad
 \|L_gv\|^2\le\|J_gv\|^2=\langle v,L_{g^*g}v\rangle .
```

The inequality follows by Cauchy–Schwarz with $L_gv$ in the first slot. Under the singleton rule $`L_h+L_{h^*}=2r(\{h\})I`$, so $`L_{g^*g}`$ is scalar. If $`g^*g=1`$ it is already the identity.

More generally the growth test gives $`\|L_g\|\le R_g`$. To see this, write $v=P e$ for a polynomial in the shifts. The sequence $`q_n=\|L_g^nv\|^2`$ satisfies $q_n^2\le q_{n-1}q_{n+1}$ by Cauchy–Schwarz, commuting one adjoint across and using $`\|L_{g^*}w\|=\|L_gw\|`$. Also

```math
 q_n\le\|P^*P e\|\,\|(L_{g^*}L_g)^ne\|
 =\|P^*P e\|\,\|L_g^{2n}e\|.
```

Thus $(q_1/q_0)^n\le q_n/q_0$ for positive $q_0,q_1$, and taking roots proves the bound. Conversely bounded shifts imply the growth test by applying powers to $e$.

## 3. Every spectral point is a trace

Take the unital commutative $`C^*`$-algebra generated by the bounded shifts. By the commutative Gelfand representation and the Riesz representation theorem, the state $`\langle e,\,\cdot\,e\rangle`$ integrates over its compact character space. At a character $\chi$ put $W(g)=d\chi(L_g)$. We have $W(1)=d$, $`W(g^*)=\overline{W(g)}`$, and the moment at $A$ gives $S(A)$ after restoring $d^{|A|}$.

For the original journeys put
$$
 D_{ij}=d^{|B_{ij}|-k}\prod_{g\in B_{ij}} L_g .
$$
The replica formula says exactly that $\langle [A],D_{ij}[C]\rangle=K((A,i),(C,j))$. Hence for any complex $c$, $\sum_{ij}\bar c_i c_jD_{ij}$ is a positive operator by testing on a dense span. Applying **any** character gives

$$
 0\le d^{-k}\sum_{ij}\bar c_i c_j\prod_{g\in B_{ij}}W(g).
$$

This is the full exchange law. The [finite representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) now gives a star representation of dimension $W(1)=d$. The argument holds at every character, avoiding an intersection of possibly uncountably many almost-sure events. The measure is on trace functions. No simultaneous measurable choice of matrix bases is needed.

Under singleton reversal, taking characters of the scalar shift identity fixes every $`\mathrm{Re}\, W(g)`$. Conversely the matrix direction of the same theorem gives the integer tests componentwise, and equal real singleton traces let the singleton rule pass through the integral.

Even without singleton reversal, the compactly supported regular probability measure is unique after averaging with its complex conjugate. On the union of two proposed compact supports and their conjugates, coordinate polynomials contain constants, separate points and are closed under conjugation since $`W(g^*)=\overline{W(g)}`$. Their integrals against the symmetrized measures are precisely specified by the real bag scores. Stone–Weierstrass gives equality.

For example, scalar actions $T(g)=e^{i\theta}I_d$ on the infinite cyclic group with inversion as star and uniform $\theta$ give a continuous distribution. The normalized score on $`\{g^{-j},g^k\}`$ equals one if $j=k$ and zero otherwise by integration. This yields identity matrices of arbitrary size. Any mixture of $m$ trace functions gives real Gram matrices here of rank at most $2m$, by taking real and imaginary parts as coordinates.

## 4. How many components and how much history?

Fix one component $T$. Every other $U$ with the same real trace has
$U\oplus\bar U\simeq T\oplus\bar T$, where the bar on a representation denotes entrywise conjugation. Indeed these doubled representations have identical complex traces. Sending corresponding matrices to one another preserves Hilbert–Schmidt inner products by the trace on $`g^*h`$, hence defines a trace-preserving star isomorphism of their linear spans. These are finite-dimensional matrix algebras. In their decomposition into full matrix blocks the trace of a minimal projection gives the multiplicity of each block. Thus the representations are unitarily equivalent.

In the doubled representation each self-conjugate irreducible has fixed half-multiplicity in $U$. For each remaining conjugate pair the two multiplicities in the double coincide, say at $m_j$. In $U$ they are $t_j,m_j-t_j$ with $t_j=0,\ldots,m_j$. Every choice is possible and $\sum m_j\le d$. The trace functions are affine in these coordinates, and conversely each $t_j$ is linear in the traces of finitely many loop labels by expressing a minimal projection in the doubled algebra as a linear combination of its matrices.

There are at most $\prod_j(m_j+1)\le2^d$ choices. Conjugation pairs opposite choices, with at most one fixed point. The number of orbits is therefore at most $2^{d-1}$. Orbit indicators on this finite grid are polynomials of total degree at most $\sum m_j$ by product Lagrange interpolation. Average each polynomial with its reflection about the grid centre. Only even total degrees in $t_j-m_j/2$ remain. Substituting the trace expressions and taking real parts now requires only real bag scores of degree at most $2\lfloor d/2\rfloor$. Indeed the orbit indicator is real and reflection invariant, so averaging the substituted expression over $W,\bar W$ replaces each trace monomial by its real part. This recovers every orbit weight, proving uniqueness and distinguishing all orbits.

For sharpness take $M=C_4^d$ with inversion as star. For the generator $g_j$ of factor $j$, take $T_\epsilon(g_j)$ identity except for $i\epsilon_j$ in diagonal position $j$, $`\epsilon_j\in\{-1,1\}`$. Every loop trace is affine in the signs with constant real part. The uniform mixture needs all $2^{d-1}$ orbits. Let $D=2\lfloor d/2\rfloor$. Uniform laws conditioned on opposite values of $\prod_{j=1}^D\epsilon_j$ agree through degree $D-1$, while the bag of the first $D$ generators separates them by the nonzero real coefficient $i^D$. Here $D$ bounds the number of loops pooled in a bag. There is no limit on the length of the word in one loop or the number of travellers used to establish positivity.

## 5. Idle alone has a moment obstruction

Take $d=2$ and the free monoid on one self-adjoint generator $`u=u^*`$. Its distinct words are $u^n$ for $n\ge0$, including $u^0=1$. Define $p_n=x^n+y^n$ for commuting real indeterminates and $S(A)=\Lambda(\prod_{u^n\in A}p_n)$ using the following linear functional on real polynomials. Through degree six set moments odd in either variable to zero, impose $x,y$ symmetry and prescribe

$$
 \Lambda(1,x^2,x^4,x^2y^2,x^6,x^4y^2)=(1,3,18,1,512,1/2),
$$

where the left side denotes a list of values. The degree-three Gram matrix splits by parity. The blocks on $(1,x^2,y^2)$ and $(x,xy^2,x^3)$ are

```math
 \begin{pmatrix}1&3&3\\3&18&1\\3&1&18\end{pmatrix},
 \qquad
 \begin{pmatrix}3&1&18\\1&1/2&1/2\\18&1/2&512\end{pmatrix}.
```

Their leading minors are $1,9,17$ and $3,1/2,445/4$. There is one mirrored odd block and the scalar $1$ for $xy$. Extend successively to degree $2n$, $n\ge4$. Set the new odd total degree moments to zero. On homogeneous degree $2n$ take $C_n$ times the sum of evaluations at $(1,j)$ for $j=0,\ldots,n$. This gives a positive definite new diagonal block by polynomial interpolation. The old and cross blocks are fixed, so a sufficiently large multiplier works by the Schur complement. Start at $C_n=n^{2n}$ and square it until the enlarged matrix is positive definite. Thus $\Lambda$ is positive on squares at all degrees. Moreover

```math
 r(2n\{u\})=2^{-2n}\Lambda((x+y)^{2n})
 =2^{-2n}C_n\sum_{j=0}^n(1+j)^{2n}
 \ \ge\ \left(\frac{n(n+1)}2\right)^{2n}.
```

As $`u^*=u`$, this proves $R_u=\infty$.

The idle rule and reversal symmetry hold. All exchange matrices before applying $\Lambda$ are polynomial Gram matrices from the diagonal action $\mathrm{diag}(x,y)$ on each traveller, permuting output slots as prescribed. Equivalently expand the Hilbert–Schmidt products in the tensor basis and sum each common basis index round its cycle. Every real quadratic form is a sum of polynomial squares, so the integer tests hold.

But a genuine two-level component has two real eigenvalues. At every such pair the Motzkin polynomial
$$
 1+x^4y^2+x^2y^4-3x^2y^2
 =1+p_4p_2-p_6-\tfrac32(p_2^2-p_4)
$$
is nonnegative by arithmetic–geometric mean. Its prescribed expectation is $1+1025-1024-\tfrac32(38-36)=-1$. Even these few one- and two-loop scores exclude **any** probability mixture. Some control of growth or additional positivity is essential in the idle-only statement.

The dimension threshold matters too. At $d=1$ take the cyclic group $C_3$ with $`g^*=g^{-1}`$. Score a bag $1$ if its product is the identity and $-1$ otherwise. At every traveller count the comparison matrix is twice the equal-product indicator minus the all-ones matrix, so balanced tests pass and all normalized scores are bounded. Yet a scalar trace has real part at least $-1/2$ on the generator. The two-marker argument needs $d>1$. This counterexample concerns idle reversal alone.

Run **python -B mixture.py** with Python 3.11 and assertions enabled. The calculation uses exact arithmetic to check finite moment extensions, exchange matrices, the negative polynomial value, the dimension-one example and parity recovery. The general deductions use the earlier formal representation theorem. No new formal certification or experimental evidence is claimed.
