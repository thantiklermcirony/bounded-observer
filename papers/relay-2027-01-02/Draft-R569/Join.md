# A second traversal detects adjacency. Can a positive loop weight favor it?

**Bounded Observer R569 · Finite permutation model and conditional obstruction**  
[The swap detector](../Draft-R567/Web.md) · [Exact checks](join.py) · [Transcript](join.txt)

In the single-edit model, a second traversal recognizes whether a change of wiring is local in the unchanged graph. Giving the detector a large bonus looks like a way to keep local changes and suppress distant ones. This note tests that proposal against positive weights on closed loops. Under the trace assumptions below, **keeping the total distant single-edit weight bounded drives even the total adjacent single-edit weight to zero**. For five doors the particular proposed bonus already fails a two-by-two positivity test.

## 1. The unit of length

Use the finite abelian translation web and the distinct directed differences in [Web §1](../Draft-R567/Web.md). Take $d\ge3$ fixed doors, $N$ sites of each type and $R=\binom{d-1}{2}$. Restrict to swapping the destinations of one door at two sites. Count labeled edits relative to one specified unedited web. For a triple of doors, follow their cyclic order, alternating sides. Starting at one fixed outgoing door on the first side, the next visit to that door on that side occurs after **six** steps. This first-return map is the permutation in Web, up to inversion and relabeling.

A permutation cycle of length $\ell$ is one face of length $6\ell$ in the oriented sheet of the triple. It is counted once, since each directed edge belongs to one face and the selected outgoing section is met $\ell$ times on that face. The graph has $2N$ vertices and $3N$ undirected edges. At baseline it has $N$ faces, all of length six. A changed triple has either two 12-step faces replacing four sixes, or one 18-step face replacing three sixes. In both cases the face count is $N-2$, and the Euler characteristic falls by two. A connected orientable sheet remaining connected gains one handle. If components merge, the Euler deficit by itself does not fix the change in total genus.

Assume the weight factors over individual faces and triples. Divide out the baseline by defining

$$
 p_\ell=\frac{w_{6\ell}}{w_6^\ell},\qquad w_6>0,\qquad p_1=1.
$$

For instance with $w_m=\mathrm{tr}(T^m)$ for a finite positive transfer $T$ and ordinary unnormalized trace, the $r_i$ below are the eigenvalues of $T^6/\mathrm{tr}(T^6)$. One may equivalently assign a positive transfer to an entire six-step segment. Normalizing the trace separately on each face can change the relative weights because the number of faces varies.

For an adjacent edit, exactly one of the $R$ affected triples has a three-cycle. The other $R-1$ have two disjoint two-cycles each. For a distant edit all $R$ have two disjoint two-cycles each. The respective total relative weights are therefore

```math
 A=dNR\,p_3p_2^{2R-2},\qquad
 F=d\left(\binom N2-NR\right)p_2^{2R}.
```

All other triples are unchanged. The [calculation](join.py) walks the actual directed edges for every single edit at $N=31$ with three, four and five doors.

## 2. A sharp tradeoff

Suppose $p_\ell=\sum_i r_i^\ell$ with $r_i\ge0$, $\sum_i r_i=1$. The list can depend on $N$. Cauchy–Schwarz and $\max_i r_i\le\sqrt{p_2}$ give

$$
 p_2^2\le p_3\le p_2^{3/2}.
$$

The first bound is also a Hankel minor. **The second does not follow from log convexity alone.** Section 3 gives sufficient positivity tests that imply it without assuming a trace list.

Write $M=d(\binom N2-NR)$, $f=F/M$ and $a=A/(dNR)$ when $M>0$. Then

$$
 f\le a\le f^{1-1/(4R)} .
$$

Consequently $F=O(1)$ gives $A=O(N^{-1+1/(2R)})$. Conversely if $A$ stays bounded below by a positive constant, then $F=\Omega(N^{(4R-2)/(4R-1)})$. At five doors $R=6$, the exponents are $-11/12$ and $22/23$. The upper exponent for $A$ is sharp. Take $N=m^{2R}$ and probabilities $1/m$ followed by $m^3$ equal shares of the remaining mass. Then $p_2\sim m^{-2}$, $p_3\sim m^{-3}$ and $F\to d/2$. Distinct directed differences exist along this sequence for large $m$ by taking fixed shifts $2^j-1$ in the cyclic group. With uniform probabilities the lower inequality $a=f$ is exact.

**A weaker test already rules out the five-door bonus.** Suppose for each number of strands the weight on permutations is a product of $p_\ell$ over cycles, and the matrix of weights of $\sigma^{-1}\pi$ is positive semidefinite. The two rows of identity and a three-cycle give $|p_3|\le1$. For nonnegative weights this alone gives $a\le f^{1-1/R}$ when $R>1$. Hence $A=O(N^{-1+2/R})$ if $F$ stays bounded, which tends to zero for all $d\ge4$. For the tuned five-door example in [Web §2](../Draft-R567/Web.md), the one-trip penalty $b=(3/10)\log N$ and second-trip bonus $c=(59/30)\log N$ assign $p_2=e^{-2b}$ and $p_3=e^{-3b+3c}=N^5$. The normalized minor has determinant $1-N^{10}<0$ for $N>1$. This objection is conditional on testing this permutation kernel.

**Different positive traces on different triples.** Index the affected triples by $j$ for a fixed edited door. The distant factor is $f_i=\prod_j p_{2,j}^2$. The adjacent factor for overlap at $j$ is at most $f_i^{3/4}$, since $p_{3,j}\le p_{2,j}^{3/2}$ and all other factors are at most one. For fixed $d$, bounded total distant weight implies each $f_i=O(N^{-2})$, giving $A=O(N^{-1/2})$. This obstruction survives probabilistic mixtures of these normalized laws by concavity of $x^{3/4}$. It assumes that the factors for each triple do not themselves depend on the sites being edited.

## 3. Sufficient positivity tests without a prescribed trace

Here the normalized nonnegative factors $p_\ell$ must extend consistently to **all** lengths and strand counts for each fixed choice of the model. Assume

1. The permutation kernels of §2 are positive semidefinite at every finite size.
2. The two Hankel arrays $`(p_{i+j+2})_{i,j\ge0}`$ and $`(p_{i+j+3})_{i,j\ge0}`$ have positive semidefinite finite sections.

The Hankel tests correspond algebraically to adding arc lengths $6i+6$ to $6j+6$, and $6i+9$ to $6j+9$, respectively, followed by positive diagonal rescaling. Their availability requires that these families of cuts and gluings really be allowed. A single reflection plane or a finite list of tested cuts does not establish these assumptions.

**Claim.** These assumptions imply $p_2^2\le p_3$ and $p_k\le p_2^{k/2}$ for every $k\ge2$.

For the lower inequality take unit Gram vectors for the identity and the $m$ transpositions $`(0\,j)`$ with $1\le j\le m$. The mean of the latter vectors has overlap $p_2$ with the identity and squared norm $1/m+(1-1/m)p_3$. Let $m\to\infty$. Likewise $0\le p_k\le1$ by the two-row test.

For the upper inequality use the following elementary generating-function argument. If $p_2=0$, the first Hankel array has zero first row by positivity and all $p_k$ for $k\ge2$ vanish. Otherwise $p_3>0$. The two Hankel arrays give $p_k^2\le p_{k-1}p_{k+1}$ for every $k\ge3$. Thus $p_{k+1}/p_k$ increases weakly to a limit $r\in(0,1]$ since the sequence is bounded. In particular

$$
 p_k\le p_2 r^{k-2},\qquad
 P(z)=\sum_{k\ge1}p_k z^{k-1}\quad\text{has radius }1/r .
$$

To see the required analytic continuation on the negative real ray, give polynomials the positive semidefinite inner product $\langle x^i,x^j\rangle=p_{i+j+2}$. Multiplication by $x$ is symmetric and positive by the shifted array. For each polynomial $u$ the numbers $`\|x^n u\|`$ are bounded in $n$ since $p_k\le1$, and $`\|x^n u\|^2\le\|x^{n-1}u\|\|x^{n+1}u\|`$ by symmetry. Hence $`\|xu\|\le\|u\|`$, including null vectors. Passing to the quotient and completion gives a positive self-adjoint contraction $S$. Thus near zero,

$$
 P(z)=1+z\langle 1,(I-zS)^{-1}1\rangle.
$$

This extends analytically near each negative real $z$ because $I+tS$ for $t\ge0$ is bounded below by identity, self-adjoint and invertible.

Let $e_0=1$ and for $m\ge1$ let $e_m$ be the signed average of the cycle products over the symmetric group on $m$ symbols, with signs given by permutation parity. This is nonnegative by testing the permutation kernel against the sign vector. Also $e_m\le1$. Sorting terms by the cycle containing the first symbol gives

$$
 m e_m=\sum_{j=1}^m(-1)^{j-1}p_j e_{m-j}.
$$

Therefore $E(z)=\sum e_m z^m$ satisfies $E'=P(-z)E$ near zero. The preceding resolvent extends this differential equation analytically along the positive ray. A power series with nonnegative coefficients cannot be analytic at a positive real point equal to its finite convergence radius. Indeed its derivatives there would be the increasing limits of the termwise derivatives from below, and summing the convergent Taylor expansion a little to the right would give convergence of the original series there by regrouping nonnegative terms. Consequently $E$ is entire.

Now $P(z)=E'(-z)/E(-z)$ is meromorphic. By the same positive-series argument it is singular at $`R_*=1/r`$. A zero of $E$ at $`-R_*`$ has positive integer multiplicity $`m_*`$, so $`\lim_{z\uparrow R_*}(R_*-z)P(z)=m_*\ge1`$. But $P(z)\le1+p_2 z/(1-rz)$ on that interval. Hence $1\le p_2/r^2$, proving $r\le\sqrt{p_2}$ and the claim.

**Scope.** The positivity of selected physical cuts has not been shown to imply every permutation and Hankel test used here. The sequence $p_k=2^{k-1}$ has positive rank-one Hankel arrays and violates the permutation bound. It illustrates why these hypotheses have to be distinguished. The result concerns individual edits and independent loop factors. It does not rule out collective changes, a sum over other geometries, or weights that couple several loops. A detector of adjacency and an equilibrium that favors adjacency remain distinct mathematical requirements.
