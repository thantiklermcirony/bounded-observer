# What can an observer know when its instruments move too?

**Daniel John Murray · R482 · 31 December 2026 · Local research draft**

[Try the missing output](Draft-R482/Loss.html) · [Main paper](Draft-R482/Main.md) · [Reproduce the work](Draft-R482/README.md) · [Browse the collection](R452-R482.md)

Imagine three pairs of couriers. Each pair starts together, and each courier takes a different route. One group arrives at one destination, the other group at another. Nobody has a map or a compass that stayed still through the trip. What can they find out by comparing what arrived?

In this experiment the couriers carry quantum states. We can compare two at a time before departure and after arrival. At the end we must be able to bring all six together. A new set of hidden motions is drawn on each visit.

**The first finding is constructive.** A reader can measure how much the order of the relative motions matters. It can also predict how well a qubit encoded across three carriers would survive those relative motions. Every path is travelled only forwards. The trick is to subtract what a completely random pair would report before combining the three records.

**The second finding is a limit.** Suppose the reader has perfect data on every group of five arrivals. It may change which one is missing each time, but never gets a complete six-output observation. Two devices can give exactly the same data on every such group. For qubits, one device gives the memory a score of zero and the other a score of one quarter. The best guaranteed estimate for those data is one eighth. It must be wrong by one eighth on one of them.

| States per carrier | Device A | Device B | Smallest guaranteed worst-case error |
|---:|---:|---:|---:|
| 2 | 0 | 0.25000 | 0.12500 |
| 3 | 0.25000 | 0.39583 | 0.07292 |
| 4 | 0.20000 | 0.35000 | 0.07500 |
| 6 | 0.22857 | 0.36429 | 0.06786 |

These particular pairs attain the largest possible ambiguity for their dimension. We have [a proof for even dimensions](Draft-R482/Limit.md) and [a different proof for odd dimensions](Draft-R482/Odd.md). The error approaches one sixteenth as dimension grows. Keeping all six makes exact recovery of the mean score possible from the probabilities, although estimating those probabilities can be very expensive.

**The third finding is a complete description of this reader's data.** When the frames are randomized in the specified way, [five averages](Draft-R482/Five.md) determine everything this reader can learn in any sequence of the allowed experiments. For qubits only four are independent. Other apparatuses and other kinds of drift need separate analysis.

This closes a measurement question inside a finite quantum model. It does not select the physical laws governing the couriers, prove that a laboratory realizes the ideal conditions or establish a theory of everything. The next challenge is to include what it takes to bring the records together and keep them intact.
