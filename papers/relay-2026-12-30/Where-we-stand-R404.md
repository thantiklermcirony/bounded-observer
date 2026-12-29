# How much of a world can an observer infer from inside it?

**Daniel John Murray · Bounded Observer programme through R404 · 30 December 2026 · Local research overview**

[The short paper](Draft-R404/Memory.pdf) · [Try the experiment](Draft-R404/index.html) · [Studies and proofs](Draft-R404/README.md) · [Replay](R404-replay.txt) · [R403 review](Where-we-stand-R403.md) · [Public overview through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The point of the project

A universe that contains us also contains the clocks we use to time it, the instruments we use to measure it, the material that stores our memories and the physical processes through which we compare answers. The central question is whether requiring all of these to work together selects a common dynamics and explains the effective laws we already know.

R404 gives a particularly clear example of what it would mean to answer part of that question. A local observer can establish something about a physical system beyond direct reach. The observer can also prove that another, apparently similar question would be far harder to settle. Both limitations come from accounting for the actual intervention.

Imagine keeping one half of an entangled pair and letting the other half travel through a device twice. At the end, the pair always fails the comparison you expected it to pass. What happened inside? A simple miscalibrated rotation can cause exactly this. So can an interaction with an unseen memory. The endpoint alone gives no reason to prefer one explanation.

Now run the experiment many times under the same conditions. On one group of trials you check the first turn. On a second you let the first turn happen, then replace the travelling system with half of a fresh pair. The hidden part keeps its history. You check the new pair after one more turn. Pool these local checks equally. Separately test the original pair after both turns without interrupting it.

The numbers are small enough to remember.

| Model | Local error | Final agreement | What follows |
| --- | ---: | ---: | --- |
| A qubit rotating by 45 degrees alone | 50% | 0% | The endpoint is compatible with an ordinary rotation. |
| A qubit exchanging charge with a four-level memory | 42.14% | 0% | The pair was entangled with hidden memory under the stated controls. |
| A controller warned whenever a replacement occurs | 25% in the demonstration | 0% | A false signal is possible. The controller breaks a premise of the test. |

The test comes from a theorem. If the pair and memory have a positive partial transpose after the first turn, the pooled local error $p$ and final agreement $f$ must satisfy

$$
 2p+\sqrt f\ge1.
$$

This covers every separable joint state, whatever the size of the classical history. Loss is allowed. A missing local result counts as an error, and a missing endpoint counts as no agreement. The result says something stronger than “a memory affects the future”. A sufficiently large violation forces a particular kind of quantum correlation across a specified physical division. The [written proof](Draft-R404/Hidden.md) also bounds an entanglement measure without seeing the memory. Under these assumptions the second row requires negativity of at least 0.07857 to the shown precision. It does not identify the material storing the memory or attach any subjective meaning to entanglement.

## What had to be proved to get there

### 1. How much an ordinary record leaves open

[R403](Draft-R403/README.md) found a two-qubit example where complete readings on a fixed grid allow a 16-state classical simulation. Leaving one question unread on selected turns permits a rotating phase that defeats every fixed finite classical state count over all exact histories. The rival still has access to ordinary stochastic transitions. A continuous classical direction can reproduce this effect. The decisive distinction was the permitted memory and timing budget.

That left a harder inverse question. When a rotation appears in the record, what is really rotating? [Two devices](Draft-R404/Filter.md) give the same visit counts and final signs at all ages. A third physical level is enough to hide the difference. If independent full states can be compared, [ten overlaps at four visits](Draft-R404/Four.md) identify an actual two-dimensional rotating subspace. Three visits can be fooled. Access to every hidden degree of freedom is an expensive premise.

### 2. What changes when the observer can intervene locally

[Three visible inputs](Draft-R404/Port.md) at randomly sampled ages can certify a proposed local rotation on reachable histories when ideal replacement leaves hidden memory untouched. For a fixed horizon of $N$ turns a short-test error $p$ bounds the joint probability of reaching the endpoint and answering wrongly by $3N^2p$. The coefficient is sharp for that test. In this convention early losses contribute zero to a wrong-outcome indicator, so survival is a separate number. The two-rate witness above has a different scoring rule and uses a retained reference.

The coherent [apparatus audit](Draft-R404/Audit.md) uses a control pair and interference to check whether replacement disturbed the hidden state. The implementation needs a returned sign to avoid rejecting a perfect lossless device under the specified interference test. It still needs a trusted way to send the control, isolate the reference and stop an extra wire from announcing the trial. A claim about the instrumented experiment need not hold if the apparatus is removed.

### 3. How much freedom hidden physics has

The [finite record criterion](Draft-R404/Ledger.md) handles the uninterrupted and fresh-pair probabilities for any specified finite number of turns. It allows loss and arbitrary finite hidden size. Two real two-by-two matrices and two scalar variables per turn are enough to decide mathematical compatibility. Every feasible table has a finite construction with an internal counter. This is a statement about the listed experiments. A fixed hidden dimension, a restricted Hamiltonian or a single infinite history can pose further constraints.

For lossless comparisons the [exact minimum](Draft-R404/Arc.md) has an unexpected form. At long horizons and fixed endpoint angle $X$, the best possible average local error scales as $L(X)^2/N^2$, where

```math
 L(X)=\int_0^X\sqrt{\cos^2 x+\frac{\sin^2 x}{d^2-1}}\,dx
```

for visible dimension $d$. This elliptic integral is the natural distance for a particular prediction problem. It is derived by minimizing what the observer can detect. Assuming that a given physical angle always costs the same amount to detect would miss the effect of accumulated memory. Ordinary coordinates still describe the motion correctly. What changes is the relation between those coordinates and a finite experiment.

### 4. Detecting a connection before identifying the shape

[One Hamiltonian](Draft-R404/Site.md) couples a stationary qubit to a wave at a single site. On this model a short test certifies an entangled memory under a range of conditions independent of the network size. The leading short-time coefficient contains the probability that a two-step walk returns to the site. That is a concrete link between the quantum comparison and local transport. A measured coefficient could reject the proposed coupling and walk rule. Many geometries can share the coefficient.

[Two periodic networks](Draft-R404/Transport.md) have the same number of sites, identical local dynamics and markedly different long-distance transport. One can make the ratio of their lowest positive frequencies arbitrarily large while both frequencies vanish. With periods 8 by 8 by 8 and 4 by 8 by 16, the computed entanglement scores are 0.0883798104 and 0.0883797929. Both clear the positive threshold. Telling them apart by the small difference between these scores would be much harder. A longer protocol with a stable reference can resolve sufficiently different shapes without counting elapsed turns, using independent stopping choices and many launches.

An inference about geometry and a mechanism that actually selects a geometry are separate problems. Grouping indistinguishable networks does not change their total physical probability. In the model of a finite equilibrium reader with bounded interaction strength, its ability to change the odds of two events is bounded as well. This prevents a reader with a fixed coupling budget from reversing an exponentially large statistical disadvantage. The work does not establish such an exponential disadvantage for our universe.

## The programme as a whole

| Question | What the present work supports | What a complete theory must add |
| --- | --- | --- |
| What does an observer start with? | Finite records, controlled comparisons and procedures for updating them. The [public formal work](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) proves finite representation results with explicit hypotheses. | Derive or justify which questions compose, what operations are physical and how a subsystem is identified. Boundedness alone does not give the apparatus assumed here. |
| Quantum mechanics and time | [Intrinsic stopping](Draft-R403/Stop.md), [two clocks](Draft-R402/Route.md) and R404 narrow what can be learned about an internal evolution. | Select the common physical law and account for the source, comparison frame, calibration, clock, energy and reusable records within it. |
| Matter, forces and constants | [Motion](Draft-R388/Motion.md) and [charge exchange](Draft-R404/Charge.md) give restrictions and model realizations. | Select observed particle content, couplings, masses and scales. A conserved generator chosen in a circuit does not identify a fundamental interaction. |
| Geometry and gravity | [Local reconstruction](Draft-R390/Permanent.md) and R404 separate accessible geometry from global transport. The public overview records conditional gravitational arguments. | Select spatial dimension, causal order and a stable background. Explain why clocks and matter share the same geometry and how the geometry responds to energy. |
| Cosmology | Earlier work identifies ambiguities in reconstructing histories and the role of boundary data. | Supply testable large-scale evolution and initial or selection conditions, then compare with independent astronomical observations. |
| Life and adaptation | [Repair](Draft-R398/Repair.md) and [preparation costs](Draft-R400/Main.md) identify tasks for which physical records are useful or necessary. | Show under which material and environmental conditions systems maintaining and reproducing those records arise. A memory required for a task does not establish the inevitability of life. |
| Selfhood and experience | The observer's choice of what to retain and what to replace can have measurable consequences. The [IDA branch](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes signals from reports. | Connect a physical self-model to subjective experience with independent evidence. These quantum models provide no mental-health intervention or explanation of emotional experience. |
| Evidence | A short test can exclude an entire alternative under named controls. The mathematical constructions include counterexamples. | Independent review, physical implementation and comparisons with established accounts. The proposed experiment tests an intermediate-state claim inside quantum mechanics, so its success alone would not distinguish the programme from quantum mechanics. |

## Where to put the next effort

The largest outstanding assumption in the new example is that we supply the interaction between the root and the wave. It has a special rotational symmetry, a scalar root state and three exterior components tied to the Pauli matrices. The natural next test is to vary that structure and ask what the records force. Does local conservation together with an identifiable exchange and a stable reference select this coupling on the reachable sector, or can inequivalent couplings reproduce all the measured rates? Distinguishing these possibilities would help locate the line between reconstructing a device and selecting a physical law.

For an independent reader, the most useful first target is [the short proof of the hidden-memory test](Draft-R404/Hidden.md). Attempt to violate it with a separable memory while preserving all controls. The next target is the [constructive converse](Draft-R404/Ledger.md), including its assertion that no hidden-size search is necessary for the specified observations. The [7,000-launch proposal](Draft-R404/Charge.md) gives conditional error rates under independent preparations and a 0.001 absolute calibration allowance. The optional audit needs further data. No physical experiment or independent referee report is claimed.

## What is verified

The [guide](Draft-R404/README.md) links ten calculation scripts and six Lean files with 29 supporting declarations. The strongest operator results remain written arguments. The earlier work is preserved in the cumulative local research archive. [GitHub](https://github.com/thantiklermcirony/bounded-observer) and the [profile](https://github.com/thantiklermcirony) carry the public edition through R362. R363 through R404 are local drafts. All demonstrations are synthetic. No count of papers or proofs measures how close the programme is to selecting our universe.
