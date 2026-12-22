# One more neighbour changes the forecast

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Research in progress**

[Interactive demonstration](../00-BRANCH.html) · [Joint Lean theorem](BranchLaw.lean#L123) · [Reproduction guide](Checks.md) · [Programme map](../00-EXPLORE.html)

Give a reader eight signs in a line and ask for the average of **one** sign after a sequence of local updates. The reader must summarize the starting distribution before it learns which updates will run. Eight numbers are enough for an exact forecast.

Move the last link so that one site has three neighbours. Same eight signs. Same local rule. Same final question. The minimum for a continuous exact summary rises from **8 to 128 real coordinates**.

At 24 signs the corresponding numbers are **24 and 8,388,608**. A single realized configuration still takes only 24 bits. The hard task is keeping enough information about an arbitrary uncertain preparation to answer every later schedule.

This gives a precise sense in which an observer's limitations depend jointly on the world and on the questions the observer can pose. No coordinate system, distance, flat background or external spatial dimension enters the rank calculation. The result also holds for a network drawn on ordinary flat paper. The failed assumption is that local averages remain a complete description when the parts interact.

## The same network answers a second question

Pick a root $r$ and measure its equilibrium correlation with each sign, $c_j=\mathbb E[\sigma_r\sigma_j]$. By global reversal symmetry this is also the conditional mean when the root is positive. Put those numbers into the unpinned coherent device as real amplitudes, up to a common normalization. Its row on an oriented edge $i\to j$ is $c_j-vc_i$. Call the edge quiet when that difference is zero.

**Theorem.** At $0<v<1$, on any finite connected simple graph with the specified equilibrium, some choice of directions makes every edge quiet **if and only if the graph is a tree**. The unique directions point away from the chosen root. This statement starts with the finite spin sum in [RootRecord.lean](RootRecord.lean) and ends at the [tree equivalence](RootRecord.lean#L190) and [detour bound](RootRecord.lean#L257). It is included in the [joint theorem](BranchLaw.lean#L123).

Delete the edge under test. If a route of length $l$ from the root to $j$ survives, the original unnormalized response satisfies

$
\boxed{c_j-vc_i\ \ge\ (1-v)v^l>0.}
$

This measures a specific failure of the simple transfer rule. It says nothing against the existence of loops in nature. A loop requires a residual signal, a different profile, or an enlarged interaction rule if the other assumptions are retained. The [tree paper](Tree.md) separates open wave dynamics, the root correction in the inverse covariance and the additional assumption of a quiet record.

**Try three signs.** For sizes 1 and 4, $v=8/17$. On the path $r-i-j$, $c_i=v$ and $c_j=v^2$. Close the triangle. The two correlations both become $(v+v^2)/(1+v^3)=136/217$. The residual on $i\to j$ changes from zero to **$72/217$**, about 0.332. Reversing that link cannot erase it. The result is a signed amplitude in the convention $c_r=1$. A click probability would also require state normalization, the coupling and the exposure time.

The two results have different boundaries. A cycle can be described by single-site means for the scheduled prediction task, yet it fails the quiet-record test. A branching tree passes the quiet-record test, yet its exact prediction task requires exponentially many independent moments as the system grows. Among connected graphs with unequal comparator sizes, **paths are exactly the graphs that pass both tests** when the first test requires every mean to close on the single-site means. An isolated site counts as a path. [Lean checks the intersection](BranchLaw.lean#L114) directly for the two local tests. The formal conclusion is a tree of maximum degree two. It avoids having to formalize the full rank theorem first.

Here is the link between the local test and the prediction question. At degree $d$ with $k$ positive neighbours, the conditional odds are $z^{-d}(z^2)^k$ for $z=(1+v)/(1-v)$. The formal [threshold theorem](BranchLaw.lean#L70) checks when the mean is affine in $k$. An affine mean can always be averaged using just single-site marginals. Conversely, for any non-affine table on $0,\dots,d$ a second difference is nonzero. Hold $d-2$ neighbours fixed and let the remaining two be fair and either perfectly correlated or perfectly anticorrelated. Every one-site mean is unchanged. The final mean differs by half that second difference. This operational equivalence is the short analytic step connecting the Lean predicate to arbitrary input distributions.

## One route through the mathematics

1. **Start with observable returns.** The [exchange law](../One-Proof/InsideKernel/Law.lean#L107) presupposes composable operations, an involution, complex weights and nonnegative forms for all finite exchange histories. Applied to two nonzero return functions, the [reconstruction](../One-Proof/README.md) supplies positive integer representation sizes $n,m$. The [specified comparison](../Inside-Comparison/README.md) gives $v=2nm/(n^2+m^2)$. The same law can be used twice. It does not require that the two sizes differ.
2. **Specify what changes.** Use distinct sizes and set $\tanh J=v$ on each edge of a connected simple graph. Redraw one sign at a time from its zero-field Ising conditional distribution. The reader can be asked for any finite sequence of addressed updates. This is a concrete proposed dynamics. The [previous chapter](../Inside-Collisions/README.md) shows why equilibrium alone leaves choices.
3. **Count what a reader has to remember.** If the maximum degree is at most two, the exact minimum is $N$. If any vertex has three or more neighbours it is $D=2^{N-1}-\mathbf 1_{\{N\ {\rm odd}\}}$ for this entire family of comparator values. Every root works. The basis is all odd products except the one covering the entire graph. The proof uses conditional projections, moving products across an edge and generating two extra factors at a time. [Full proof and limits](Rank.md)
4. **Ask why the effect cannot cancel.** For higher-degree graphs, unobserved neighbours could in principle cancel a three-sign term. The relevant conditional coefficient has the form $v^3P(v)/L(v)$ with integer polynomials, $P(0)=-2$, $L(0)=1$ and $L(v)\ne0$ on the physical interval. The [graph calculation](Rank.md#every-common-comparator-value-on-every-branching-graph) establishes this form. At the comparison value a zero would force $(n^2+m^2)/(nm)$ to be an integer. If $0<n<m$ and that integer is $k$, the positive integer $kn-m=n^2/m$ is smaller than $n$, and the pair $(kn-m,n)$ satisfies the same equation. Descent is impossible. [Lean proves the arithmetic for every such polynomial](Arithmetic.lean#L33). The [exhaustive four-to-six-site check](atlas.txt) covers 133 branching graph shapes and 13,390 conditional coefficients across five pairs.
5. **Make the information visible.** A [line with pendants](Signals.md) gives $2^d$ independent questions using at most $2d$ updates. Two 34-sign preparations agreeing on all initial six-site marginals give 58.234% versus 41.766% positive at one output after 16 updates. [The first simulated test](Trial.md) fell short of its threshold. The full theoretical effect and the miss both belong in the record. [Fixed coupling, timing and error bounds](Approximation.md) show where a small record works and where it fails.
6. **Pay for the updates.** Fresh detector bits with unknown bias can run a common clock at degrees zero through three. [Six biased bits are necessary and sufficient](Supply.md) per attempted contact under the stated controls. A seventh can raise the success rate. The [general minimum](Higher.md) grows quadratically in the maximum degree for the full family of imbalances. This turns the third neighbour into a cost for both prediction and implementation.
7. **Try a coherent reader.** A different contact couples a central register to three independent flags. If all three flags never return to blank at the earliest allowed pulse time, the three central Hermitian signs must anticommute. Pauli matrices realize the minimum on one qubit. The associated [spin graph](Spin.md) has a linear evolution for selected operator observables. Some are strings extending over many sites. They answer different questions from the full classical forecast.

## Why the two reader sizes are compatible

For the classical task, suppose a single $K$-dimensional quantum memory is prepared from the initial distribution, then a schedule-dependent measurement on one copy must return the exact requested expectation. Any intervening quantum channels with fixed auxiliary inputs can be folded into this final measurement. The vector of outputs lies in an affine space of dimension at most $K^2-1$, the real dimension of trace-one Hermitian matrices. The [moment construction](Rank.md) contains an open $D$-dimensional family of forecasts. Therefore $K^2-1\ge D$, even if preparation is nonlinear.

At eight sites and a junction that requires $K\ge12$, or at least four qubits. A one-qubit centre in the flag experiment is consistent with that bound. It lives in a larger device and has a different job. This distinction prevents an apparent quantum shortcut from being mistaken for a solution of the original prediction problem.

## A single proof has a precise boundary

[BranchLaw.joint](BranchLaw.lean#L123) uses the same extracted pair throughout. It retains the earlier representation, experiment, history, population and wave conclusions and adds a conditional result for unequal sizes. Open the definitions of [response](BranchLaw.lean), [fast](BranchLaw.lean) [geometry](BranchLaw.lean) and [bothTests](BranchLaw.lean#L108) to see the actual quantifiers. There is no new physical postulate hidden as a Lean axiom.

* **Formalized.** The local nonlinear term, its repeated projection, the arbitrary-length tensor inverse, signed-mixture cancellation and output difference, the ratio identities, the arithmetic obstruction, the spectral implication for three Hermitian block responses and the graph theorem for the equilibrium profile. The concrete [six-sign example](Six.lean) is a separate specialization. The audit lists [59 declarations in ten new files](Checks.md).
* **Proved in the accompanying arguments.** The graph-to-polynomial step, exact rank on the full graph class, continuous memory bound, mapping of redraw histories to the tensor and mixture recurrences, the operational blank-return reduction, general resource optimization and approximation results. These still require formalization before a single Lean theorem covers this whole chapter.
* **Chosen or assumed.** The operations admitted by the exchange law, two unequal sources, the graph, common coupling, individual addressing, initial ensemble, fresh supply, clock budget, independent flags, pulse generator and orientation. The mathematics says what follows when those pieces are present.
* **Physically unresolved.** Which microscopic interactions supply these conditions, how the same substrate selects ordinary matter, dimensionality, gravity, constants and cosmic history, and when it produces self-maintaining records or subjective experience. This edition offers model calculations and simulations. It contains no new laboratory evidence or proof that nature uniquely uses these rules.

The classical starting point has a long history in [Glauber's kinetic Ising model](https://doi.org/10.1063/1.1703954). The coherent calculation is related to [quantum speed limits](https://arxiv.org/abs/0905.3417) and [spin models with free-fermion descriptions](https://arxiv.org/abs/2003.05465). These connections help identify exactly what needs independent review. No claim of priority is made.

## What to try to break next

Keep the two return functions and all the successful straight-line tests fixed. On a three-way device reverse the orientation of all links. This preserves the bulk line spectrum while changing the squared frequency ratio from $1/(1+3v^2)$ to $v^2/(3+v^2)$. Thus the line data leave a genuine ambiguity. We now know that a quiet equilibrium profile selects the outward orientation when the root is the centre. The next question is whether the actual preparation and readout require a quiet profile at all. A coupled apparatus could instead produce an observable residual.

The [independent two-device test](Supply.md) estimates the frequency ratio from one apparatus and two normalized switching contrasts from another. A shared value imposed in both calculations is insufficient evidence. The stronger target is to derive both couplings and the availability of their records in one autonomous model, with all inactive registers and failed attempts counted.

Follow the earlier work on [restoring a record](../Collective/Negentropy.md), [internal transport](../00-INSIDE.html), [matter](../00-MATTER.html), [spinor tests](../The-Ninth-Tick/README.md), [gravity](../Common-Cone/README.md) and [the reconstructed law](../00-OPEN.html). Each retains its own scope and evidence.
