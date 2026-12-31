# What can one unrecorded visit change?

**Daniel John Murray · Bounded Observer · 31 December 2026 · R485 supplement for review**

[Earlier criterion](../Draft-R485/Main.md) · [Failure of average equilibrium](../Draft-R485/Balance.md) · [Lean](Silent.lean) · [Axiom reports](Silent-log.txt) · [Calculation](silent.py) · [Output](silent.txt)

## The question

A box can look the same every day for two quite different reasons. It could apply a fixed rule chosen once at the start. Or each visit could change how later visits fit together, while leaving the daily averages unchanged.

Try an extra visit. Choose a button at random, send through a completely mixed signal and throw away the output. Never tell the later observer which button was chosen. Compare the **joint record before and after the gap** with the record made when the extra visit was omitted. The correlations across the gap count. A test of later averages alone can miss the entire effect.

The [three-call result](../Draft-R485/Main.md) used an equilibrium premise to test fixed reversible actions. We can remove that premise entirely by asking a different question and allowing a longer experiment.

## Statement

There are finitely many classical button choices and a finite carrier with equal input and output dimensions $D\ge2$. Each button applies a fixed completely positive trace-preserving map on a carrier and a persistent register of Hilbert dimension at most $h$. The register starts in an arbitrary fixed state independent of the laboratory. Include all internal persistent degrees of freedom in the register. There is no other drift. The inserted call uses a fixed probability distribution positive on every button, independent of the history. Its input is $I/D$ and its output and button choice are ignored. Other calls have open input and output ports.

A **table** assigns one ordinary quantum channel to each button. A random table is sampled once, then the channels act independently on their respective slots conditional on that choice. Channels in the table can themselves be noisy.

**Silent-call theorem.** For $h\ge2$ the following are equivalent.

1. Every comparison with one inserted call leaves the joint visible process unchanged through **$h^2+1$ total calls**, counting the inserted one. Include the cut before the first call.
2. Inserting such a call anywhere leaves every finite visible process unchanged.
3. All experiments admit a mixture of at most $h$ fixed channel tables, including adaptive classical choices of buttons and arbitrary quantum interventions between calls.

The depth in 1 is best possible for this comparison. A one-dimensional register already gives a single table. The bound is for an exact equality of probabilities, uniformly over every tested word and cut. It does not bound the number of trials, settings or simultaneous reference systems. Estimating those probabilities in separate runs requires a reproducible initial preparation.

**Corollary.** After the silent-call test passes exactly, the adjacent sign test on each button alone decides whether the tables can be chosen unitary. Given a fixed table and button, the sign product on two independent calls has mean $\mathrm{Tr}(J^2)$ for that channel's normalized Choi state $J$, by the [swap calculation](../Draft-R485/Horizon.md). Zero average change requires purity one for every positive-weight table. Such a channel in equal dimensions is unitary. The converse is immediate.

## Proof

### 1. A finite list of ordinary outcomes

At each observed step draw a button with the same positive weights used for the extra call. Retain the button name. Feed half of a normalized maximally entangled pair into that button, and measure the output and reference jointly with a finite informationally complete measurement. Its positive effects span all Hermitian matrices. Such a measurement exists, for instance by taking a spanning family of rank-one projections and conjugating by the inverse square root of their sum.

Let $T_i$ be the completely positive map on the hidden register for one particular button and outcome, including its button probability. Write
$$
                 G=\sum_i T_i,\qquad o(X)=\mathrm{Tr}(X).
$$
Forgetting this entire record implements precisely the inserted call $G$, because the carrier marginal was mixed. Joint outcome probabilities are $oT_{i_n}\cdots T_{i_1}\rho$ from the initial state $\rho$. For each fixed button word they determine the full joint Choi state on the open slots, by linear spanning and division by the positive button weights. Equality of those states gives equality under arbitrary external interventions by contraction of the slots. The proof uses ordinary probabilities for a particular experiment. It requires no assumption that noncommuting observables are simultaneously definite.

### 2. What remains after many discarded calls

Let $E$ be the Cesàro limit of powers of $G$. In finite dimension the powers are bounded by trace-norm contraction on Hermitian inputs. Thus averaging projects onto the fixed space. A stationary density of maximal rank exists. Its support $S$ contains the supports of all stationary densities, since averaging two states spans their supports. Every $E(X)$ for Hermitian $X$ is supported there, by taking positive and negative parts **before** applying $E$.

Use the union of Kraus lists of the $T_i$ as a list for $G$. Each Kraus operator preserves $S$ because each positive summand of the stationary output is supported there. On $S$ the stationary density is faithful. Any invariant subspace there reduces all the restricted operators. Indeed its projection $P$ obeys $`G^*(P)\ge P`$ on $S$ and the difference has zero faithful expectation, hence is zero. This eliminates incoming blocks as well. Split $S$ into $k$ orthogonal minimal invariant subspaces $S_j$ with projections $P_j$, so $1\le k\le h$.

On each $S_j$ there is a unique stationary density $\sigma_j$. Any stationary density there has full support by minimality. If there were two different ones, subtracting the largest positive multiple of one that leaves the other nonnegative and normalizing would give a stationary density of smaller support. Consequently the diagonal blocks of $E(X)$ are multiples of the $\sigma_j$. The off-diagonal blocks between distinct $S_j$ stay off diagonal under every $T_i$ and contribute zero to every future trace.

### 3. Only visible differences count

Quotient the real Hermitian matrix space by the subspace

```math
     \mathcal N=\{X:oT_vX=0\text{ for all finite outcome words }v\}.
```

Include the empty word. The subspace is invariant under each $T_i$ by concatenation, hence also under $G$ and $E$. Let $d$ be the dimension of the quotient. It is positive since the trace is visible. We use the same letters for induced maps. Two bounds are crucial.

* The invisible off-diagonal blocks counted above have at least $k(k-1)$ real dimensions. Each unordered pair contributes at least two. Hence $d+k(k-1)\le h^2$.
* The fixed space of the induced $G$ has dimension at most $k$. Indeed its Cesàro projection is the induced $E$. By step 2 its image is spanned by the classes of the $\sigma_j$.

Every nonzero quotient vector is detected by some suffix of length at most $d-1$. The suffix functionals start with trace, grow by appending one letter and stabilize permanently after the first equality of consecutive spans. By definition of the quotient they separate every vector.

### 4. Why the finite tests propagate

For a prefix $u$ of length at most $k$, test every suffix of length at most $d-1$. These tests fit, since
$$
       k+1+(d-1)=k+d\le h^2+2k-k^2=h^2+1-(k-1)^2.
$$
Their agreement says that $GT_u\rho-T_u\rho$ is invisible. Thus in the quotient every prefix vector through length $k$ is fixed by $G$. Their span has dimension at most $k$. The span starts with dimension one at length zero, so at least one step through $k$ failed to increase it. That equality gives invariance under every letter. It follows that **every** reachable vector is fixed by $G$. This proves 1 implies 2. [Silent485.silent](Silent.lean) proves this propagation given the separation and dimension bounds. The Lean convention lists the earliest applied map on the right.

### 5. Why a fixed table follows

On every reachable vector $E$ now acts as identity in the quotient. We can insert $E$ before the first call and between any successive calls without changing a probability. Formally, after each replacement the vector agrees in the quotient with the corresponding original prefix, so the next replacement is legitimate.

The first $E$ gives diagonal weights $p_j=\mathrm{Tr}(P_j E(\rho))$. In block $j$, the outcome $i$ has probability $b_{ij}=\mathrm{Tr}(T_i\sigma_j)$. Applying $E$ again restores that block to $\sigma_j$ times its new weight. Cross terms remain invisible. Consequently every outcome word has probability
$$
                     \sum_{j=1}^k p_j\prod_{t=1}^n b_{i_tj}.
$$
These are physical tables. In block $j$ prepare $\sigma_j$ for a single use of each button and trace the register afterward. The resulting ordinary channel has exactly the observed one-step law for that button. Informational completeness gives the claimed equality for all protocols. This proves 2 implies 3. Conversely an unreported call to a trace-preserving channel within a fixed table leaves the table and the other slots unchanged, proving 3 implies 1.

### 6. Why one fewer call can fail

Set $m=h^2$ and choose a Hilbert–Schmidt orthonormal Hermitian basis with first vector $I/\sqrt h$. Let $A$ shift these $m$ vectors cyclically and extend complex linearly. Let $G(X)=\mathrm{Tr}(X)I/h$. Define a hidden two-outcome instrument

```math
         T_s=(G+s\epsilon A)/2,\qquad s\in\{-1,1\},\qquad
         \epsilon=1/(2h^2).
```

It is physical. In the unnormalized Choi convention the matrix for $G$ is $I/h$. That of $A$ is Hermitian, with Hilbert–Schmidt norm $h$ because rearranging superoperator entries preserves this norm. Its operator norm is at most $h$. Both instrument Choi matrices are therefore bounded below by $I/(4h)$. The two maps sum to the trace-preserving $G$.

Use one button, ignore the input carrier, and output one of two orthogonal states recording $s$. Start the register mixed. In an expansion of a word probability, every nonempty run of fewer than $m$ successive shifts starting at the identity ends traceless. A subsequent $G$ or final trace kills it. Until length $m$ the signs are independent and fair, with the first exception at exactly $m$,
$$
             p(s_1,\ldots,s_m)=2^{-m}
                  (1+\epsilon^m s_1\cdots s_m).
$$
Every insertion comparison of total length at most $m$ still agrees, since ignoring any one sign removes the term. At total length $m+1$, insert $G$ strictly inside a string of $m$ observed signs. It splits the string into two shorter independent pieces. The parity mean falls from $\epsilon^m$ to zero. The whole visible channel is specified by these signs, since the inputs are discarded. No other choice of probe can expose an earlier insertion difference in this model.

| Hidden levels | First insertion difference | Absolute change of parity mean in this construction |
|---:|---:|---:|
| 2 | 5 | 1/4,096 |
| 3 | 10 | 1/198,359,290,368 |

The [calculation](silent.py) uses exact fractions for every sign string and cut through these two horizons. It also checks the Choi lower bound numerically through ten levels. The second example shows how little practical power even an exact depth theorem may offer with a small sample.

## What an observer actually needs

One can replace the calibrated probes of the proof by the [two-run swap comparison](../Draft-R485/Horizon.md) if independent starts are available. For each visible word and cut compare the two normalized joint Choi states with and without the discarded call. Average their squared distances over a full-support choice of tests. All distances are nonnegative. An exact zero of this one expectation decides the condition. Conditional on the chosen visible word and cut, each copy with an added call must randomize its ignored button independently. Reusing the same hidden state or sharing the ignored random choice changes the comparison.

The proof has a broader reading. A world may retain an unknown fixed choice and generate fresh noise on every visit. Both are compatible with perfect silence under insertion. A change in the joint record instead detects a form of history dependence that no such fixed choice can explain under the device assumptions.

The result is related to [Fuchs, Schack and Scudo on exchangeable quantum operations](https://arxiv.org/abs/quant-ph/0307198) and [Kretschmann and Werner on channels with memory](https://arxiv.org/abs/quant-ph/0502106). The finite argument above derives a table decomposition from inserting one specified operation. It assumes finite memory, a repeatable law and access to the indicated observations. No claim of priority, laboratory confirmation or selection of the laws of nature is made.

## Replay and scope

This is the R485 supplement, included with R486. Keep this folder beside Draft-R485. Run `python -B silent.py` with the [same environment](../Draft-R485/README.md). [The transcript](silent.txt) records the expected output. The [four Lean statements](Silent-log.txt) concern separation by short suffixes, linear differences, the length inequality and propagation of the tests. The [ordinary replay](README.md) rebuilds [Span](../Draft-R485/Span.lean) and [Silent](Silent.lean) with the pinned project. The physical reduction, the two bounds on the quotient and the matching example are written proofs. This supplement was produced after the R452–R485 archive and is separate from its counts.
