# What a leaf forces even with an unknown environment

**Daniel John Murray · Bounded Observer R430 · 30 December 2026 · Local proof for critical review**

[Sixth-order reconstruction](../Draft-R428/Signs.md) · [Order test](../Draft-R429/Order.md) · [Checks](forest.py) · [Output](forest.txt)

Suppose a proposed law connects spins in a forest. Can the first two derivatives of one-spin responses test whether an arbitrarily more complicated Hamiltonian is hiding behind it? With invertible target edges, one extra signed coefficient per link suffices to check the entire law on the observed sites. Dropping that check can hide a four-site interaction even on a path.

## 1. The comparison

Identify a set of active qubits with calibrated Pauli axes. Let $H$ be **any** static Hermitian generator on those qubits and an arbitrary finite spectator, with normalized trace on the whole system. This includes many-body terms and arbitrary noncommuting hidden operators. Use the signed singleton records and orientation of [R428](../Draft-R428/Signs.md).

Let the target be

```math
 H_0=\sum_i h_i\cdot\sigma_i+\sum_{ij\in E} D_{ij},\qquad
 D_{ij}=\sum_{a,b=1}^3 J^{ij}_{ab}\sigma_i^a\sigma_j^b
```

with $E$ a forest, isolated vertices allowed, $J^{ji}=(J^{ij})^\top$ and every edge matrix invertible. The graph and numerical target are hypotheses to check, not assumptions about the true generator.

**Theorem.** Require agreement with $H_0$ on all singleton derivatives of orders one and two. For each edge choose just one nonzero matrix entry of its target coupling. In addition require agreement on the **one** first derivative with a singleton input and pair output that measures this entry, as in [R428, Section 5](../Draft-R428/Signs.md). These conditions are equivalent to
$$
 H=H_0\otimes I + I\otimes L
$$
for arbitrary Hermitian $L$ on the spectator. **Every active prediction now agrees at every time.** This is a result about exact returns and a given identification of active qubits. It does not need a preassigned total dimension, pair order of the true dynamics or a supply of switchable interactions. It tests a proposed law. It does not discover all its parameters for free.

For a star and isolated sites the singleton data alone already restrict the generator to replacing each interaction $D_{ij}$ by $D_{ij}\otimes A_{ij}$ for a Hermitian spectator operator of normalized squared norm one, in addition to the known fields and arbitrary spectator-only term. The different $A_{ij}$ need not commute. The same assertion for arbitrary trees is false, as shown in Section 5.

## 2. The local budget

First derivatives determine the visible fields. Subtract them and write the remainder as $V$. There is no visible singleton coefficient in $V$. Their contribution can be subtracted from the second derivatives because, in the normalized trace, commutators of singleton probes with these fields are orthogonal to their commutators with $V$.

For each site write the terms of $V$ nontrivial there as $\sum_a\sigma_i^a\otimes R_a$ and let $`G_i(V)_{ab}=\langle R_a,R_b\rangle`$. Matrices $G_i$ are positive semidefinite and add over orthogonal coefficients on the other factors. The one-site second derivative block after subtracting fields equals
$$
 -4(\mathrm{tr}(G_i)I_3-G_i).
$$
This follows by summing dot products of Pauli cross products. The map is invertible by taking the trace. Therefore the initial budget is
$$
 G_i(V)=\sum_{j\sim i}J^{ij}(J^{ij})^\top .
$$

For a pair $i,j$, expand its simultaneous coefficients on any Hermitian trace-orthonormal basis $(B_\nu)$ of the other factors. The terms are

```math
 \sum_{\nu,a,b}(M_\nu)_{ab}\ \sigma_i^a\sigma_j^b\otimes B_\nu .
```

All $M_\nu$ are real. By the same commutator calculation as for a single pair, the cross-site second derivative divided by eight is
$$
 C_{ij}(V)=\sum_\nu\mathrm{cof}(M_\nu).
$$
Only components with both sites active can contribute, and orthogonality removes distinct $\nu$. Thus $C_{ij}=\mathrm{cof}(J^{ij})$ on edges and zero elsewhere. No commutation of the hidden basis elements is required.

## 3. A leaf cannot hide spare capacity

At each step maintain the same cross blocks for the remaining graph, and only the inequalities
$$
 G_i(V)\preceq\sum_{j\sim i}J^{ij}(J^{ij})^\top
$$
in the positive semidefinite order. A remaining isolated site has zero budget and hence cannot occur in $V$. Choose a leaf $i$ with neighbour $j$ and put $J=J^{ij}$. For the simultaneous slices above,
$$
 \sum_\nu M_\nu M_\nu^\top \preceq G_i(V)\preceq JJ^\top,\qquad
 \sum_\nu\mathrm{cof}(M_\nu)=\mathrm{cof}(J).
$$
Whiten from the left by $J^{-1}$, writing $N_\nu=J^{-1}M_\nu$. Multiplicativity of cofactors, valid also for a singular right operand by polynomial continuation, gives
$$
 \sum_\nu N_\nu N_\nu^\top\preceq I,\qquad
 \sum_\nu\mathrm{cof}(N_\nu)=I.
$$
For every real $3\times3$ matrix $N$, write $S=(N+N^\top)/2$, $K=(N-N^\top)/2$ and $S_0=S-\mathrm{tr}(S)I/3$. Then

```math
 \|N\|_F^2-\mathrm{tr}\,\mathrm{cof}(N)
 =\frac32\|S_0\|_F^2+\frac12\|K\|_F^2.
```

Indeed $`\mathrm{tr}\,\mathrm{cof}(N)=((\mathrm{tr}\, N)^2-\mathrm{tr}(N^2))/2`$. So the summed trace of the cofactors is three while the summed squared norms are at most three. Equality forces every $N_\nu$ to be scalar. Writing $M_\nu=c_\nu J$ gives $\sum_\nu c_\nu^2=1$.

This exhausts $G_i(V)$ exactly. All terms using $i$ also use $j$ and together equal $D_{ij}\otimes A$ with $A=\sum_\nu c_\nu B_\nu$ of normalized squared norm one. At this point $A$ may still involve other active sites. That possibility must be removed before the theorem follows.

## 4. The joint coefficient closes the induction

The extra signed first derivative for this edge reads the selected nonzero coefficient multiplied by $\tau(A)$ on the remaining factors. Contributions not involving $i,j$ together are orthogonal to that measurement. Agreement thus gives $\tau(A)=1$. Since $`\|A\|_2=1`$, we have $`\|A-I\|_2^2=2-2\tau(A)=0`$, so $A=I$ on **all** remaining active and spectator sites.

Subtract $D_{ij}$ and delete $i$. The remainder has no factor on $i$. Hence mixed contributions to all remaining budgets and cross blocks vanish by trace orthogonality there. The budget of $j$ decreases by $J^\top J$ and all other remaining budgets and cross blocks stay unchanged. Every joint coefficient still required on a remaining edge is unchanged. Repeat to exhaustion. What remains acts only on the spectator. Conversely, such a term commutes with the candidate and every active probe, so the stated equivalence follows.

In fact for the **star** case no joint check is needed to conclude the weaker form stated in Section 1. Apply the leaf argument separately to every outer vertex in the original model. Each leaf contributes the full required budget at the centre when considered alone. To justify summing those budgets one must exclude an overlap between different leaves. If two leaves $i,k$ appeared in one term, then for a fixed basis index on all sites except $i,j,k$ its three-index array would have to be both $`J^{ij}_{ab}v_c`$ and $`w_a J^{kj}_{cb}`$ by the two leaf conclusions. Fixing $c$ with $v_c\ne0$ would express an invertible matrix as rank at most one. Thus the overlap vanishes. Isolated sites have no available budget. The centre is exhausted by the disjoint edges, leaving exactly the stated form. Sufficiency follows immediately from the formulas in Section 2.

## 5. A failed stronger claim

An initial attempt tried to delete the leaf **before** testing its selected coefficient. This fails. Although the removed $D_{ij}\otimes A$ has zero cross response between $j$ and another site $k$ (the simultaneous slices have rank at most one), it can supply the entire cross response of a second disjoint edge through $A$.

Take four active qubits, with no spectator. Set
$$
 D_{ij}=(X_iX_j+Y_iY_j+Z_iZ_j)/\sqrt3,\quad
 H_0=D_{12}+D_{23}+D_{34},\quad
 H_1=D_{12}D_{34}+D_{23}.
$$
Each normalized edge has squared norm one and an invertible coupling matrix. All first derivatives between singletons vanish. In the second derivatives the product supplies the same budgets and same two cross blocks as the disjoint end edges. A cross pair meeting both end edges has rank-one slices for that product and hence zero cofactor contribution. The middle edge has no mixed term with the four-body product since their active supports differ. Therefore the entire tables agree through second order, even though $H_1$ has a four-site term and zero visible end interactions. The extra signed derivative on either end immediately distinguishes them. This counterexample is about the first two derivatives. It claims no equality of all later records.

## 6. What one could test

In exact data, use the first two singleton derivatives to construct a candidate forest with invertible matrices up to signs, checking the full diagonal budgets. For each edge measure a selected entry of largest predicted magnitude with a joint output. The sign fixes the representative, and matching the predicted magnitude lets the proof above certify the full active dynamics. A mismatch falsifies this model. A hidden subsystem uncoupled from the active sites cannot be ruled out.

The extra coefficient count is sharp **among nonadaptive tests that add only individual first derivatives with singleton input and one prescribed pair output** to the singleton data through order two. Omitting an edge leaves a model with exactly that edge reversed. This changes no singleton records through order two and affects none of the other pairs' first derivatives. The statement also applies to a worst-case adaptive list of such entries by following the target's transcript. It does not bound general joint observables or later singleton coefficients.

The argument uses faithful normalized trace, exact derivatives, a trusted active Pauli algebra and autonomous finite unitary motion. Ill-conditioned couplings make whitening unstable. No finite precision guarantee, physical experiment or priority claim is asserted here.
