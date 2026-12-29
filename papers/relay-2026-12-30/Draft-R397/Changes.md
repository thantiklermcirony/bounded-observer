# What can change together?

**Daniel John Murray · R397 · From repeated records to energy**

[Network theorem](Network.md) · [Quadratic generator](Quadratic.md) · [Tests](network.py) · [Output](network.txt)

On one irreducible block of the network of binary questions, read all compatible signs, wait a time $t$, and read them all again. Let $D$ be the random subset whose answers changed. The whole law is determined by a symmetric matrix. It is independent of the starting state and even of which answers were obtained on the first read.

## 1. The probability formula

Let $A$ be the signed matrix in [Network](Network.md). Write $`b=\sin^2(\sqrt2\,t)`$ and put
$$
 G=(1-b)I+b A,\qquad K=(I-G)/2=b(I-A)/2.
$$
For every set $S$ of labels, with a subscript denoting the principal submatrix,
$$
 \boxed{\mathbb E(-1)^{|D\cap S|}=\det G_S,\qquad
        \Pr(S\subseteq D)=\det K_S.} \tag{1}
$$
The formulas hold conditional on every possible first answer word. They also hold when reading just the questions in $S$ at both times. Inclusion probabilities determine the law by inclusion and exclusion. The kernel obeys $0\le K\le I$. This is a determinantal point process in the usual finite sense, as in [Lyons](https://arxiv.org/abs/math/0204325). Here the determinant follows from the observed pair conditions without assuming a many-particle thermal or Gaussian input.

For one sign the change probability is $b/2$. For two signs the probability both change is $b^2(1-p_{ij})/4$. Equation (1) predicts what happens at every larger size, including effects that pairs cannot determine without the signs around cycles.

## 2. Proof

Take the ordered product $Q_S=\prod_{i\in S} Q_i$. Its factors commute. In the auxiliary calculation of Network the whole product $Q_S(t)Q_S\otimes I$ equals $a_S(t)a_S^\dagger$, where $a_S$ is the ordered product of the lifted signs. The auxiliary letters cancel because the second product is reversed.

Dephase this whole product by the initial signs in $S$. On a physical operator tensored with identity, conjugating by the lifted $a_i$ implements exactly the physical conjugation by $Q_i$. Now restrict to one auxiliary joint eigenspace. Use [the Gram representation](Quadratic.md), with an orthonormal frame beginning with the $|S|$ initial vectors labelled by $S$. The ordered product of the evolved signs is the product of $|S|$ mutually orthogonal Clifford vectors.

Expand that product as its completely antisymmetrized product, which agrees with it by anticommutation. Repeated basis indices cancel, leaving ordered words of exactly $|S|$ distinct letters, each with coefficient the corresponding determinant of coordinates. After right multiplication by $a_S^\dagger$, a word missing any of the initial letters in $S$ is odd under conjugation by that letter. The dephasing kills it. A surviving word must contain the entire initial set. Its product with $a_S^\dagger$ is identity, and its coefficient is exactly the determinant of the overlap matrix $G_S$. This computation only uses algebraic identities, so it also holds in a representation with dependent Clifford words.

All auxiliary sectors give the same determinant by vertex sign invariance. The dephased physical product is thus $\det G_S$ times identity. Compressing to any initial joint answer projection gives the same result. Multiplication by the known initial parity then gives the conditional mean of the final parity. This proves the first identity without an assumption on the conditional state. For the second, expand the product of the change indicators to obtain
$$
 \Pr(S\subseteq D)=2^{-|S|}\sum_{T\subseteq S}(-1)^{|T|}\det G_T
                 =2^{-|S|}\det(I-G_S).
$$

If complete joint reads continue at predetermined intervals, every next change vector has this conditional law independently of the entire record so far. The chain rule gives independence over time within the block. Mixtures of blocks can retain memory of the block across all trials.

## 3. Three questions that pairs cannot distinguish

Use three labels and $p_{12}=p_{23}=p_{31}=1/4$. Thus every off-diagonal entry of $A$ has magnitude $1/2$. Both signs of the product around the triangle are allowed. Every individual sign and every pair give the same change probabilities for the two realizations, for every delay. At the half-period $\tau$ the predictions are as follows.

| Quantity | Positive product | Negative product |
|---|---:|---:|
| One specified answer changes | $1/2$ | $1/2$ |
| Two specified answers change | $3/16$ | $3/16$ |
| All three change | $0$ | $1/16$ |
| None changes | $1/16$ | $0$ |
| Possible number of changes | 0 to 2 | 1 to 3 |
| Irreducible dimension | 16 | 32 |
| Multiplicities from lowest to highest energy | 4, 8, 4 | 4, 12, 12, 4 |

For example $`\Pr(D=\{1,2,3\})=(1-\sum_{i<j}p_{ij}-2 A_{12}A_{23}A_{31})/8`$. The cycle sign is a physical distinction. Local changes of sign convention for the auxiliary directions leave it unchanged.

**A predeclared comparison.** Use 96 successive full intervals on one persistent block. An all-change event identifies the negative triangle and a no-change event identifies the positive triangle. If neither happens, use a fair random guess. If both happen, flag violation of the ideal two-block model. Under either pure alternative the error is $(15/16)^{96}/2$, about 0.00102. An implementation whose entire record is within total variation $\delta$ of the stated ideal law increases this risk by at most $\delta$ counting any violation flag as an error. This guarantee presupposes verified timing and readout. An equal mixture with block fixed for the whole run gives all-change twice in succession with probability $1/512$, compared with $1/1024$ if redrawn independently. The [numerical checks](network.txt) include this difference.

## 4. The energy connection

For one connected component of $m$ labels put $N=|D|$ on that component. The inclusion formula gives
$$
 \mathbb E z^N=\det(I+(z-1)K)=\prod_{j=1}^m(1-\lambda_j+z\lambda_j)
$$
where $\lambda_j$ are the eigenvalues of $K$. At $t=\tau$, the smallest possible count $k_{\min}$ is the multiplicity of eigenvalue one of $K$, and the largest $k_{\max}$ is the rank of $K$. Every intermediate count has positive probability. Therefore
$$
 k_{\min}=m-\mathrm{rank}(I+A),\qquad
 k_{\max}=\mathrm{rank}(I-A).
$$
Substitution in [the dimension and energy formulas](Quadratic.md) yields
$$
 \boxed{d_c=2^{m+k_{\max}-1-\lfloor k_{\min}/2\rfloor},\qquad
 \frac{Z_{\rm centered}(\beta)}{d_c}
   =\cosh(\beta\omega/2)^{k_{\max}}.}
$$
Use the dimension formula separately on each connected component. For the whole irreducible block the maximum counts add and the normalized centered partition functions multiply.

This statement involves the exact support of the change distribution, not simply the largest count seen during a short run. An eigenvalue near zero can require many trials to detect. Hidden multiplicities and sector-dependent energy shifts remain unconstrained. The conclusion concerns one irreducible block in the model and the partition function associated with its generator.

## 5. How much of the graph do joint readings identify?

At the half-period (1) supplies every principal minor of $A$ by a parity average. The two-by-two minors give the edge magnitudes. On each chordless cycle of length at least three the determinant expansion contains just two directed full cycles with combined coefficient $2(-1)^{l-1}$ multiplying the cycle product, besides terms made of disjoint transpositions. The latter are already known from the magnitudes. Thus every chordless cycle product is fixed. A chord splits a larger cycle into two, so the product of the two smaller cycle products includes the chord twice. Dividing by that nonzero square gives the larger product. All signs are therefore fixed up to the vertex convention in Network.

If only full change records are used, distinct orientations of an odd Clifford representation can remain indistinguishable. A dynamical law identified from a restricted set of records need not resolve every mathematically possible test.
