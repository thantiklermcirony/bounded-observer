# Five qubits beat the free-motion equilibrium bound

**Daniel John Murray · Bounded Observer R424 · 30 December 2026 · Constructive comparison for review**

[Equilibrium bound](Symmetry.md) · [Global pairing](Pairing.md) · [Full Hamiltonian](five.py) · [Output](five.txt)

Can the equal-density obstruction fail without using the enormous configuration permutation of [Pairing](Pairing.md), exact timing or an exact signal? **Yes.** Five qubits suffice for a strict separation. The difference is already visible with three-body occupancy controls on the particle side.

## 1. What is held fixed

Put a certain particle at zero. Fill sites $1,2,3$ independently with probability $p$. Additional inert sites to the left can have the same density $p$. There is no hopping to the left. This is the equal-density reference conditioned on occupancy at zero. A fifth qubit, initially zero, registers every net transfer across the cut between zero and the three sites. Read its complement. On this preparation the flag equals one exactly when site zero is empty. This is the same net-gain question as the marked read at $x=0,D=1$. No permanent label tracking the identity of a particle is required. The flag stores the answer itself.

Compare the same signal bands $|d|\le1/8$ and $|d-1|\le1/8$ throughout the final quarter of the run. In the order-preserving free model the error on the low band alone is at least $\min(p,1/2)$ by [Symmetry](Symmetry.md). The device below gives worst one-visit error under $0.22$ at $p=1/4$ and under $0.45$ at $p=1/2$.

We change the dynamics. In particular the star permits occupation-dependent transfers and is outside the free nearest-neighbor line. There are three common terms and one local signal term at the central site. This permits **four** terms there, one more than the strict degree limit used in [Flow](../Draft-R423/Flow.md). Each term touches at most four qubits. No claim of optimality over interacting devices or vanishing error with size is made.

## 2. A controlled exchange

Let $n_i$ indicate occupation, and $s_i^+,s_i^-$ create and remove a single hard-core particle. For each cyclic triple $(i,j,k)$ of $(1,2,3)$ put
$$
 a=(1/2,\ 1/2+1/(2\sqrt2),\ 1/2-1/(2\sqrt2)),\qquad
 f_i=a_i(1-n_k)+(1-a_i)n_j.
$$
All $a_i$ lie in $[0,1]$. With flag flip $X_f$, use the dimensionless generator
$$
 H_d=d n_0+g X_f \sum_i f_i(s_i^+s_0^-+s_0^+s_i^-),
 \qquad g=1/\sqrt{12}.
$$
Group contributions by the unordered pair consisting of destination and controlling site. This gives three common terms on sets $`\{0,f,i,j\}`$, each of norm at most $2g$. Multiplying by $J/4$ gives incident strength at most $`(J/4)(9/8+6g)<J`$. Time below is in units $Jt/4$. The signal is affine, on one qubit, and lies one common interaction from the readout.

In a sector with zero occupied and $k$ particles on the three other sites, the transfer block to zero empty takes the following form, ignoring its common factor $g$ and the flag flip.

* At $k=0$ it is the column $a$, of norm one.
* At $k=1$, if site $j$ is occupied, only the destination $i$ whose next cyclic site is $j$ has amplitude one. The three destinations as unordered occupied pairs are different. The block is a permutation.
* At $k=2$ it is the row of entries $1-a_i$, indexed by the missing site, again of norm one.
* At $k=3$ no transfer is possible.

Every nonzero singular value therefore equals one. Conditional on $k$, the launch on the right is uniform over that sector. The average coupled fraction is
$$
 F_3(p)=(1-p)^3+3p(1-p)^2+p^2(1-p).
$$
It equals $57/64$ at $p=1/4$ and $5/8$ at $p=1/2$. In each coupled mode the Hamiltonian reduces to the same two-by-two matrix as in [Pairing](Pairing.md). All remaining launch vectors stay on the original side. The exact probability of flag one is

```math
 F_3(p)\,\rho^{-2}\sin^2\big(\pi u\rho/2\big),
 \qquad \rho=\sqrt{1+3d^2},\quad
 u=\frac{Jt}{4t_*},\quad t_*=\pi/(2g).
```

## 3. Uniform margins

Choose $`JT/4=8t_*/7`$, so $6/7\le u\le8/7$.

* On the low band, $1\le\rho\le\sqrt{67}/8$, so $|u\rho-1|\le0.17$. Since $\sin^2(\pi u\rho/2)\ge1-(0.17\pi/2)^2$, the probability of failure is at most $1-F_3(p)(64/67)[1-(0.17\pi/2)^2]$.
* On the high band, $\sqrt{211}/8\le\rho\le\sqrt{307}/8$, so $|u\rho-2|\le0.51$. The probability of failure is at most $(64/211)(0.51\pi/2)^2$.

Substitution, even with $\pi$ replaced by $22/7$ in the error bounds, proves both claimed strict improvements. The [calculation](five.py) constructs the three interactions, checks the full 32-dimensional evolution, tests both sides of the bands and verifies these last rational margins.

## 4. Why this distinction matters

In the absence of conditioning, the uncolored equal-density ensemble is stationary under the particle dynamics with the flag removed, since the Hamiltonian preserves total number. Conditioning on occupancy at zero changes the reference state. The nonlinear dependence of hopping on the other occupations lets the machine use that preparation more efficiently for the selected question. The dynamics is still linear in the quantum state. This example retains a finite uncertainty interval, a distant flag in the sense $D=1$, and a local budget. It does not address long-range transport, the cost of preparing the conditioned input, repeated invasive tests or a permanent record.
