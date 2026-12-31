# Which motions can a reliable observer use?

**Daniel John Murray · Bounded Observer R541 · 1 January 2027 · Local research edition**

[Try the counting ring](R541-counting-ring.html) · [Main proof](Draft-R541/Motion.md) · [Proposed experiment](Draft-R541/Balance.md) · [Technical guide](Draft-R541/README.md) · [Verification](R541-replay.txt)

When you choose what to inspect, the choice itself is a physical event. It can share a history with the evidence. What would have to be true of the device making that choice for its conclusions to be reliable?

## The case that changed the question

Imagine thirteen reports, with five hidden pairs that duplicate whether there is an answer, and three reports standing alone. A device selects one from each pair and all three singles. Every selected report looks independent of the others. The device can choose perfectly fairly between members of a pair. Even the source need never know which eight will come out.

Averaged over the hidden pairings, every list is equally likely. Every measurement on the inspected batches gives the same statistics as in a second world with thirteen independent reports. Yet in the specified sign-reading task, the best use of all thirteen gives **92.49%** accuracy in the paired world and **97.70%** in the independent one.

A single new comparison now has a purpose. After an empty inspection, check one omitted report. A hit there is impossible in the ideal paired model. In the independent model, the joint event of an empty inspection followed by this hit occurs in about **3.17%** of groups. [Construction and test](Draft-R541/Pairs.md)

## Run the reasoning backwards

Demand that the same physical selector support the R540 scoring rule for every stable pattern of reports and every stationary state. We derived the following implications.

1. **The rule forces equal sampling.** For both eight and nine inspections the exact score inequalities force every possible list to occur with the same probability. [Proof and error budget](Draft-R541/Lists.md)
2. **Equal sampling constrains the motion.** With one internal state per list, each energy must be distinct and each energy eigenvector must give equal probabilities to the lists. More internal states change that requirement in a precise way. [Selection theorem](Draft-R541/Motion.md)
3. **A cost assumption selects a graph.** Allow each connection to transport a memory reversibly. Use the fewest such connections. The possible lists must form one ring with equal coupling strengths. The change to the memory after a lap cannot leave a direction unchanged or simply reverse its sign. The two large examples use 1,287 and 715 lists. Every step changes just one report. [Construction](Draft-R541/cycles.py)
4. **The same motion can keep a count.** Add the incoming hit and subtract the departing one. This preserves a correct count and also preserves any initial mistake. When the sampling theorem holds, the error rate at a single reference list equals the error rate across the whole apparatus. [Count and failure case](Draft-R541/Record.md)
5. **One connection can favor a correct count.** A phase change on that link places correct counts at the lowest energy. Balancing two energy gaps in a smaller three-list model gives a precise prediction. [Energy calculation](Draft-R541/Balance.md)

## A number to test

Set the coupling strength to one. For the balanced three-list model, the energy levels for a correct counter should be −3, 1 and 2 multiplied by **√(3/7)**. For an incorrect counter they should be −2, −1 and 3 multiplied by the same factor. The three-list version tests the mechanism only. The accuracy figures above belong to the thirteen-report example.

The test requires independent calibration of the links and phases. A measured discrepancy could reveal a failed model or implementation assumption. This number is a property of the proposed apparatus, with no claim to a new constant of nature.

## Where this leaves the larger programme

The shape that emerged is the shape of the **possible questions**. It required a stable record, a specific test, a stationary family, Hamiltonian evolution and a cost choice. The reasoning uses no given distance between physical points. It has yet to explain why nature supplies these assumptions. Even labeling the apparatus has a [quantifiable cost](Draft-R541/Frames.md) in a model where all label permutations must be represented.

There is an important limitation. Both correct and incorrect counts remain dynamically possible. A preference for correct counts in the energy spectrum gives a low-energy guarantee. A closed device that starts in the wrong sector stays there. **What physical process repairs an incorrect record, where does the old information go, and how does the reader retain the evidence that the repair worked?** That is the next test for this route.

The 22 machine-checked statements cover specified algebraic and spectral steps. Eight calculation scripts and an interactive demonstration accompany the paper arguments. No experiment or outside peer review is claimed.
