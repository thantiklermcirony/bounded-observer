# R278 · Can the same qubit answer both observers?

**Daniel John Murray · The Bounded Observer · Research draft · 27 December 2026 UTC**

[Interactive experiment](index.html) · [Setup](Reader.md) · [Main theorem](Every.md) · [Verification](Checks.md)

Suppose an observer checks whether two signals form a quantum pair. A later reader must recover a partner for the newest signal, even when the earlier observer kept their result. Let the later reader reuse the earlier partner. Can one fixed operation work however the first person chose to measure?

**The answer depends on which choices remain hidden.** In this model the first observer may perform a complete Bell measurement on the two qubits or omit it. The second has access to the older qubit and any amount of auxiliary memory, with no access to the newest qubit, the earlier setting or its record. The newest qubit is only brought into the final comparison after the decoder has returned its answer.

## An example with a 95% initial pair probability

Require the final comparison to pass with certainty if the earlier reading was omitted. Optimize over preparations and decoders, holding that initial probability fixed.

| Possible earlier measurements | Best guaranteed chance of a final pair |
|---|---:|
| One specified Bell basis, with a suitable encoding | 100% |
| Two specified mutually unbiased Bell bases | 33.6652% |
| Any Bell basis | 29.8326% |

The guarantee is the smallest chance among the allowed earlier choices. **Fifteen specified settings give the same optimal guarantee as the entire continuous family.** The result includes an explicit decoder that attains the bound. With the initial probability left unrestricted, the corresponding ceilings are 100%, 62.5% and 50%.

### Reading path

1. [The reader and the record](Reader.md) gives the experiment, the single-setting solution and a short proof of the unrestricted ceilings.
2. [One operation on a whole code](Code.md) asks which probabilities and coherent histories a device can preserve at once. It also explains why a binary check that always passes may carry no information.
3. [The two-choice calculation](Two.md) gives the exact optimum for initial probabilities of at least 25%. A failed shortcut is preserved.
4. [Fifteen settings](Every.md) reduces every qubit Bell basis to two averaged tests for this optimization. The [solution](Optimum.md) covers perfect omission and numerical checks allowing imperfect performance.
5. [What to measure](Protocol.md) specifies a finite test and the controls needed before interpreting a violation.
6. [The evidence map](Checks.md) separates [23 Lean results](Record-log.txt), exact arithmetic, constructive simulations and two numerical optimizations.

### What this settles

One must specify which earlier choices and records the later reader can access. A single well-chosen recovery can work for a known question while failing for other possible questions, even with shared physical storage. The mathematical result assumes repeatable quantum preparations, projective measurements and a fixed causal order. It neither establishes which of those operations a falling observer could actually perform nor derives a spacetime or a law of emission. No physical trial data enter the calculation. No claim of priority is made.
