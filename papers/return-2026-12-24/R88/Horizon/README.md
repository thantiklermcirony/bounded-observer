# How long can one bit be updated without losing the way back?

[Guide](../README.md) · [Two-way map](../Ledger/README.md) · [Lower bound](Horizon.lean) · [Construction and sharp result](../Sharp/Sharp.lean) · [Noise](../Noise/README.md)

A visible bit can be set to zero or flipped. Treat the current command as a read-only input. Only the internal state persists from one command to the next. We want an exact readout at any stopping point. How long can the system work if the underlying motion has to be reversible and nothing can carry old information away?

## Assumptions

* Both starting values are allowed. Each has a prepared state in the machine. The readout of any state is a fixed function, available as a terminal query. The machine can have as many hidden distinctions as its state count permits.
* The command set is the same at every step. For either command, the evolution on the **entire** internal state is a permutation. The command can be chosen freely, remains unchanged, and is unavailable as history to the next step. No earlier query result is available. If a physical process exports a record, it belongs to the [open version](../Rate/README.md).
* The two permitted visible updates are $0\mapsto0,1\mapsto0$ for clear and $b\mapsto1-b$ for flip. One fixed pair of permutations must work on every sequence through step $h$. A future experiment may stop after any prefix, including the initial bit.

Let $F_0=0,F_1=1$ be the Fibonacci sequence. For a guarantee through $h$ commands, **the minimum number of internal states is exactly $F_{h+3}$**. The [Lean theorem](../Sharp/Sharp.lean) is named Horizon.sharp. This bound concerns the entire reversible device. It is different from the two predictive labels needed to update the bit if an irreversible rule is allowed.

| Commands $h$ | States ending at 0 | States ending at 1 | Minimum total | Fixed binary storage |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 2 | 1 bit |
| 1 | 2 | 1 | 3 | 2 bits |
| 2 | 3 | 2 | 5 | 3 bits |
| 3 | 5 | 3 | 8 | 3 bits |
| 4 | 8 | 5 | 13 | 4 bits |
| 5 | 13 | 8 | 21 | 5 bits |
| 16 | 2,584 | 1,597 | 4,181 | 13 bits |

### Why no smaller device works

A possible sequence of visible values, including the start, is a binary string with no adjacent ones. Every such string is realizable. Choose clear when the next value is zero, and flip when the next value is one. We have deliberately picked **one** command history per string. Actual commands may differ on transitions from one to zero.

Suppose two of those chosen strings reach the same final internal state. Their final visible bits agree. That fixes their last command by our choice. Invert that permutation. The preceding states agree. Repeat to the start. The strings were identical. Thus all those strings require distinct final states, even for a machine that has never been asked to recall its past.

If the two counts at step $h$ are $a,b$, the next counts are $(a+b,a)$, since a one must follow a zero. Starting from $(1,1)$ gives $a=F_{h+2}$ and $b=F_{h+1}$. [Lean checks this lower bound](Lean-log.txt).

### Why that many suffice

Use all legal strings of length $h+1$ as storage, with the newest bit first. Start with the desired bit followed by $h$ zeros. For either command, when the oldest slot is zero, remove this padding zero and put the new visible bit at the front. The remaining suffix recovers the previous string by reattaching a zero, so this is an injection on the specified domain. For each command separately, match unused domain states to unused image states to make a permutation. The padding guarantees that the specified action is available for the first $h$ steps. The readout is always the newest bit. [Lean checks this construction for every horizon](../Sharp/Lean-log.txt).

The underlying reversible state can be traversed backwards with the actual commands. The current bit alone need not identify even the previous bit. Nor does the device retain enough to reconstruct every command that ever occurred. State, input, and readout play different roles.

## The finite-state boundary in general

Apply the [R87 partition](../../R87/Observer/README.md) before asking for reversibility. At a given public reading $x$ there may be several predictive classes $s$. If each induced command $f_i$ permutes the classes, permute those classes directly. R87's labels at each reading suffice. Conversely a closed finite controller supporting all commands forever has an invariant set of reachable states. Each command injects this finite set into itself and hence maps onto it. Its projection onto predictive classes is therefore onto and also a permutation. Extra hidden memory of fixed finite size cannot evade this restriction indefinitely.

For a fixed fresh outlet of $g$ symbols per tick the exact test changes. Let $n_s$ count how many internal refinements encode class $s$. A dynamic refinement may depend on the route taken even after its current class is fixed. If $K$ private labels fit beside each public reading, feasibility is equivalent to positive integer weights satisfying

$$
\sum_{s:x(s)=x} n_s\le K,\qquad
\sum_{s:f_i(s)=j} n_s\le g n_j\quad\text{for every }i,j .
$$

Necessity counts slots. For sufficiency, allocate distinct labels locally at each reading. For each fixed input and destination match the predecessor slots injectively into its new slots paired with an outlet symbol. Different destinations are already distinguishable on the combined state. With a fresh standard blank this partial injection extends to a permutation. The least feasible weights, if any, are obtained by iterating the componentwise maximum of one and the ceiling of the largest predecessor sum divided by $g$, starting from all ones. Monotonicity bounds every iterate by every feasible solution. Stop at a fixed point or a reading that exceeds capacity. Finite caps make this a terminating test.

This allows the microscopic implementation to refine the original histories. If a prescribed reset must always return to **one specific** microstate the test may underestimate the price. Three distinguishable classes all sent to the first can use weights $(2,1,1)$ and a binary outlet. A prescribed unique target microstate would require three outlet symbols.

### Quantum version at zero error

If every class has an exact decoder, its reachable density matrices have support in mutually orthogonal subspaces for different classes. It suffices that every pair of classes can be distinguished with certainty by some common continuation, since an effect scoring one on the first and zero on the second forces their supports apart. The continuation must operate on the counted system with the same auxiliary resources for both inputs.

Span all reachable supports for each class. A unitary at fixed command with a fresh pure outlet blank maps those spans into the successor span tensor the outlet space. This follows for pure and mixed states because support of the reduced output bounds support of the joint state on that subsystem. It follows for the entire span by linearity. Dimensions obey the same slot inequalities. A classical permutation acting on an orthonormal basis attains sufficiency for deterministic labels. With a re-readable classical register use orthogonal blocks per public reading and count private dimension in each block. Keeping coherence across different labels throughout is a further task. Approximate decoding requires a [separate inequality](../Noise/README.md).

## Scope

The exact finite flip-or-clear theorem in Lean treats permutations. The general outlet and quantum arguments here are written proofs. Reversible simulation and its history cost have a substantial literature, including [Bennett's reversible computation](https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html), [reversible automata](https://arxiv.org/abs/1705.10533) and [bounds on quantum automata](https://arxiv.org/abs/quant-ph/9804043). We make no priority claim. The tabletop task fixes the commands, access rules and scoring explicitly. Its costs are logical capacities. No energy scale, heat cost or claim that people implement these two commands is implicit.
