# Counting the hidden parts that touch the observer

[Contact experiment](Probe.md) · [Correlation price](Price.md) · [Lie test](ideals.py) · [Commuting test](axes.py)

[R366](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R366/Horizon.md) detects a shared neighbour in a pairwise qubit network. [R367](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R367/Commuting.md) gives sufficient tests for isolating sites, including an atom test for a commuting contact and a subsequent use of hidden motion. Here we give a classification of the **contact coefficients alone**. It covers degeneracies, arbitrary faithful launches and exact equality of the recorded word moments. Hidden drift can give additional information.

## 1 · What is being classified

Assume a tensor product of qubits and a Hamiltonian with at most pair terms. The nonidentity visible coefficients from [Probe](Probe.md) have two forms. A two-visible-site coefficient is a real scalar times identity. A single-visible-site coefficient, indexed by a visible site and Pauli direction $a$, is
$$
 B_a=h_a I+\sum_j v_{aj}\cdot\sigma_j .
$$
Every nonzero hidden projection is either a single direction or spans at least two independent directions among the $a$. In the latter case call the site noncommuting. These are assumptions about the allowed realizations. The recovered algebra need not tell an unrestricted theorist which operators deserve the name of a site.

The endpoints of the spectrum of $B_a$ are $`h_a\pm\sum_j\|v_{aj}\|`$ because distinct hidden sites commute and each has its full two-dimensional factor. The midpoint therefore fixes the visible field even for an unknown biased launch. Spectra are obtained algebraically, for example by the first dependence of successive powers giving the minimal polynomial. Hermitian matrices are diagonalizable and faithfulness ensures no eigenvalue disappears from the word test.

## 2 · Noncommuting sites can be counted even in lockstep

Generate the real Lie algebra of the centered $B_a$ under $[X,Y]/(2i)$. On local Pauli vectors this is the cross product. Its projections to the noncommuting sites are onto the three-dimensional simple algebra and those to the other active sites are one-dimensional. By the [spin-block classification of Lyons and Walck](https://arxiv.org/pdf/1107.1372#page=4), or by the following argument, its derived algebra is a sum of independent simple ideals and the rest is central.

Indeed the ambient Hilbert–Schmidt form gives a positive invariant metric, so orthogonal complements of ideals are ideals. Decompose into minimal summands. Abelian summands are central. The nonzero projections of a simple summand are ideals in their respective projected algebras, hence are isomorphisms onto full local spin algebras. Two distinct simple summands cannot act on the same site, since their images commute. A central direction projects to zero on every full spin algebra.

On each simple ideal the metric $`-\frac12\mathrm{tr}(\mathrm{ad}_X\mathrm{ad}_Y)`$ is the ordinary Pauli dot product in **each** participating site. This follows by composing two cross products. The bracket fixes the orientation. Projecting the labelled generators onto the ideal thus recovers all their vectors at every site in the block up to independent proper rotations. Pairwise dot products alone would also allow a reflection. Use an oriented bracket basis, or the triple products with a bracket, if handedness matters.

How many sites carry this same block? Choose any nonzero Hermitian element $X$ of the ideal. In each participating site it has eigenvalues $\pm c$ for the same $c>0$. With $k$ sites its spectrum consists exactly of $(2j-k)c$, $0\le j\le k$. Therefore

```math
 \mathrm{rank}\,G(I,X,\ldots,X^u)=\min(u+1,k+1).
```

Independence through degree $k$ follows by polynomial interpolation, and degree $k+1$ brings the first relation. This fixes **every noncommuting multiplicity**, even if the launch weights inside the sectors are unknown.

In [the numerical exhibit](ideals.txt) a single spin and a locked pair have identical inner products of Lie words. A faithful pair preparation gives second moments identical to those of the single spin. Its fourth moment on a collective axis is 4 instead of 1. The extra power raises the rank to three instead of two. The matrix tests also show why exact rank and numerical rank can disagree near locking.

## 3 · Commuting sites reduce to independent one-dimensional questions

The residual central operators have the form $C_a=\sum_j w_{ja}Z_j$ after rotating each commuting site separately. The joint eigenvalues, with the visible field removed, form the finite set

```math
 S=\left\{\sum_j \epsilon_j w_j:\ \epsilon_j\in\{-1,1\}\right\}.
```

Recover this set by forming all products of individual spectral projections and keeping nonzero products. Count distinct joint values here, without multiplicities. Omit zero columns. If $`S=\{0\}`$ there are no active commuting sites.

The following is a finite procedure for **all** compatible lists up to order and reversal of individual signs.

1. Form the convex hull of $S$ in its own linear span. This is the sum of segments $[-w_j,w_j]$. Its unoriented edge directions are exactly the lines containing the columns. To see this, maximize a linear functional. Columns on which it is nonzero are fixed at the maximizing end. Those on which it vanishes remain free. A one-dimensional face therefore frees exactly one group of parallel columns. Conversely for each line choose a functional vanishing on it and on no other column line. Such a choice avoids finitely many proper subspaces. In dimension one take the whole segment.
2. On each chosen edge retain **every point of $S$ on that edge**. Give the line a unit coordinate, orient it and let $D$ be the set of distances from the lower endpoint divided by two. These are exactly all subset sums of the positive column lengths along the line. This statement includes every collision of distinct sign patterns.
3. Enumerate multisets of positive elements of $D$ summing to $\max D$ whose subset sums as a set are exactly $D$. The length of a list is at most $|D|-1$, because its successive partial sums including zero are distinct. For each line this is a finite search with no prior hidden-size cutoff. Combine the choices independently across the lines.

Necessity follows from the exposed-edge argument. For sufficiency the centered sign set on one line is $2D-\max D$ times its unit vector. Every retained list produces exactly that set. Adding the sets over the lines reproduces the original $S$, even if the lines are linearly dependent. Thus a lower and upper count can be found by separately minimizing and maximizing the list length on every line and adding the noncommuting count. The arbitrary unit chosen on a line has no bearing on which lists are possible.

In particular, every allowed list has the same column lines. A line reveals exactly which visible sites share that type of hidden neighbour, since rescaling a nonzero column does not change its zero pattern. This still leaves the number and strength of parallel copies open in some cases. [Exact rational examples](axes.txt) include a case where the three lines are dependent.

## 4 · Why the ambiguity is real

The generated coefficient algebra contains the noncommuting ideals and the residual central operators individually, since all were formed by linear combinations and products. It is the tensor product of the algebra generated on the noncommuting blocks and the functions on $S$. All choices in section 3 have the same latter algebra with the same labelled coordinates.

In any faithful launch the state on the coefficient algebra consists of positive weights on $S$ and a faithful conditional state on each copy of the noncommuting algebra. Keep the existing noncommuting realization. For each $s\in S$ use the corresponding normalized conditional density on those sites, obtained by projection and partial trace in that realization. Combine it with the normalized identity on the new sign eigenspace for $s$, multiply by the recorded weight and add over $s$. This gives a faithful physical density with exactly the same word table. It accounts for arbitrary correlations between the two kinds of contact. If the hidden drift commutes with all coefficients, the algebra with zero derivation suffices for every timed experiment in [Probe](Probe.md). A noncommuting drift can break these equivalences.

## 5 · Independent signs give uniqueness

Suppose the commuting sign outcomes are known to be independent in each candidate and each sign has both probabilities positive. The full joint law, including spectral weights, now determines every nonzero column and its sign bias up to the same relabellings. Project to a generic real direction and orient each sign so that its projected strength $a$ is positive. The moment generating function is the finite entire product
$$
 \prod_i\left[p_i e^{a_i z}+(1-p_i)e^{-a_i z}\right].
$$
Its zeros closest to the real axis have imaginary part of magnitude $\pi/(2\max a_i)$. The real parts at that height are $\log((1-p_i)/p_i)/(2a_i)$ with multiplicities. This identifies all factors of greatest strength and their biases. Divide them out and continue. For two proposed finite lists choose the direction to separate the absolute projections of all distinct columns in their union, except sign-equivalent ones. The recovered projected multiset then forces the same vector multiset and biases. This is a uniqueness proof using exact finite support and masses. It makes no claim of stable numerical analytic continuation.

At fair signs, bin masses are proportional to subset-sum multiplicities, a related question studied by [Glaudo and Kravitz](https://arxiv.org/abs/2305.11062). For correlated signs, [Price](Price.md) gives an exact limit on how much dependence changes the conclusion for an equally spaced grid. Independence cannot be inferred simply because an independent explanation works.
