# How much capacity does a finite predictor need for discarded information?

[R88 overview](../README.md) · [Python check](check.py) · [Replay](results.txt)

Take a single bit. The incoming command either **flips** it or **clears** it to zero. A flip is reversible. A clear merges two possibilities. A straightforward reversible implementation sends the old bit to a fresh cell on every tick.

How much room for those outgoing distinctions is really needed? The answer for this example approaches **$\log_2((1+\sqrt5)/2)=0.694241914\ldots$ bits per tick**. It comes from Fibonacci growth. A larger finite working store and fewer, larger outgoing records approach the bound. A different example with a clear operation has rate zero but still cannot run forever in a finite closed reversible device.

## 1 · The exact question

Start with a finite nonempty set $C$ of distinct predictive classes. Their complete future responses distinguish them. A public reading $x(s)$ belongs to each class. A finite nonempty command set $I$ gives total deterministic maps $f_i:C\to C$. Each command can be supplied at any step from every reachable state. The machine has to work for all initial classes and all command sequences.

Count the public reading and the private label together when requiring reversibility. The private alphabet has fixed finite size $K$ for each machine. It may include a phase counter. Different microscopic labels may carry the same predictive class depending on past operations. The observer need only maintain the correct current class. The command is retained unchanged. Past commands and past outputs cannot be consulted to update the machine, and an answer is a function of the current state. There is no separate free tape that stores the old state.

At tick $t$ a new blank cell with alphabet size $g_t\ge1$ is available. The step must inject all valid incoming states into valid successor states paired with this outgoing cell, at each fixed command. The output cell is then sealed. A one-symbol cell costs nothing. We charge $\log_2 g_t$ bits of available capacity regardless of which symbols occur. A schedule of cell sizes is fixed in advance, independent of the command and hidden state. The upper bound will use a periodic schedule with its phase included in $K$.

This is a question about exact, online, reversible implementation with a stream of fresh storage. A finite apparatus continuously exporting records does not make its surroundings finite. No equilibrium assumption, energy unit, erasure protocol or distribution of typical inputs is implicit in this accounting.

## 2 · The rate theorem

For a vector of nonnegative label counts $n$, define

```math
F_j(n)=\max_{i\in I}\sum_{s:f_i(s)=j} n_s,\qquad
m_h=\|F^h\mathbf 1\|_\infty,\qquad
\lambda=\lim_{h\to\infty} m_h^{1/h}.
```

An empty sum is zero and $m_0=1$. The operator is monotone, positively homogeneous and subadditive. Each row can select its own worst command because the successor class is fixed in that row. Thus $m_h$ may exceed $|C|$ even though a fixed command word has at most $|C|$ predecessors of any single destination. The same device must be ready for the next command before it knows which will arrive.

Write $S$ for a random starting class, $I_0$ for a random current command, and $J=f_{I_0}(S)$ for the next class. The exact statement is

```math
\boxed{
\inf_{\text{finite periodic devices}}
\frac1h\sum_{t=0}^{h-1}\log_2 g_t
=\log_2\lambda
=\max_{\substack{\mathcal L(S)=\mathcal L(J)\\J=f_{I_0}(S)}}H(S\mid J,I_0).
}
```

Here $h$ on the left is the device period. It and the finite memory may vary across devices. The same lower bound applies to the limiting inferior of the long-run average for any fixed finite memory with a preassigned schedule. The right side maximizes over joint laws of one transition with equal incoming and outgoing class marginals. It allows correlation of the command with the current class. Such laws can be run by choosing the command conditionally on the current class. They represent worst-case accounting for a machine required to handle all commands. Restricting the actual command source can give a different problem.

The maximum has a useful interpretation. Given the new predictive class and the retained command, how uncertain could the old predictive class still be in a stationary operation? That worst conditional entropy agrees exactly with the infimum of the storage rate even though the implementation must never err.

### Lower bound and existence of the limit

Let $n^t_j$ count the distinct valid public/private pairs for class $j$ reachable at tick $t$. Distinguishable classes cannot share such a pair. At a fixed command all predecessor pairs going to $j$ must fit in $`g_t n^{t+1}_j`$ slots. Thus

```math
F(n^t)\le g_t n^{t+1},\qquad
F^h\mathbf 1\le\left(\prod_{t<h} g_t\right)n^h,\qquad
\prod_{t<h}g_t\ge m_h/K .
```

Here $n^0\ge\mathbf1$ and each class has one public reading, so $n^h_j\le K$. Hidden distinctions can absorb a finite backlog, but their contribution to the average is at most $\log_2 K/h$.

Every fixed command gives a transition matrix with one unit entry per column. Using it repeatedly shows $m_h\ge1$. Monotonicity and homogeneity give $m_{h+r}\le m_h m_r$. Consequently $\log_2 m_h/h$ tends to its infimum over positive $h$. Indeed, divide a long horizon into whole blocks of any fixed size and a bounded remainder. The limiting upper average is bounded by the average for that block. Taking the infimum proves the assertion. In particular $1\le\lambda\le |C|$.

### Upper bound, including transient classes and the counter

Fix a period $h\ge1$. Write $v_t=F^t\mathbf1$. If every class has some predecessor under some command, $v_t$ is strictly positive at every phase. Use $N_t=v_t$ for $`0\le t<h`$. Use no outlet until the last step, which has alphabet size $G_h=m_h$. Return to $N_0=\mathbf1$ after this step. The inequalities $F(N_t)\le g_tN_{(t+1)\bmod h}$ hold, including at the return. This is optimal for a block starting and ending with exactly one label per class since the same inequalities require a product of at least $m_h$ then.

For an arbitrary transition graph a class may have no predecessor. Use the positive counts and final outlet

$$
N_t=\sum_{r=0}^t v_r,\qquad
G_h=\sum_{r=1}^h m_r .
$$

These need not be optimal at a fixed period. Subadditivity gives $F(N_t)\le\sum_{r=1}^{t+1}v_r$, sufficient at every phase, including the return. There is room even for classes that eventually cease to be reached. For any $r>\lambda$, $m_t\le A_r r^t$ with finite $A_r$. This bounds $G_h$ above by a geometric sum and below by $m_h$. Hence $\log_2 G_h/h\to\log_2\lambda$ in both constructions. Rounding to whole bits costs less than one additional bit per block.

For either construction, one sufficient private alphabet size **including the counter** is

$$
K_h=\max_x\sum_{t=0}^{h-1}\sum_{j:x(j)=x} N_t(j).
$$

Within each public reading, give every triple (phase, class, slot) its own label. For each command and each destination at the next phase, enumerate the incoming triples and assign different pairs of successor slot and outgoing symbol. The counting inequalities make this possible. Different predecessor phases have different successor phases. Thus a single finite rule suffices at all phases. For each command it extends to a permutation by matching unused inputs to unused outputs on the joint finite space. One can keep one blank $G_h$-cell for the whole block, leave it unchanged during the first $h-1$ steps, and replace it after the last step. A cyclic phase therefore does not require a free clock indicating which command to execute. Supplying the commands and advancing to fresh storage are physical resources beyond the finite rule.

## 3 · Why an entropy appears

### Every stationary law obeys the bound

For $r>\lambda$ form $w=\sum_{t\ge0}r^{-t}v_t$. This converges componentwise by the rate limit. Subadditivity and continuity give $F(w)\le r(w-\mathbf1)\le rw$.

Given $(J,I_0)=(j,i)$ with positive probability, compare the actual conditional distribution of $S$ with the probability proportional to $w_s$ on that predecessor set. Entropy is bounded by cross-entropy, by concavity of the logarithm. Averaging yields

$$
H(S\mid J,I_0)
\le \mathbb E\log_2\frac{\sum_{s:f_{I_0}(s)=J}w_s}{w_S}
\le\log_2 r+\mathbb E\log_2 w_J-\mathbb E\log_2 w_S
=\log_2 r.
$$

The last two terms cancel by stationarity. Send $r$ down to $\lambda$.

### A reverse tree attains the bound in the stationary limit

For each depth $h$ start at a destination maximizing $v_h$. At a node with class $j$ and $r>0$ steps remaining, choose one command attaining $F_j(v_{r-1})$, breaking ties consistently for the same class and remaining depth. Branch to every predecessor for that command, omitting branches with zero completions. By induction the number of depth-$`h`$ paths is exactly $m_h$.

Draw a path uniformly. At each reverse step, the next predecessor is selected proportionally to the number of completions below it. Given the current destination and remaining depth, earlier reverse choices no longer affect this distribution. The command is already determined at that node. By the entropy chain rule the sum of the $h$ one-step conditional entropies $H(S\mid J,I_0)$ equals $\log_2 m_h$.

Take the average of the $h$ one-step joint laws. Conditional entropy is concave in the joint law, since retaining the step index as extra conditioning can only reduce entropy. Thus this averaged law has conditional entropy at least $\log_2 m_h/h$. The difference of its incoming and outgoing marginals telescopes to the difference of the endpoint laws divided by $h$. Their total variation distance is at most $1/h$. A convergent subsequence exists in the finite probability simplex. Its limit is stationary, supported on lawful transitions and, by continuity of finite-alphabet entropy, has conditional entropy at least $\log_2\lambda$. The upper bound establishes equality.

## 4 · Which mergers carry a lasting cost?

Draw a directed edge $s\to f_i(s)$ for every class and command. There is a strictly positive asymptotic rate **if and only if two distinct classes in the same strongly connected component go to the same member of that component under the same command**.

To prove necessity, a stationary flow cannot use edges between different components. Number the components in topological order. The number can only increase along such an edge, yet its expected change is zero. With no merger inside a component, $J$ and $I_0$ then determine $S$ almost surely. For sufficiency, close each of the two merging edges into a directed cycle by a path back inside the component. Mix their stationary edge frequencies with positive weights. The shared destination and command now have two predecessors of positive conditional probability. The entropy is strictly positive.

The same criterion can be checked by counting paths. If such a merger exists at $j$, there are two reverse walks from $j$ back to $j$, beginning with two branches of the same command and each of length at most $|C|$. At a branch one can choose commands separately at the subsequent nodes. Repeating the two return choices gives $m_h\ge 2^{\lfloor h/|C|\rfloor}$, since any remaining reverse steps can be filled inside the component. If no such merger exists, any reverse tree has at most one same-component predecessor at a node. With $c$ components a path can change components at most $c-1$ times. Specifying the jump positions and next classes therefore identifies a path from the root. In that case $m_h\le \sum_{j=0}^{c-1}\binom hj |C|^j$.

**Zero rate and no disposal are different conditions.** In a finite closed device with no outlet, each command acts injectively on the finite set of valid states and therefore permutes it. Its projection onto classes must be surjective and hence a permutation. This is stronger than having zero asymptotic rate across a sequence of ever larger machines.

## 5 · Small devices with distinct outcomes

The following examples use a constant public reading. The classes are distinguishable by the stipulated responses. The storage figures for a given period count the phase labels explicitly.

| Permitted commands on one bit | $F(a,b)$ for slots at 0 and 1 | $m_h$ for $h\ge1$ | Limiting bits per tick |
|---|---|---|---:|
| Hold or flip | $(\max(a,b),\max(a,b))$ | 1 | 0 |
| Clear only | $(a+b,0)$ | 2 | 0 |
| Hold or clear | $(a+b,b)$ | $h+1$ | 0 |
| Flip or clear | $(a+b,a)$ | Fibonacci number $F_{h+2}$ | 0.694241914… |
| Set to either value | $(a+b,a+b)$ | $2^h$ | 1 |

**Hold or clear.** Until the first clear, either state can remain possible. After a clear the state stays zero. The merger is between components. At period four, counts $(1,1),(2,1),(3,1),(4,1)$ use 14 labels and a five-symbol cell once per cycle. The average cost tends to zero as the period grows, although clear is never a permutation.

**Flip or clear.** A flip can make the next clear matter again. The counts evolve as $(1,1),(2,1),(3,2),(5,3),(8,5),\ldots$. At period four use the first four vectors, totaling 18 labels, and an eight-symbol cell once per cycle. This costs three bits per four ticks. The recurrence has dominant root $\varphi=(1+\sqrt5)/2$. The rate $\log_2\varphi$ is an infimum, since $G_h^{1/h}$ for an integer $G_h$ cannot equal $\varphi$ at any finite period. Every positive power of $\varphi$ is irrational by the Fibonacci recurrence.

Here is a stationary maximizing law. Assign probability $\varphi^2/(1+\varphi^2)$ to destination zero. Given that destination, the command was clear and the old value was zero with probability $1/\varphi$. Given destination one the command was flip and the old value was certainly zero. These choices give the same old and new marginals. The conditional entropy is exactly $\log_2\varphi$.

**Five signs.** For the R87 majority example all 32 masks of reversals are permutations, so the device needs 32 predictive labels and no disposal. Add the command that clears all five signs. The original questions still distinguish the 32 starting states. From an all-ones count vector symmetry leaves a count $a$ at zero and a common $b$ elsewhere, with $a\ge b$. The recurrence becomes

$$
(a,b)\longmapsto(a+31b,a),\qquad
\lambda=(1+\sqrt{125})/2.
$$

The average outlet cost tends to $2.606482487\ldots$ bits per tick. If the same integer outlet size is required on **every** tick, at least seven symbols are needed by the rate lower bound. Counts $(6,1,\ldots,1)$ attain seven because the largest loads are 37 at zero and 6 elsewhere. For this fixed outlet at least 37 labels are necessary, since $7n_0\ge\sum_j n_j\ge n_0+31$. Even a time-dependent scheme with seven symbols per tick needs at least 37 labels. Each nonzero class has at least one slot at every tick because the identity command is available. Starting at one, the lower bound on zero slots rises to $\lceil32/7\rceil=5$ and then $\lceil36/7\rceil=6$. Adding one possible command changes the long-run physical bookkeeping while leaving the abstract predictive state count unchanged.

## 6 · Reproduce and interpret

Run `python -B check.py` using Python 3.10 or later with assertions enabled. The [replay](results.txt) considers all 746 labelled systems with one to three classes and two commands. It independently enumerates attainable reverse leaf counts at depth three, checks direct injections for the cyclic schedules, verifies the entropy chain identity by integer products and tests growth bounds against the component criterion. It also reports convergence of the averaged reverse laws and the worked examples. The general theorems above are written proofs. Finite enumerations and decimal values do not certify the general limit.

The result prices the need to keep old distinctions somewhere when the machine must be ready for every possible next command. It does not identify the number of energy units required to do so. An external archive of old answers, a controller allowed to keep extra state, nonblank resources, conditional access to an old command tape, errors, or a cost based on expected variable-length messages would all change the optimization problem.
