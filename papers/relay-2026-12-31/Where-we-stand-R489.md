# A clock that is easier to read if you allow a small error

**Daniel John Murray · Bounded Observer · R489 · 31 December 2026 · Local review**

[Explore the curve](Draft-R489/Readout.html) · [Study and replay](Draft-R489/README.md) · [Cumulative guide](R452-R489.md)

Imagine a clock with four stops. The question is whether you are looking at the start or the finish. How stable can the answer be while the clock itself is changing?

A simple reader uses only which stop is occupied. A second reader may compare the waves at different stops. At 98% accuracy, the best simple reader has a worst-case rate of change of 0.48 in clock units. The second reaches about 0.4293. Above 98.64% the second reader loses ground. At 100% they both reach 0.5. [Why the curve bends](Draft-R489/Four.md)

**The more general result** starts with two records and the rule that moves the system. A finite set of exact comparisons determines the optimization even if we do not know the total size of the machine. One example gives identical answers to every question asked about the two records separately. Ask just one question involving both and it distinguishes an answer that can stay fixed from one that must be capable of moving. [The missing comparison](Draft-R489/Main.md)

When the returns obey two conditions, we can find the exact initial tradeoff and the point where it ceases to hold, without first choosing a spatial grid. [Proof and limits](Draft-R489/Spectrum.md) · [How to bound unseen modes](Draft-R489/Errors.md)

**Scope.** The clock is a model, the rule of motion is provided, and the best joint reader might be hard to build. Drift means the largest instantaneous rate of change of the response across possible input states. It is not energy use. Eight component statements are machine checked. The main matrix arguments are written proofs. [Check the scope](Draft-R489/Kernels.md)

**Next question.** The signs proof covers two relative phases. What survives for arbitrary phases, and can the clock itself implement a reader that attains this bound using only its internal records?
