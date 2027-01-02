# Two neighbours, one bit and the size of their world

**Daniel John Murray · R556 · Local research edition · 1 January 2027**  
[Start here](Draft-R556/README.md) · [The proof](Draft-R556/Horizon.md) · [How to read it](Draft-R556/Reading.md) · [Lean](Draft-R556/Horizon.lean) · [Verification](R556-replay.txt)

Imagine a pair of neighbours in a ring. They may hop, and when they meet they can make or remove a place. The observer is given two possible starting sizes. All motion rules are shared. Can any record made by the pair tell which one they started in?

**The first moment that knows.** If the smaller starting size is L, all energy moments below order L−2 agree. At exactly that order the difference is the hopping weight raised to L−2. This survives any shared interaction depending on the shorter gap. Look at the paths contributing to that reading. Only one can just get around the other way in the available steps. That path also gives the size of the difference. The same exact records identify part of the interaction assumed in the model.

**How to see it.** For the worked case of 35 versus 36, a polynomial of degree 48 applied to each energy lets 43 independent readings suffice for a 5% error guarantee, allowing 10% uncertainty in the making amplitude. Alternatively read only whether the particles are still neighbours at time 10. The smaller start yields less than 20%, the larger more than 30%. A threshold of one quarter and 600 fresh trials gives the same error guarantee. These results assume zero potential and size price, fixed hopping units, controlled preparation and the stated measurement rules. The clock can be noisy in a specified way. How to supply it internally remains open.

**What moves.** A [separate argument](Draft-R556/Bound-pair.md) shows that on the unbounded model a positive share can move to larger and larger rings while the particles stay close under three attractive potentials. The proof concerns a component of the evolving quantum state. A hard maximum gives recurrences and charging for size changes the conclusion. Detecting the size is possible even with no growth.

**What was checked.** Both kernel tools accepted the 13 walk statements and rejected a deliberately changed result. The exact calculations include 455 first differences, 910 cap checks and 1,680 recovered interaction entries. The numerical and analytic extensions are identified separately. These are consequences of one candidate dynamics, with no measurements of the natural world. The outstanding step is to derive an apparatus and a clock under the same rules, including how their records alter the evolution.
