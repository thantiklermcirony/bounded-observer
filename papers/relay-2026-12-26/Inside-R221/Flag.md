# A detector that writes its own decision

**Daniel John Murray · The Bounded Observer · R221 · Analytical draft**

[Guide](README.md) · [One contact](Leakage.md) · [Parallel bound](Tags.md) · [Shared bosons](Shared.md) · [Finite clock](Clock.md)

The contact calculation gives probabilities at a time. Who actually writes the answer? Here a finite observer launches its probes, accumulates a changing flag, and transfers that flag to a separate record. One time-independent Hamiltonian runs throughout. The early coupling and any later return of the signal or the clock must be counted.

## 1 · The decision problem

Assume the Hamiltonian of [Leakage](Leakage.md) with $r_A=\dim A=n$. The two classes have $`r_B<n`$ or $r_B\ge n$. For uniform time estimates take a bounded norm class, with a positive lower bound on the contact and first $n-1$ links of the two cyclic chains in the second class. The device uses a common preparation and calibration bounds. It does not know the link values or the internal chain bases. Let $k=4n-2$. For all sufficiently small $t>0$ there are uniform constants $a>0,t_0>0$ with $q_n(t)\ge a t^k$ up to $t_0$ in the second class.

Let $T$ be the requested write deadline and $`H_*\ge T`$ any finite last reading time. The reader begins in a blank state distinct from either completed answer. An unfinished record counts as failure. For each $0<\epsilon<1/4$ the following is attainable for $`0<T\le t_0`$.

* From time $T$ to $`H_*`$, at **any one inspection** during undisturbed autonomous evolution, the correct record has probability at least $1-\epsilon$.
* The low-rank class can never produce a false positive, including while the detector is still writing.
* The signal cost is $m=O(T^{-k}\log(1/\epsilon))$ particles. A shared bosonic realization also uses $m$ local reference particles. The clock needs bandwidth $O(T^{-1}\log(1/\epsilon))$ and $`O((H_*/T)\log(1/\epsilon))`$ positions. Constants may depend strongly on the contact class and on $n$.

This is an upper bound for the autonomous machine. The sharp lower bound in [Tags](Tags.md) concerns a single parallel channel interrogation. The added reader couples during evolution. We do **not** import the parallel lower bound as a universal bound for interacting machines. The time window may extend far beyond the validity of the small-time approximation. The guarantee concerns one reading at any time in that window. Repeated invasive monitoring changes the problem.

## 2 · An exact changing flag

First use the bare signal and reference dynamics $D$ of [Shared](Shared.md). Denote the accessible certificate projector by $P$, tensored with identity on the hidden modes. One can instead use the indexed version in [Tags](Tags.md) with $P$ controlled on the set of locally absent labels. In either case $P$ annihilates the launch. Add a blank bit $F$ initialized to 0 and define

$$
 U=(I-P)\otimes I_F+P\otimes X_F,\qquad
 D_F=U(D\otimes I_F)U^\dagger ,
$$

where $X_F$ swaps the two logical values. These are fixed matrices. The launch is unchanged by $U^\dagger$, so the evolved state is exactly $U(|\Psi_t\rangle|0\rangle_F)$ and its probability of flag 1 is the bare certificate probability. This uses the dressed dynamics at every instant. Inserting a projective measurement at each crossing would not justify this formula.

The transformation leaves the hidden Hamiltonian unchanged. It also commutes with the bare, number-preserving, colour-independent spatial Hamiltonian of the laboratory. The only changes are at the boundary. In a hopping term that moves a particle out, the laboratory annihilator becomes $U a_{j,c}U^\dagger$ paired with the unchanged hidden creator. The reverse is its adjoint. This prescription uses only accessible occupation, colours, reference and flag to modify the laboratory end, with the same rule for every boundary direction. It does not require a coupling to an interior hidden site. It preserves number, spectrum and total energy of the isolated dressed source relative to its own time-independent generator. The passive signal description alone no longer gives the physical laboratory state after tracing out the bit.

Write $\eta_b(t)$ for the probability that this changing bit is wrong under class $b$. Throughout evolution $\eta_0(t)=0$ because every instantaneous map in that class has deficient rank. For $m\ge2n$ and $`0<t\le t_0`$, (2) gives

$$
 \eta_1(t)\le n\exp\left[-m a t^k/(2n^2)\right]. \tag{7}
$$

This is not yet a durable record. The physical flag can change back. A rank loss at a single later time in class 1 must not be confused with the hypothesis of too few directions at **all** times.

## 3 · A second system acts on the flag

The independent [clock construction](Clock.md) supplies a tridiagonal Hamiltonian $J$ on a line, a starting state $|0\rangle$, a gate edge from $d-1$ to $d$, and a parameter $l$ divisible by four. Let $\chi(t)=e^{-iJt}|0\rangle$. The only other system is a three-state memory with distinct orthogonal labels blank, 0 and 1. Let $W_0,W_1$ swap blank with the corresponding label, leaving the other label alone.

Add $D_F$ to the clock generator. On just the forward gate edge replace the identity on flag and memory by

```math
 W=\sum_{j=0}^1|j\rangle\langle j|_F\otimes W_j ,
```

with adjoint on the reverse edge. Both terms are present from the start. This specifies the entire Hamiltonian, with no conditional action by an outside agent.

To bound the error under class $b$, compare to a fictitious autonomous system in which the edge always uses $W_b$. In this comparison the source evolves independently, and a basis change applying $W_b$ to every position $j\ge d$ removes the gate. The memory is therefore correct on the portion of the clock at $j\ge d$. Its failure amplitude norm is $`\|\Pi_{<d}\chi(t)\|`$. The two Hamiltonians differ only on the gate edge, only for the wrong flag. Duhamel's integral identity for the difference of propagators, evaluated on the **comparison** state, gives

```math
 \|\Psi_{\rm actual}(u)-\Psi_{\rm ideal}(u)\|
 \le 2\|J\|\int_0^u
 \| \Pi_{\{d-1,d\}}\chi(t)\|\,\sqrt{\eta_b(t)}\,dt . \tag{8}
```

Here the edge block has norm at most $`2\|J\|`$ on its two endpoints. The comparison factorizes between source and clock with memory, so the two norm factors multiply. This step counts backreaction of the actual reader. It requires no independence assumption after interaction. Under class 0 the two evolutions coincide identically.

## 4 · Early, useful and late interaction

Take $l\ge 12$ a multiple of four. From [Clock](Clock.md) we have $`\|J\|\le C l/T`$ with $C=8\pi+1$. Put $\alpha=1/(12eC)$ with $e$ Euler's number. The following bounds hold on the gate norm in (8).

* For $0\le t\le\alpha T$ it is at most $4^{-l/3}$.
* For $\alpha T\le t\le T$ use the bound one. In this range the source error amplitude in class 1 is at most $\sqrt n\exp[-m a(\alpha T)^k/(4n^2)]$.
* For $`T\le t\le H_*`$ the gate norm and the unfinished comparison amplitude are each at most $(T/(8t))^{l/2}$. No bound on source accuracy here is needed.

Integrating to any $u$ in the holding window gives the total failure amplitude bound

$$
 8^{-l/2}+2Cl\left[\alpha 4^{-l/3}
 +\sqrt n e^{-m a(\alpha T)^k/(4n^2)}
 +\frac{8^{-l/2}}{l/2-1}\right]. \tag{9}
$$

Choose $l$ a sufficiently large constant times $\log(1/\epsilon)$ rounded up to the next allowed integer, then $m$ a sufficiently large constant times $T^{-k}\log(1/\epsilon)$ rounded up and at least $2n$. The expression is then below $\sqrt\epsilon$. The construction proves section 1. The conservative constants are not apparatus specifications. For example $\alpha^{-k}$ is already large at small $n$. The bound avoids a factor growing with $`H_*/T`$ in the particle cost by controlling the integral of the late gate amplitude.

The three-state memory itself is an independent physical output. Another device can couple to it. The same edge construction can write any fixed number of further blank registers on adjacent links. For $j$ writes place the last edge at $d$ and the first at $d-j+1$ with $l\ge6j$. Then the earliest endpoint is at least $l/3$. The estimates remain valid with at most a factor $j$ on the gate error. Alternatively the first record can control a later copier when it is sufficiently stable, with the interface conditions of [Hold section 10](Hold.md). Predictions for arbitrary later uses require accounting for those couplings.

## 5 · The price hidden in the apparatus

The clock can be a single particle on a finite line. Logical flag and memory states can each be represented in a fixed one-excitation subspace. All gates preserve these numbers. The clock with controlled edge alone is unitarily equivalent to $J$ with spectator degrees of freedom. Add a constant $`\|J\|`$ to this term and a carrier above $`\|H\|`$ per signal particle to make the sum bounded below by zero. A constant carrier on references is allowed. No large negative-energy cancellation is required. With fixed bounded single-particle Hamiltonians, the total occupied energy width is bounded by $`2m\|H\|+2Cl/T`$. The upper bound grows with resources.

The statement that one contact suffices concerns the hidden interface. The dressing may require simultaneous access to many particles, an exactly matched internal symmetry, and high precision on a large occupation space. It does not supply a bounded-degree local microscopic implementation of that projector. The shared construction holds the number of source modes fixed at fixed $n$ and fixed hidden system. Increasing $m$ increases their occupation, the collective operator norm and preparation cost. The clock size and bandwidth also grow. There is no single fixed finite machine for arbitrarily short deadlines or unbounded holding times. The inputs include prepared blanks, a synchronized launch, a direction of operation and a chosen duration scale for the clock. No externally timed intervention is needed once the preparation is released.

[Failure tests](Failure.md) quantify false certification from broken symmetry and a locality obstruction. These assumptions determine where the construction can and cannot be used to infer physical laws.
