[All studies](../../ORDER.md) · [Original source](../../collection/Internal-Paths/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A rule and a replay

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Research in progress**

[Try the experiment](../../collection/00-INSIDE.html) · [Combined Lean theorem](../../collection/Internal-Paths/Select.lean#L33) · [Checks](Checks.md) · [Prior edition](../../collection/00-OPEN.html) · [52 earlier chapters](../../collection/00-EXPLORE.html)

A falling signal can teach a finite observer a rule it cannot reproduce forever in its available space. Two things can be true at once. A short set of exact comparisons can establish agreement about every future history in a specified class of models. The physical space needed to reproduce **every interval** of such a history can keep growing.

The [combined theorem](../../collection/Internal-Paths/Capacity.lean#L172) puts the comparison and the resource limit in the same formal argument. Its most important distinction is between **describing a law** and **carrying a reversible implementation of everything the law describes**. The observer is represented here by its physical operations and records. No claim about experience is required.

**New connection to matter.** [Eight comparisons on one loop](Loops.md) distinguish the two previously proposed colour assignments where their normalized phase data differ, subject to physical access to the specified operations. The [extended Lean theorem](../../collection/Internal-Paths/Select.lean#L33) proves that a pair passing the whole reconstruction test with these assignments must have scalar colour blocks on the tested loop, with phases whose fifth powers are one. It leaves those exceptional cases and other candidate families open.

**How little access is enough?** The [two-use test](Channel.md) removes the separate determinant reading and coherent bypass on nonscalar loops. In the explicit six-dimensional example, one use per independent shuffle gives exactly the same channel in both models. Holding the shuffle for two calls gives a decision with 4.05% error after five independent pairs at equal priors. A separate swap control also estimates unknown persistence in the specified partial-redraw model. The two ideal slopes are 1 and 11/21, and both become unidentifiable at zero persistence. This is a proposed operation on a specified model. No physical loop has been measured.

## A way in

At each step a selected outcome of a fair coin has amplitude $1/\sqrt2$. The target after $k$ steps is $2^{-k/2}$. Build a finite reversible system with 2,048 oscillating modes and read their average. It tracks the target to absolute error below 0.075 through step 524,256. At 524,282 it misses by more than 0.1 for the first time. At 524,288 the modes come back into alignment, giving one where the target is $2^{-262144}$.

The precise return time comes from this example's phase grid. **The eventual failure is general** under the closed, finite, all-interval assumptions. Even a newly designed reader at each horizon cannot support arbitrarily long histories if the available dimension stays bounded and one input direction fades exponentially. [Lean proof for that direction](../../collection/Internal-Paths/Precision.lean#L46). The [paper](Precision.md) connects this to any repeated nonunitary square contraction and proves the scaling laws.

| What accuracy means | Coherent dimension needed for the scalar model through $L$ steps |
|---|---|
| Exact on every interval | $L+1$ |
| Fixed relative error, for example 10% | At least a positive constant times $L+1$ |
| Fixed absolute tolerance strictly between 0 and 1 | Of order $\log(L+1)$ at large $L$ |

Dimension counts the number of orthogonal modes. A register of $b$ qubits has $2^b$ dimensions. This comparison excludes the clock and the cost of programming the gates. A coin can be sampled with different resources. The replay problem asks for its complex branch amplitudes and covers every possible start and end point without an intermediate reset.

## One formal statement

[HistorySpace.bounded_observer_with_reader](../../collection/Internal-Paths/Capacity.lean#L172) is the general result. The [selection theorem](../../collection/Internal-Paths/Select.lean#L33) specializes it to a pair of proposed loop spectra. It imports the earlier reconstruction theorem through the actual thermal matrix calculation and a construction of the live input and output spaces. [ThermalPath.in_the_world](../../collection/Internal-Paths/Sectors.lean#L149) also quantifies over every reader report meeting the interface.

**What goes in.** Two candidate complex return functions on the same trips. Each obeys [exchange positivity](../../collection/One-Proof/InsideKernel/Law.lean#L107) for every finite number of travellers and is nonzero on the identity. The action and outcome labels generate the trips, including the adjoints. Each labelled branch has one matrix. Each candidate gets an ordered pair of shifted clock matrices with a positive path through a strict gap and a common positive normalization. This specifies a family of readers. The order hypotheses suffice for the algebra. Physical Gibbs examples additionally use Hermitian energies and their actual partition functions.

The law supplies the two matrix sizes $n,m$ as the respective identity returns. For a finite menu and known sizes, compare a finite list. With infinite choices it is a length bound.

**The test.** Within each apparatus divide the signed terminal means by its own idle mean. Use the first reader to check one quadratic sum per action. Then require equality of the two readers' normalized comparisons for every pair of words each shorter than $n^2+m^2$. The quadratic test also uses products of up to four elementary factors when adjoints count as letters. Exact access to these expectations is mathematical. A noisy finite sample does not establish an exact equality.

**The equivalence.** Reports from the specified interface exist and pass precisely when the following conclusions hold together.

1. Both sets of branch records are normalized, nonnegative and consistent on every finite history, and they agree on all histories. Each instrument sums to probability one on every input state.
2. Repeat the first representation $m$ times and the second $n$ times. They agree up to a common unitary change of basis and at most one overall complex conjugation, in the sense of the [scaled return functions](../One-Proof/README.md).
3. For either model and any action, every listed branch can be repeated with exact coherent access to every interval, indefinitely in a fixed workspace, **if and only if there is one listed outcome**. All supplied labels count, even zero branches. The obstruction also holds with two genuinely possible outcomes.

The third statement follows from completeness and the separate dimension identity. It adds a consequence of the same hypotheses. Passing the comparison does not require building an infinite replay. The reverse direction [builds the ports](../../collection/Internal-Paths/Realize.lean#L90) for valid instruments. It establishes mathematical realizability of the input and output matrices, without assuming reports exist. Access to actual phase-coherent controls in nature still has to be justified.

## Where to check the argument

| Question | Result and limit | Evidence |
|---|---|---|
| Can an observer identify the dynamics from ordinary records? | Even complete channel access can hide a relative sign. A charge and phase test identifies which comparisons survive. | [Gauge](Gauge.md) · [712 menus](../../collection/Internal-Paths/gauge.txt) |
| Can the observer do it with an isolated device? | Two uses of the same channel suffice for a signed witness away from scalar loops. | [Phase-independent comparison](Channel.md) · [Checks](../../collection/Internal-Paths/channel.txt) |
| Can two proposed colour assignments still hide? | A new determinant test works for arbitrary unitary loops in the pair of models. One scalar fifth root can still hide the difference. | [Test and counterexample](Loops.md) · [6,302 cases](../../collection/Internal-Paths/loops.txt) |
| Can it build a reader? | Two routes realize the comparison in a thermal state. A moving clock gives another construction. An unmatched field breaks the calibration. | [Equilibrium](Equilibrium.md) · [Transport](Transport.md) |
| Can the result survive an energy coupling? | Yes for the factorized finite quantum load specified in the paper, including noncommuting load matrices. | [Matrix test](../../collection/Internal-Paths/equilibrium.txt) · [Conserving pointer](../../collection/Internal-Paths/stationary.txt) |
| How much must it retain? | Each step adds the rank of its loss matrix to the exact active dimension. Allowing additive error can change the growth law. | [Capacity](Capacity.md) · [Precision](Precision.md) |
| Can an observer actually read it? | In a seven-step sign experiment the same decision at 5% error takes 33 independent cold preparations or over $10^{27}$ warmer ones. | [Decision proof](Power.md) · [Interval checks](../../collection/Internal-Paths/power.txt) |
| Who pays for the blank memory? | The timed experiment needs a launch resource. Record order can supply blank memory under specified operations. | [Ledger](Ledger.md) · [Earlier work calculation](../Selection-Clock/Work.md) |

## What this changes for the wider project

The [previous edition](../One-Proof/README.md) asked how a comparison could exist inside the system. This edition realizes the **comparison function** in a finite model and places a lower bound on what internal access costs. It still assumes coherent implementation, a preparation, a measurement and a choice of interactions. Relative phases are physical resources when a bypass is present. There is no operation on an arbitrary isolated channel that produces them for free.

No spatial distance function enters the exchange law. A Hilbert norm and an observer's physical spacetime geometry have different roles. The finite norm used for errors does not establish a hidden spatial curvature or a failure of Euclidean measurements. Neither the clock Hamiltonian nor the thermal ensemble has been derived uniquely from boundedness.

The central open task is now sharper. Give the observer the operations available to the matter in the same candidate world, a finite supply of clean memory, a time horizon and an accuracy target. Determine which comparisons survive before the reference must be renewed. Two inequivalent candidate worlds that agree on that entire reachable set would rule out unique reconstruction under those premises. A positive result would have to exclude such pairs without putting the desired answer into the menu.

The [matter alternatives](../Collective/Rival.md), [causal reach](../Forest/Domain.md) and [geometric dynamics](../Whole/Argument.md) remain relevant constraints. Selecting a universal dynamics, the observed particles and their parameters, cosmological initial conditions, life and subjective experience are open. These proofs and simulations neither certify a complete theory of nature nor provide an empirical preference over ordinary quantum mechanics.
