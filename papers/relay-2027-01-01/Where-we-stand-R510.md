# What can observers establish from inside their world?

**Daniel John Murray · Bounded Observer R510 · 31 December 2026 · Ongoing research**

[Interactive calculation](R510-reference.html) · [Main proof](Draft-R510/Faces.md) · [Formal scope](Draft-R510/Kernels.md) · [Replay receipt](R510-replay.txt)

The outside reader's most useful question was whether the programme can account for the standards it uses to make measurements. Consider a small part of that problem. Two people can prepare records, ask a device to compare them and use the returned record again. Can they discover a shared reference without someone outside the experiment handing them one?

**Under the conditions below, they can characterize one uniquely.** There must be a record that gives the same average reply when compared with every normalized input. It is also the record with the smallest average reply when compared with an independent copy of itself. This gives two ways of recognizing it.

## What the calculation added

R509 started with comparisons and separately tested a rule called the Jordan identity. R510 proves that rule follows from simpler conditions. The observer still needs a stable device, independent preparations, a finite-dimensional space of record differences and ordinary mixing. The signed return from a comparison must be symmetric and bilinear. Three other requirements carry the proof.

1. **Every genuine direction has positive squared length in the comparison data.** This includes differences between mixtures.
2. **Reordering a triple preserves its mean product of signs.** Compare the first two, reuse the result against the third and multiply the replies. The average must agree if you begin with the last two.
3. **Comparing identical copies respects a boundary.** If their mixture rules out alternatives, the signed difference of the two returns cannot require a direction outside that face of the possible records. Returning the same record on average is sufficient.

The proof works by reducing the number of directions at each step. The very boundaries that limit the observer make the argument possible. The geometry used here measures differences between records. We supply no ruler for physical space.

These conditions have consequences. With the specified labels, **two independent records can never yield a plus less than half the time in the ideal probability law**. A confidently lower rate would force us to examine the hypotheses, calibration or sign convention. Finite samples can of course fluctuate. The [competing models](Draft-R510/Rivals.md) show what can break if a premise is removed.

## A number the observer can count

Use the mean sign, the fraction of plus reports minus the fraction of minus reports. Under an added assumption that the comparison algebra is simple, the [ratio of the strongest to the weakest self-comparison](Draft-R510/Levels.md) counts the number of distinguishable algebraic levels. In the example the extremes are 1 and one third. Reduce the sign strength by a quarter and they become three quarters and one quarter. The ratio stays at three.

This counts the levels visible to the experiment. A larger memory can encode the same records and conceal extra distinctions. For example, a three-level system with half-strength comparison and a six-level system with two identical equally populated blocks and full-strength comparison can give the same records at every step of the restricted experiment. Both give an accessible count of three. The calculation does not establish the true size of the carrier.

A further argument considers two copies. If product preparations cover the independent directions, their means factorize, both algebras are simple and there is no increase in maximum self-mean beyond products, then the possible dimensions select complex Hermitian matrices. The last condition is automatic with a perfectly sharp local comparison. The dimension argument has [prior work](https://arxiv.org/pdf/2001.11421#page=15). Our application uses the internally determined reference to account for the count of levels.

## What remains open

The algebra, reference and sign bound have Lean proofs. The rank formula and the physical interpretation of combining two copies are written arguments. Lean also checks the final integer elimination after the classification and size conditions have been supplied. [The guide](Draft-R510/README.md) explains how to reproduce each check. No physical experiment was run. Ordinary classical and quantum systems both meet the core theorem in suitable examples.

The next critical question is **whether independent preparations exhaust what can be learned about a pair**. If an interaction can expose a direction invisible to every separately prepared probe, local comparisons alone cannot rule it out. This question joins the programme's work on hidden memory to its choice of complex quantum theory. An independent reason for the composition rule would carry more weight than another example built with that rule already installed.

The outside reading sharpened the question. It provides no independent validation. The programme still needs an account of which physical dynamics make these devices possible, why those dynamics describe our universe, and how life and subjective experience arise within them.
