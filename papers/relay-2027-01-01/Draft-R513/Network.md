# When every loop fits and the whole network fails

**Daniel John Murray · Bounded Observer R513 · Written proof for review**

[Guide](README.md) · [Pair theorem and orientation vectors](Orientation.md) · [Exact agreement](Capacity.md) · [Numerical checks](network.txt)

A two-level system can have a different partner in each comparison. Each pair may allow the entire ordinary quantum description. The open question is whether all these descriptions can hold at once in a common record space when the permitted differences at each meeting are specified.

## 1. What the data constrain

Use the exact pair assumptions of [Orientation, §1](Orientation.md). In particular all record images lie in one finite Euclidean Jordan algebra. Each edge has a positive, trace-preserving embedding of its two-qubit records scaling their inner product by a positive constant. Each endpoint has three labeled Pauli contrasts $A_{ie,r}$, half the difference of the two preparations obtained by changing axis outcome while leaving the partner neutral. Divide each contrast and the neutral $w_e$ by their common norm to obtain barred quantities. The cost of comparing a site $i$ in its two contexts $e,f$ is
$$
d_i(e,f)=\sum_{r=X,Y,Z}\left(1-G(\bar A_{ie,r},\bar A_{if,r})\right)
-2\left(1-G(\bar w_e,\bar w_f)\right).
$$

Specify a finite loopless graph with relative transpose signs $`s_e\in\{1,-1\}`$. For each tested meeting supply an **upper bound** $d_i(e,f)\le b_{i,ef}$. Untested meetings are free. Pick incidence signs $r_{ie}$ with $r_{ie}r_{je}=s_e$ for $e=ij$. Either assignment works. Changing both endpoint signs on one edge just reverses its Gram vector below.

**Theorem.** Allow arbitrary finite ambient dimension and free positive calibration scales. The prescribed pair signs and meeting bounds have a simultaneous realization under this contract exactly when a real matrix $Q$ exists with
$$
Q\succeq0,\quad Q_{ee}=1,\qquad
1-r_{ie}r_{if} Q_{ef}\le b_{i,ef}\quad\text{at every test}.
$$
This is a semidefinite feasibility problem with one row per edge. Exact target values for every raw measurement, a fixed local purity scale or a preassigned dimension can impose further constraints.

**Necessity.** [Orientation, §2](Orientation.md) constructs real unit vectors $h_{ie}$ in the weighted Hilbert–Schmidt inner product, satisfying
$$
h_{ie}=s_e h_{je},\qquad 1-\langle h_{ie},h_{if}\rangle\le d_i(e,f).
$$
Consequently $u_e=r_{ie}h_{ie}$ is independent of the endpoint. Its Gram matrix is a witness.

**Sufficiency.** Factor $Q$ as the Gram matrix of real unit vectors $u_e$ of dimension $p$. Choose $p$ Hermitian pairwise anticommuting involutions $\Gamma_a$ on an auxiliary system of dimension $D_0$. One explicit choice on $\lceil p/2\rceil$ qubits uses $Z$ on all earlier slots, either $X$ or $Y$ on the chosen slot and identity thereafter. Keep the first $p$ such matrices. Put $H_e=\sum_a u_{ea}\Gamma_a$. Then
$$
H_e^2=I,\qquad \mathrm{Tr}(H_eH_f)/D_0=Q_{ef}.
$$
The off-diagonal traces vanish by anticommutation and cyclicity. This is the familiar [Clifford realization of correlations](https://arxiv.org/abs/1702.06305).

Give every site its own qubit. In the full matrix system of dimension $`D_*=2^{|V|}D_0`$ use, independently for each edge, the positive map

```math
F_e(R)=\frac4{D_*}\left(R\otimes I_{\rm rest}\otimes\frac{I+H_e}{2}
+R^{\mathsf T}\otimes I_{\rm rest}\otimes\frac{I-H_e}{2}\right).
```

Choose transposed local coordinates at the endpoints where $r_{ie}=-1$. The transpose inside the displayed map covers the whole pair. As in [Orientation, §3](Orientation.md), the map preserves trace, scales the inner product by $`4/D_*`$, and supports every pair unitary by conditional conjugation. Each pair can use the ordinary swap comparator on the full carrier. All neutrals equal $`I/D_*`$. The $X,Z$ contrasts at a site agree for every partner. The $Y$ contrast carries the additional factor $r_{ie}H_e$. Thus the actual cost at each meeting equals $1-r_{ie}r_{if}Q_{ef}$. This achieves every proposed upper bound simultaneously. The constructed controls are pair-specific. Their effect on other contexts is unrestricted by the contract.

## 2. Four observers, seven loops, one obstruction

Start with four original sites. Insert one new intermediary on each of their six links. Choose signs on the two halves whose product is negative. Demand zero cost between every pair of incident halves at each original site, and allow cost at most $b$ at each intermediary. This graph has ten sites and twelve edges.

All orientation vectors at an original site must coincide. Write the four unit vectors as $v_1,\ldots,v_4$. Across an intermediary the product of the two signs is negative. Thus the criterion reduces exactly to
$$
1+\langle v_i,v_j\rangle\le b\qquad (i\ne j).
$$

**Every simple cycle separately fits at $b=1/2$.** An original triangle can take three vectors at $120^\circ$ separation. An original square can alternate a vector and its negative. These account for all four triangles and all three squares before subdivision. Each isolated fit is free to choose its vectors again.

**One shared fit requires $b\ge2/3$.** Indeed

```math
0\le\left\|\sum_{i=1}^4 v_i\right\|^2\le 4+12(b-1).
```

Equality is achieved with the four vectors $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$ divided by $\sqrt3$. The [formal lower bound](Inside.lean) and the [matrix realization](network.py) check different parts of this argument.

For $n\ge2$ original sites and all links present the same proof gives $b\ge(n-2)/(n-1)$, attained by centering and normalizing the coordinate basis of $\mathbb R^n$. The worst isolated cycle for $n\ge3$ still requires exactly $1/2$. Every longer cycle admits a proper three-coloring and hence the same three vectors. For an arbitrary original graph with this negative subdivision rule, the reduction is exactly [vector coloring](https://people.csail.mit.edu/karger/Papers/color.pdf#page=4). For $0\le b<1$ the vector color parameter is $1+1/(1-b)$. The established optimization problem supplies the bound. The step here is its operational derivation and realization using comparison records. No priority claim is made.

## 3. What can be ruled out

* Ruling out one sign assignment leaves others possible. At $b=1/2$ the complete four-site example with just one negative link can fit. Put its endpoints $120^\circ$ apart and put the other two vectors at their angular midpoint. Every positive link then has cost at most $1/2$.
* If signs are unknown, choose site conventions making a spanning forest positive and test the remaining sign choices. Only exclusion of every unbalanced class forces a common convention, assuming some class is feasible. With upper bounds alone the all-positive choice always fits nonnegative budgets. A budget fit does not predict the actual signs.
* At zero budget with missing tests, split each site into the connected components of its tested incidences. On this split graph the zero-cost criterion is precisely that every cycle have positive product. At a meeting zero forces equal unit vectors. Transport along an edge multiplies by its sign. Conversely choose a unit vector in each component and propagate it using the signs.
* If upper bounds come from data, they must hold simultaneously. Rejecting a model by infeasibility requires a sound certificate, such as the squared-norm inequality above, or a verified dual bound. A floating-point solver status near the boundary is insufficient. The criterion assumes the pair embeddings exactly. It does not account for unmodeled errors in those embeddings.

The full [zero-cost consequence](Capacity.md) concerns the actual local records, and requires all pairs for the claim about a common quantum system.
