# When does a history stop costing memory?

**Bounded Observer · R441 · Daniel John Murray · 30 December 2026 · Research draft**

[Proofs and checks](Draft-R441/README.md) · [Previous question](Where-we-stand-R440.md) · [Replay](R441-replay.txt)

Imagine a device that hands back a result after each visit, until a permanent warning stops the experiment. The person testing it can save every result, keep a reference and supply new inputs. The device itself must use the same internal machinery every time. How large does that machinery have to be?

If **every input risks a warning**, eventually the chance of still running becomes small. To match all event probabilities to a fixed tolerance, the device can keep the early history exactly, then stop. With a permanent warning the required total dimension grows linearly in the number of visits at fixed tolerance. That can still be impractical. In one example the cutoff for 1% error is 231 visits, with exponentially many early histories.

If **some inputs can keep going forever**, the answer changes. For a pure starting memory we find exactly what sets the long-run rate. Look only at those perfectly quiet inputs and ask how much information per visit can enter the hidden environment. The maximum entropy of that output is the required rate in private qubits per visit, up to sublinear costs. This result uses the full record, including the chance of receiving the warning. [Read the argument](Draft-R441/Main.md).

**Which test is strongest?** Looking at the end can miss a much larger difference earlier. In a [64-visit example](Draft-R441/prefix.txt) a bound on the error at visit 34 is more than 4,000 times the corresponding bound at visit 64. The simulator has had time to run short of space, and enough trials still survive to expose it. [The error exponent](Draft-R441/Exponent.md) explains this tradeoff.

The examiner supplies the new systems here. [R439](Where-we-stand-R439.md) instead puts the examiner inside a fixed laboratory. Bringing that physical cost back into the warning model remains an open step. The proofs are for finite models, with 13 Lean statements on the underlying probability trees. They do not select a universal interaction or identify consciousness.
