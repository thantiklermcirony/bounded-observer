# What a finite quantum source must supply through one contact

**Daniel John Murray · Bounded Observer R454 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Earlier theorem](../Draft-R453/Main.md) · [Prior work](Context.md)

Suppose a small system in contact with its surroundings looks as though fresh disturbances arrive at every moment. How much private memory must a closed finite device carry to reproduce that appearance? How fast must the part touching the system move? We can ask both questions even when the rest of the laboratory is arbitrarily large and fast.

## 1 · Comparison

Fix a finite port $P$, duration one, $\hbar=1$ and a time-independent Lindblad generator $\mathcal L$ on the port. The laboratory attaches any finite memory $L$, prepares any state on $P\otimes L$ and chooses a constant Hermitian generator $C$. Its admissibility condition is

```math
 b_P(C)=\min_{D=D^\dagger}\|C-I_P\otimes D\|\le W .
```

By [Speed](Speed.md) twice this number is the maximum instantaneous commutator norm for a unit-norm observable on the port and an auxiliary reference. A finite clock or controller can be included in the laboratory. The cost does not bound the speed of the memory on its own.

The target evolves by $-i[C,\cdot]+\mathcal L\otimes I_L$. The alternative has a private finite source, free Hamiltonian $H_B$ and Hermitian interaction $V$ on port and source, and evolves by $C+H_B+V$. Identities are suppressed. The same design, including the same initial source state independent of the laboratory, must serve every setting at a given $W$. Each trial starts afresh. A supplied fixed port drift may be included in $V$. No intermediate operation or external reseeding is available.

Accuracy is a worst-case error $\le\epsilon$ in every final binary probability. In the **laboratory test** any final laboratory effect is allowed. In the **reported test** one fixed measurement on the source must also report a jump count and rounded ages for the centered representation in [R453](../Draft-R453/Rate.md). Laboratory questions and acceptance may depend on the report. Ignore jump labels. Use $q=2M-1$ equal circular bins, rounded to the nearest cell, with $M=\lfloor cW\rfloor$ for sufficiently small fixed $c>0$ and sufficiently large $W$. The count can be truncated above the fixed $J$ chosen in the lower proof, with an overflow flag. This is an extra physical reporting requirement. An unobserved generator alone does not specify observed jump records.

Measure private dimension $m$, initial rank $r$, coupling $`g=\|V\|`$, spectral half-width $`K=\min_{\lambda\in\mathbb R}\|H_B+V-\lambda I\|`$, and

```math
 b_s=\min_{F=F^\dagger,\ [I_P\otimes F,V]=0}\|H_B-F\|
```

where $F$ acts on the source alone. The last cost ignores free terms commuting with the interaction. All costs refer to the chosen split of the device into free motion and interaction. All private registers count.

## 2 · Result

Let

```math
 R=\max_{\|u\|=1}-\mathrm{tr}\left[P_u(\mathcal L\otimes I)(P_u)\right],\qquad
 T_j=\Pr\{\mathrm{Pois}(R)>j\}
```

where $P_u=|u\rangle\langle u|$ on port and a copy. Fix $R>0$, $k\ge1$ and $`T_k<\epsilon<T_{k-1}`$. As $W$ tends to infinity,

| Required resource | Lower bound | Achievable order on a finite source |
|---|---|---|
| Private dimensions, laboratory test | $mr=\Omega(W^k)$ | $m=O(W^k)$ with pure preparation |
| Private dimensions, reported test | $m=\Omega(W^k)$ even with mixing | $m=O(W^k)$ |
| Half-width, either test | $K=\Omega(W)$ | $K=O(W)$ |
| Coupling, either test | $g=\Omega(\sqrt W)$ | $g=O(\sqrt W)$ |
| Source contact, either test, if $g=O(\sqrt W)$ | $b_s=\Omega(W)$ | $b_s=O(W)$ |

One unrestricted finite source family attains all the upper orders together. The lower bounds already apply to laboratories that include the specified line probes below, with fixed local dimensions and nearest-neighbour terms. At the optimal coupling order the block of $[H_B,V]$ linking ready and departed states also has necessary and achievable order $W^{3/2}$ by [Contact, section 5](Contact.md). The memory bounds permit distributed terminal measurements. **One fixed probe with a local binary readout and a variable energy offset suffices for the last three lower bounds.** It can depend on the law and the chosen accuracy. It uses a growing range of settings, with one common source across them.

For example, $R=1$ gives $T_1=1-2/e$ and $T_2=1-5/(2e)$. A tolerance of 0.10 lies strictly between them. Doubling $W$ then quadruples the polynomial scale of the pure memory requirement. This does not fix a dimension ratio for any two particular devices.

## 3 · Proof and dependency map

1. [R453](../Draft-R453/Cap.md) centers the jumps, limits the private record depth and controls the missing tail. [Speed](Speed.md) removes all laboratory memory-only terms in a common rotating frame. The finite approximation uses endpoint estimates, so it remains uniform even if that frame rotates rapidly. Rounding a continuous report cannot increase the probability error. The free width of the resulting source is $O(W)$, which bounds $2b_s$ from above by a scalar shift.
2. [Line](Line.md) constructs a constant nearest-neighbour detector. Old and new records travel through the same sites. Averaging over the event times controls returns and collisions in the highest reachable particle sector. With fixed test counts $k$ through $J$ the loss is $O(1/M)$. Choose $J$ so that $\Pr(k\le N\le J)>\epsilon$ for $N\sim\mathrm{Pois}(R)$. Choose $c$ so the contact cost, at most $`3d\,2\pi(q-1)+\|H_0\|`$ without detuning, fits $W$.
3. [Read](Read.md) gives the rank cost by excluding the simulator's laboratory support. When reports are required, a common Fourier measurement on the line replaces the support test. A bound on the number of compatible reports gives the mixed-state result. The proof uses disjoint time windows at fixed radius in bin units. The radius can be chosen large using the slack above $\epsilon$ before increasing $W$.
4. [Contact](Contact.md) fixes the line length once using $1-e^{-R}>\epsilon$. An offset changes every departed sector by the same energy. The target still has a positive departure margin. An average over real settings bounds how much of the response a finite source can supply using only its contact. Conservation and the [R452 integrated bound](../Draft-R452/Supply.md) give the other two energy costs.
5. [SiteSource](SiteSource.md) realizes the upper construction by nearest-neighbour couplings with a bounded number of states per site. On the full spin space it still attains the coupling and contact orders, with a pure launch. On the conserved sector it realizes the original dimension and width exactly. The full tensor product instead has exponentially many states and quadratic width in this encoding. Even arbitrary local changes outside the encoded sector cannot remove its quadratic width while preserving the specified matrix elements.
6. [Digits](Digits.md) changes the encoding. For each fixed integer $t\ge2$ the same finite source can be implemented at suitable resolutions with $O_t(W^{1/t})$ sites and $O_t(W^{1+1/t})$ full width, including the unused states. Unequal digit sizes can lower the width exponent to $1+1/(2^t-1)$ with more sites asymptotically. The local dimension depends on $t$. This improves the exponent without establishing a linear full-width construction at fixed local size.

## 4 · What remains

The model takes the effective law, port, time, launch and available observations as inputs. A line is one sufficient experimental arrangement. No spatial metric, causal cone or universal microscopic dynamics has been derived. Couplings grow with resolution. Preparation and decoding are supplied separately, and their duration and work are not bounded here.

The findings leave open the exact threshold cases, mixed unreported exponent, readout restrictions, optimal full-space cost for other encodings, and which actual reservoirs can satisfy the additive target under interventions. [Contact](Contact.md) gives a way to challenge the last assumption using a calibrated grid of offsets. The calculations here are synthetic. The paper proof, including the analytic and many-particle steps, awaits independent checking.
