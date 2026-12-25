# Can a message reveal what the conserved readings leave out?

**R167 · Same entire equilibrium family, different first arrivals**

[Overview](README.md) · [Three directions](Edge.md) · [Motion comparison](Twin.md) · [Code](route.py) · [Results](route.txt)

Three internal spin directions survive a strong equilibrium test. Must messages between the systems carrying those spins travel in the same geometry? Even **all** the conserved additive means, all equilibrium preparations and their complete directional responses can agree while the first arrivals disagree. One extra family of observations finds exactly the missing contact graph in a specified class.

## 1. Fix the carriers and allow one local interaction per tick

Use $n$ two-level factors, with the same convention for the three Pauli matrices $X,Y,Z$ on each. The three collective observables are sums of the corresponding one-site matrices. Suppose every allowed two-site unitary preserves all three collective sums exactly. Which interactions can it perform?

On the pair, conservation of the sum of $Z$ preserves the two extreme lines $00$ and $11$ and the middle plane. Commutation with the sum of $X$ takes the vector $00$ to the symmetric sum $01+10$ with the same eigenphase. Applying the same argument to $11$ identifies both extreme phases. The orthogonal singlet line is invariant by unitarity and has its own phase. With $S$ the swap and $P_\pm=(I\pm S)/2$, all possibilities are

```math
e^{i\phi_+}P_++e^{i\phi_-}P_-
=e^{i\phi}(\cos\alpha\,I+i\sin\alpha\,S).
```

The converse follows because swap preserves each collective sum. This short argument uses the two-level factors and exact common orientation. [The earlier interaction study](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/relay-2026-12-25/Inside-R164/Exchange.md) treats collective motion under a different set of assumptions.

Draw an edge for every pair with at least one nontrivial move, $\sin\alpha\ne0$. A sum of one-site traceless observables commutes with this move exactly when the terms at the two ends coincide in the common axes. Indeed commutation with the nonzero swap term requires invariance under exchange, and taking the partial trace isolates the terms. Thus for **every connected graph** the complete traceless additive conserved algebra consists of the three collective sums. It passes the stable test of [Edge](Edge.md).

Even the full common commutant is the same on every connected graph. Commuting with each available swap implies commuting with every permutation, because successive swaps along a path and then back along all but the final edge exchange its endpoints. This observation concerns commutation. Synthesizing a swap in a given time is another matter.

Every initial product of full-rank inputs $\rho_j$ has the same limiting state under the [unassisted reconstruction](Interior.md) for any fixed positive mixture of these moves and idle,

$$
\bar\rho^{\otimes n},\qquad \bar\rho=n^{-1}\sum_j\rho_j.
$$

It matches all three conserved means and its log is an additive conserved observable. This proves the formula by the entropy characterization. In particular all limiting local states, all equilibrium responses and the entire cone in [Edge](Edge.md) coincide at fixed $n$. Transient rates and signal arrival times need not.

## 2. A signal starting from equilibrium

Initialize every site at $I/2$ except a chosen sender, whose state is $\rho$. This local encoding is a supplied resource. Compare two sender states using the same operations and receiver. No timing information beyond the number of allowed ticks is used. On an unused neighbor the above unitary gives

```math
\rho_{\rm next}=\tfrac12 I+\sin^2\alpha\,(\rho-\tfrac12 I).
```

Expand the two swap terms. The cross term is proportional to the commutator with $I/2$ and vanishes. The incoming site can already be correlated with earlier sites. Tracing those out first gives the same formula as long as the new neighbor is fresh and independent.

Consider a single pair operation or idle at each tick, with a schedule fixed independently of the encoded message. Define the distance $d(i,j)$ as the fewest edges in a path. Before this many ticks the local state of $j$ is independent of the choice at $i$. Induct on the support of a receiver observable evolved backwards through the gates. Each gate can grow it only across its own edge. At exactly $d(i,j)$ ticks a contributing schedule must use every tick to advance along a shortest path, since a causal sequence from sender to receiver cannot be shorter. Thus for a fixed shortest path the trace distance between the two receiver outputs equals the initial trace distance times

$$
\prod_{e\ {\rm on\ path}}\sin^2\alpha_e>0.
$$

Therefore the first possible nonzero signal arrives **exactly** at the graph distance. Perfect transfer at that earliest tick requires a full swap on every traversed edge. Full swaps also suffice. With suitable partial swaps an arbitrarily small influence can arrive on time. Detecting it reliably may take many trials.

If each tick independently chooses the move from a fixed distribution, put $p_e=\sum_{\text{moves on }e}w_{\rm move}\sin^2\alpha_{\rm move}$. At first arrival the factor for the unconditioned receiver is

$$
\sum_{\text{shortest paths }i\to j}\ \prod_{e\ {\rm on\ path}}p_e.
$$

Each contributing word gives the same sign and orientation of the input difference. All other words give zero. This argument uses the actual joint evolution, with no rebuilding between ticks. In particular one-tick coefficients recover the edge set as the strictly positive off-diagonal entries. If a word label can depend on the message, the controller itself can become a separate communication channel. This is why schedules are independent of the message.

## 3. A separating family

Use the same 64 sites and all nearest-neighbor swaps on each of three periodic arrays. The names of the arrays describe the allowed contacts. No lengths or angles are supplied to the inference.

| Contact graph | First neighbors | Largest first arrival | Independent conserved directions |
| --- | ---: | ---: | ---: |
| Cycle of 64 | 2 | 32 | 3 |
| Product of two cycles of 8 | 4 | 8 | 3 |
| Product of three cycles of 4 | 6 | 6 | 3 |

The [replay](route.txt) propagates reachable sets, checks each arrival against the sum of cyclic distances, verifies that the incidence constraints have rank 63 and checks both one-step and two-step quantum channels. The shortest path formula follows by counting the required changes in each coordinate and then making those changes in order.

For a growing product of cycles before wraparound the attainable displacement in $m$ steps has sum of absolute coordinates at most $m$. Under rescaling by $1/m$, for any point of that solid cross-polytope, round each coordinate toward zero to an integer multiple of $1/m$. The result is attainable with idle steps and has total error at most the number of axes divided by $m$. Thus even in three dimensions the limiting set can have flat faces while the internal states form a round ball. Under random schedules this describes **possible influence**, with no guarantee of macroscopic strength at that edge.

A relation between a stable internal cone and a common propagation cone must constrain how the carriers meet, the relative duration of contacts or their available signal paths. The equilibrium test alone leaves each of those choices free. Within the stated family one-step transmission distinguishes the choices without first fitting a spatial metric. No assumption about entropy production or collective rotation can substitute for that observation here.
