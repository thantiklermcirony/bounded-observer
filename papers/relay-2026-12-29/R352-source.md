# R352 companion · What does shared evidence cost?

**Daniel John Murray · Bounded Observer · Ongoing research · 29 December 2026**

[Programme overview](Source-R352/Overview.md) · [Eight-page paper](Source-R352/Blank.pdf) · [Explore the budget](Source-R352/index.html) · [Formal construction](Source-R352/Pack.lean) · [Reproduce](Source-R352/Checks.md)

The [earlier paper](Inside-R352/Share.pdf) asks whether two observers with apparently identical maps can infer that they are studying one system. A [common source](Inside-R352/Source.md) can help. This study asks how to produce such evidence without hiding the work in the initial state.

## What changed

1. **Account for the order we supply.** Start with a completely mixed system and one blank register. With unrestricted joint control the best common coverage is explicit. The register cannot be returned to its original pure state if the system has gained order. [Derivation](Source-R352/Blank.md) · [Capacity proof](Source-R352/Fill.lean)
2. **Build the preparation.** For any specified state the smallest possible number of register levels is one of two consecutive integers. The [Lean construction](Source-R352/Pack.lean) verifies a permutation and orthonormal columns for the upper bound. The paper gives a family that needs the extra level.
3. **Distinguish a repeated average from genuine independence.** In the example, eight systems reaching the same average can require as few as six register levels. Eight exact independent preparations require at least 26. [Proof and finite rates](Source-R352/Batch.md)
4. **Ask who supplies the operations.** The original private gates cannot improve the starting coverages. With additional coherent access to both detectors a sequence can approach a useful optimum without knowing their overlap. This extra access already relates the two detectors. [Construction and obstruction](Source-R352/Access.md)
5. **Let the source change.** An independent choice made after delivery yields a statistical test even if the source adapts to the past. The proposed 530-hit threshold in 2,400 attempts assumes the four-direction calibration. It is a conditional prediction with no collected data. [Decision rule and cost](Source-R352/Late.md)

These results quantify a role for ordered starting conditions. The calculations assume finite quantum dynamics and specified control. Explaining how a physical observer obtains a blank register or a sufficiently independent choice from the same dynamics remains open.

[Archived study](Bounded-Observer-R352-source.zip) · [Replay log](R352-source-checks.txt) · [Previous local overview](Programme-overview-R352.md) · [Prior public edition](Programme-overview-R333.md)
