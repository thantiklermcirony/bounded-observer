# The cost of discarding the failures

**R468 · [Test instructions](Tests.md) · [Eight-state simulation](selection.py) · [Output](selection.txt)**

The target has the form $g=A/r$ from [the worked pair](Pair.md). Prepare a four-way internal selector with amplitudes given by the square roots of $(2/5,1/5,1/5,1/5)$. According to that selector apply
$$
 -I,\quad e^{ik_1 X},\quad e^{ik_2Y},\quad e^{ik_3 Z}.
$$
Undo the selector preparation. If the selector returns to its initial state, the amplitude block acting on the two-state system is exactly
$$
 \tfrac15\big(-2I+e^{ik_1 X}+e^{ik_2Y}+e^{ik_3 Z}\big)=A(k)/5.
$$
Every coordinate shift allowance is one. The block is embedded in a finite eight-state unitary. The chance of returning is $r(k)^2/25$ for every input. It ranges from **4% to 100%**. Conditional on return, the target law is exact, even on inputs entangled with a separate reference. The missing norm resides in the other outputs. The unit-vector argument in [the degree proof](Pair.md) does not apply to that block.

On the line of test B the unconditional flip probability in the designated block is $\sin^2(x)/25$. The two averaged flip rates are both 0.02, whereas the target gives approximately 0.23025 and 0.06387. The [script](selection.py) verifies unitarity and conditional agreement at all 512 points of a side-eight grid. The algebra holds at every setting.

This is also a link back to the project's record question. An observer given only successful records can see a perfect degree-one response even though the complete finite device uses only the simplest shifts. Recording whether a trial was attempted and how it ended changes what can be inferred.

[The optimal success ceiling](Ceiling.md) · [What more shifts buy](Depth.md) · [Interactive comparison](Records.html)
