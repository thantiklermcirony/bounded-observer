# R507 · Can observers discover the limits of their own records?

**Daniel John Murray · Bounded Observer · 31 December 2026 · Ongoing research**

[Interactive example](R507-memory.html) · [Papers in reading order](Draft-R507/README.md) · [Proof ledger](Draft-R507/Kernels.md) · [Replay](R507-replay.txt)

Imagine two people agree perfectly about every record they have ever compared. Would they notice if something erased part of their shared memory? It depends on which records they can make and what their comparisons can reveal.

The outside reader's strongest question is about the starting conditions. Can the programme explain how an observer could establish a shared fact without first assuming a complete description of the world? R507 takes one part of that question and makes it decidable inside a specified finite quantum model.

## A test from inside

Give an observer repeatable preparations and an instrument that compares two copies with a plus or minus reply. Let them combine those replies across trials. With exact averages, they can infer two numbers without being told how large the carrier is.

* **Occupied levels** count how many independent memory levels the preparations use in total.
* **Independent comparisons** count how many distinct directions the records and their combinations let the observer distinguish.

If the second number equals the **square of the first**, a perfect return of every tested state forces every use of the occupied memory to be undisturbed, even when it is entangled with the active system. If the count falls short, we can construct a rival operation that passes every return test while changing another record. The criterion concerns all positive, probability-preserving joint operations under the assumptions below. [Derivation and procedure](Draft-R507/Occupied.md).

## The case that made the difference

Use two mixed preparations on a three-level memory. Add three more levels in two different ways. Supply the search only with answers to comparison questions.

| What the simulator did | Occupied levels found | Independent comparisons | Required | Would perfect returns settle it? |
|---|---:|---:|---:|---|
| Used the original pair | 3 | 9 | 9 | Yes |
| Left three extra levels empty | 3 | 9 | 9 | Yes, on the three used levels |
| Split the population across two identical blocks | 6 | 9 | 36 | No |

In the last row, erasing the phase relationship between blocks passes every supplied return test. The [exact calculation](Draft-R507/Occupied.txt) distinguishes the cases even though the last two have the same physical size in the simulator and give the same count of independent comparisons. No experiment was performed.

[Two suitably chosen mixed preparations](Draft-R507/Mixed.md) suffice in every complex memory dimension of three or greater. For a two-level memory it takes three. These counts assume accurate equality checks with repeated copies. They do not imply that two individual observations can certify a device.

Other results give [exact search lengths](Draft-R507/Depth.md) for controls starting with one pure memory state, [a sign experiment](Draft-R507/Access.md) to separate specific rivals and [a quantitative guarantee](Draft-R507/Errors.md) for imperfect results on a larger set of pure inputs. A small phase or a tiny population can change the exact answer while making the difference almost impossible to see. Deciding what finite data can support is essential.

## Can the reader be trusted?

A three-level memory whose reader reports the wrong sign one time in four can imitate a six-level memory with a perfect reader. The [supplement](R507-reader.md) proves that the two models give identical sign histories for every allowed comparison tree that immediately discards one output at each comparison. A longer run of the same observations cannot settle this.

Change one operation. Keep both outputs and ask the same question twice before moving on. The predicted chance of a disagreement is **37.5% versus zero**. This needs an undisturbed repeat measurement and independent reporting errors. A device that simply repeats a mistaken answer could still fool the test. These numbers are predictions for explicit competing models.

Run `python -B R507-reader.py` alongside this overview with the Draft-R507 directory present. The [supplementary replay](R507-reader.txt) includes the occupied-dimension checks, 256 exact branch comparisons, asymmetric reporting and a further consistency check. Its [script](R507-reader.py) uses the Python standard library. The supplement is separate from the six central transcripts and the Lean targets.

## The foundational audit

| The reader's question | What this calculation actually uses |
|---|---|
| Is space assumed? | No spatial coordinates, physical distance or spacetime metric enter. The trace supplies a geometry of comparisons. The paper makes no inference from that geometry to physical space. |
| Is time assumed? | Controlled operations can be ordered. No elapsed time enters the depth bounds. The order and ability to repeat operations are inputs. |
| Are objects assumed? | An identifiable memory, an active system, preparations and a way to match copies across trials are supplied. The size of the occupied sector can be inferred. |
| Is shared reality assumed? | The same operation and comparison rules must apply to the trials. Three sign means can test equality of two density matrices under those conditions. They cannot certify a common external cause of all records. |
| How much quantum structure follows? | The founding One Law gives a finite trace representation. The new Lean result derives every finite comparison-tree trace from that law. Acting on the represented system, supplying copies, the joint state cone, the probability rule and the comparison instrument are further premises. |
| Does it pick out our universe? | No. Distinct laws and many physical realizations remain possible. This result concerns what can be identified within them. |

The pasted assessment is a useful test of the research direction. Its enthusiasm supplies no independent evidence for the premises. The next question is whether the same dynamics that produce the records can also supply a repeatable comparison with calibrated error, without an independent protected reference. A competing world that produces identical reports while changing the records would identify exactly which further premise is necessary.

All calculations use synthetic examples. The 27 Lean statements support named steps. The full identification, depth and error theorems remain written proofs awaiting independent review. The broader programme still needs an account of dynamics, matter, gravity, cosmology and the emergence and experience of observers.
