[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Collisions/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much of the motion follows from the observer's record?

**Daniel John Murray · The Bounded Observer · Ongoing research · 22 December 2026**  
[Run the experiments](../../collection/00-COLLIDE.html) · [Joint Lean theorem](../../collection/Inside-Collisions/SharedLaw.lean#L77) · [Reproduction and scope](Checks.md) · [Earlier framework map](../../collection/00-EXPLORE.html)

Two rules bring the same system to the same equilibrium. Each can preserve the record we care about. Which one should an observer use to predict what happens next?

Give the observer a specific limitation. It can keep the average sign at each site. It must predict the next averages for any preparation, including preparations with hidden correlations. In the binary model below that demand selects the **relative rates** of local change. It also restricts the interaction graph. A line works. An ordinary junction with three independent neighbours can hide information the observer needs.

The central calculation ties three different experiments to the same two source dimensions. It starts at the [previous comparison theorem](../../collection/Inside-Comparison/Convergence.lean#L92) and extends it through [SharedLaw.joint](../../collection/Inside-Collisions/SharedLaw.lean#L77). It makes the assumptions that select the motion visible.

## One comparison, three tests

| Question | What to change | Prediction in the model |
|---|---|---|
| Does each local average carry enough information? | At a three-way junction reverse the product of the three neighbouring signs while keeping all one-site and pair distributions unchanged. | For the 3 versus 4 comparator at the stated coupling, a full redraw gives a central mean of about −0.470 or +0.470. [Derivation](Selection.md) |
| Can a bounded reader distinguish two rates with an unknown clock? | Randomize two target bits. Allow at most one contact. When the first bit changes, count how often the initial bits differed. | For 3 versus 4, 50% under rule A and 3.92% under B. With ideal controls, eight observed changes suffice to keep both decision errors below 3.7%. [Design](Discriminate.md) |
| Does a coherent readout have the predicted timing? | Compare two relaxation modes, repeat on a coherent detector, then reverse the sign of its response. | For modes 1 and 2 on twelve sites, the decay ratio and squared frequency ratio both equal about 0.25894 under the reversal condition. An extra flag energy can split them. [Proof and diagnostics](Waves.md) |

These are prospective checks. Eight changes can require many attempted contacts. Reading only the first output bit still needs knowledge of the initial preparation. All three examples use the same overlap $v=24/25$ in different settings. No new laboratory observations enter this edition.

## What is forced, and by what?

1. **Source.** The [exchange law](../../collection/One-Proof/InsideKernel/Law.lean#L107) uses trips that compose, an order-reversing operation, complex weights and positivity over all finite exchange histories. Applying it to two nonzero return functions yields two finite representations. In the specified neutral preparations a swap and two singlet tests give scalar responses $1/n,1/m$. The [matched detector](../Inside-Comparison/README.md) yields $v=2mn/(n^2+m^2)$, and fresh difference-port readings have probability $b=(1-v)/2$.
2. **Motion.** Independently addressable single-sign contacts preserve a binary pair equilibrium. Predicting every next mean from present means forces the conditional equilibrium mean to be affine. On the homogeneous line this removes a hidden triple term. With two fresh supply bits, occupation conservation and maximum exchange per available contact, the target transition probabilities are unique. Changing the retained information or sacrificing speed changes the conclusion. [Selection and counterexamples](Selection.md)
3. **Implementation.** A [reversible collision](../../collection/Inside-Collisions/BathMove.lean) realizes the rates using an additional independent fair bit. [Two static Hamiltonians](Clock.md) generate finite histories including unsuccessful attempts. One uses linear source couplings with extended interactions. The other completes an ordered sequence with more elaborate couplings. Both use an engineered clock and initialized registers.
4. **Price of repetition.** A [finite reservoir](Resources.md) can pass all equilibrium and adjacent-time tests and fail on the third reading. For exact universal simulation of $t$ ticks from independent classical samples of an unknown bias, $2t$ supplied samples are necessary in the worst case and sufficient with the stated controls. An error allowance can lower the budget.
5. **Waves.** A different readout couples coherent alternatives to a record of which pair responded. Calibration, distinguishable parity sectors and zero response on both valid coherent records fix its matrix of response inner products. Reversing the sign of this coupling must undo the motion for the squared frequencies to follow the claimed law within the specified block construction. The resulting long-wavelength expression is the one-dimensional massive wave dispersion after rescaling time. The [derivation](Waves.md) includes the different clocks, extra zero modes and a nonadditive many-mode spectrum.

## Where the larger programme stands

This result narrows the class of laws under additional operational requirements. A finite reader need not insist on exact averages. Requiring every individual contact to preserve equilibrium is stronger than requiring equilibrium for the whole system. The fastest rule needs an optimality assumption. A detuned detector survives the initial calibration tests. The simplest scalar closure forces paths and cycles, which leaves a genuine problem for a branching world.

The next physical question is which finite records can carry the missing correlations through a branching interaction while retaining locally checkable dynamics. That bears directly on whether the earlier [matter](../../collection/00-MATTER.html), [spinor](../The-Ninth-Tick/README.md) and [gravity](../Common-Cone/README.md) constructions can use the same substrate. The physical selection of dimensions, constants, couplings, higher-dimensional geometry, cosmological history, life and subjective experience remains open. The older [source experiments](../../collection/00-CYCLES.html), [internal paths](../../collection/00-INSIDE.html), [reconstruction theorem](../../collection/00-OPEN.html) and [negentropic comparison](../Collective/Negentropy.md) remain accessible.
