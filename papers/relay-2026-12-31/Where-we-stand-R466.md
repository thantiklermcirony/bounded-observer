# When can an observer trust a map of its world?

**Daniel John Murray · The Bounded Observer · R466 · 30 December 2026 · Local research study**

[Start here](Draft-R466/README.md) · [Try the experiment on paper](Draft-R466/Trial.md) · [The theorem](Draft-R466/Main.md) · [Replay](R466-replay.txt)

Imagine a room in which a wave can return to the same place after travelling around the room many times. A very weak path can have an outsized effect on long waves because its contribution grows with the square of its displacement. The [previous study](Where-we-stand-R465.md) showed why no fixed observation time suffices if sufficiently long paths remain possible.

This study asks a different question. **Can the observer tell, from inside, when it has seen enough?**

There is a sharp answer for this family of worlds. Suppose we know a ceiling on the total contribution of all the paths. As we refine our observations we account for more of that total. If the gap between the ceiling and the true total is $s$, the best possible uncertainty radius for the whole law approaches **half that gap**. An observer can set a target above this limit and eventually certify it. Below it even unlimited patience cannot guarantee a reliable stopping rule. [The exact cutoff and equality cases](Draft-R466/Boundary.md) depend on what the instrument already tells us about its workings.

![Two diagonal measurements expose what the axes miss](Draft-R466/Diagonal.svg)

## An experiment small enough to specify completely

Two polarizations appear to agree on all three axes. In the example above, turn the launch diagonally and their squared speeds become 0.60 and 0.10. On the other diagonal the values reverse.

Choose between two launches by a fair coin each time. Wait one tick and ask only whether the wave reached an edge. With an independently justified total cap of 1.80, **314 or more hits in 1,024 trials** would count against a shared geometry. The probability bounds above follow from [exact arithmetic](Draft-R466/trial.txt). The test is designed for this example. There are no laboratory results.

Give the hidden paths more room in the budget and the conclusion changes. At a cap of 2.60 they can exactly restore a shared geometry while making their effect on any fixed finite experiment as small as desired. [The calculation](Draft-R466/Trial.md) gives both the construction and why a cheaper repair is impossible.

## What the observer needs

One independent measurement of the total with sufficient accuracy would let the observer recover the whole long-wave response. Another route uses the exact number of active channels and a looser cap. Once every channel has appeared, the waiting time bounds how weak the weakest channel could be, at a stated confidence. Merely knowing how many channels fit inside the apparatus does not do this. [See both methods](Draft-R466/Stop.md).

The hardest remaining question is where a real observer could get the cap independently. The proof assumes the wave law, three translation labels, access to boundary phases, calibrated preparations and repeated trials. It cannot establish that all matter in our universe shares a cone, or derive spacetime from bounded observation alone. [What Lean verifies](Draft-R466/Formal.md) distinguishes the formal inequalities from the written theorem.
