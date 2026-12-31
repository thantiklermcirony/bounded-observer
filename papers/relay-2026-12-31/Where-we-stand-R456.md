# R456 · What does the arrangement of a memory cost?

**Daniel John Murray · Bounded Observer · 30 December 2026 · Local draft for review**

[Main argument](Draft-R456/Main.md) · [All files and checks](Draft-R456/README.md) · [Previous result](Where-we-stand-R455.md)

Suppose a machine receives fair coin flips and produces independent results with a 75% chance of heads. A head sits one energy step above a tail. On average the outputs gain a quarter of a step each. Where does that energy come from, and where does the uncertainty go?

[R455](Draft-R455/Stream.md) found the ideal cost when the machine can organize its private memory freely. R456 asks whether the same limits survive when each part of the store carries energy on its own or shares an energy term with a neighbour.

![Minimum energy and a finite count test](Draft-R456/Cost.svg)

## The answer

**At the smallest possible memory rate, the arrangement matters.** For the example, the machine must absorb about 0.189 bits of missing randomness per output. If it provides only that much storage in a long run, the store ends nearly as random as possible per site. Its final energy is then close to the average over all its states. For separate two-state cells or a line of coupled neighbours, that average has to sit a definite distance above the bottom.

| How the free storage energy is arranged | Minimum initial extractable energy per output | Left above ground in the attaining design |
|---|---:|---:|
| Separate two-state cells | 1/2 step | 1/4 step |
| Two-state sites with nearest-neighbour pairs | 1/3 step | 1/12 step |
| Any pair may interact | 1/4 step | Approaches zero per output |

The [lower bound](Draft-R456/Edges.md) covers even interactions that cannot be minimized simultaneously. A different [storage design](Draft-R456/Build.md) attains each rate under the stated freedom to choose local energy scales. [Fixing a stricter energy ceiling](Draft-R456/Cells.md) can cost extra memory. The [scheduled circuit](Draft-R456/Operate.md) preserves energy in each exchange. Its controller is still supplied.

## A count that could challenge the model

Ask whether at least 7,470 of 10,000 outputs are high. The independent 75–25 law gives about **75.97%**. A source with at most 1,900 two-state sites on a line, a total energy range of 2,500 steps or less, and a contact cost at most one step per site gives **less than 0.131%** under the exact conservation and preparation conditions. Contact cost measures how much of the source Hamiltonian must be retained to account for what changes at a particular site.

The [finite proof](Draft-R456/Reject.md) uses integer counts and a probability upper bound. Two controls change the available interactions. One beats a bipartite bound with the same dimension, width and contact ceiling. Another can match a chosen count exactly while leaving the rest of the distribution unresolved. A single impressive match can therefore conceal an inadequate model.

## What this contributes to the wider programme

An observer with a specified memory and energy budget can rule out entire classes of hidden connections, even without knowing the exact microscopic motions. That inference requires evidence for the budget, independence of inputs and energy conservation. It cannot identify the shape of space from output frequencies alone.

The sharp remaining implementation question is whether the higher local costs can be attained with the timing, controller and all private states included in one spatially local, time-independent machine. An internal clock was possible in [R455](Draft-R455/Clock.md) with arbitrary access to the data. That access now matters.

Nineteen selected Lean statements and six calculation transcripts accompany the written result. The proof uses quantum mechanics and a defined experimental contract. It does not derive quantum mechanics or establish an empirical law of nature. [Prior research and credit](Draft-R456/Context.md).
