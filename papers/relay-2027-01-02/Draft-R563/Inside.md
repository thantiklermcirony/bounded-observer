# Can a reader inside the network detect a failure of shared records?

**R563 · Finite mathematical model · Written proof for review**  
[Earlier criterion](../Draft-R562/Route.md) · [Reference sizes](Reference.md) · [Five doors](Response.md) · [Calculation](station.py) · [Output](station.txt)

Each link may preserve every letter while the network defeats any attempt to teach everyone one common alphabet. Here an observer at one site detects that obstruction by reading a binary position once. No map, trip counter, recorded routes or prepared pure internal register is needed. A known starting place, protected storage, local gates, classical routing and enough time are required. The alarm is reversible. Its occupation probability differs from the probability of ever visiting it.

## 1. The test

Take a connected undirected multigraph with $n$ ordinary sites, $q\ge2$ levels, unitary links and inverse transports on reversal. Let $H$ be the group of closed transports at home $r$. A full alphabet means $q$ perfectly decodable classical letters in one carrier, with the site known and route and duration forgotten. It exists exactly when all elements of H commute as matrices. Orthogonal message supports must be lines by dimension. The empty path and each return must preserve them. Conversely transport a simultaneous eigenbasis from home to each site. Comparing paths by reversal proves independence of the transported lines. Anticommuting Pauli matrices fail this test even though they commute up to phase.

Write $|U\rangle$ for row-wise vectorization without normalization. Define $\Omega=|I\rangle/\sqrt q$ for a carrier and its dual. Take two such pairs in dimension $D=q^4$. At home use

$$
 e=\Omega\otimes\Omega,\quad Q=|e\rangle\langle e|,\quad
 F(|U\rangle\otimes|V\rangle)=|UV-VU\rangle,\quad P=F^\dagger F/(2q).
$$

Bilinearity defines F. Its adjoint sends $E_{ab}$ to $\sum_i(E_{ai}\otimes E_{ib}-E_{ib}\otimes E_{ai})$. Hence $FF^\dagger=2q(I-|\Omega\rangle\langle\Omega|)$. Thus P is a projection of rank $q^2-1$ orthogonal to Q. Both are invariant under simultaneous changes of home basis acting by conjugation on both matrices. This uses matched dual registers. On two normalized returned pairs

```math
 \langle P\rangle_{U,V}=\frac{\|[U,V]\|_F^2}{2q^3}.
```

No larger effect on these same returned pairs can be silent on all commuting unitary pairs. Every bra in the support of a positive such effect is a bilinear functional vanishing on commuting pairs, hence factors through F by [the matrix unit argument](Reference.md). The effect is supported on P and bounded by P. This zero test answers a different question from estimating the cubic functional of R561.

## 2. One repeated step

Add a start site s and a bank of $m\ge1$ alarm positions. Only the first carrier moves through ordinary sites. The other three registers stay protected at home. Start and bank are attached to home, where all four registers are accessible. Use a direct sum of position blocks.

1. Erase position coherences. At s mix uniformly at its existing weight. At the bank mix uniformly over all $mD$ states at its existing total weight. Leave ordinary blocks alone. Call this orthogonal projection of operators $\mathcal D$.
2. With probability at least one half do nothing. Otherwise select one of the pulses below, each with fixed positive unconditional probability independent of the state.
3. Apply $\mathcal D$ again.

An ordinary edge pulse swaps its two sites, applying transport on the first carrier and inverse transport in reverse. For a self-loop mix a unitary and its inverse equally. A home pulse swaps the **whole pairs**. A launch pulse exchanges s and home only on Q. A readout pulse exchanges home and the first bank position only on P. Both act identically on their complements. Every pulse fixes positions outside its scope. Conditional exchanges are unitary before position dephasing.

Let $T=\mathcal D M\mathcal D$ be the step. The middle average M is a self-adjoint Hilbert–Schmidt contraction. Its half-idle weight makes it positive semidefinite in this inner product. Thus $0\le T\le I$ there. The channel is also completely positive, unital and trace preserving. These are distinct properties. Port randomization is realizable by a finite average of unitary shifts and phases.

Let $S_0,W$ denote the identity projections of start and bank. Begin with $S_0/D$. The internal state is maximally mixed. The probability at step k is $p_k=\mathrm{tr}(W T^k(S_0))/D$. Uniform equilibrium instead gives $m/(n+m+1)$ forever on every network. The preparation's entropy deficit from that equilibrium is $\log(n+m+1)$ nats. This time-homogeneous open stochastic model assumes a source of unbiased mixing, stable pulses and a final readout. It supplies neither a physical clock nor an isolated finite bath that can work forever.

## 3. First possible alarm

**If the alphabet exists then $p_k=0$ for all k. Otherwise $p_{4n+1}>0$, and this deadline is sharp.**

At home consider the span of $|U\rangle\otimes|V\rangle$ for $U,V\in H$. Launch supplies e. Closed trips multiply one matrix on the left. Pair exchange, launch rejection $I-Q$ and stalling preserve the span. For commuting H, P kills the entire span. This argument applies to every conditional history.

If H fails to commute, two fundamental loops of a spanning tree already fail to commute. In tree coordinates all tree links are identity and chord matrices generate H. The trips out along the tree, across a chord and back each cost at most $2n-1$ pulses. Launch succeeds with probability $1/D$. Take one loop, swap the pairs, take the other loop, apply the readout pulse. This string has positive weight and the commutator gives strictly positive conditional probability. Idle pulses fill any remaining time.

For sharpness take an identity path from home to the far endpoint and put two self-loops X and Z there, extended by identity if necessary. Before the first possible click a readout rejection acts as identity. A launch rejection only subtracts a multiple of e. Thus in every contributing product term both pairs must have made a nonidentity trip, each taking at least $2n-1$ steps. They require a launch, pair exchange and readout in addition. This works also for $n=1$.

A deadline for positive probability gives no guarantee of detection. An arbitrarily rarely pulsed essential edge defeats every fixed waiting time. Even with fixed pulse rates the law varies continuously at every finite k as noncommuting links approach commuting ones. An error in a gate or a stored state can cause false positives.

## 4. The price of a visible record

Let $\mathcal R$ be the least reducing subspace containing all of s for the position projections, pulses and port randomizing unitaries. Take the span of their words applied to the start space. Each ordinary edge carries its source fiber to its target fiber, so the ordinary rank is a common $h\le D$. A nonzero bank component generates the entire bank under its randomizing unitaries. Write R for the projection onto this subspace.

A fixed operator X of T lies in the range of $\mathcal D$. The sum of squared Hilbert–Schmidt differences from conjugation by each pulse, with the pulse weights, is zero by taking the inner product of X with $(I-T)X$. Thus X commutes with all pulses. It also commutes with position projections and port unitaries and is scalar at s. Commuting it through the generating words proves $XR=cR$ and likewise $RX=cR$. Conversely R is fixed. The Hilbert–Schmidt projection of $S_0/D$ onto the fixed space is therefore $R/\mathrm{tr} R$, by testing against every fixed X. Spectral convergence follows from $0\le T\le I$. For noncommuting H this gives

```math
 p_\infty=\frac{mD}{(m+1)D+nh}\ge\frac{m}{m+1+n},
 \qquad |p_k-p_\infty|\le\sqrt m\,\lambda^k,
```

where $\lambda$ is the largest eigenvalue below one, using the Hilbert–Schmidt norms of W and the initial state. When H spans the full matrix algebra, the returned pairs span D dimensions and $h=D$. Without mixing at s the initial weight $1-1/D$ outside Q stays trapped. Without pair exchange the second matrix stays proportional to the identity until a click, so P never fires.

**At every time $p_k\le m/(m+1)$.** This holds for any channel with the same positivity, symmetry and normalization on disjoint sectors of ranks $D,mD$. Compress $T^k$ to $S_0,W$ and divide the inner products by D, obtaining entries $a,b,b,c$ with $b=p_k$. Trace preservation and nonnegativity give $a+b\le1$ and $b+c\le m$. The quadratic form on $(m,-1)$ gives $0\le m^2a-2mb+c$. Substitution proves the bound. Uniform mixing on just the two sectors attains it in one step in the wider channel class. Deterministic exchange of equal sectors violates it and has a negative eigenvalue. Detailed balance alone is insufficient.

A desired occupation $1-\epsilon$ requires $m\ge(1-\epsilon)/\epsilon$. Here $m\ge(n+1)(1-\epsilon)/\epsilon$ suffices in the limit, and strict inequality suffices after some finite waiting time. This uses the same two-by-two positivity as the [middle wall](../R562-Middle-wall.md) applied here to time evolution. It assumes no spatial reflection axiom. [Lean](Volume.lean) checks the scalar inequalities and projector implications under stated algebraic hypotheses. The graph, channel, rank and convergence arguments remain written proofs.
