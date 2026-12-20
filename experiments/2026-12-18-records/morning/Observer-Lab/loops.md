# What one observer can count from return order

*18 December 2026 · candidate theorem, proof and numerical checks*

Suppose a message and its reverse start together. One takes a closed route and the other travels the same links in reverse order. The first to get back is immediately sent round its own route again. **If it gets back twice before the other gets back once, at least four mutually exclusive alternatives are necessary in the model below.** The observer can make this comparison by marking arrivals on a single record. No outside map, synchronized clocks or choice of spatial distance enters that decision.

There are two distinct interpretations. One is a calculation using only the loop weights of the project. The other is a proposed measurement of physical signal arrivals. The second requires an additional identification that could be wrong. We keep them separate.

## 1. From weights to thresholds

Use the project's [permuted-copy rule](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/for-experts-2026-12-17/traces.tex#L46-L104) on one involutive monoid with a finite positive identity weight. The two-copy version alone gives a finite faithful quotient $A=\bigoplus_b M_{d_b}(\mathbb C)$ by the [two-copy lemma](cutoff.md). Alternatively take this algebra as a starting hypothesis. Write

$$r=\sum_b d_b.$$

Here $r$ counts the maximum number of nonzero mutually orthogonal projections. Each minimal projection occupies one diagonal place in some choice of basis. Each block counts once, even if its states occur with multiplicity in a representation. This definition keeps $r$ separate from the weight $W(1)$, the vector-space dimension $\sum d_b^2$, and any number of physical space directions.

For positive invertible records $X,Y$ in that algebra, ask for the smallest number $k$ for which every available test $a$ gives

```math
W(a^*Xa)\le k W(a^*Ya).
```

With **all** algebraic tests available, the answer is exactly

```math
k(X,Y)=\min\{k>0:X\le kY\}.
```

One direction follows from positivity. For the other direction take $a$ to be the spectral projection on the negative part of $kY-X$. It gives a strict violation if that part exists, since $W$ is faithful. The quotient and the tests can be described using linear combinations of journeys. Algebraic availability of those combinations does not guarantee their physical preparation. A fixed, incomplete set of probes can change the answer.

This is the order criterion in the project's [comparison of two records](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L309-L341) extended to all block sizes. Its logarithm is a form of the Funk distance on a cone. See [Papadopoulos and Troyanov](https://arxiv.org/abs/1406.6983) for the geometry on a section.

## 2. How much one loop can reveal

Take $m\ge2$ records $X_0,\ldots,X_{m-1}$, with cyclic indices. Let $F$ be the product of the $k(X_i,X_{i+1})$ and $B$ the product in reverse. Write $S=\min(F,B)$ and $T=\max(F,B)$. Independent rescaling $X_i\mapsto c_i X_i$ cancels out of each product. Composing inequalities gives $F,B\ge1$. A product equal to one forces all rays on the route to be proportional, so both products are one.

**Bound and equality cases.** For every nontrivial loop,

```math
1<S\le T\le S^{\min(r,m)-1}.
```

The exponent is sharp for each $r,m\ge2$. A single observation supplies the lower bound $r\ge\lceil1+\log T/\log S\rceil$. Equivalently, $T>S^{d-1}$ rules out $r\le d$. In the ideal relay experiment, compare one slow circuit with $d-1$ repetitions of the fast one. For $d$ at least two this test needs only a count and an order comparison. The logarithms are optional.

**Proof of the rank bound.** Travel in the direction giving $S$. Start with $Y_0=X_0$ and set $Y_i$ equal to $X_i$ multiplied by the product of the preceding slopes, including the return $X_m=X_0$. The resulting records obey

$$Y_0\le Y_1\le\cdots\le Y_m=S Y_0.$$

Consider each relative matrix $Z_i=Y_i^{-1/2}Y_{i+1}Y_i^{-1/2}$, represented with one copy of each block. Its $r$ eigenvalues are at least one. Its largest eigenvalue is $k(Y_{i+1},Y_i)$, the product of the two original slopes on that link. Therefore

$$ST=\prod_i\lambda_{\max}(Z_i)
\ \le\ \prod_i\det Z_i
=\frac{\det Y_m}{\det Y_0}=S^r.$$

For the separate route-length bound, $Y_{i+1}\le S Y_i$ on every link, so $ST\le S^m$. This second bound needs only transitive order and positive scaling. Together the two bounds give the claim.

**Construction attaining the bound.** Put $h=\min(r,m)$. Resolve the identity into $h$ mutually orthogonal nonzero projections $p_1,\ldots,p_h$. Choose any $u>1$ and take the route

$$I,\quad I+(u-1)p_1,\quad I+(u-1)(p_1+p_2),\quad\ldots,\quad I+(u-1)\sum_{j=1}^{h-1}p_j,\quad I.$$

Insert repeat stops if $m>h$. Each step before the return has forward threshold one and backward threshold $u$. The last has forward threshold $u$ and backward threshold one. Thus $S=u$ and $T=u^{h-1}$. The construction works arbitrarily near $I$. Applying the same invertible congruence to the whole route preserves its thresholds and moves the base point to any positive invertible record.

**What equality tells us.** If $m=r$, $S>1$ and $T=S^{r-1}$, every $Z_i$ has at most one eigenvalue above one. Consequently each increment $Y_{i+1}-Y_i$ has rank at most one. Their sum is $(S-1)Y_0$, of full rank $r$, so all $r$ increments have rank one. Conjugating by $Y_0^{-1/2}$ and dividing by $S-1$ turns them into $r$ positive rank-one matrices summing to $I$. Writing them as $`v_i v_i^*`$ gives a square matrix of columns with $`VV^*=I`$, hence an orthonormal basis. The nested construction is forced up to congruence and local scales. Every pair of different stops must have round-trip product $S$, including untraversed shortcuts. Those extra comparisons give a check on an apparent equality case.

## 3. Why two levels matter for space

With all rays available, $r$ is the **least integer $d\ge1$** such that $T\le S^{d-1}$ for every loop. Rank one has only trivial loops. The construction above supplies all the required failures for lower exponents when $r\ge2$.

A useful special case is that all triangles close in both directions if and only if $r\le2$. It suffices to test every triple in any open neighbourhood of an interior record. Three independent alternatives would already give the failure $u$ versus $u^2$ there.

If, in addition, changing the order of some two journeys makes a detectable difference, for example

```math
W((ab-ba)^*(ab-ba))>0,
```

the possibilities $\mathbb C$ and $\mathbb C\oplus\mathbb C$ disappear. The remaining algebra is exactly $M_2(\mathbb C)$. Its self-adjoint records can be written as

```math
\begin{pmatrix}t+z & x+iy\\ x-iy & t-z\end{pmatrix}.
```

Positivity means $t\ge0$ and $t^2\ge x^2+y^2+z^2$. This is the **3+1 Lorentz cone**. No value for $W(1)$ and no choice of two-dimensional matrices was needed at the start of this argument. The inputs include complex linear combinations, the two-copy law, full access to the positive cone locally, universal reciprocal triangles there and an observable order difference. The last two conditions are independent restrictions. The conclusion concerns a cone of records. Identifying that cone with the causal order of the world is an additional physical hypothesis. It does not derive curvature, dynamical laws, an interaction network or a shared speed for all messengers.

There is also a converse using only a real convex order and no matrix assumption. [The three-clock proof](clocks.md) forces a Lorentz cone in unspecified dimension. The algebra and the order-sensitive pair are what narrow the dimension here.

## 4. How the inference can fail

* **Missing probes.** On the six-coordinate diagonal records $(x,1,1,1,1,1)$ every triangle closes. A family confined to these rays acts like a two-coordinate system. Closure on an arbitrary finite list cannot bound the number of unseen alternatives above. In particular a large commuting algebra can duplicate any finite admissible threshold table, as proved in [the clock note](clocks.md).
* **Multiplicity.** Replacing every record by two identical copies leaves all thresholds unchanged. Thresholds see the support of the algebra. They cannot count representation multiplicities. Under the two-copy hypothesis every minimal projection weighs at least one, so independently knowing $W(1)$ also gives $r\le\lfloor W(1)\rfloor$.
* **Wrong physical interpretation.** To use actual signals, steady rays must share an origin, a leg must send reading $s$ to $k_{ij}s$, and relays must impose negligible or independently corrected delays. Vary send time, swap devices and check direct legs separately. Acceleration, paths with different propagation laws or offsets can produce a false discrepancy. A monotone relabelling of the starting clock preserves the order of returns. It need not preserve the linear model for extracting slopes.
* **Uncertainty.** If each directed log slope on a length-$`m`$ route has worst-case error $\epsilon$, a measured $\log T-(d-1)\log S>dm\epsilon$ rules out rank at most $d$ within those error bounds. Each sum has error at most $m\epsilon$, as do their minimum and maximum. Near $S=1$ use this inequality directly. Dividing two small noisy logarithms is unreliable.

## 5. Where to test next

A concrete four-record test uses $I$, $\mathrm{diag}(2,1,1,1)$, $\mathrm{diag}(2,2,1,1)$ and $\mathrm{diag}(2,2,2,1)$. Calculate the thresholds independently from prepared weights. The two circuit products should be 2 and 8. Two repetitions in the easier direction give 4, still earlier than 8. If all four records are realized, all six pair round trips should give 2. Hold back the two diagonals of the route until the circuit test is fixed. Ordinary finite matrix theory makes these same predictions. A distinct physical test needs an independent way of measuring arrival order without using the weights to program it.

[loops.py](loops.py) verifies the sharp examples in ranks 2 through 8 with rational arithmetic at $u=2$ and $u=1.001$. It exhausts 74,896 ordered binary diagonal loops in ranks 2–4 and lengths 2–4, including repeats. Its optional matrix checks use 360 synthetic complex loops, six transformed equality cases and twelve independent reconstructions of thresholds from the quadratic forms in the weights. These are checks on the reasoning. None are measured signals or independent confirmations of the underlying physics.

*This is a proposed derivation. The proof has not been checked in Lean and no literature priority is claimed.*
