# Can the same motion write and check a count?

**Daniel John Murray · Bounded Observer R541 · Finite construction and limits**

[Selection theorem](Motion.md) · [Optimal protection](Balance.md) · [Code](record.py) · [Results](record.txt)

## 1. A count that moves with the question

Take one of the [cyclic orders](cycles.py) of the $M$ possible lists, each differing from the next by one position. Hold a pattern $T$ of thirteen hits fixed. Write $J_j(T)=|L_j\cap T|$. Supply a pointer with $k+1$ positions read modulo $k+1$. In position $j$ define its offset $b$ by

$$
 \mathrm{display}=J_j(T)+b\pmod{k+1}.
$$

When the ring advances from $j$ to $j+1$ the pointer adds the incoming flag and subtracts the departing flag. This link needs just those two flag values. The reverse link undoes the change. The offset stays constant. The [replay](record.py) verifies every edge against every pattern in both large rings, over sixteen million cases.

A precise quantum version uses orthogonal stable pattern projectors $F_T$ on the evidence. They may project onto a space of dimension greater than one. The evidence Hamiltonian $K$ commutes with these projectors. Let $D$ add $J_j(T)$ to the pointer controlled by the pattern and list. In coordinates before this change the generator is

$$
 K + \sum_b H_b\otimes |b\rangle\langle b|,
$$

where the omitted factors are identities. Conjugate by $D$ to obtain a **single time-independent Hamiltonian** in the physical display coordinates. The $H_b$ are scalar rings with a common hopping magnitude $w$, a common on-site value, and possibly different phases on the closing link. The display update on every edge is as above. Applying an offset-dependent phase on the closing edge requires one additional comparison of the displayed value with the correct count on the reference list. A general phase choice requires the modular difference. For the two phases below, equality suffices. This comparison uses that list's flags. It is a specified many-body coupling unless compiled into smaller operations.

No external hand advances the ring. The physical Hamiltonian supports amplitudes moving in both directions. The list and its current count can be read together at a stationary snapshot. There is no claim that a trajectory visits the lists as a classical deterministic tour.

## 2. The one-reference identity

Assume the full state is stationary. In each offset sector require a non-real phase around the ring. Conditional on any pattern and offset, the reduced list state commutes with $H_b$. By the [spectral criterion](Motion.md), every list then has probability $1/M$. This uses neither a prepared zero offset nor independence between offset and pattern. Even if there is coherence between different offsets, joint readings of list, pattern and display are diagonal in the offset coordinate after undoing $D$.

Only the reference list $L_0$ needs its count checked. Let $r$ be the probability of **both** being at this list and finding a mismatch. Let $f$ be the overall probability the display is wrong. Then

$$
 \boxed{f=M r}.
$$

In conditional language, the error rate at the reference is the error rate everywhere. It can be expensive to estimate when the reference occurs only once in $M$ on average. The result is a population identity. It assumes the reference comparison itself is reliable.

For the unrestricted scores in [Lists](Lists.md), let $s$ be the observed mean score of the display and $q$ the probability all thirteen batches are blank. Since the score lies between zero and one,

$$
 a+cq\le s+Mr.
$$

Thus $`s+Mr<a+c/20`$ implies accuracy above 97.5% for the full R540 rule, if conclusive signs are calibrated. This places one source of measurement error inside the dynamics. If the non-real phase is removed, a degenerate pair can form a standing wave with a node at the reference. Give this wave a wrong offset. Then $r=0$ but $f=1$. Mixing it with a correct flat preparation allows some visits to the reference and still no visible mismatches there. Its changed list histogram supplies a separate diagnostic.

## 3. Which physical records are assumed?

In the R539 example a hit is the projector on length-eight words whose prefix sums of $2z_i-1$ stay within $[-2,2]$ and finish at zero. These projectors commute with additive bare energy. They can control the pointer without reading the unknown sign. They do require access to those predicates. A supply of stable hit flags, or the couplings to compute them, is a resource. The counter is a separate instrument for checking evidence. It does not grant an earlier streaming reader access to discarded carriers.

The construction works on arbitrary frozen records. It does **not** select which pattern nature prepares. If the initial state has coherences between hit patterns, the controlled change of coordinates can change its reduced density matrix. The theorem concerns the specified commuting hit statistics. For the supplied mixtures of restricted batch states, the sign reader can act within each hit sector. No independence between unobserved labels is inferred.

The current display is a relation between the moving list and stable evidence. Its offset is a conserved quantity. A permanent register commuting with the separated evidence dynamics cannot at the same time predict the moving list in every stationary state. Conditioning on such a register still gives probability $1/M$ for each list. If a recorded label were always correct, its own probability $p$ would obey $p=p/M$. A read-and-freeze operation changes the physical dynamics or the conditions of the theorem. Blank archives and permanent copies remain resources.

## 4. Exact stationarity and how to test a departure

A finite model need not relax to a stationary state. In decoded coordinates let $\sigma_{T,b}$ be the subnormalized selector states conditional on the stable pattern and offset. Let $\gamma>0$ be the smallest within-sector level separation over all the rings and $`\|\cdot\|_2`$ the Hilbert–Schmidt norm. The total variation distance $\eta$ between the actual joint law and the law with the same $(T,b)$ marginal and independent uniform list satisfies

```math
 \eta\le \frac{\sqrt M}{2\gamma}\sum_{T,b}\|[H_b,\sigma_{T,b}]\|_2 .
```

In each energy basis the commutator multiplies every off-diagonal entry by its energy difference. Deleting off-diagonal entries therefore changes the matrix by at most the commutator norm divided by the gap. The remaining state reads uniformly. Taking the list diagonal is a contraction in this norm and its vector one-norm costs at most $\sqrt M$. The bound may be uninformative on large rings. A justified upper bound on $\eta$ changes the earlier inequality to $a+cq\le s+Mr+(M+1)\eta$ by comparing the ideal and actual score and reference event. Calibration of the commutator norm is extra information.

## 5. Time cannot be supplied by a slogan

For a single scalar ring $b$ with flat eigenvectors and simple spectrum, suppose a reader samples an arbitrary launch at independent ages drawn from a law $\nu$. Exact uniformity for **all** launches holds precisely when

```math
 \int e^{it(E_i-E_j)}\,d\nu(t)=0\quad (i\ne j).
```

This follows by testing superpositions of two energy eigenstates. Every eigenvector has nonzero entries at each list. For discrete ages the columns of sampled phases weighted by square roots of the probabilities are then orthonormal. At least $M$ ages are required. If the support fits in a time interval of width $D$, the closest pair within this ring forces $D\ge\pi/\gamma_b$ where $\gamma_b$ is its own smallest separation. A shorter arc cannot average to zero. A single age law that must serve every offset sector has the stronger bound $D\ge\pi/\gamma$ from the smallest separation among those sectors. Times here use $\hbar=1$. A finite sufficient law is the sum of independent fair choices of zero or $\pi/|E_i-E_j|$ for every distinct positive gap. Each unwanted frequency has a zero factor. This expensive construction assumes its own source of choices.

For the large odd rings, **no finite set of equally spaced, equally weighted times** can solve this exactly. The geometric sum condition would make all energy differences integer multiples of one scale. After removal of their mean, all energies would be rational multiples of one scale. In cyclic Fourier order the centered energies satisfy $e_{j+1}+e_{j-1}=2\cos(2\pi/M)e_j$. Some $e_j$ is nonzero. This would make $2\cos(2\pi/M)$ rational and hence an integer as a sum of roots of unity. The only possibilities correspond to $M=1,2,3,4,6$. The same obstruction applies to a continuous uniform time interval. The three-list exception in [Balance](Balance.md) has an exact three-time realization.

A stationary density, a time average, a single snapshot at a known launch age and repeated independent samples are different resources. No public record in the present construction establishes its own stationarity from one read. For background on equilibration times under other assumptions see [Short and Farrelly](https://arxiv.org/abs/1110.5759).
