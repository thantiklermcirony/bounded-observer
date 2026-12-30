# What does it take to read a law of motion?

**Daniel John Murray · Bounded Observer through R428 · 30 December 2026 · Local research after the R427 GitHub preview**

[Four papers and checks](Draft-R428/README.md) · [Earlier diagram problem](Where-we-stand-R427.md) · [Replay](R428-replay.txt)

Imagine putting a small bias on one spin and watching one spin at a time. The first traces can tell us the local fields. The next tell us which pairs are coupled, under a condition we can check. But two links that cooperate and two that oppose each other can look identical longer than expected.

## Five orders agree. The sixth can separate them.

Take a line of three spins. Reverse one of the two interactions and leave the other alone. Every one-spin response agrees in the example through the first five time derivatives. For the same spin measured along the same axis the sixth derivative is −5888 in one case and −6912 in the other, in the chosen units. [Check the numbers](Draft-R428/signs.txt).

[The theorem](Draft-R428/Signs.md) explains when this works for any number of spins. With known qubit axes, a closed system, calibrated time, a maximally mixed background and only one-site and pair terms, the first six derivative orders suffice for generic couplings. On [networks without triangles or four-cycles](Draft-R428/Girth.md) with invertible coupling matrices the conclusion holds without further exceptions. This is an exact derivative result. Estimating six derivatives from noisy hardware records is a separate and potentially difficult experiment.

**There is a limit even with unlimited time.** Reversing all pair interactions in one connected group leaves every one-spin record of this kind unchanged. Measuring one suitable two-spin product per group settles the remaining sign. On special couplings the ambiguity can be greater. A triangular prism and a graph with no triangles give identical one-spin records forever in one explicit example.

## One physical world, two questions

What we can make a device do need not equal what it does unaided. [With bounded reversible control](Draft-R428/Response.md), an effect that needs extra sites must first involve those sites, then remove them from the measured component. For two endpoints separated by three links the earliest such response has order five. In the [earlier line and star test](Draft-R427/Choice.md) one diagram permits a response above 0.198 at a fixed short wait while the other has an upper bound below 0.00134. This assumes the specified control and measurement access.

The wider programme aims to explain how a physical world can contain an observer who can learn its laws. Here the observer can recover part of a law that was previously supplied. The type of system, type of interaction, preparation and measurement contract still come from outside the derivation. Recovering unknown coefficients from data does not select nature's coefficients from first principles.
