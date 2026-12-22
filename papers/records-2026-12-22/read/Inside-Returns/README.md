[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much must an observer see to predict every return?

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Research in progress**

[Interactive model](../../collection/00-RETURN.html) · [Combined Lean theorem](../../collection/Inside-Returns/SignalLaw.lean#L111) · [Reproduction guide](Checks.md) · [Previous edition](../Inside-Branches/README.md) · [Programme map](../../collection/00-EXPLORE.html)

Suppose you are inside an apparatus. You can prepare a limited set of states and measure how much comes back. You cannot see the whole mechanism. **Can your own readings tell you when you have seen enough to predict every later return?**

For a fixed finite unitary evolution the answer has a precise sufficient test. You need the full complex matrix of returns after one step and a single signed average after two steps. If the second reading reaches its mathematical lower bound, every later return to your chosen states is fixed. The hidden machinery can still differ.

The same device can pass this test for one observer and fail for another. In the network below, observing individual signs suffices on a line or ring. At a three-way junction a combination of signs carries part of the motion. The reader can detect its own loss of information **without first naming the missing variables**.

**What selects this law?** We now have an [if-and-only-if theorem](../../collection/Inside-Returns/MemoryLaw.lean#L136). Among finite unitary devices with the same Hermitian first return, the whole reference sequence follows exactly when three things hold together.

1. **Minimum active memory.** The preparations and their first images already span all directions reached in the apparatus.
2. **Reciprocity.** Swapping preparation and readout at step two conjugates the complex amplitude.
3. **Stationary records.** Projecting any fixed vector of the full device back onto the preparation space leaves a fixed vector or zero.

Each assumption can fail independently. [Four explicit devices](Selection.md) share even the full first action on the preparations and preserve the same equilibrium. Their second returns on a common contrast are $-1/2$, $-1/3$, $(-1-3i)/5$ and $1$. A single interference setting distinguishes these four possibilities in the ideal model. The [exact error calculation](../../collection/Inside-Returns/selection.txt) gives less than 0.902% misclassification for each candidate with 1,200 independent trials. Those numbers are predictions awaiting an experiment.

## 1. The result in three equations

Represent the accessible preparations by an isometry $J$ with $d$ columns and a step by a unitary $W$. Write $F_n=J^\dagger W^n J$, $B=F_1$, $S=B+B^\dagger$ and $a=\Re\mathrm{tr}(F_2)/d$. Then

```math
\delta=2+2a-\mathrm{tr}(S^2)/d
=\|(W+W^\dagger)J-JS\|_F^2/d\ \ge 0 .
```

At zero the complete prediction is

$$
F_0=I,\quad F_1=B,\quad F_{n+1}=F_nS-F_{n-1}.
$$

For a known exact $B$ and nonzero excess, the same recurrence produces forecasts $\widehat F_n$ with the finite-time guarantee

```math
\|F_n-\widehat F_n\|_F/\sqrt d\ \le\ \binom n2\sqrt\delta .
```

The identity and exact recurrence are [proved in Lean](../../collection/Inside-Returns/ReturnTest.lean). The [paper](TwoTimes.md) gives the stability proof, noise allowances and an extension to every real time under a time-independent Hamiltonian with a strict frequency bound. This is an application of the equality case of [the Schwarz inequality for positive maps](https://doi.org/10.1215/ijm/1256051007). No priority claim is intended.

Two times can require many experimental settings. Measuring $B$ generally involves $d^2$ complex entries and a phase reference. The result concerns signed amplitudes with no intervening disturbance. An exact zero is a mathematical statement. Experiments give uncertainty bounds. A positive excess flags a failure of this particular recurrence. Other ways to predict the motion remain possible.

**A sharp limit.** At a single observed state, cyclic shifts on three and four states both give amplitudes $1,0,0$ at steps zero through two. At step three they give $1$ and $0$. The excess is positive in each. [Check both counterexamples and the saturated cases](../../collection/Inside-Returns/times.txt).

## 2. How the observer acquires a map

Consider a finite simple graph with binary signs at equilibrium and identical, positive Ising couplings. At each attempt choose a site uniformly and, with a specified positive activation probability, redraw it from its conditional equilibrium distribution. Form a pulse by multiplying the square-root equilibrium amplitudes by the sign at a chosen site. Compare two such pulses using the reflection walk of [the device paper](Device.md).

Let $M_k$ be their signed overlap after $k$ steps and $C_k$ the ordinary equilibrium correlation after $k$ fresh updates. For a pair at graph distance $l$,

$$
M_0=C_0,\qquad M_k=M_0\quad (k\le l),\qquad
M_{l+1}-M_0=2^l(C_{l+1}-C_0)<0.
$$

Thus **two distinct sites share a link exactly when $`M_2<M_0`$**. For a connected pair, subtract one from the first changed step to get the shortest path length. The initial overlap can already be large. What matters is its change.

[The Lean timing proof](../../collection/Inside-Returns/ConeTime.lean) and [the edge equivalence](../../collection/Inside-Returns/SignalLaw.lean#L27) use no coordinates. A site choice can carry a dependence only one link at a time. Equilibrium keeps a two-site reading unchanged until the update sequence includes the whole route. Positive coupling prevents the shortest contributions cancelling. The [signed square control](Controls.md) shows how cancellation can defeat the distance reading with mixed signs.

| Six sites, measured from A to F | First change | Links on a shortest route | Wave drop / ordinary drop |
|---|---:|---:|---:|
| Line | 6 | 5 | 32 |
| Add a shortcut | 4 | 3 | 8 |
| Close the line into a ring | 2 | 1 | 2 |
| Remove the middle link from the line | None | Disconnected | Undefined |

[Exact rational verification](../../collection/Inside-Returns/maptest.py) covers every labelled simple graph on one to four sites plus these four six-site graphs. The decoder receives only the return tables. All 470 distinct-site comparisons match a separate graph search. [See values](../../collection/Inside-Returns/maptest.txt). On the six-site line even the amplified first change is only about $5.15\times10^{-7}$.

There are other ways to learn a graph. Under the finite pair model the exact equal-time correlations already identify its couplings via strict convexity. [Controls](Controls.md) explains this and details a sign-only test. See also [learning from Glauber dynamics](https://arxiv.org/abs/1410.7659). The result here links a local timing test, a wave and a probability experiment. The inferred distances count links of the supplied interaction graph. Recovering them does not derive physical space, Lorentz invariance or curvature.

## 3. What changes for a smaller observer

Take the [same apparatus](TwoTimes.md), observe only the span of the single-sign pulses and account for their nonorthogonal initial overlaps. For the zero-field model with finite couplings and positive activations the excess vanishes exactly when every site has at most two neighbours with nonzero coupling. The [junction argument](Modes.md) also gives the first failure in a return to just one root. With attractive links and the nearest junction $r$ links away, the restricted forecast first disagrees at step $2r+2$.

The [previous edition](../Inside-Branches/Rank.md) let an experimenter choose a sequence of local updates. Now use one fixed rule, drawing a uniform random site on every attempt. At $v=4/5$ an exact prediction of one sign's future means for arbitrary initial distributions needs the following numbers of independent real directions.

| Layout | Readout | Directions |
|---|---|---:|
| Eight-site line | End | 8 |
| Eight sites, arms of lengths 1, 2 and 4 | Any one site | 128 |
| Nine-site example with a loop | Any one site | 255 |
| Ten sites, arms of lengths 1, 2 and 6 | Junction | 512 |

[Exact finite certificates](Krylov.md) show that one unchanging rule can expose every direction previously reached by choosing updates. The symmetric four-site star reaches only four of eight at the centre. The rank counts information about an arbitrary unknown distribution needed by an exact continuous summary. A realised eight-sign configuration still fits in eight bits. The rank-128 matrix has condition number at least $2^{506}$. Resolving every direction from noisy records is a very different problem.

## 4. Where the single proof begins and ends

[SignalLaw.joint](../../collection/Inside-Returns/SignalLaw.lean#L111) imports [BranchLaw.joint](../../collection/Inside-Branches/BranchLaw.lean#L123). Its starting hypotheses are two nonzero complex return laws satisfying [exchange positivity](../../collection/One-Proof/InsideKernel/Law.lean#L107) on composable histories with reversal. The [representation theorem](../../collection/One-Proof/InsideKernel/Law.lean#L257) supplies finite matrix dimensions $n,m$. These hypotheses already have mathematical content beyond the statement that an observer is bounded.

| Stage | What follows | What the construction supplies or still requires |
|---|---|---|
| [Comparison](../Inside-Comparison/README.md) | The matched comparator uses $v=2nm/(n^2+m^2)$ | Preparations, histories, transport and reading rules |
| [Population and wave](../Inside-Collisions/README.md) | Earlier conditional predictions share that parameter | The admissible interactions and schedules |
| [Branching](../Inside-Branches/README.md) | A cubic response, earlier tree test and supply identities for unequal dimensions | The contact and graph hypotheses of each result |
| [Equilibrium](../../collection/Inside-Returns/HeatSpace.lean) and [update](../../collection/Inside-Returns/WeightedRun.lean) | For unequal dimensions, $`0<v<1`$. The constructed redraw has a normalized stationary law and detailed balance | Choose any finite nonempty simple graph, coupling $`\mathrm{atanh}\,v`$ and activation $(1+v^2)(1+3v^2)/8$ |
| [Gate](../../collection/Inside-Returns/TwinGate.lean) and [calibration](../../collection/Inside-Returns/QuietLift.lean) | An explicit isometry and swap realize the law. Every calibrated lift has the same compressed block | Loading transition amplitudes on two configuration registers can be costly |
| [Repeated motion](../../collection/Inside-Returns/ReadBack.lean) and [two-time test](../../collection/Inside-Returns/ReturnTest.lean#L105) | For **any** rival finite unitary, matching the constructed walk's first matrix and second real trace is equivalent to matching every integer return | Stable step, same observed input space and phase-sensitive readings |
| [Memory and equilibrium](../../collection/Inside-Returns/MemoryLaw.lean#L126) | For a Hermitian first reading, the three conditions together are equivalent to zero excess | The hypotheses concern all active directions and all coherent fixed states |
| [Fixed generator](Driver.md) | A Hermitian generator has the prescribed even powers. A trace criterion selects the same square action for any Hermitian rival | Continuous dynamics, its units and its physical implementation are inputs |
| [Geometry from changes](../../collection/Inside-Returns/SignalLaw.lean#L27) | The return law recovers adjacency and distance for the specified positive model | The graph is recoverable from data. Which graph occurs in nature remains open |

The joint statement actually constructs a finite instance for each graph. It also covers other lifts under the stronger calibration identities. [Device](Device.md) gives an alternative implementation for degree at most three using a reversible local permutation, including the cost of preparing the supply. That implementation, the rank certificates, the smaller-observer characterization and continuous-time estimates have their own arguments and tests outside the combined Lean proof. [See the complete audit](Checks.md).

## 5. The remaining selection problem

At fixed Hermitian first matrix $A$, the smallest possible average signed return at two steps is $2\mathrm{tr}(A^2)/d-1$. The reflection walk realizes it. Repeating the unreflected collision $U$ gives the same first matrix and the largest possible second average, one. Both are reversible. At the four-site junction in [the calculation](../../collection/Inside-Returns/times.txt) the two averages are **0.0509011434 and 1**.

This is a concrete choice between laws with the same first record. The first maximizes the average squared displacement of the input vectors after two steps, since that displacement is $2-2a$ in a fixed phase convention. Calling maximum displacement a principle would add an assumption. The [selection theorem](Selection.md) now identifies precisely what makes that extremum automatic. Both mechanisms can use the minimum active space, have reciprocal second returns and preserve one known equilibrium. The unreflected collision also admits additional fixed states whose visible projections change after reset. That difference decides between these two rules. The next physical question is whether the three requirements follow independently from the resources and repeatability of an observer that prepares, compares and restores its own records. Finite resources alone do not entail minimum use of them.

A second way to challenge the inference is [the phase test](Challenge.md). At $v=24/25$ two proposed gates agree on all real input probes but a specified complex input yields event probabilities **0.2402 and 0.0001**. For a static device [the timed test](Test.md) gives **0 and 0.153172349** under two ideal alternatives. These are calculated targets, with no hardware observations yet.

The broader programme includes [internal transport](../../collection/00-INSIDE.html), [matter](../../collection/00-MATTER.html), [gravity](../Common-Cone/README.md), [spinor tests](../The-Ninth-Tick/README.md), [record restoration](../Collective/Negentropy.md) and [the original reconstruction](../../collection/00-OPEN.html). Their independent assumptions and open problems remain. The present theorem establishes when a bounded record suffices inside a class of models. A universal law selecting the substrate, graph, couplings, particles, physical clocks and observers remains open.