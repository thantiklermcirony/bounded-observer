# When can a finite classical alphabet reproduce every sign?

**Daniel John Murray · Bounded Observer R515 · Written theorem for review**

[Guide](README.md) · [From preparations to profiles](Histories.md) · [Finite experiment](Trial.md) · [Proof scope](Kernels.md)

## One question, two different measures of size

A state can be specified by a few real numbers. Does that mean there is a finite set of possible classical labels that could carry it through every comparison? A distribution over a fixed set of labels is allowed to use real probabilities. Even with that freedom there is a precise obstruction.

A **finite classical simulator** has a fixed finite set of hidden labels per record. Each preparation draws a label independently. Given two labels, a fixed stochastic table draws a sign and a new label. All information carried onward is in the surviving label and the public transcript, which the experimenter may use to choose subsequent joins. The device itself gets only its two input labels. There is no additional shared memory, common random tape, clock signal or access to the recipe. Equality means the exact joint probabilities of all finite sign histories for all allowed experiments. An approximate numerical simulation, or a classical machine with an arbitrary real register, faces a different question.

## The theorem

Adopt the independent preparations, grouping and reuse of [Histories](Histories.md), with a uniform positive self-mean and the same-source inequality of its Theorem 2. Denote a mean product of three signs by $B(a,b,c,d)$. Compare $a$ with $b$, $c$ with $d$, then the two survivors. Retain all signs in the product and use every trial.

**A finite classical simulator exists exactly when both conditions hold.**

1. The first-sign table over reachable preparations has finite rank $d$.
2. For every pair of preparations, including independently randomized mixtures and reusable outputs,
$$
B(x,x,y,y)=B(x,y,x,y).
$$

A simulator then needs at least $d$ labels and at most $2^d-1$ suffice. The test is an exact family of identities. One discrepancy excludes this finite classical class if the background laws hold exactly. A finite set of successful checks cannot certify those laws for all future histories.

### A. Why the four records detect associativity

Finite rank gives the completed observable space $V$ from [Theorem 2](Histories.md). Write $xy=J(x,y)$. The bilinear product is symmetric. The comparison form $G(x,y)=t(xy)$ is positive definite and satisfies $G(xy,z)=G(x,yz)$. Arithmetic return holds. Summing over signs with their signs as coefficients gives
$$
B(a,b,c,d)=G(ab,cd).
$$
If multiplication is associative, the two readings agree. Conversely extend the displayed test by homogeneity to the cone of weighted records. Substitute $a+b$ into the first repeated input, cancel the diagonal terms, then do the same with $c+d$ in the second. This gives
$$
2B(a,b,c,d)=B(a,c,b,d)+B(a,d,b,c).
$$
Permuting the pairings gives equality of all three. Extend by multilinearity to $V$. By triple invariance the difference of two pairings is $G((ab)c-a(bc),d)$. Positive definiteness gives associativity. See [Pair.four and Pair.twoSources](Inside.lean).

### B. A hidden simulation would supply a cone with finitely many faces

Suppose there are $k$ labels. The table factors through $\mathbb R^k$, so $d\le k$. Work in the span $U$ of reachable weighted simulator distributions, which is closed under both branch maps by bilinearity and reuse. Send each such distribution to the observable profile for the same recipe. This defines a linear surjection $\pi:U\to V$. Indeed a linear relation among the distributions has zero weight and zero comparison against every reachable probe. By [Theorem 1](Histories.md) it is the zero profile. The map intertwines the branches since both sides assign the corresponding weighted survivor to each preparation pair.

Even if some hidden labels cannot be prepared in isolation, the cone
$$
P=\pi(U\cap\mathbb R^k_+)
$$
is a spanning polyhedral cone. For example, intersect the hidden nonnegative cone in $U$ with the mass-one hyperplane. This is a bounded polytope and its linear image is the convex hull of finitely many points. Weight is strictly positive on nonzero elements of $P$, so the cone is pointed. Both branches send pairs from $P$ into $P$ by nonnegativity of the simulator's transition table. This argument does not assume the simulated preparations themselves form a polytope.

### C. The facet argument

Every face $F$ of $P$ spans a subalgebra. Indeed $t(x)x\pm x^2\in P$ for $x\in F$ by arithmetic return and branch positivity. Their sum belongs to the face, so both do. Thus $`x^2\in\mathrm{span}\,F`$. Polarization on sums in $F$ gives product closure on its span.

On every nonzero such span $W$, represent the weight by $G(e_W,x)=t(x)$ for $x\in W$. This representative is nonzero because the face contains positive-weight elements. It is the unit on $W$, since
$$
G(e_W x,y)=G(e_W,xy)=t(xy)=G(x,y)\qquad(x,y\in W).
$$
No availability of $e_W$ as a preparation is required.

Induct on face dimension. The zero case is immediate. In its span a pointed polyhedral cone is the intersection of its facet half-spaces. Its facet hyperplanes intersect only at zero, since a vector in all of them and its negative would both belong to the cone. Choose a facet whose span omits $e_W$. Its span is a codimension-one associative subalgebra by induction. Adjoining $e_W$ fills $W$ and preserves associativity by trilinearity, as every associator involving the unit vanishes. [Unit.spanUnitAssoc](Inside.lean) checks the last step. Apply this to the whole cone $P$.

### D. Constructing a simulator in the converse direction

Suppose multiplication is associative. In the compact base of the actual completed record cone consider an extreme point $x$. By positivity $x\pm x^2$ lie in its ray since they sum to $2x$. Thus $x^2=G(x,x)x$, and $p=x/G(x,x)$ is a nonzero idempotent. Different normalized points give different idempotents.

There are at most $2^d$ idempotents including zero. The multiplication operators are self-adjoint for $G$ by grouping and commute by associativity. Diagonalize them simultaneously. An idempotent acts by a diagonal of zeros and ones. This representation is faithful by evaluating on the unit. Alternatively, distinct idempotents have a uniform separation, proved in [Unit.idempotentGap](Inside.lean), and the normalized points rescale into a compact set by the uniform self bound.

A compact convex set in finite dimensions is generated by its extreme points. We have only finitely many. Use each as one label. Choose a convex decomposition of each preparation. On each pair of labels decompose each weighted branch into nonnegative amounts of those same labels. Both lists together have total mass one, so they are a stochastic table. Induction on joins reproduces every transcript. The decomposition need not be unique. The labels can represent limiting points in the mathematical simulator.

## Why this boundary matters

Finite observational dimension and a finite classical alphabet are different claims. A comparison with only two signs can separate them. In ordinary finite quantum theory with the ideal swap comparison, the product is $(AB+BA)/2$ and

```math
B(X,X,Y,Y)-B(X,Y,X,Y)=\tfrac14\mathrm{Tr}([X,Y]^*[X,Y])
```

for Hermitian states. Expand the square and cycle the trace. Consequently a finite source list of density matrices with only these comparisons and mixtures admits an exact finite classical simulator precisely when the sources commute pairwise. Commuting sources can be measured in common diagonal coordinates in the mathematical simulation. A noncommuting pair already violates the identity. The [experiment](Trial.md) computes one such pair and explains why a single discrepancy alone cannot establish the premises.

This argument concerns the full reachable comparison process. It does not exclude physical classical models with other resources, derive the choice of quantum theory, or assign states to human consciousness. A positive realization using an invariant polyhedral cone is a familiar strategy in other settings. See [Monràs and Winter on stochastic processes](https://arxiv.org/abs/1412.3634). The specific step here uses two-input return positivity to force a subalgebra on every facet, then a unit to force associativity. No priority claim is made.
