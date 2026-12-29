# What a fixed number of travellers forces

**Daniel John Murray · Bounded Observer R411 · 30 December 2026 · Mathematical draft for review**

[Two-traveller reduction](Pair.md) · [Independent cutoff argument](Cutoff.md) · [Prior work](Context.md) · [Calculation](swap.py) · [Output](swap.txt)

Two travellers already force a finite matrix description. What can remain hidden at three, ten or a hundred? A block still allowed to distinguish the starting point of a loop must pay at least $k-1$ **per eigenvalue** to pass order $k$. Below that threshold a surviving block is already an ordinary trace with a whole-number multiplicity.

For example, a two-level block with weights $2$ and $2.5$ passes every three-traveller test. A particular four-traveller exchange gives a negative count. Even the weights $1$ and $2$, both integers, fail at three. The test can see a difference between two directions within one block.

## 1. Statement and convention

Use a monoid $M$ with an involution reversing products and a function $W:M\to\mathbb C$. Write $L_k(W)$ for the order-$`k`$ clause of the 17 December law in `InsideKernel/Law.lean`. Its definitions of `tour` and `Top` are in `SignedSum.lean`, and `side` is in `Patterns.lean`. For histories $(\sigma,a)$ and $(\tau,b)$ put

```math
 g=\tau\sigma^{-1},\qquad z_t=a_{\sigma^{-1}t}^* b_{\sigma^{-1}t}.
```

For each cycle $C$ of $g$ start at $v=\max C$ and follow $g$ **forward**. The matrix entry is
$$
 K_{(\sigma,a),(\tau,b)}
  =\prod_C W(z_v z_{g v}\cdots z_{g^{|C|-1}v}).
 \tag{1}
$$
Labels are $0,\ldots,k-1$. Every finite list of histories must give a positive semidefinite matrix, equivalently a real nonnegative quadratic form for every complex coefficient list. This includes arbitrary coherent mixtures even with $k$ fixed.

**Fixed-order theorem.** Fix $k\ge2$. Suppose $d=W(1)\ge0$. Then $L_k(W)$ holds exactly for the zero function and the finite sums
$$
 W(a)=\sum_\alpha \mathrm{Tr}\big(\rho_\alpha\pi_\alpha(a)\big)
$$
where the $\pi_\alpha$ are pairwise inequivalent, finite-dimensional, irreducible unital star representations. Independently in each nonzero block the precise alternatives are

```math
 \boxed{\quad
 \rho_\alpha=m I,\quad m\in\{1,\ldots,k-2\}
 \qquad\text{or}\qquad
 \rho_\alpha\ge(k-1)I .
 \quad} \tag{2}
```

The first set is empty at $k=2$. The threshold is included. Spectra on different blocks need have no relation to one another.

Without a sign convention on $d$, odd orders give the same answer. Even orders also allow the negative of the **entire** displayed sum. The sign choice is global.

**Initial reduction.** Histories with all entries $1$ have diagonal $d^k$ and off-diagonal entry $d^{k-1}$ in both directions for a transposition. Positivity makes the first real nonnegative and the second real. Their ratio gives real $d$ when nonzero, positive at odd order. If $d=0$, the all-stay history has zero diagonal, so its entire row vanishes. Pair it with a full cycle carrying $a$ in one slot and $1$ elsewhere to obtain $W(a)=0$.

Replacing $W$ by $-W$ multiplies (1) by $`(-1)^{\#\text{cycles}(g)}=(-1)^k\mathrm{sgn}(\sigma)\mathrm{sgn}(\tau)`$. At even order this is a diagonal unitary congruence. We may therefore assume $d>0$. Padding a shorter test with idle travellers fixed by every permutation multiplies every entry by the same positive power of $d$. Thus $L_k$ implies every smaller order. In particular the [two-traveller result](Pair.md) applies, giving the displayed representation with each $\rho_\alpha\ge I$.

## 2. How histories separate

The complex span of the simultaneous image of $M$ is the direct sum of its full matrix blocks. Indeed the span is a unital finite-dimensional star algebra. Its commutant consists of one scalar on each block by irreducibility and inequivalence. The finite-dimensional double commutant theorem gives the assertion. Equivalently use the image algebra obtained in [Pair](Pair.md).

Extend $W$ linearly to the complex monoid algebra. For fixed permutations, (1) is conjugate linear in the tensor of first-history entries and linear in the tensor of second-history entries. Any tuple of linear combinations can thus be expanded into a finite list of original histories with coefficients. Conversely the form factors through the simultaneous image since the representations preserve products and stars. We can test positivity on any basis of that image in each slot, including matrix units with no single path representative.

Diagonalize each $\rho_\alpha$ and denote its eigenvalues by $\lambda_j$, keeping the block name as part of every index. Use units
$$
 F_{ij}=E_{ij}/\sqrt{\lambda_j}
$$
for $i,j$ in the same block. They are orthonormal for $`W(x^* y)`$ on the image. Describe a basis history by a row list $r$, a column list $c$ at the **finishing places**, and a permutation $\sigma$. Its entry at initial slot $u$ is
$$
 a_u=F_{r_u,c_{\sigma u}}.
$$
It exists when each row and its indicated column belong to the same block. Repeated labels are allowed.

Take another history $(r',c',\tau)$. A row mismatch makes a factor $`a_u^* b_u`$ zero. When the rows agree, the factor at $t=\sigma u$ is

```math
 z_t=\frac{E_{c_t,c'_{g t}}}{\sqrt{\lambda_{c_t}\lambda_{c'_{g t}}}}.
```

Products around a cycle force $`c'_{g t}=c_{g t}`$ at each junction, including the last junction by the diagonal weighted trace. Histories with different $r$ or $c$ do not couple. For identical lists each cycle contributes $\lambda_{c_{\max C}}/\prod_{t\in C}\lambda_{c_t}$. In this part of the matrix put $x_t=1/\lambda_{c_t}$. The entry becomes

```math
 K_{\sigma,\tau}=f(\tau\sigma^{-1}),\qquad
 f(g)=\prod_C\ \prod_{\substack{t\in C\\t\ne\max C}}x_t .
 \tag{3}
```

For two travellers in one block the exchange entry is $x_0$. Dependence on the lower slot follows from starting the trace at the higher one.

If several blocks occur, fix one allowed $\sigma_0$. All allowed permutations are $h\sigma_0$ with $h$ permuting the finishing places separately within each block. Thus (3) is a tensor product over blocks of the same form on their respective ordered subsets. Relabel each subset in increasing order. It suffices to treat one block on $l\le k$ positions. Conversely any list of $k$ columns from one block occurs by taking all rows in that block.

## 3. The permutation calculation

The needed identity is a form of [Féray, Lemma 2.1](https://arxiv.org/pdf/math/0612090#page=4) with the order reversed, the variable signs changed and the coefficients normalized. Its equal-weight case goes back to [Jucys](https://doi.org/10.1016/0034-4877(74)90019-6). Here is the short proof to specify all conventions.

On labels $0,\ldots,l-1$ let $`J_i=\sum_{j>i}(i\,j)`$ in the group algebra. Then

```math
 \sum_{g\in S_l} f(g)\,g
   =\prod_{i=0}^{l-2}\big(1+x_i J_i\big).
 \tag{4}
```

Extend a permutation of the larger labels by fixing the smallest available label $i$. Leaving $i$ fixed introduces a singleton with weight one. Left multiplication by $`(i\,j)`$ inserts $i$ immediately before $j$. The old cycle maximum stays the same and the added weight is $x_i$. Every nonsingleton occurrence of $i$ is obtained uniquely by taking $j=g(i)$ and removing $i$ first. Induction proves (4). The $J_i$ commute since conjugation by any permutation of the larger labels preserves $J_i$ and hence $J_i$ commutes with all later sums.

Use the regular representation $L_g e_\sigma=e_{g\sigma}$. The matrix of (4) has entry $f(\tau\sigma^{-1})$ at row $\tau$, column $\sigma$. It agrees with (3) since $f(g)=f(g^{-1})$ is real. Each $L_{J_i}$ is self-adjoint with norm at most $l-1-i$, being a sum of that many unitary transpositions.

**Sufficiency.** If all eigenvalues in the block are at least $k-1$, each factor in (4) is positive semidefinite since $x_i(l-1-i)\le1$. Commuting positive semidefinite matrices have positive semidefinite product. For the other case $\rho=mI$ with positive integer $m$, (3) is $`m^{\#\text{cycles}(g)-l}`$. This is the normalized Hilbert–Schmidt Gram matrix of the permutations of the tensor factors of $(\mathbb C^m)^{\otimes l}$. A basis word is fixed exactly when the letters are constant on each cycle. This proves positivity at every order for such a block. Taking tensor products and separate parts of the history matrix proves sufficiency.

With a common eigenvalue $\lambda\ge1$, the scalar kernel is the Cayley distance kernel at inverse temperature $\log\lambda$. Its exact positivity phases are already [Corfield, Sati and Schreiber, Theorem 1.3](https://arxiv.org/pdf/2105.02871#page=2). The remaining issue here is which *unequal* weights survive when every column assignment of an arbitrary image block is available.

**Necessity.** We prove necessity for every fixed image decomposition as above. No uniqueness of the representations is needed. The vector of permutation signs is an eigenvector of (4) with eigenvalue
$$
 s(x)=\prod_{i=0}^{l-2}(1-(l-1-i)x_i).
 \tag{5}
$$
This supplies a particular mixture whose count is $`l!\,s(x)`$.

Induct on $k$, starting with [Pair](Pair.md). By padding and the preceding order's criterion on this same image algebra, each block at order $k\ge3$ is already an integer scalar of size at most $k-3$ or has all eigenvalues at least $k-2$. Keep the first kind. For the second, suppose the least eigenvalue $a$ is below $k-1$. If some eigenvalue $b$ exceeds $k-2$, choose $l=k$, put the column of $a$ at finishing place zero and repeat the column of $b$ at every later place. These columns may even coincide if $`k-2<a=b<k-1`$. The first factor in (5) is negative and all others are positive. This contradicts the test. The only surviving possibility below the threshold is therefore $\rho=(k-2)I$. This proves (2).

## 4. What remains at the next order

A block that is already a positive integer scalar never fails. Suppose the account passes order two with $d>0$. Take any remaining block and write $a$ for its least eigenvalue. Its first failing order is exactly
$$
 k_{\rm fail}=\lfloor a\rfloor+2 .
$$
Take the earliest such failure among the blocks. At an integral minimum a larger eigenvalue is essential to this witness. At a fractional minimum a single repeated column suffices. For the opening examples, $(2,2.5)$ at order four gives sign eigenvalue $(1-3/2)(1-2/2.5)(1-1/2.5)=-0.06$. The pair $(1,2)$ at order three gives $-1/2$.

There are two useful sharp limits on the required order. Assume again $d\ge0$.

* **Known positive integer $d=N$.** One order $K=\lceil N/2\rceil+1$ suffices for the full law. A surviving nonscalar block costs strictly more than $2(K-1)$ in total eigenvalue weight. If there is a fractional scalar eigenvalue, integrality of the total requires at least two fractional eigenvalues, again costing strictly more than $2(K-1)$. Both are impossible. For sharpness let $j=K-1$ and on $M_2(\mathbb C)$ take $\rho=\mathrm{diag}(j-1+1/4,N-j+1-1/4)$. The smaller eigenvalue is $j-1+1/4$. This passes order $j$ but fails at $j+1$. For $j=1$ use ordinary positive definiteness at order one.
* **Only an upper bound $0\le d\le D$, $D>0$.** One order $K=\lceil D\rceil+1$ suffices. Any eigenvalue at least $K-1$ would exhaust the entire allowance, with equality possible only for a single integral weight. All blocks must therefore be integral scalars. To see sharpness take a single scalar weight $d=D$ for nonintegral $D$, or $d=D-1/2$ for integral $D$. It passes order $K-1$ and fails at $K$. More precisely, at a known nonintegral total $d$ the latest possible first failure is $\lfloor d\rfloor+2$. Indeed testing the identity alone with permutation signs gives $k!\prod_{i=0}^{k-1}(d-i)$, by (4) with every $x_i=1/d$ and the overall factor $d^k$ restored. At $d=0$ the order-one Gram test forces $W=0$.

For another proof using complementary projection shares, see [Cutoff](Cutoff.md). Once every block is an integer scalar, taking the specified number of copies of each representation realizes $W$ as a finite matrix trace. These are bounds on traveller number. The number of histories and lengths of the paths in each test remain unrestricted.

The [script](swap.py) checks direct highest-first cycle products for complex matrix units, mixed blocks, a singular weight, permutation parity and both orders of the commuting factors. It checks the factorization and sign witnesses through six travellers. These examples are synthetic. The classification is a mathematical deduction using the two-traveller reduction. The checks supply neither a Lean formalization of the extension nor empirical verification of the law.
