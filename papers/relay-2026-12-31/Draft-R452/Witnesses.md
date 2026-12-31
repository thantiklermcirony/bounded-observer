# One source and two witnesses inside the same finite device

**Daniel John Murray · Bounded Observer R452 · 30 December 2026 · Written proof for review**

[Source](Stack.md) · [Earlier relay bound](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R451/Relay.md) · [Small examples](source.txt) · [Larger examples and failure test](diagnostics.txt)

## What changed

In R451 an outside rule injected flips into a relay. Here a single finite Hamiltonian generates the source signal, the first detector's response and the second detector's response. The initial state is a product. Nothing chooses when the detectors interact. The source can be measured separately at the end. This lets us ask whether one part of the apparatus agrees with the others.

For this question a **single** source slot suffices. This choice can reproduce the first arrival law in a limit. It cannot store a count of two. The guarantee below deliberately asks about a first event.

## Finite construction

Take $r\ge1$ detectors, each a finite pointer. At stage $i$ let $J_i$ have energies $M_i+\pi j$ for $0\le j\le 2M_i-2$. The squared components of its ready vector $u_i$ in this eigenbasis are the probabilities of the sum of two independent integers uniform on $0,\ldots,M_i-1$. Take positive components. Write
$$
 P_i=|u_i\rangle\langle u_i|,\quad Q_i=I-P_i,\quad A_i=Q_iJ_iQ_i,\quad W_i=M_i+2\pi(M_i-1).
$$
The sign projections $\Pi_\pm$ are the two $X$ eigenspaces on the qubit. The laboratory Hamiltonian is
$$
 C=\Pi_+ A_1+\Pi_- J_1+
 \sum_{i=1}^{r-1}(P_i A_{i+1}+Q_i J_{i+1}).
$$
Products on separate factors denote tensor products with identities suppressed. A detector reads lit on $Q_i$. The only directly driven component is the port. Attach the source in [Stack](Stack.md) with one slot and bandwidth parameter $M$. Launch in $|+\rangle\otimes u_1\otimes\cdots\otimes u_r\otimes\Omega$. This state is a free energy eigenvector, above the joint free ground by $\pi(M-1)$. The coupling has zero initial expectation. With no intermediate inspections the total energy expectation stays constant. The free width of the laboratory is at most $\sum_i W_i$. Only the first term changes under conjugation by $Z$, hence $`\|[C,Z]\|=\|J_1-A_1\|\le W_1`$.

## A readable interval

Fix $`0<T\le t\le1`$. Test any finite sequence of individual detectors at times in $[T,t]$, using ideal projective reads. At $t$ read the source length and its coordinate if occupied. Define $B$ to mean the source reports a coordinate in $[0,T]$, and $D$ to mean some detector read blank. Let

```math
 E=4\sum_{i<r}W_{i+1}/M_i,\qquad S=\sum_i1/M_i,\qquad
 B_0=2E^2+4\lambda(1+3\pi)S,\qquad \delta=\delta_M(W_1).
```

Then
$$
 \left|\Pr(B)-(1-e^{-\lambda T})\right|\le\delta,\quad
 \Pr(B\cap D)\le B_0+\delta,\quad
 \Pr(\text{empty source and any light})\le\delta .
$$
For an early mark and all lights the direct lower bound is $1-e^{-\lambda T}-B_0-\delta$. The probability inequalities may be clipped to $[0,1]$.

**Proof.** In the stopped comparison the first event at $s\le T$ is followed by no further flips. The R451 relay proof compares this actual detector state first to the product of free $J_i$ trajectories and then to its projection onto the lit spaces. For $x=T-s$ its conditional probability of any blank is bounded by

```math
 2E^2+2\min\{1,((1+3\pi)S/x)^2\}.
```

Only the first uninterrupted dwell enters this bound. Here its length before $T$ is exactly $x$. The subdensity of $x$ is $\lambda e^{-\lambda(T-x)}\le\lambda$. Integrate using $\int_0^\infty\min(1,(a/x)^2)dx=2a$. With no event the initial laboratory vector is fixed, so it never lights. Store the results of the supplied inspections coherently. They commute with the port flip, so the variation bound in Stack is unchanged regardless of their number. Apply the joint estimate once to each stated event, including the joint success event directly. No tail term occurs because the comparison already stops after the first arrival.

For $r$ fixed, choose $M_i=L^{r+2-i}$ and $M=L^{r+3}$ with integer $L\ge2$. Both $B_0$ and $\delta$ are $O_{\lambda,r}(L^{-2})$. This gives a quantitative family at finite resource cost for every nonzero tolerance. The detector dimensions multiply, and the source has $4M-2$ levels. The free energy above its ground grows as $\pi(M-1)$. This particular scaling is sufficient. Its optimality for this single-alarm problem is open.

## A check requiring no calibrated time coordinate

One may inspect the detectors simultaneously at **any** terminal time $T\le t\le1$ and read only the source's empty or occupied sector. The same proof with $T$ replaced by $t$ gives
$$
 \Pr(\text{occupied and some blank, or empty and some lit})
 \le B_0+\delta .
$$
The two failures form one event, so only one approximation error is paid. Neither the occupation projector nor the pointer projectors depend on $t$. The same fixed apparatus works for every such choice. This statement is uniform in the choice of one endpoint. It does not assign simultaneous values to incompatible experiments. Resolution of a particular arrival time would require a calibrated readout.

## A way to break it

Read the source itself for emptiness $n$ times during $[0,t]$, equally spaced. Along the all-empty branch the private system starts each step empty. The free dynamics preserves that sector. The interaction on this sector has norm $`\|g\|`$. On each interval the conditional probability of first leaving it at the next check is at most $`(t\|g\|/n)^2`$ by the integral equation. Hence the probability of ever seeing an occupied slot is at most $`t^2\|g\|^2/n`$. The same initial source can look silent if repeatedly inspected. These tests disturb the source. Their number is outside the commuting laboratory read guarantee.

The pure preparation, choice of interaction, final inspection and any extra read memories have a cost outside the proof. The time-independent model supplies no thermodynamic reset. The construction explains how records can agree within the specified dynamics. It does not establish that every finite physical system must generate these arrivals.

## Reading the simulations

The small sanity check in [source.py](source.py) uses two **three-level** detectors with energy offsets 12 and 2. The offset 12 changes the spectrum without changing the size of the first pointer. The larger test in [diagnostics.py](diagnostics.py) varies the triangular pointer parameters themselves, including a setting with $M_1=12$, which has 23 levels on that pointer. It holds the source profile at $M=96$ for the last three comparisons. A better conditional response at fixed source budget can accompany a worse match to the target timing distribution. The simulations compare instrument outputs. A physical interpretation as a change to an underlying event rate would require an independent model of the readout.
