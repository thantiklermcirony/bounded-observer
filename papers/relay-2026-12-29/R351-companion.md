# When does a map follow from the readings?

**Daniel John Murray · Bounded Observer · R351 companion studies · 29 December 2026 · Research in progress**

[Complete overview](Load-R351/Overview.md) · [Original study](Inside-R351/README.md) · [Reproduction and limits](Load-R351/Checks.md)

**Start with [When do return readings imply a network?](Load-R351/Recognize.pdf)** The observer receives names for launch buttons and a way to change their couplings. No site coordinates or list of endpoints is given. Under an explicit finite wave law, measurements decide whether one ordinary weighted graph can account for the observations, up to changes of basis. A positive result gives the graph's nonisolated vertices, bond incidences and weights. A negative result can identify a global inconsistency even after every local test agrees.

## What was assumed, and what was removed?

| Paper | Starting point | Conclusion |
|---|---|---|
| [Recognize](Load-R351/Recognize.pdf) · [text](Load-R351/Recognize.md) | Arbitrary complex coupling matrix with two sectors, independently scalable rows, all rows accessible, calibrated return series | An exact graph recognition criterion. With $m$ rows the worst-case Taylor order is $2m$, sharp for $m\ge4$. Local evidence can miss a phase around a loop. |
| [Map](Load-R351/Map.pdf) · [text](Load-R351/Map.md) | The system is an incidence graph, possibly weighted with additional hidden bonds | A ratio determines which named bonds meet at the same endpoint. It survives unknown load sizes and a common smooth detector with nonzero slope. A separate calibrated finite test requires an error budget. |
| [Weak](Load-R351/Weak.pdf) · [text](Load-R351/Weak.md) | The original four-site specimen with two equal static increases | A useful probability gap costs inverse time in the size of the increase. The best limiting gap of 43.75 percentage points costs cubic inverse time, with a sharp leading constant. |
| [An exact failure](Load-R351/Stability.md) | A hidden change on one unmarked bond | A star and triangle can have identical returns at every time for one load. Three load settings recover the shape under a specified one-defect model. |
| [Earlier clock](Inside-R351/Read.pdf) | A designed larger graph implementing a schedule | A single physical bond can launch a signal whose terminal site always carries the right label on arrival. |

The table runs from the most general representation question to the more specific instruments. A calibrated comparison, an uncalibrated limiting ratio and an engineered device rely on different resources. Their conclusions cannot be merged while discarding their assumptions.

## Why a local success can be misleading

Three bonds that meet pairwise could form a star or a triangle. A triple product resolves the ambiguity. Beyond that, in a larger system a phase may travel around a loop and remain invisible to every shorter closed walk. No choice of static row strengths exposes it at an earlier Taylor order. At the first affected order the contributions from different shortest loops have one sign, so they cannot conceal each other. [See Sections 5–7](Load-R351/Recognize.md) and [the exact examples](Load-R351/recognize.txt).

This is a test for a representation. A different hidden basis can preserve all the evidence. The equations assume the ability to vary named couplings independently. Deriving that access and the underlying dynamics remains a central open task. There is no new experimental evidence in these files.

[Archived study](Bounded-Observer-R351-companion.zip) · [Replay log](R351-companion-checks.txt) · [Previous local overview](Programme-overview-R351.md) · [Prior public edition](Programme-overview-R333.md)
