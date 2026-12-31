# What survives when an observer loses the history of a measurement?

**Daniel John Murray · Bounded Observer · R481 · 31 December 2026 · Local research draft**

[Follow a six-step path](Six.html) · [Short overview](../Where-we-stand-R481.md) · [Proofs and replay](README.md)

## Abstract

A reader can lose the time of a measurement, the sequence of operations, or the calibration shared between carriers. Each loss leaves different information. We derive a return formula connecting the programme's exchange law to the performance of a three-carrier quantum memory. A reversed six-step word is necessary in general. Its real trace can be measured by comparing two cyclic permutation outcomes around one parallel forward application. The same word measures the failure of two relative transports to commute. We also give a finite word criterion for simultaneous classical and quantum storage and compare four kinds of clock access in the explicit R480 walk. The results assume specified physical operations. They do not select the dynamics of nature.

## 1. A link between field measurement and memory

Take three reversible histories $a,b,c$ in the [return law](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). The law reconstructs finite matrices of dimension $D=W(1)$. Assume $D\ge2$. Add an implementation on three addressable carriers and coherent access to their permutations. Encode a qubit in the two-dimensional standard permutation representation. Prepare the other factor of that sector maximally mixed. If the three carriers undergo the same rotation, this memory is protected. This is the familiar noiseless subsystem under collective rotations.

What does an observer need to predict the damage when the motions differ? Put $`x=a^*b,\ y=b^*c,\ z=c^*a`$. Although $xyz=1$, the order $xzy$ can carry a signal. Let $F$ be the unconditional Bell fidelity of the fixed decoding in [the derivation](Six.md), counting leakage as failure. Then

```math
 6(D^3-D)F=D^3-5D+D\sum_{u=x,y,z}|W(u)|^2+
         2\mathrm{Re}(W(x)W(y)W(z))-\mathrm{Re}\,W(xzy).
```

The last return is also $D(1-J)$ in real part, with $J$ the normalized squared commutator cost in [R472](../Draft-R472/Loops.md) for the two motions measured relative to arm $a$. All these quantities are unchanged by a common choice of output frame. The expression needs no background metric.

**Why six matters.** Two specified six-state devices agree on all 364 single-carrier trace queries through length five. Their reversed returns are $+2$ and $-2$. Their memory scores are $46/315$ and $47/315$. Both satisfy the original law. This supplies a constructive counterexample to any universal prediction of this score from shorter individual traces. It also shows why exchange positivity and a physically distinct prediction must be kept separate.

**The readout.** Start three carriers maximally mixed. Read a cyclic permutation label before and after one forward application of each arm in parallel. The probability that the labels sum to zero modulo three is $55/162$ or $53/162$ in the two cases. No operation has to run backwards. More generally three pair settings and this one triple setting suffice to predict the separate memory experiment. [The test specification](Trial.md) includes the statistical margin, failures of the assumptions and a direct simulation of the code. [The formal link](Exchange.lean) imports the programme's original theorem through [Return.lean](Return.lean). It establishes the matrix score. The physical interpretation in terms of coding, entanglement and measurement is written mathematics.

## 2. When the unknown history is a sequence

The [word-span argument](Capacity.md) applies to any finite alphabet of reversible operations. One needs the complex return table and access to the final device to use the result. Let $m_i$ be the multiplicities of irreducible sectors of the hidden actions. With freedom to choose an encoding, the exact number of classical alternatives that can each carry an arbitrary $d$-dimensional quantum state is
$$
                  \sum_i\left\lfloor m_i/d\right\rfloor .
$$
The same bound holds when the reader may announce failure but must have some positive exact success for every alternative. It is enough to include all forward words through length $D^2-1$. A bounded Gram calculation recovers the multiplicities from exact returns. If the reader can measure only the original history algebra, the surviving states inside a repetition sector may be wholly inaccessible. This is why the exchange controls in the first experiment have to be named.

These distinctions preclude a universal memory threshold in terms of carrier count alone. A common fixed known unitary at unknown time can preserve a qubit on the two orders of a pair of eigenvectors. An arbitrary unknown common rotation requires three carriers for guaranteed protection. Arbitrary independent rotations of every carrier can remove that guarantee entirely.

## 3. When the unknown history is an age

For one fixed isometric launch and an arbitrary unknown integer age, [the spectral calculation](Worst.md) gives both the best guaranteed exact success probability and the best guaranteed deterministic Bell fidelity. A finite choice of hidden times suffices to attain the obstruction. The spectrum determines which sectors can retain the state. A reader can attain both optima, in their respective tasks, at every age. For a calibrated qubit pair the same proof gives a sharp drift limit for a specified conditional decoder, even with unknown drift sign.

For a bounded window the answer changes. In [R480](../Draft-R480/Main.md) there was no clock. Append a two-state clock initially independent of the system. One known pure spin is launched. Every age in the consecutive window has positive probability. Require exact restoration of the arbitrary source state, including outside entanglement, on success.

| Access or design | Last width with positive average success | Full-rank hidden launch spin |
|---|---:|---:|
| Clock missing, or all clock states have identical support | 13 | 6 |
| Read the clock first and keep only its classical outcome | 14 | 7 |
| Keep the same clock quantum until a joint operation | 26 | 13 |
| Change the clock to indicate parity perfectly | 27 | 13 |

The middle two rows use phase ratio $(5+12i)/13$. The parity row may throw away an entire age class. [The polynomial certificates](Spin.md) treat every pure spin and distinguish success at every age. [The general theorem](Clock.md) proves the generic qubit threshold $3N<2mD$ for $D\ge3$ and $m$ occupied clock phases with specified genericity. Exceptional designs can beat it. Matching a pair of system phases permits unbounded windows for a known launch, with a guaranteed probability at least $1/76$ in the 20-dimensional example. The construction needs exact tuning.

**An important scale check.** At 26 uniform possible ages with the fixed untuned clock, the best of the three named launches succeeds with probability about 0.002780264. A one-in-a-thousand unreported sign flip of the clock removes the possibility of perfect recovery there. The fixed filter can still yield a flagged Bell fidelity above 0.9954 for that test. [The exact optimization bounds](Rate.md) separate the frequency of the flag from fidelity on flagged events. An approximate guarantee for every state does not follow from the Bell example alone.

## 4. What is still a physical premise?

The return theorem supplies a matrix representation. It does not tell us which words actually occur, that three carriers share a motion, that permutations are implementable, or how an observer obtains a calibrated reference. A finite observer can in principle test the agreement of the memory and the exchange readouts in a specified machine. The same agreement follows from ordinary quantum mechanics. Nothing here establishes a unique Hamiltonian, spacetime dynamics or an empirical confirmation of the full programme.

The next question concerns the controls themselves. If the only interactions available to the reader also appear on the unknown paths, what minimum extra physical record lets the reader implement the permutation test, and what survives if that record drifts with the apparatus?
