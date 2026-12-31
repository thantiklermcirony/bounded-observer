# How many wrong triangle reports can the observers correct?

**Daniel John Murray · Bounded Observer · R483 · Written proof and finite checks**

[Main paper](Main.md) · [Network classification](Class.md) · [Qubit calibration](Calibration.md) · [Calculation](triangles.py) · [Results](triangles.txt)

Seven stations can lose four of their 35 triangle signs, or have two reported incorrectly, and still reconstruct every relative sign the triangles specify. A single unreliable physical link can defeat this guarantee. The unit of error matters.

## Which signs can the stations compare?

Use the independent repeated experiments of [the classification](Class.md), with local storage and the real swap controls. Take $n\ge3$ labelled stations. On each unordered pair $ij$ select one nonzero real coefficient $c_{ij}$ with skew parity at both endpoints. Its physical direction and the measurement convention are fixed. Suppose the magnitudes are known. Write $s_{ij}=\mathrm{sign}(c_{ij})$.

Changing the sign convention at a station flips every incident edge. More generally $s_{ij}\mapsto u_i s_{ij}u_j$ for $`u_i\in\{-1,1\}`$. Each triangle comparison uses two skew factors at each of its three stations. Its measurable sign is
$$
                  t_{ijk}=s_{ij}s_{ik}s_{jk}.
$$
These signs survive all station changes. For exact data choose station 0 and fix its incident signs to $+1$. The remaining edge signs in that convention are exactly $s_{ij}=t_{0ij}$. Consequently there are $2^{\binom{n-1}{2}}$ distinct arrays. The general classification of signed graphs by cycle signs under such changes is classical. [Zaslavsky, Proposition 4.1](https://people.math.binghamton.edu/zaslav/Tpapers/petersen.pdf#page=8)

The following guarantee concerns the complete collection of triangle reports alone. Extra information such as a separately calibrated physical reference or other cycle measurements could change the inference. The graph argument is elementary and carries no priority claim.

## The sharp guarantee

For $b$ incorrect reported signs and $e$ missing reports at known positions, the sign class can always be recovered if

```math
                     \boxed{2b+e<n-2.}
```

For any budgets failing this inequality, two different sign classes can give the same received reports within those budgets.

**Distance.** Every four distinct vertices obey
$$
              t_{ijk}t_{ijx}t_{ikx}t_{jkx}=1
$$
because each of the six edges occurs twice. Suppose two classes differ at triangle $ijk$. For every fourth vertex $x$ they must disagree at one or more of $ijx,ikx,jkx$. These additional report positions are disjoint for distinct $x$. With $ijk$ itself this forces at least $1+(n-3)=n-2$ disagreements. Flipping one edge changes exactly its $n-2$ incident triangles. The minimum Hamming distance between different arrays is therefore exactly $d=n-2$.

If two arrays fit the same reports, they can differ only on the missing positions and the union of their error positions, at most $e+2b$ in all. Conversely take arrays separated by one edge flip. Erase $\min(e,d)$ of their disagreements. When $2b+e\ge d$, the remaining disagreements can be split into two groups of at most $b$ each. Report the first array on one group and the second on the other. The result fits both classes. This includes the boundary case where no disagreements remain visible.

## Recovery without searching all sign assignments

For a desired triangle $ijk$, take the following votes.

* The reported sign of $ijk$ itself gives one vote.
* Each other station $x$ contributes the product of the three reported signs at $ijx,ikx,jkx$.
* Omit a vote if any report it needs is missing.

For this fixed target the $d$ votes use disjoint sets of **triangle reports**. They can share physical links. Each missing report removes at most one vote and each incorrect report spoils at most one surviving vote. There are at least $d-e$ surviving votes and at most $b$ wrong ones. The correct sign has strict majority under the boxed inequality. No stochastic independence among report errors is needed.

It suffices to recover the $\binom{n-1}{2}$ triangles containing station 0. This costs $O(n^3)$ elementary sign operations given the table. Set every edge incident to 0 positive, copy those corrected signs to the other edges and multiply around any desired cycle. A tied or empty vote signals the guarantee is inapplicable. A majority alone gives no assurance outside the budget.

## Does the sharp example exist in the quantum model?

Yes. For each edge independently select either of the two averaged three-qubit channels in [Calibration, section 5](Calibration.md). Both have the same symmetric data. For $L=(R-R^\dagger)/(2i)$, where $R$ cycles three slots, their actions satisfy
$$
              \Phi_\pm(L)=\pm L/2.
$$
Thus $c_{ij}=\pm1/2$ can be chosen independently on every edge without changing any magnitudes. Both sign classes in the sharpness argument are physically allowed in this idealized model. Convex mixtures also permit smaller nonzero magnitudes. The argument does not assume arbitrary transpose choices preserve positivity for general channels.

Here is a direct triangle experiment for these channels. Orient every edge from smaller to larger label. For $`i<j<k`$, use the signed preparation $Q\otimes Q/2^6$ at $i$, with $Q=R-R^\dagger$. Send one triple directly to $k$ and forward the other through $j$ to $k$. Use a signed $Q\otimes Q$ effect on arrival. This requires scheduling the two successive uses in order and storing the earlier arrival. Since $\mathrm{Tr}(Q^2)=-12$, independence gives mean score
$$
          \frac{(-12)^2}{2^6}\ c_{ij}c_{jk}c_{ik}.
$$
Multiplying by $4/9$ estimates the signed product directly. Each score uses three independent channel calls. The [classification](Class.md) also supplies the product test using stored local markers when direct forwarding is inconvenient.

**Finite data.** A sign here belongs to an expectation. The normalized score above has absolute value at most $`M=(4/9)\,84^2=3136`$ using the word bounds in [Calibration](Calibration.md). If all $|c_{ij}|\ge a>0$, then each product has magnitude at least $a^3$. For $N$ independent scores per triangle a conservative sufficient condition for all signs to be correct with probability at least $1-\delta$ is

```math
       N\ \ge\ 2 M^2 a^{-6}\log\!\left(2\binom n3/\delta\right).
```

Apply the bounded-score tail estimate from Calibration at radius $a^3$ and sum over triangles, treating a zero sample mean as a failure. This bound illustrates the cost of small signals. An uncertain triangle can instead be marked missing. A genuinely zero coefficient removes all triangles containing that edge. One drifting link can change $n-2$ reports coherently and mimic a different class. None of the counting guarantees establishes that a physical experiment meets its error budget.

## Reproduction

The [script](triangles.py) enumerates all classes for $3\le n\le7$, checks the exact distance to the all-positive array, and verifies that multiplying by any class multiplies all votes for a target by its true sign. This symmetry reduces exhaustive correction testing to the all-positive class. At seven vertices it checks **32,768 classes** and **80,991 allowed error and erasure patterns**. It also constructs ambiguous reports at the minimal failing budgets. [Recorded output](triangles.txt)
