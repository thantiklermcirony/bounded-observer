# What could a small observer mistake for fresh noise?

**Bounded Observer · R439 · Daniel John Murray · 30 December 2026 · Research draft**

[Try the model](Draft-R439/index.html) · [Proofs and calculations](Draft-R439/README.md) · [Previous question](Where-we-stand-R438.md)

A machine keeps a short circular list of signs. Each time a qubit passes through, the next sign decides whether to flip its phase. The list never changes. Another machine makes a fresh fair choice every time. Could an observer inside the experiment tell them apart?

In a **17-visit calculation**, the circular list has 1,742 starting positions. A small observer can compare two possible paths coherently. We bounded the difference in every allowed final event probability by **10.45 percentage points**. That bound covers every pair of Pauli settings, every input on the two paths and port, and every stopping visit. The calculation evaluates 131,071 possible nonempty subsets of positions.

A second observer keeps the entire sequence using a reference for each visit. It can ask whether the observed sequence ever occurs on the circular list. The event probability differs by **98.68 percentage points** between the machines. The devices are unchanged. The difference comes from what the observers kept. [See the numbers](Draft-R439/offsets.txt) and [why the bound works](Draft-R439/Exact.md).

## Two decisions determine what the observer can learn

**Keep more of the past.** For a specified catalogue of closed quantum laboratories and independent Pauli errors, the relevant rate is the smaller of the noise entropy and the laboratory's storage per visit. A private device starting pure needs that many qubits per visit in the worst case. A fully mixed start can halve the cost. If the device must also contain the system that purifies its initial mixture, the saving disappears. [The rate theorem](Draft-R439/Main.md) accounts for intermediate entropy budgets and nonzero error.

**Measure more precisely.** Even the small two-path observer has enough settings to determine a process given exact probabilities across separate preparations. Under fair phase noise, halving the allowed probability error every two visits already costs the pure simulator the full rate of one private qubit per visit. At fixed positive tolerance below one half the same family needs only a logarithmic number of private qubits. [The precision theorem](Draft-R439/Precision.md) connects those two limits.

## How this fits the whole project

A program that passes every check of a summary can still fail a question about the original sequence. A physical observer pays for the ability to ask that question by keeping records, supplying controlled interactions or resolving smaller differences. The computing branch gives us examples in which the correct answer can be checked directly. Its success is evidence about the particular programs tested. The mathematical link is the rule for deciding which histories a record is allowed to merge.

[The return calculation](Draft-R439/Room.md) shows how specific exact relations between controls identify a laboratory within a finite world. The remaining factor must then accommodate private memory. The return law alone does not supply the controls, the launch state, the time step or a reason for nature to choose this noise. The next physical question is how to certify that division of the world when the returns themselves are known only to finite precision.

The full results are written proofs for review. [The replay](R439-replay.txt) lists the 34 Lean statements checked and seven synthetic calculations reproduced. These findings concern the resources needed to reproduce observations in a quantum model. Deriving our universe's dynamics, matter, spacetime, cosmological state and the origin of experience remains open.
