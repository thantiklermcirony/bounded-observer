# The last word needed to decide the exchange law

**Daniel John Murray · Bounded Observer R412 · 30 December 2026 · Local mathematical draft for review**

[Earlier stopping problem](https://github.com/thantiklermcirony/bounded-observer/tree/af5fed8372c4aaf2b41c575ebec9f2ce48a3fc33/papers/relay-2026-12-29/Inside-R348) · [R411](https://github.com/thantiklermcirony/bounded-observer/tree/af5fed8372c4aaf2b41c575ebec9f2ce48a3fc33/papers/relay-2026-12-30/Draft-R411) · [Software connection](https://github.com/thantiklermcirony/bounded-observer/tree/af5fed8372c4aaf2b41c575ebec9f2ce48a3fc33/branches/computing) · [Lower-bound code](length.py) · [Output](length.txt)

## What is being counted?

R411 limits the number of travellers, while leaving their journeys unlimited. Here we count the length of the longest word whose **complex return** the observer has to obtain. A single exchange entry can contain much longer words than any individual traveller follows. We charge for each concatenated word, including reversals. The result concerns depth, with no small bound on the number of queries or the precision required.

Take a finite alphabet closed under reversal, its free involutive monoid of words and a function $W$ on words. The identity has weight $W(1)=N$, a positive integer. Form the infinite table
$$
 H_{u,v}=W(uv).
$$
Its rank measures the number of independent future response functions, over complex scalars. Assume a **global** upper bound $r$ on that rank. This is an external promise about the system. It does not require that the exchange law already holds. Assume access to exact returns and exact arithmetic, for instance algebraic numbers with an effective representation.

**Result.** Knowing all returns through length $2r-1$ decides the full exchange law. For each $N\ge r\ge2$ this maximum length is necessary in the worst case, even for one self-reversing letter. The positive and negative examples already have ordinary one-traveller positivity. A device with no supplied rank bound can pass any fixed finite list and fail later.

In particular, a rank-four promise gives an exact decision from lengths zero to seven. For total weight four a pair exists which no reading of length six or less distinguishes. The length estimate and the traveller estimate answer different questions. Neither permits inferring the promise from the successful observations themselves.

## Recovering the table

Write $c_v(u)=W(uv)$. The linear span of these columns carries the left action $T_s c_v=c_{sv}$ of a letter, well-defined because $c_{sv}(u)=c_v(us)$. The empty column is the start state and evaluation at the empty row is the readout. If $q$ is the true rank, both the columns and, separately, the rows have spanning lists of length at most $q-1$. Indeed the spans start at dimension one. On the first step without growth the relevant space is already stable under adjoining any letter. This is the classical finite linear representation argument. See [Kiefer, Sections 2–4](https://arxiv.org/abs/2009.01217).

Compute the table with row and column lengths at most $r-1$. It has rank $q$. Choose basis rows $U$ and columns $V$, and put $B=H_{U,V}$. The matrices, empty column coordinates and readout are

```math
 T_s=B^{-1}(W(usv))_{u\in U,v\in V},\qquad
 c=B^{-1}(W(u))_{u\in U},\qquad
 a=(W(v))_{v\in V}.
```

No entry longer than $2r-1$ occurs. Therefore $W(w)=aT_w c$ on every word, including ones never observed. The linear uniqueness argument is familiar. The issue specific to this project is how to decide the exchange law itself and whether the last word can matter even with the total fixed.

## Two finite decisions

**Direct fit.** Seek a complex $N$ by $N$ matrix for each letter, with conjugate transpose for its reversal. On a self-reversing letter require a Hermitian matrix. Impose

```math
 \mathrm{Tr}(Q_w)=aT_wc\qquad (|w|<q+N^2).
```

Evaluate the longer right sides from the recovered matrices. No further observation is required. The trial matrix products give a linear representation on a space of dimension $N^2$, by left multiplication starting at identity. The difference of the two predictions has a representation of dimension at most $q+N^2$. If zero through length $q+N^2-1$ it stays zero by the same span argument. The published equivalence now makes this a necessary and sufficient test. The constraints are finite real polynomial equalities in the unknown matrix entries. Over real algebraic data one can decide feasibility by real quantifier elimination in principle. Practical cost is a different question.

For a presented monoid, impose its defining relations as well if there is a known finite presentation compatible with reversal. For a general monoid the Lean theorem quantifies over actual representations. A finite feasibility claim should not be inferred for an arbitrary infinite presentation.

**Via R411.** There is also an exchange-matrix test using the new written order result. To avoid assuming that the recovered matrices respect reversal, use

```math
 Z_w=T_w\oplus (T_{w^*})^\dagger .
```

Products concatenate and reversal is conjugate transpose followed by swapping the two diagonal blocks. This is an algebraic involution. No operator positivity of that involution is assumed. These pairs span a space of dimension at most $2q^2$. Starting from identity and closing under letter multiplication, choose a basis of actual words by length $2q^2-1$. Each letter and product is computed internally. $W$ is linear on this algebra by reading the first block.

At $K=\lceil N/2\rceil+1$, form one exchange matrix indexed by permutations and ordered $K$-tuples of those basis words. Every other history expands in this list because the kernel is conjugate multilinear in the row slots and multilinear in the column slots. Hence its positivity is equivalent to positivity at order $K$ on all histories. Apply R411. This route can be extremely large. The direct fit gives an independent decision without assuming the R411 paper proof.

## Why the last word can change the verdict

For $N\ge r\ge2$, take positive integers $m_i$ summing to $N$, indexed by $i=0,\ldots,r-1$. Use one self-reversing letter $x$. Set
$$
 D=\mathrm{diag}(0,1,\ldots,r-1),\qquad
 e_i=\sqrt{m_i},\qquad
 v_i=(-1)^i {r-1\choose i}/\sqrt{m_i},\qquad
 A_t=D+t vv^\top,\qquad
 W_t(x^j)=e^\top A_t^j e .
$$
The rank of these real symmetric models is at most $r$ and all satisfy ordinary one-traveller positivity. At $t=0$ the account is the trace of the diagonal matrix repeating each entry $i$ exactly $m_i$ times and of its powers. It satisfies the full law.

Finite differences give $v^\top D^j e=0$ for $`0\le j<r-1`$, with value $(-1)^{r-1}(r-1)!$ at $j=r-1$. Hence
$$
 A_t^j e=D^j e \quad(0\le j\le r-1).
$$
These $r$ vectors are a nonsingular diagonal scaling of a Vandermonde basis. Their Gram matrix contains every moment through $2r-2$, so the accounts agree on this entire prefix and have rank exactly $r$. Insert one more matrix between the last two vectors and obtain
$$
 W_t(x^{2r-1})-W_0(x^{2r-1})=t((r-1)!)^2 .
$$

**Why the law fails.** A self-reversing letter must correspond to a Hermitian matrix. The sequence of all powers determines its distinct eigenvalues and their multiplicities by the Vandermonde identity on the union of the finite spectra. The vector $e$ is cyclic for $A_t$, so every eigenvalue carries a positive weight. Take $`t> (e^\top D e)/\|v\|^2`$. The matrix $A_t$ is positive semidefinite and its largest eigenvalue is at least $`t\|v\|^2`$, exceeding the unchanged first moment. No trace of a matrix having all and only these nonnegative eigenvalues with positive integer multiplicities can equal that first moment.

For $N=r$ each $m_i=1$ and any nonzero real $t$ works. Each of the $r$ eigenvalues must occur once. Their sum is $`\mathrm{Tr}(D)+t\|v\|^2`$, whereas $W_t(x)=\mathrm{Tr}(D)$. The perturbation may be arbitrarily small. No fixed nonzero experimental tolerance gives the same decision over this class. Scaling both candidate letters by the same sufficiently small positive number also gives examples with operator norms at most one.

**Smallest example.** With $N=r=2$ and $t=1$, $A_0$ has diagonal $0,1$ and $A_1$ has rows $(1,-1),(-1,2)$. The two sequences begin $(2,1,1,1)$ and $(2,1,1,2)$. The first three answers agree. The fourth answer decides whether any ordinary trace model is possible at this rank and total for these candidates.

The [exact calculation](length.py) independently reconstructs the recurrence from the returned numbers and checks the trace mismatch for 45 pairs. The range is $2\le r=N\le16$, with three signed or small rational changes at each rank. No floating-point eigenvalue threshold is used.

## A second route without a memory promise

There is an alternative to the assumption that rank is bounded by $r$. Assume the **one-traveller** pairing $`W(u^*v)`$ is globally positive semidefinite on every finite word list. This does not assume two-traveller positivity, trace symmetry or a finite-dimensional state space. The distinction is visible already for mixtures of positive noninteger weights.

Take the complex word span, with this pairing. Quotient out vectors of zero norm. Cauchy–Schwarz says that a null vector pairs to zero with every word, so its left translates are null as well, by moving the letter to the other side with a star. Thus the resulting inner product space admits stationary linear transitions, even when it is infinite-dimensional and the transitions are unbounded. No completion is necessary. Add an idle symbol that acts as the identity. The Lean definition of path explicitly places each new letter on the left. This makes the time list read in reverse product order and uses only the left ideal property of null vectors. Right multiplication would need its own justification.

**Finite comparison principle.** In this case the full law is equivalent to matching the finite table of a size-$`N`$ trace model on all word pairs through depth $N^2$ in each slot. Length $2N^2$ of scalar returns suffices if reversals are available as letters. There is no rank bound at all on the competing one-traveller model.

To see why, let $V_j$ be the span of a candidate's matrix words of length at most $j$. It starts at dimension one and has dimension at most $N^2$. Let $d$ be the first index with $V_{d+1}=V_d$. Thus $d+1\le N^2$. The joint Gram comparison of all words through $d+1$ transports every linear relation, including its zero norm, to the rival. In particular every one-letter extension of a basis of $V_d$ reduces to that basis with the same coefficients in both spaces. Induct on the word length. All future comparisons agree. Pair with the identity to obtain all scalar returns. Conversely a lawful account has such a candidate by the original Lean equivalence.

This direction reverses the use of [R348](https://github.com/thantiklermcirony/bounded-observer/blob/af5fed8372c4aaf2b41c575ebec9f2ce48a3fc33/papers/relay-2026-12-29/Inside-R348/Return.lean). Previously both accounts were required to obey the law. Here one positive competitor can have arbitrarily many directions and lack the law. The matching finite table forces it to obey the law on the monoid **generated by the available labels**. Unavailable generators need not be determined. The [new Lean proof](Extension.lean) imports these older results and uses their exact definitions. It assumes the competitor's inner-product realization, a generating interface, an idle action and a known nonzero count. The quotient construction from a globally positive kernel is the written step above.

**Sharp one-letter limit.** With a single self-reversing letter, the candidate matrix powers span at most $N$ dimensions by Cayley–Hamilton. Length $2N$ of scalar returns therefore suffices. One cannot replace it by $2N-1$. In the earlier construction take $r=N$, all masses one, and consider the enlarged symmetric matrix

```math
 B=\begin{pmatrix}D&cv\\cv^\top&0\end{pmatrix},\qquad
 b=(e,0),\qquad c\ne0.
```

The returns $b^\top B^j b$ give ordinary positive single-journey comparisons. Through power $N-1$ the column $B^j b$ is $(D^j e,0)$. At power $N$ the old part is still $D^N e$ but the extra component becomes $c(-1)^{N-1}(N-1)!$. Pairing these vectors shows equality with the trace sequence through $2N-1$. At $2N$ the difference is $c^2((N-1)!)^2$. The Gram rank is now $N+1$, impossible for powers of an $N$-dimensional trace realization. This works also at $N=1$. The [second calculation](extra.py) checks [90 instances](extra.txt).

For $N=2$ the trace sequence begins $2,1,1,1,1$. A positive three-dimensional rival begins $2,1,1,1,2$. If a two-dimensional rank bound is trusted, the third power already determines the continuation. Without that bound but with one-traveller positivity, the fourth is necessary and sufficient. This is an exact example where one independently trusted restriction buys one fewer observation depth.

## What a finite record cannot certify

Remove both promises. Against the constant trace sequence $W(x^j)=N$ pick any integer $m$ beyond the longest test and replace only $W(x^{2m})$ by $-N$. Now the one-traveller diagonal at the word $x^m$ is negative. Every earlier answer survives. This rival even has finite, though unrestricted, linear rank. Boundedness without a value or a structural constraint is insufficient.

The two positive conclusions require exact data and one of the two global promises. They do not establish either promise from a finite list. The lower-bound families can approach a lawful account arbitrarily closely on every fixed finite set. This makes a finite **error guarantee**, with an explicit separation threshold, a different problem. In particular there is no inference here from a short list of laboratory probabilities to an exact law of nature.

## Formal scope

* [Finite.lean](Finite.lean) · [Compiler report](Finite-log.txt). The span, plateau, linear comparison and equivalence with a short trace fit for a given linear realization of dimension at most $r$ are formalized. The fit uses lengths below $r+N^2$. The sharper acquisition budget uses the written reconstruction above.
* [Extension.lean](Extension.lean) · [Compiler report](Extension-log.txt). The second route from a stationary inner-product realization is proved without a dimension bound on that realization. The proof concludes the actual published Law. For abstract monoids it assumes label coverage. Finiteness of the resulting table requires finitely many labels.
* The tight one-letter constructions, the finite algebra search and the passage from mere positivity to a realization are on paper. These are mathematical examples with no hardware data. No novelty claim is made for general linear realization theory or for the elementary moment identities.
