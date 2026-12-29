# How much can a table of separate observations hide?

**R374 · Written proof for independent review · Daniel John Murray**

This argument supplies the algebra behind [the paper](Rates.pdf). The input is one real symmetric polynomial matrix. Its values need only be inferred at finitely many settings. The result uses positivity on the **whole real line**, which follows from a fixed polynomial list of vectors in the physical model. A polynomial fitted to data must pass that test separately.

## The theorem

Let $M(x)$ be a real symmetric polynomial matrix, positive semidefinite on the real line. Let $b_j\ge0$ be integers with $\deg M_{jj}\le 2b_j$. A realization consists of vector polynomials $L_j(x)=\sum_{a=0}^{b_j}v_{ja}x^a$ with the specified Gram matrix $M=L^TL$. Its dimension $D$ is the real span dimension of **all coefficient vectors** $v_{ja}$. Equivalently it is the rank of their constant joint Gram matrix $K$. Two realizations giving the same $K$ are equivalent by an isometry of the spans. We allow any finite target dimension.

Let $r$ denote the rank over $\mathbb R(x)$. For $r>0$ let $\delta$ be the monic greatest common divisor of the nonzero principal $r$-minors. Let $q$ count conjugate pairs of nonreal roots of $\delta$, with multiplicity. For zero data take $\delta=1$ and $r=q=0$.

**Claim.** Over all compatible $K$,

```math
D_{\min}=r+{\bf 1}_{\delta\ \mathrm{not\ a\ square}},\qquad
D_{\max}=r+q,\qquad
\dim\mathrm{aff}\{K\}=\binom q2 .
```

Both endpoints occur. In particular the entire coefficient Gram is unique exactly when $q\le1$. When $q\ge2$ even the dimension is ambiguous. The endpoints need not fill in. For the two moving columns on the cover, $M=((1-x)^2+x^2)I_2$. In the basis $1-x,x$ the two diagonal blocks of $K$ are $I_2$ and its off-diagonal block is skew with entry $z$. The eigenvalues are $1\pm z$, each twice. The ranks are precisely two and four.

This is a statement about exact polynomial data. Near a multiple root the answer can change sharply. A rank measured to a numerical tolerance has a different meaning.

## 1. Reduction to nondegenerate size

We use [Hanselka and Sinn, Corollaries 2.7 and 2.8](https://arxiv.org/pdf/1707.08261#page=8). A positive semidefinite univariate matrix of size $r$ with nonzero determinant has a real polynomial square factor exactly when the determinant is a square. A real polynomial factor with $r+1$ rows always exists. In every factor the degree of column $j$ is at most $b_j$ by looking at its diagonal sum of squares. The proof below adds the upper endpoint and dimension calculation and deals with degree constraints explicitly.

All module operations are over the real univariate polynomial ring. The saturated row module

```math
\mathcal B=\mathrm{row}_{\mathbb R(x)}(M)\cap\mathbb R[x]^{1\times m}
```

is a direct summand. Indeed the quotient is finitely generated and torsion free over a principal ideal domain, hence free. Take a basis as the rows of $B$ and a polynomial right inverse $R$, so $BR=I_r$. Every factor $L$ has the same rational row space as $M$. A sum of squares of real rational functions can vanish identically only if each vanishes, so the rational kernels agree. Thus

$$
L=CB,\qquad C=LR,\qquad S=R^T M R=C^TC,\qquad M=B^T S B.
$$

Conversely every factor of $S$ gives one of $M$ and the two conversions are inverse. They act by fixed linear maps on polynomial rows, hence preserve the real dimension of the span of rows viewed as coefficient lists. This dimension equals $D$ by ordinary row rank equals column rank. They also induce inverse linear maps on coefficient Grams restricted to the feasible sets, by taking the corresponding congruences. The same reasoning applies to the reversible row operations below, including exact division on a subspace.

A principal maximal minor indexed by $J$ is $\det(S)\det(B_J)^2$. The minors of $B$ have gcd one by Cauchy–Binet applied to $BR$. Thus $\delta$ is $\det S$ up to a positive multiplier. The quoted factorization theorems now give $D_{\min}$, since redundant real rows can always be removed by a constant orthogonal rotation. A full-size nonzero principal minor also suffices for testing the square class. Its extra factor is a square.

## 2. Accounting for infinity and moving null vectors

We may assume that the matrix of leading coefficients of $M_{ij}$ in degrees $b_i+b_j$ has rank $r$. To see this, pick a real $a$ at which $M(a)$ has rank $r$ and transform each column of a realization to $x^{b_j}L_j(a+1/x)$. This is an invertible real linear change of coefficient coordinates. The data transform by substitution and the corresponding two diagonal powers. At nonreal points those powers are units and the real fractional linear substitution preserves conjugate pairs and multiplicities in the gcd. Square status is unchanged because every real zero of the gcd has even order, by positivity of the nonzero principal minors. This change may be used before step 1.

For a row $b$ of $B$ set $d(b)=\max_j(\deg b_j-b_j^{\rm cap})$, where $b_j^{\rm cap}$ means the column budget named $b_j$ above. Take the zero polynomial to have degree minus infinity. Its weighted leading row has entries from degrees $b_j^{\rm cap}+d(b)$, with negative degrees read as zero. Choose a basis whose weighted leading rows are independent. If dependent, replace a participating row of highest weighted degree by itself plus suitable multiples of the others, aligned with powers of $x$ to cancel its leading row. This is a unimodular operation. The sum of the weighted degrees decreases, with each bounded below by $-\max b_j^{\rm cap}$.

Independence gives
$$
d\left(\sum_i c_i B_i\right)=\max_i(\deg c_i+d(B_i)).
$$
Put $e_i=-d(B_i)$. Then all $e_i\ge0$, since otherwise one column of $C$ must vanish in every bounded factor, contradicting full rational rank. The degree bounds for $C$ are precisely $e_i$. Write $`C_*`$ for the columns at these degrees and $`B_*`$ for the weighted leading rows. The leading matrix of $L$ is $`C_*B_*`$. Its Gram has rank $r$ by the choice at infinity. Therefore $`C_*`$ has full column rank and

$$
\deg\det S=2\sum_i e_i.
$$

The last equality follows from the nonzero leading coefficient $`\det(C_*^TC_*)`$. No generic simplicity or constancy of the null space has been assumed.

## 3. Remove real zeros without changing the answer

If $\det S(a)=0$ at a real $a$, choose a real nonzero vector $w$ in $\ker S(a)$. Then $C(a)w=0$ for **every** factor. Choose $j$ with $w_j\ne0$ and maximal $e_j$ among its support. Necessarily $e_j>0$ since the constant columns are independent. Replace column $j$ of $C$ by $Cw/(x-a)$ and reduce its degree budget by one. No other column changes.

The new Gram matrix is the corresponding rational congruence of $S$ and is polynomial because a factor exists. The determinant is multiplied by $w_j^2/(x-a)^2$. Its degree still equals twice the sum of budgets, so the leading columns remain independent. Conversely, for every factor of the new data, multiply the changed column by $x-a$ and solve back for the old column $j$. Maximality of the chosen budget ensures the reverse degree bound. The maps are linear and inverse on allowed rows, and preserve $D$ and affine dimension as in step 1.

Repeat. The process terminates with a matrix $T$ positive definite for every finite real $x$ and at infinity after the column scalings. Denote the remaining budgets by $c_i$. Exactly two real roots counted with multiplicity disappeared at each step. Thus $\sum c_i=q$.

## 4. Count every direction left

There are $N=\sum(c_i+1)=r+q$ scalar column-monomial positions. Let $E(x)$ be the $N$-by-$`r`$ matrix putting $1,x,\ldots,x^{c_i}$ into the disjoint block of column $i$. The possible coefficient Grams are exactly
$$
K\succeq0,\qquad E(x)^T K E(x)=T(x).
$$
A positive definite $K$ exists. Rescale column $i$ by $(1+x^2)^{-c_i/2}$ on both sides of $T$. The resulting matrix has positive definite limits at both infinities, related by signs, and a uniform positive lower bound by continuity. Under the same scaling $E^TE$ is bounded. Hence for some $\epsilon>0$, $T-\epsilon E^TE$ is positive semidefinite everywhere. Apply the quoted polynomial factorization theorem to the difference. Its columns obey the same budgets. Add $\epsilon I_N$ to the resulting coefficient Gram. This proves $D_{\max}=N$ and puts a feasible point in the interior of the positive cone.

The map $K\mapsto E^TKE$ onto symmetric matrices with entry budgets $c_i+c_j$ is surjective as a linear map on symmetric matrices. Each requested power can be made by a single pair of monomials in the appropriate blocks, with a factor of one half if needed on a symmetric diagonal block. Distinct entries and powers have disjoint sets of contributing coefficients. Thus the affine dimension is
$$
\frac{N(N+1)}2-\sum_{i\le j}(c_i+c_j+1)
=\frac{q(q-1)}2 .
$$
This proves the claim, including repeated real factors, singular matrices and arbitrary column budgets.

## 5. When can a memory of a different setting settle it?

A scalar product between columns at two settings is linear in $K$. If the accessible evaluations span the column-monomial positions, their pairwise products separate all symmetric $K$. Once the single-setting data are known, exactly $\binom q2$ additional independent scalar linear readings suffice. Choose rows of the evaluation map that stay independent on the kernel of the known constraints. Every fixed list with fewer readings leaves a nonzero null direction at an interior feasible point. The same lower bound holds for an adaptive deterministic rule using only exact scalar linear readings by following the transcript of that point. This is a worst-case cost for recovering the entire Gram, not a bound on the number of trials, nonlinear instruments or the cost of deciding only the rank.

[Exact arithmetic implementation](exact.py) · [Checks](exact.txt). The code uses principal minors, rational Euclidean division and Sturm sign changes with repeated gcd peeling. It tests small inputs and basis changes. It does not check the proof.
