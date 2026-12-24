# R88 · How far can a map take you back?

Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research

**[Try the two devices](Demo/index.html)** · [The two-way proof](Ledger/README.md) · [Physical recorder](Spin/README.md) · [Verification](Checks.md) · [Previous question](../R87/What-remains.md)

An observer sees a light go out. Did somebody turn it off, or did somebody press clear while it was already off? The rule can predict the light perfectly. Working backwards from the dark bulb gives two possible pasts.

There are two different ways to lose the return journey. A **change of coordinates** can preserve everything, until the instrument rounds the result. A **physical reset** can move the old distinction into a part of the world the observer can no longer read. The two cases call for different experiments.

## 1 · The count and its inverse

A device displays one bit. It must obey either of two commands, flip the bit or clear it. Suppose that for each command the underlying physical operation can be reversed. No other register is allowed to take old information away. With either initial bit possible, how many states does the whole device need to work through $h$ commands?

The [answer](Horizon/README.md) is exactly $F_{h+3}$, where $F$ is the Fibonacci sequence. [Lean proves both necessity and attainability](Sharp/Sharp.lean). Eight states suffice for three commands. Thirteen are needed for four. A four-bit store can handle four commands perfectly and cannot handle every five-command sequence.

Now count pairs of possible visible histories that finish at the same reading. There are $a$ histories ending in zero and $b$ ending in one. The count is $a^2+b^2$. **The Euclidean square has a direct operational meaning here.** It counts agreements.

[The next proof](Ledger/README.md) takes those ordinary counts to a bounded reading and back. In the project's original additive coordinate the step is exactly $2\log\varphi$, with $\varphi$ the golden ratio. The same number enters the [long-run rate](Rate/README.md) in different units. The additive step divided by $2\ln 2$ is the infimum of the required outgoing bits per update when a finite device may periodically use fresh storage. Both numbers come from the same growth law.

An exact reading determines the horizon and hence the minimum size of this device. Three decimal places already conflate steps 3 and 8, despite their requiring 8 and 89 states. More digits can separate those histories of the calculation. They cannot reconstruct a particular past from a cleared bulb.

## 2 · A rival that agrees at first

Replace flip by hold. At first both models give agreement counts 2 and 5. The next count is **13 for flip and 10 for hold**. The usual calculation remains valid in both. The law connecting successive normalized readings changes.

For invertible real two-by-two linear dynamics, the [formal criterion](ReturnMap/ReturnMap.lean) identifies exactly when the specified squared-length recurrence works for every starting vector. The matrix must commute with its transpose. A single instrument trace may be too weak to establish this. The example derives a condition for a particular two-way map. It does not imply that every observer sees these dynamics or that physical spacetime has this curvature.

## 3 · Where can the old information go?

| Question | Answer in this edition |
|---|---|
| [Can fresh storage keep the controller small?](Rate/README.md) | The least asymptotic capacity equals the largest stationary conditional uncertainty about the previous class given the next class and current command. Flip or clear needs about 0.69424 bits per update in the limit. Hold or clear has zero limiting rate but cannot run forever in a fixed closed device. |
| [Can quantum storage evade the limit?](Noise/README.md) | At zero error it has the same minimum dimension. For one specified test of a closed 16-dimensional quantum memory the mean success probability is below 88.006%. This proposed test uses standard quantum information theory. |
| [Can the previous scattering comparator fit inside finite walls?](Room/README.md) | Yes, for a specified inspection window in this model. With an optional energy restriction and encoded input the dimension is below $10^{60}$ and the error in one probability stays below 0.00063. |
| [Can we return a physical measuring pair to blank and keep a copy?](Spin/README.md) | Seven positive angular interactions leave two readable flags for the same bit. The source orientation within a sector and the working pair return. With the stated finite preparation the probability error is below 0.00063. A naive three-pair reset gives only 1/4 success on triplet inputs. |

The physical calculation implements a label copy and coherent undo. A sector superposition becomes correlated with a retained record, so restoring every superposition perfectly would also require removing every outside copy. The mathematical flip-or-clear theorem applies to a different task. We have yet to build the optimal controller and its command supply from the same spin Hamiltonian. We should not multiply these one-run accuracies together as though the runs and supplies had been proved independent.

## 4 · Implications for a theory including its observers

[R87](../R87/README.md) asked how a person could use a theory that describes them. Here, a device knowing the exact law can calculate its own horizon of guaranteed operation. It can predict when it will need more physical storage, even before it knows which command will arrive. An observer can also calculate when a particular instrument will stop distinguishing two answers. Learning the distinction tells us whether to improve the instrument, retain a physical record or restrict the question.

These statements are conditional on a defined machine and access rules. A finite room and energy cap, tuned interactions, available commands and prepared blanks are supplied inputs. The next physical test is to realize the command selection and the program's history storage in the same reversible dynamics, with all incoming resources counted. The larger question of which laws our universe selects remains open. Neither these proofs nor the numerical examples establish experimental confirmation, human predictability or a theory of subjective experience.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
