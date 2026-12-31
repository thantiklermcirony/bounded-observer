# Can the observer make a common reference?

**Daniel John Murray · Bounded Observer R550 · 1 January 2027 · Research draft**

[Guide](README.md) · [Formal proof](Archive.lean) · [Gate order experiment](Order.md) · [Error and cost](Range.md)

The previous result lets a laboratory enlarge its collection of operations. If one fixed account fits its records, it may consistently introduce a perfect quarter-turn. Now forbid adding the turn. Give the observer only its existing moves.

There are three different questions. Could a reference coexist with the records? Can the existing moves produce one to arbitrary accuracy? Will one finite sequence ever be exact? A yes to the first can coexist with a no to the second. A yes to the second can coexist with a no to the third.

This paper starts with real comparisons. The first theorem uses no matrix, metric, dimension or clock. A second, conditional argument explains how to calculate its tests for unitary controls. A [separate construction](Order.md) handles the case where even the phase of a single gate is unavailable.

## 1. A comparison law before geometry

Write $F(x,y)$ for a symmetric real comparison of records. Suppose $F(x,x)=1$. In the intended application the scores lie in $[-1,1]$. We want pairs with score arbitrarily close to $-1$. The formal definition asks for a score below $-s$ for every $`0<s<1`$.

**Finite resolution.** For each $`0<a<1`$ there is a partition into finitely many classes such that two records in the same class score at least $a$. Classes may depend on the resolution. We assume no way of naming a class by a location.

One sufficient operational condition is compression of the first record to a finite message from which its comparison against *any* second record can be estimated to any specified uniform tolerance. If two messages are the same, compare both records to the second one. Its comparison with itself is one. The two estimates together cost at most twice the tolerance. This is a uniform predictive requirement. A finite readout on one test does not establish it.

Take an ordinary list of $N>0$ records, with repetitions. Include all ordered comparisons and the diagonal. Put

$$
 E_k=\frac1{N^2}\sum_{i,j} F(x_i,x_j)^k .
$$

**Theorem.** Under finite resolution, scores approach $-1$ precisely when, for each positive odd integer $k$ and each $\epsilon>0$, some finite list has $E_k<\epsilon$.

The formal result uses just this upper inequality. When the comparison is an inner product every $E_k$ is nonnegative. In that case the criterion says every odd lower limit is zero.

**Proof.** A pair scoring $t$ has $E_k=(1+t^k)/2$, proving one direction. Conversely suppose every pair scores at least $-s$, with $`0<s<1`$. Choose $`s<a<1`$ and let $m$ be the number of classes at that resolution. At least $N^2/m$ ordered pairs lie within one class by summing the squared class counts. Thus

$$
 E_k\ \ge\ (a^k+s^k)/m-s^k .
 \tag{1}
$$

A sufficiently large odd $k$ has $m(s/a)^k<1$. The right side is then strictly positive for **all** lists. This also gives a usable finite test when a class bound is known. If the observed mean is below (1), some pair in that very list scores below $-s$.

In particular, if the true scores have absolute value at most one and each measured score has simultaneous error at most $\delta$ after clipping, the empirical mean of powers needs a margin greater than $k\delta$. This follows by factoring the difference of powers.

**A necessary caution.** Give every distinct record a fresh name forever. Score matching names one and everything else zero. On a list of $N$ distinct names all the means are $1/N$, yet no two have negative score. A binary output alone says nothing about how many distinctions the system can maintain.

The [Lean file](Archive.lean) proves the finite bound, the criterion, the implication from finite messages and the counterexample under the names count_bound, criterion, message_criterion, fresh_small and fresh_cannot. The argument never assumed the matrix realization below.

## 2. Which comparison would mean a quarter-turn?

Use the R548 mixture setting with a fixed collection of unitary operations. Equivalently take the following as additional explicit inputs. A word $u$ acts in each component $t$ by a unitary matrix $U_t(u)$ of size $d$. The component weights $p_t>0$ sum to one and are fixed across experiments. A single component is shared throughout a launch. Put $\tau=\mathrm{Tr}/d$ and assume the real single traces agree across all components on every word including mixed products. The normalized real bag score is

```math
 r(A)=\sum_t p_t\mathrm{Re}\,\prod_{g\in A}\tau(U_t(g)).
```

For phase-preserving controls with inverses take $w=u^{-1}v$ and

```math
 F(u,v)=r(\{w,w\})=C(w).
```

This is a pair of separate loops. The joined word $w^2$ is a different experiment. A value $-1$ forces $U_t(w)=\pm iI$ in every active component. The reason is that the normalized trace lies in the unit disk and the real part of its square reaches minus one only at those two points. The unit-modulus trace then forces the eigenvalues to agree. The sign convention can reverse in each component.

The comparison is the real inner product of the unit vectors

$$
 x_u=\bigoplus_t \frac{\sqrt{p_t}}{d}\big(U_t(u)\otimes U_t(u)\big)
$$

with the real part of the Hilbert–Schmidt product. This follows by multiplying inside the trace of the tensor product. Finite resolution follows by a finite covering of this unit sphere. This geometry describes the records given the matrix hypotheses. It supplies no physical distances between observers.

The group closure of the tuples of unitaries is compact. If a sequence drives the score to $-1$, pass to a convergent subsequence and conjugate components individually so the limiting matrices all equal $iI$. For every word $g$ the shared real trace of $w g$ then tends to the negative imaginary trace of $g$. Those imaginary traces must coincide. Hence all components give one real table. The conclusion concerns the labels on which joined comparisons are available. Stability is necessary. It is insufficient, as the example below shows.

## 3. How much must the observer actually measure?

Under the matrix hypotheses, all pair scores can be recovered from a finite calibration. Use the real single-word kernel $`G(u,v)=r(\{u^{-1}v\})`$. Its rank $R$ is at most $2d^2$, since in any one component it is the real Gram matrix of the unitaries under $`\mathrm{Re}\,\tau(U^*V)`$. A real linear dependence is shared by all components.

Start with the idle word in a basis. Append each generator and inverse to each newly accepted basis word. Retain a child if it increases the rank. A full pass gives an invariant span, hence every word is covered. Basis words have length at most $R-1$ and the last edges have length at most $R$. With $l$ signed letters there are $lR$ candidate edges. Reading each child against the final basis uses at most $lR^2$ such single-word settings, plus any separate basis entries. The joined words have length at most $2R-1$.

The Gram systems supply a real transition matrix for every letter. Let $\alpha(w)$ denote the coordinates of a word in the accepted basis. Now read the $R(R+1)/2$ unordered pairs $`B_{ij}=r(\{u_i,u_j\})`$. Then

$$
 C(w)=\alpha(w)^{\mathsf T}B\alpha(w).
$$

This uses real linearity of both traces and the shared linear relations. It makes no choice of imaginary orientation. Exact rank decisions can be unstable under noise. At finite precision additional lower bounds on the resolved directions are needed.

## 4. Why an obstruction has a finite witness

For odd $k$ let $m_k$ be the infimum of $E_k$. Form the real tensor vectors $v_g=x_g^{\otimes k}$. Their Gram entries are exactly $F(g,h)^k$. Their real dimension is at most

$$
 D_k=\binom{R+2k-1}{2k},
$$

because every entry is a homogeneous polynomial of degree $2k$ in the $R$ real coordinates. The average of a list of vectors has squared norm $E_k$.

The least possible squared norm in the closed convex hull is $m_k$. Rational weights are dense, and repetitions realize them. The nearest vector to zero is unique and fixed by translation, which acts orthogonally and preserves this hull. Every orbit point has the same projection onto the fixed space. Thus the nearest vector is that common projection. It is also the nearest point of the affine hull. These are finite-dimensional statements.

This gives a finite calculation for fixed $k$. Grow an affine basis starting at the identity by appending letters. Test independence of differences from $v_1$ using the Gram entries. Once closed, it spans the orbit. At most $D_k+1$ points can be accepted. For the accepted points other than identity, set

$$
 K_{ij}=F(g_i,g_j)^k-C(g_i)^k-C(g_j)^k+1,\qquad b_i=C(g_i)^k-1 .
$$

Then $m_k=1-b^\mathsf T K^{-1}b$, with value one for the empty difference basis. If $m_k>0$, the two-record list gives $C(g)^k\ge2m_k-1$ everywhere. By section 1 a positive witness occurs at some odd order whenever approximation fails.

Conversely, if $m_k=0$, the compact orbit closure has a convex combination of at most $D_k+1$ points with mean zero. This follows by eliminating affine dependencies. Pick a heaviest point of mass $p$. Take its inner product with the zero mean. Its own term contributes $p$. Some other point must have original score with it at most $-(p/(1-p))^{1/k}\le-D_k^{-1/k}$. Thus the infimum defect is at most $1-D_k^{-1/k}$. These are closure points. Finite words attain any strictly looser bound. The estimate tends to zero with increasing odd $k$ for fixed $R$.

## 5. Two identical ranks and two different answers

Take the swap $B$ of two levels and $A=\mathrm{diag}(e^{2\pi i/n},1)$. These controls do not commute. Here the word phases are available. In both examples the real single kernel has rank eight and the first odd lower limit is zero.

| Period $n$ | Reachable matrices | Best $C$ | Shortest minimizing word | $m_3$ |
|---|---:|---:|---|---:|
| 3 | 18 | $-1/2$ | $ABAB$ | $11/256$ |
| 4 | 32 | $-1$ | $ABAB$ | 0 |

The [exact reconstruction](orbit.py) learns the transitions from real scores only. It checks the learned scores against the original device on every pair of reachable states. It computes the odd minima both by affine distance and finite group averaging. [Transcript](orbit.txt).

The [optimization supplement](Range.md) gives two-sided bounds converging to the best possible score, including an inverse-square rate from coordinate moments and a word extraction procedure. [Commuting controls](Clock.md) admit a more explicit lattice analysis. If coherent selection with real coefficients is supplied, the [real algebra criterion](Span.md) gives a different answer. In the period-three case the real algebra contains $iI$ even though no word attains it. Indeed real combinations of $A$ and its inverse isolate a nonzero imaginary entry on one coordinate, and conjugating by $B$ moves it to the other one.

**Which resource is in the comparison?** Multiplying a word by an arbitrary scalar phase may change $C$. A black box acting on a target by conjugation alone cannot reveal that phase. The examples here therefore presume phase-preserving access. [The matched-order experiment](Order.md) removes this particular resource and gives its own reachability theorem using a different set of comparisons.

The finite-support and invariant-space arguments have standard relatives in [Bayer and Teichmann on positive cubature](https://arxiv.org/abs/math/0502473) and [Schrijver on tensor invariants](https://arxiv.org/abs/math/0604240). Further context appears in the supplementary notes. No priority claim is made.

*AI-assisted written mathematics for independent review. The scope of the Lean result is section 1. No physical trials are reported.*
