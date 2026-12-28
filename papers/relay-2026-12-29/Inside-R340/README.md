# What a shared record tells us about the world that wrote it

**Daniel John Murray · Bounded Observer · R340 · 28 December 2026 · Local research draft**

[Programme overview](Overview.md) · [Try the writer](writer.html) · [Try the hidden battery](index.html) · [Reproduce the checks](Checks.md)

Imagine two launches of the same device. A switch starts down in one, up in the other. Later nine readers can each tell how the switch started. What did the possibility of those nine answers already require of the physics at launch?

## Count the answers, then look back at the motion

Suppose each term of the fixed generator can touch at most two of the readers. To connect the two finished alternatives, a product of terms must reach all nine. Miss even one and that reader can tell the alternatives apart perfectly, making the transition matrix element zero. Four terms can reach at most eight. Five can reach all nine.

**The same four zeros must have been present before the records were written.** The fixed generator commutes with its own evolution. Hence its powers have exactly the same matrix elements between the launch states as between their evolved versions. This is a restriction on one physical process, with no backwards causation.

For $m$ perfect readers with at most $k$ touched by any term, the first possible power of time in the transition amplitude between the complete launches is

$$
q=\lceil m/k\rceil .
$$

[The proof](Copies.md) works without measuring distance. [Lean checks the vanishing](Copies.lean). A finite writer with a built-in clock attains the first allowed power. It starts with one source and $m-1$ blank bits and leaves $m$ readable labels at a specified time. The clock and its couplings cost resources. This copies the label. It cannot give every reader a copy of an unknown quantum state.

There is also a connection to the founding return data. If one launch has return tables of maximum rank $r$ and a nonzero transition to the other is ever observed, then $m\le k(r-1)$. A rank inferred from one small sample is insufficient. The [paper](Copies.md) gives the rank argument, finite-error inequality and precise meanings of “reader” and “transition”.

**How long can a record last?** Under one static finite Hamiltonian a genuinely new register cannot be perfectly readable throughout an interval. [The reading window](Window.md) gives a time cost for writing many copies, an error bound and an example of a useful imperfect memory.

## A second route through symmetry

If commands mix every traceless direction of a signal and a fixed channel respects those commands, **one** receiver answering even one sharp question perfectly must carry the whole signal on its used space. If **two** separate receivers can both answer the question perfectly, its translated versions must all commute. They define a list of mutually exclusive alternatives. A connected continuous symmetry leaves each alternative fixed. This explains which information can be shared under those assumptions.

[Records](Records.md) gives a finite test using R125. If both readers score 99% on a balanced two-level question, a sufficiently mixing set of changes must expose at least a 13.64 percentage point drop for some rotated reader test. That is a bound from the model. The [synthetic example](records.txt) loses 49 points.

## How can two observers compare their clocks?

| Question | Result and limitation |
|---|---|
| [Can they compare actions before defining seconds?](Orders.md) | Interfering two orders of operations gives a return table under explicit mixing and invariance tests. [Accuracy](Accuracy.md) gives finite-error bounds. |
| [Can one exchange fix more than one setting?](Exchange.md) | For two linear signals with scalar centered squares, one active direction and conservation of the sum on a generating set force equality of the entire quadratic forms. [Robust](Robust.md) quantifies the accuracy. |
| [Must the other system also be a qubit?](Clock.md) | A conserved exchange with two noncommuting qubit controls forces matched steps inside an arbitrary partner. Other motions can survive. |
| [Can opposite handedness hide behind identical energies?](Orientation.md) | Yes. In a specified continuous family it forces zeros of a coherent transition. Combining probabilities from different channels can conceal them. |
| [Who pays for a mismatch?](Catalyst.md) | A finite battery can hide it. A phase test at complete arrival can exclude it under the stated endpoint assumptions. |
| [Does agreement travel across a network?](Network.md) | One relay can contain two independent clocks. Every local exchange can work perfectly while the endpoints disagree. |

## Scope

The two routes through finite records use different assumptions. Neither one implies the other. The generator, the operations that can reach each reader, the preparing of blanks, the time allowed to read and the means of comparing systems all carry physical information. The present work constrains candidate dynamics through the records they could support. It leaves open why our universe realizes any particular candidate. [What remains across the programme](Overview.md) · [Formal and numerical coverage](Checks.md)
