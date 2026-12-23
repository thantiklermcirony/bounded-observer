# The first event that can reveal a distributed phase

**R54 · A finite contact graph and one bit per link**  
[Lean proof](Cone.lean) · [Compiler and axiom audit](Lean-log.txt)

A receiver can have a readable phase in its **joint** state while no station can read any of it. For the code below, even a coalition missing just one untouched station gets no information about the phase. Once every station can reach a common event, one classical sign from each subtree suffices. No return transport of the quantum systems is required.

## 1. The code and the exact deadline

Let $I$ be a finite nonempty set of $N$ stations. Write $|0_L\rangle=|0\rangle^{\otimes N}$ and $|1_L\rangle=|1\rangle^{\otimes N}$. Suppose the reduced receiver state after sensing is supported on these vectors and in that basis is

```math
 \rho_t=\frac12\begin{pmatrix}1&z_t\\\overline{z_t}&1\end{pmatrix},
 \qquad z_t=V e^{itd},\quad t\in\{-1,+1\},\quad 0\le V\le1 .
```

Here $t$ is an equally likely input sign. Write $u=V\sin d$. The visibility $V$ already accounts for any discarded field record. Establishing this state for a particular physical preparation is a separate task.

Each station releases its local measurement result at a specified event. A directed edge permits transport or storage to a later event. Use fixed routes, input-independent contact times and noiseless messages. At receiver event $v$, a statistic of these results can have different distributions for the two signs **if and only if** $u\ne0$ and every release event has a directed path to $v$. A station at the receiver may use a path of length zero.

On a receiver worldline let $T_i$ be the earliest attainable arrival of station $i$'s result, with storage available thereafter. Put $`T_*=\max_i T_i`$. For the ideal protocol the best success probability, over all classical processing of available outcomes, is

```math
 \boxed{P_{\rm best}(T)=
 \begin{cases}
   1/2 & T<T_*,\\
   (1+|V\sin d|)/2 & T\ge T_*.
 \end{cases}}
```

If any station is permanently unreachable, the first line applies at all finite times. If only an infimum of arrival times exists, use the path criterion at the endpoint. In a static graph with fixed nonnegative delays and freely available edges, $T_i$ is the release time plus the shortest travel time. A propagation speed bound alone supplies a lower bound on $T_i$. Achievability needs actual available contacts and enough time to operate the nodes.

## 2. Why a missing share matters

For an arbitrary quantum measurement pull back an effect $E$ to the code input. Its phase-dependent terms are
$$
 \tfrac12\left[z_t\langle1_L|E|0_L\rangle+
 \overline{z_t}\langle0_L|E|1_L\rangle\right].
$$
If one untouched share remains inaccessible, $E$ acts as the identity there and both matrix elements vanish. This covers joint operations on all other shares. More generally an orthogonal record of the two branches in a permanently discarded subsystem kills the cross terms. Equal diagonal contributions for the two hypotheses are essential. For the entire code, $\rho_+-\rho_-$ has eigenvalues $\pm |u|$, so the trace distance is $|u|$. No collective measurement on that code alone beats the second line of the bound.

The quantum lower bound is conditional on **what is inaccessible**. An earlier transfer of a share into the receiver's past, access to a wave carrying the input sign directly, branch-dependent populations, or an input-dependent timing flag can invalidate the premise. Joint field and detector access can also change the appropriate $V$. The graph theorem below concerns the specified local outputs and any input-independent randomization. It cannot exclude other instruments designed to read the sender by a different channel.

## 3. The read and the proof

One designated station measures $-Y$, where $Y_{01}=-i$, and all others measure $X$ in calibrated axes. Measurements may be staggered if the inactive shares are stored without changing the effective measurement operators. For a result vector $s_i=\pm1$ write $P(s)=\prod_i s_i$. The product effect $\bigotimes_i(I+s_iO_i)/2$ has both code diagonals $2^{-N}$ and lower-left entry $-iP(s)2^{-N}$. Thus
$$
 \Pr(s\mid t)=2^{-N}\big(1+t u P(s)\big),\qquad
 \mathbb E[P(s)\mid t]=t u .
$$
A local apparatus can instead copy each sign into a distinct orthogonal pointer. Reading only those pointers gives the same distribution if the copy realizes these projectors and the records persist.

Flipping an unavailable sign reverses $P$ while preserving every statistic available at the receiver. Pairing strings with their flips cancels the entire term containing $t$. This works for any missing station, even one assigned extremely little weight during the interaction. Recovering 99% of a spatial weight need not recover any information from this particular code. Omitting a station **before encoding** changes the experiment.

After collection guess by the sign of $uP(s)$, resolving a zero arbitrarily. For any competing randomized rule with mean signed guess $g(s)\in[-1,1]$, its success is
$$
 \tfrac12+\frac{\mathbb E[g\mid+]-\mathbb E[g\mid-]}4
 =\tfrac12+\frac{u}{2^{N+1}}\sum_s P(s)g(s)
 \le\tfrac12(1+|u|).
$$
This proves optimality and shows that the classical signs attain the joint quantum limit.

## 4. A finite-speed construction

Use a finite graph of events, with waiting edges representing durable local storage. Gates at an event are ideal local operations. Delays that matter must be included in the schedule.

* **Preparation.** A root in $|+\rangle$ and blank children can create the equal two-branch state along an outward tree. At each parent apply a controlled flip to a blank traveling qubit, deliver it to a child and repeat. Induction on delivered edges gives the equal superposition of the all-zero and all-one branches. This requires coherent transmission, phase calibration and enough lead time before sensing. It distributes correlations and does not duplicate an arbitrary unknown quantum state.
* **Collection.** For a chosen receiver event keep one outgoing edge toward it at each relevant event, choosing an edge that decreases the minimum remaining hop count. Follow these successors from every release. Once paths meet they never split. The chosen subgraph has no directed cycle. At each event multiply all incoming signs and any newly released signs, then send this product once. Induction from the leaves shows every sign occurs exactly once at the receiver. A two-state accumulator suffices, with local factors preserved as controls if reversible storage is required.

The necessity argument even allows unrestricted local summaries. Sufficiency uses only a bit on each selected edge. If simultaneous receives, storage or merging are forbidden, encode those restrictions in the admissible event graph and check that the selected subgraph can actually run. Independent private paths are another sufficient condition. Preparation and collection are different legs and may use different speeds.

**Error accounting.** If the actual joint output law for either input differs from the ideal law by at most $\epsilon$ in total variation, every decision probability changes by at most $\epsilon$. For a worst-case guarantee, add certified per-step channel errors by telescoping, keeping any entangled reference. Multiplying marginal detector fidelities without an independence assumption is unwarranted.

## 5. Formal scope

Run **lean -DwarningAsError=true Cone.lean** under the matching Mathlib environment. The [23 audited theorems](Lean-log.txt) include the missing-share matrix-element test, complex measurement contraction, probability normalization, flip cancellation, optimum over bounded decision rules and the contact-graph equivalence. The Lean circuit uses local two-input functions, fixed values and relays. Its constructive witness routes the signs and multiplies them. The bandwidth-saving merge schedule, quantum preparation argument and trace-distance interpretation are given above. Physical propagation speeds, clock paths and the preparation of a particular field state are inputs to this calculation.
