# Which parts are really neighbours?

**Daniel John Murray · Bounded Observer R428 · 30 December 2026 · Local working paper**

[Previous ambiguity](../Draft-R427/Choice.md) · [Exact rotations](Exact.md) · [Graph checks](trees.py) · [Output](trees.txt)

In R427 two diagrams with the fewest links agreed on every sequence of the measured operations and every wait. One could ask whether a two-step effect was available in one slot. That left the cost of a slot unexplained. Here the measurable distinction is the **order of a small response in elapsed time**. A chain and a star can predict a first-order and a third-order response to the very same question.

## 1. What the clock and the controls must do

Assume a finite graph on qubits. No coordinates, spatial metric, translation symmetry or propagation velocity are supplied. Suppose the observer has identified the singleton probes, including their local axes. This step requires physical evidence, for instance [the control test](../Draft-R427/Normalizer.md). Take Hamiltonians in the real linear span of all Hermitian one-site Pauli matrices and all two-site Pauli products on edges. Scalar energy offsets are immaterial.

For a time-dependent choice $H(u)$ through time $t$, write

```math
 L=\int_0^t \min_{a\in\mathbb R}\|H(u)-aI\|_{\rm op}\,du\le Jt .
```

A known bound on the integrated spectral radius after centering suffices for the upper bound on response. For attainability assume a drift-free, reversible device can run any one listed Pauli term by itself at strength $J>0$, with either sign and freely chosen duration. The same scaling holds with different fixed upper and lower strength bounds. No instantaneous free rotations, hidden extra couplers, ancillary levels or measurements mid-course. The clock, access assumptions and family of Hamiltonians are still inputs.

Fix a nonempty set $S$ of at least two sites in one connected component and a Hermitian Pauli product $P$ of exact support $S$. Let $s$ be the smallest number of sites **outside** $S$ needed to connect it. Equivalently, a smallest unweighted Steiner tree on those terminals has $|S|+s-1$ edges. Set
$$
 m=|S|-1+2s.
$$
Choose a root in $S$ and one singleton Pauli $B$ there anticommuting with $P$. The probe $C=iPB$ is a Hermitian unitary on exact support $S$. The measurable quantity is
$$
 R(U)=|\tau(C U^\dagger B U)|,\qquad \tau=2^{-n}\mathrm{Tr}.
$$
It is one normalized correlation. It does not require producing the operation $P$ as a single gate. Measuring the product against a common frame still requires access to the specified probes.

## 2. The waiting exponent

For $0\le Jt\le m\pi/4$ the best attainable response obeys

```math
 \boxed{\sin^m(2Jt/m)\ \le\ \sup_U R(U)\ \le\
 \min\{1,(2Jt)^m/m!\}.}
```

The upper bound holds for every time. In particular the leading order at short times is exactly $m$. The same $m$ is the shortest nonzero nested commutator length producing $P$, counted in elementary Hamiltonian terms. An exact rotation $U=e^{-i\theta P}$ up to a scalar phase requires and, under the synthesis conditions of [Exact](Exact.md), admits time of order $|\theta|^{1/m}/J$ for small $|\theta|$. These orders hold for fixed graph and target. For disconnected $S$ no response or nontrivial small rotation is possible.

### Lower bound on the number of terms

The commutator of two Pauli products vanishes unless they anticommute, in which case it is a nonzero scalar times their product. Starting from one site, each nonzero bracket with a singleton or edge can add at most one site or remove at most one site. An edge acting on just one occupied endpoint adds the other. With both endpoints occupied, a nonzero bracket requires different axes at exactly one endpoint and the same axis at the other, removing that other endpoint. Here “occupied” means the current matrix has a nonidentity factor there.

The union of all visited sites is connected. To finish on $S$, at least $|S|-1+s$ additions must have occurred and at least $s$ removals. This costs at least $m$ steps. Repeated visits cannot help. For a word of Hamiltonians alone the initial term can occupy two sites, costing one letter. Starting there gives the same lower bound on total letters. Arbitrary bracketings expand by the Jacobi identity into sums of nested ones without changing the letter count.

### Uniform bound including shaped pulses

Use the Heisenberg map $\Phi_t(B)=U(t)^\dagger B U(t)$ and generator $\mathcal L_u(B)=i[H(u),B]$. In the normalized Hilbert–Schmidt norm $\Phi_t$ is an isometry and $`\|\mathcal L_u\|\le2\min_a\|H(u)-aI\|_{\rm op}`$. Integrate $\dot\Phi_t=\Phi_t\mathcal L_t$ and iterate the resulting equation $m$ times. Every term of length less than $m$ has zero inner product with $C$ by the preceding count. The remainder is an ordered integral of $m$ generators with the earliest remaining evolution acting isometrically. Its norm is at most $(2L)^m/m!$ by symmetry of the scalar integrand on the time cube. This is an inequality for the exact motion. It remains valid for pulse sequences changing with $t$. For the target rotation the probe reads $|\sin(2\theta)|$. For an approximation within operator norm $\epsilon$ up to phase the reading changes by at most $2\epsilon$ by the triangle inequality. Thus the small-angle lower bound survives an error $o(|\theta|)$.

### Attainment with a single correlation

Start at the root. Add one site at a time along a smallest tree in parent-before-child order. Then remove every extra site by bracketing along its parent edge in child-before-parent order. The parent remains present. The removal multiplies the redundant factor by an equal Pauli and the parent by a different one.

Each addition and removal changes the parent's Pauli axis to either of the two other axes. A child gets an arbitrary axis upon addition. These choices can end with any specified axes at nonroot terminals by working backward from the final axes. The root starts at $B$ and must finish at a different axis, that of $C$ there. This can be done in any positive number of root changes, using a third axis for a two-step path and inserting back-and-forth pairs. The resulting $m$ brackets send $B$ to a nonzero multiple of $C$. For the separate Hamiltonian-word assertion start with the first edge itself, choose its axes freely and continue in the same order. This gives a bracket word on $P$ in $m$ letters.

Apply the pulses in the order that makes their Heisenberg actions follow the chosen path, reversing the physical time order of the path if needed. Give each duration $t/m$. At each change the desired Pauli branch picks up a factor of magnitude $\sin(2Jt/m)$. Every other branch has fewer than $m$ changes and is orthogonal to $C$. This proves the lower bound on the best response. The protocol makes no claim that the resulting entire unitary equals the target rotation.

## 3. An operational distance test

For two terminals separated by graph distance $d$, the measured exponent is $2d-1$. A distance can therefore be read from an optimized response order, relative to the available controls. This test differs from simply spreading a signal to a second site while keeping all intermediate factors. Here the intermediate factors have to disappear from the observed component.

In the [four-qubit example](../Draft-R427/Choice.md), the shared target $P=X_3$ in path coordinates becomes $X_3 X_4$ on two leaves of the star. The common probe $B=Z_3$ stays $Z_3$ under the coordinate change. In the path proposal the singleton control directly gives $|\sin(2Jt)|$. In the star proposal the extra site is the centre, so $m=3$. Even allowing arbitrary shaped pulses within the stated budget the response cannot exceed $(2Jt)^3/6$.

At $Jt=0.1$ the path permits a response above $0.198$ and every star control stays below $0.00134$. A response confidently above the latter rules out that star model. A small observed response from a limited search cannot rule out the path. The argument assumes the same probe can be prepared and read, and that the physical time and control budgets have been established independently of the disputed diagram.

The measurement resolves a question about **available interventions**. With the same ten shared operations alone and no extra evidence, [R427](../Draft-R427/Choice.md) still applies. This is a conditional distance in the graph of allowed controls. Nothing here fixes a dimension of physical space or a universal propagation law.

## 4. What is shared with earlier work?

The integer here already occurs in digital parity synthesis. [Vandaele, Martiel and Goubault de Brugière, Section 4.1](https://arxiv.org/pdf/2104.00934#page=10) give $2|V_T|-|S|-1$ for a parity tree, where $|V_T|=|S|+s$. Toggling a vertex adjacent to a present one describes precisely the support move in the commutator argument. [Arenz and Rabitz](https://arxiv.org/pdf/1710.02579#page=7) use growth and removal for control of qubit networks. [Clinton, Bausch and Cubitt](https://arxiv.org/pdf/2003.06886#page=24) study exact small-angle pulse decompositions. The general relation between bracket depth and control cost is part of sub-Riemannian geometry. See [Bulchandani and Sondhi](https://arxiv.org/pdf/2106.08324#page=8).

Within this programme [R399](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/relay-2026-12-30/Draft-R399/Message.md) distinguishes operator spread from delivering a signal to a different single site with the unused sites maximally mixed. Its order $2d$ requires removing the source factor as well. Keeping both endpoints here costs $2d-1$. The contribution under study is how the same count applies to arbitrary target supports, a bounded analog response and the physical ambiguity in R427. No priority claim is made.
