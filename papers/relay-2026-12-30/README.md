# What can a finite observer establish?

**Daniel John Murray · The Bounded Observer · R363–R411 · 30 December 2026 · Ongoing research**

[Complete programme](https://github.com/thantiklermcirony/bounded-observer/blob/main/docs/programme-overview.md) · [1,159 supporting declarations](https://github.com/thantiklermcirony/bounded-observer/blob/main/proofs/relay363.md) · [Interactive studies](https://thantiklermcirony.github.io/bounded-observer/records.html#records363) · [Checks and sources](CHECKS.md)

## Two ways to start

**Start with the law.** Imagine taking two journeys and swapping the destinations. Just requiring consistent weights for such comparisons already limits how many independent records can exist in the model. [R411](Draft-R411/Pair.md) gives the argument. If the total weight of staying put is a known positive integer N, [one order of exchange](Draft-R411/Cutoff.md) suffices to recover the whole rule. For N = 100 that order is 51. Every mixture at that order must still pass. The full reduction is on paper. The [Lean proof](Draft-R411/Pair.lean) covers specified steps.

**Start with an experiment.** [R407](Draft-R407/README.md) and [R408](Draft-R408/README.md) show what can escape a short sequence of readings. [R409](Draft-R409/README.md) asks if choosing times at random helps. [R410](Draft-R410/README.md) changes the comparison itself. Choose two beginnings and two endings. Use them in all four combinations. A limit on memory can then bound what would happen on deliberately matched journeys, even ones almost never sampled directly. A [fourth-power inequality](Draft-R410/Routes.lean) follows in Lean from the original law. The proposed timing experiment needs additional physical control.

The same question is useful in [computing](https://github.com/thantiklermcirony/bounded-observer/tree/main/branches/computing). Which differences between pasts can still affect an allowed future operation? An application can test a specific answer without assuming the quantum premises.

## The collection

Read from the top for the sequence of arguments. Each title opens the study itself. The number opens its position in the programme. Historical phrases such as “local draft” identify the source version. All 49 studies remain open for review.

### What do two observers learn together?

| Study | Question and result | Material |
|---|---|---|
| [R363](Where-we-stand-R363.md) | [**Where does one observer end and another begin?**](Draft-R363/README.md)<br>Both observers see the same private counts in two models. Counting how their groups overlap rules out a division into separate systems in one model. | [Supplement](Sampling-R363/Sampling.md) · [Replay](R363-replay.txt) |
| [R364](Where-we-stand-R364.md) | [**Can one record force an interaction?**](Draft-R364/README.md)<br>Two sequences have the same individual counts. One forces an interaction in every allowed division. The other rules out the division itself. | [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R364/index.html) · [Replay](R364-replay.txt) |
| [R365](Where-we-stand-R365.md) | [**How far can a fresh bit travel?**](Draft-R365/README.md)<br>A fresh bit must cross two links. At the same interaction budget, separate timing controls allow perfect delivery. A fixed generator peaks near 90.14%. | [PDF](Draft-R365/Distance.pdf) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R365/index.html) · [Replay](R365-replay.txt) |
| [R366](Where-we-stand-R366.md) | [**What can two observers discover about what lies between them?**](Draft-R366/README.md)<br>Two observers can exchange a real message and still agree on every accessible test of two devices wired differently inside. | [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R366/index.html) · [Replay](R366-replay.txt) |

### Where does the detector end?

| Study | Question and result | Material |
|---|---|---|
| [R367](Where-we-stand-R367.md) | [**The world beyond one switch**](Draft-R367/README.md)<br>With two unlabelled waits and access to one qubit, phase comparisons can recover the timing ratio and hidden couplings in a class of networks. | [PDF](Draft-R367/Port.pdf) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R367/index.html) · [Replay](R367-replay.txt) |
| [R368](Where-we-stand-R368.md) | [**Learning from one detector**](Draft-R368/README.md)<br>Two readings per setting can reveal the network and clock ratio even when the observer starts without a calibrated detector. | [PDF](Draft-R368/Detector.pdf) · [Replay](R368-replay.txt) |
| [R369](Where-we-stand-R369.md) | [**Whose clock is it?**](Draft-R369/README.md)<br>A sensor with its own clock can make a still object appear to move. Two trusted switches help separate the motions when source and memory evolve apart. | [Replay](R369-replay.txt) |
| [R370](Where-we-stand-R370.md) | [**Where does the detector begin?**](Draft-R370/README.md)<br>In a model where the detector and the network evolve together, control of one qubit can reveal where the detector acts. | [PDF](Draft-R370/Boundary.pdf) · [Replay](R370-replay.txt) |

### What can clocks reveal about matter?

| Study | Question and result | Material |
|---|---|---|
| [R371](Where-we-stand-R371.md) | [**What can distant clocks weigh?**](Draft-R371/README.md)<br>Two changes that differ by a factor of two give identical clock differences to first order. A calibrated local pulse separates them. | [PDF](Draft-R371/Clocks.pdf) · [Replay](R371-replay.txt) |
| [R372](Where-we-stand-R372.md) | [**What can one inventory reveal?**](Draft-R372/README.md)<br>Keep the particle count fixed and vary the field. The size of the network and how full it is limit what can be learned about other particle counts. | [PDF](Draft-R372/Matter.pdf) · [Replay](R372-replay.txt) |
| [R373](Where-we-stand-R373.md) | [**How many clocks does matter need?**](Draft-R373/README.md)<br>With the stated controls, one and two particles suffice to test for a common rate when particles can hop. Static interactions can require three. | [PDF](Draft-R373/Witness.pdf) · [Replay](R373-replay.txt) |
| [R374](Where-we-stand-R374.md) | [**What can separate observers miss?**](Draft-R374/README.md)<br>Two devices agree at every particle count tested separately with fresh equipment. An extra link gives transfer chances of 95.32% and 2.02%. | [PDF](Draft-R374/Rates.pdf) · [Replay](R374-replay.txt) |

### Can signs and bells replace a stopwatch?

| Study | Question and result | Material |
|---|---|---|
| [R375](Where-we-stand-R375.md) | [**What can one detector establish?**](Draft-R375/README.md)<br>One equality between pairs of sign readings can force a rotating qubit on the accessible part of a quantum device and predict longer strings of signs. | [PDF](Draft-R375/Carry.pdf) · [Replay](R375-replay.txt) |
| [R376](Where-we-stand-R376.md) | [**What can a clock tell us about itself?**](Draft-R376/README.md)<br>In the stationary model the chance of a colour match after three bells cannot fall below 37.5%. At the limit a rotation is tied to the event rate. | [PDF](Draft-R376/Third.pdf) · [Replay](R376-replay.txt) |

### Can repeated answers expose a hidden memory?

| Study | Question and result | Material |
|---|---|---|
| [R377](Where-we-stand-R377.md) | [**Can a memory reveal an arrow of time?**](Draft-R377/README.md)<br>A record looks equally likely forwards and backwards at every length. A single remembered bit can still exclude a specified class of reversible mechanisms. | [PDF](Draft-R377/Arrow.pdf) · [Replay](R377-replay.txt) |
| [R378](Where-we-stand-R378.md) | [**What must a memory forget?**](Draft-R378/README.md)<br>Five agreeing votes can reuse one answer. A change in the rule for reversing a memory changes how much information a reliable instrument can retain. | [PDF](Draft-R378/Memory.pdf) · [Replay](R378-replay.txt) |
| [R379](Where-we-stand-R379.md) | [**Can one observer ask the same question of every device?**](Draft-R379/README.md)<br>In two calibrated models any single binary test chosen in advance can be fooled at five uses. A six-use test separates the predicted probabilities. | [Replay](R379-replay.txt) |
| [R380](Where-we-stand-R380.md) | [**Can a finite device hide its memory?**](Draft-R380/README.md)<br>A bound on the size of hidden memory sets a budget for testing whether a device gives fresh answers. The required calls grow linearly with that bound. | [PDF](Draft-R380/Question.pdf) · [Replay](R380-replay.txt) |

### How soon can a distant change leave a local record?

| Study | Question and result | Material |
|---|---|---|
| [R381](Where-we-stand-R381.md) | [**A change here, a reading far away**](Draft-R381/README.md)<br>A clear local change can disappear from a long-wave reading. A competing model shows how a distant signal can survive. | [Replay](R381-replay.txt) |
| [R382](Where-we-stand-R382.md) | [**What a clock can miss**](Draft-R382/README.md)<br>Different motions can give the same static response. Time the response or change the pulse to separate the explanations. | [PDF](Draft-R382/Time.pdf) · [Replay](R382-replay.txt) |
| [R383](Where-we-stand-R383.md) | [**How a closed system leaves a record**](Draft-R383/README.md)<br>Two chains agree at every free clock tick. Leaving an interaction in place lets a closed device record the difference. | [PDF](Draft-R383/Record.pdf) · [Replay](R383-replay.txt) |
| [R384](Where-we-stand-R384.md) | [**The cost of access across different preparations**](Draft-R384/README.md)<br>The strength of a field used to prepare the system changes the cost of measuring it. The analysis includes the case of zero field. | [Replay](R384-replay.txt) |
| [R385](Where-we-stand-R385.md) | [**One answer in one place**](Draft-R385/README.md)<br>Readers start apart and must bring one answer to one place. Bounds on communication and speed set the time needed to prepare and collect the record. | [Replay](R385-replay.txt) |

### Where do order and duration come from?

| Study | Question and result | Material |
|---|---|---|
| [R386](Where-we-stand-R386.md) | [**One trigger, a local record and the price of preparing a world**](Draft-R386/README.md)<br>A count that predicts its own average change can fail to predict the full distribution. A box with three directions shows the difference. | [Replay](R386-replay.txt) |
| [R387](Where-we-stand-R387.md) | [**What can a bounded observer infer about the order of events?**](Draft-R387/README.md)<br>Under a condition on how the mean count accelerates, single changes of binary marks reveal a system of prerequisites. Counting from blank can hide the order. | [Replay](R387-replay.txt) |
| [R388](Where-we-stand-R388.md) | [**What can parts of a world learn by exchanging places?**](Draft-R388/README.md)<br>Exchanging parts of copies can identify interactions even when local coordinate choices and some shared fields remain ambiguous. | [Replay](R388-replay.txt) |
| [R389](Where-we-stand-R389.md) | [**Can comparisons supply their own clock?**](Draft-R389/README.md)<br>A third measurement can reveal a change missed by every pair, even when the observer discards the middle answer. | [Replay](R389-replay.txt) |

### Can we identify the parts and pay for the experiment?

| Study | Question and result | Material |
|---|---|---|
| [R390](Where-we-stand-R390.md) | [**What can an observer discover from one end?**](Draft-R390/README.md)<br>In a six-site network a single observer at one end can distinguish two signs of a hidden interaction by comparing two copies twice. | [Replay](R390-replay.txt) |
| [R391](Where-we-stand-R391.md) | [**When can measurements identify the parts of a world?**](Draft-R391/README.md)<br>Starting with binary probes, the study asks which parts of the device and which interactions can be identified from the signs alone. | [Replay](R391-replay.txt) |
| [R392](Where-we-stand-R392.md) | [**What can a bounded observer afford to measure?**](Draft-R392/README.md)<br>Pricing calibration by an instantaneous rate can leave a collection of clocks nearly motionless at finite delays. | [Replay](R392-replay.txt) |
| [R393](Where-we-stand-R393.md) | [**How much of a law can a bounded observer test?**](Draft-R393/README.md)<br>Even a clock that reads correctly between ticks can conceal a very different distribution of energy on rarely reached states. | [Replay](R393-replay.txt) |

### What can a local reader recover?

| Study | Question and result | Material |
|---|---|---|
| [R394](Where-we-stand-R394.md) | [**What an observer can learn with a fixed number of contacts**](Draft-R394/README.md)<br>With one physical bit per clock the deadline decides how best to spend a limited supply of contacts. One randomly chosen pair per run can test the bound. | [Replay](R394-replay.txt) |
| [R395](Where-we-stand-R395.md) | [**The record after the source is gone**](Draft-R395/README.md)<br>After the source is gone, memory alone can certify the same cost in the model if a spare reader can share a source site. | [Replay](R395-replay.txt) |
| [R396](Where-we-stand-R396.md) | [**What can a device tell us about its own parts?**](Draft-R396/README.md)<br>Two independent systems can imitate the timing curve of one qubit with two controls. Ask a question halfway through to tell them apart. | [Replay](R396-replay.txt) |
| [R397](Where-we-stand-R397.md) | [**From two questions to a law for a whole network**](Draft-R397/README.md)<br>Two models agree on every single and paired change. All three answers change together once in sixteen trials in one model and never in the other. | [Replay](R397-replay.txt) |

### What does it take to deliver a message?

| Study | Question and result | Material |
|---|---|---|
| [R398](Where-we-stand-R398.md) | [**What a record forces and what it leaves undecided**](Draft-R398/README.md)<br>Erasing the last copy of a hidden bit cuts the best possible entanglement fidelity to at most half. Keeping it allows perfect recovery in the example. | [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R398/index.html) · [Replay](R398-replay.txt) |
| [R399](Where-we-stand-R399.md) | [**Can the observer tell whether a message got through?**](Draft-R399/README.md)<br>The sender sees identical returns at every time. At the other end one reader recovers the message perfectly while the other can only guess. | [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R399/index.html) · [Replay](R399-replay.txt) |
| [R400](Where-we-stand-R400.md) | [**One bit before the first message**](Draft-R400/README.md)<br>One bit of shared order prepared along a route before a letter is chosen can turn a useless channel into a perfect messenger. | [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R400/index.html) · [Replay](R400-replay.txt) |
| [R401](Where-we-stand-R401.md) | [**Between the ticks**](Draft-R401/README.md)<br>Two devices agree at the scheduled visits. Between them, the chance of both readers having the answer is 37.5% in one device and 47.625% in the other. | [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R401/index.html) · [Replay](R401-replay.txt) |
| [R402](Where-we-stand-R402.md) | [**When two clocks have to agree**](Draft-R402/README.md)<br>A perfect switch at one instant leaves the motion ambiguous. Under two resource constraints the clocks must satisfy a relation testable by waiting forwards. | [PDF](Draft-R402/TwoClocks.pdf) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R402/index.html) · [Replay](R402-replay.txt) |

### Where does a missing record go?

| Study | Question and result | Material |
|---|---|---|
| [R403](Where-we-stand-R403.md) | [**What an unread clock can remember**](Draft-R403/README.md)<br>Reading both signs admits a classical model with sixteen states. Sometimes leaving one sign unread can defeat every fixed finite classical state count. | [PDF](Draft-R403/Unread.pdf) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R403/index.html) · [Replay](R403-replay.txt) |
| [R404](Where-we-stand-R404.md) | [**What can an observer establish about unseen memory?**](Draft-R404/README.md)<br>Compare an uninterrupted return with a journey interrupted by a fresh pair. Two rates can certify entanglement with hidden memory if the controls are protected. | [PDF](Draft-R404/Memory.pdf) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R404/index.html) · [Replay](R404-replay.txt) |
| [R405](Where-we-stand-R405.md) | [**Where do the inputs go?**](Draft-R405/README.md)<br>Two devices agree on every uninterrupted test from the specified start. Feed them fresh qubits without resetting and the predicted singlet rates are 100% and 25%. | [PDF](Draft-R405/Return.pdf) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R405/index.html) · [Replay](R405-replay.txt) |
| [R406](Where-we-stand-R406.md) | [**What must a device keep to give a record back?**](Draft-R406/README.md)<br>To give out entangled pairs repeatedly, what must a device store? The answer changes when the register already shares information with the incoming stream. | [Replay](R406-replay.txt) |

### How many visits reveal quantum memory?

| Study | Question and result | Material |
|---|---|---|
| [R407](Where-we-stand-R407.md) | [**How many readings reveal quantum memory?**](Draft-R407/README.md)<br>Every triple of readings can fit a model with classical notes while four selected readings rule it out. The construction extends to every finite order. | [PDF](Draft-R407/Snapshots.pdf) · [Replay](R407-replay.txt) |
| [R408](Where-we-stand-R408.md) | [**When can a finite test settle every shorter comparison?**](Draft-R408/README.md)<br>Two devices agree at four visits. Elsewhere in the interval, one hides a pair requiring quantum memory while every triple for the other accepts classical notes. | [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Draft-R408/index.html) · [Replay](R408-replay.txt) |

### How much can a finite test settle?

| Study | Question and result | Material |
|---|---|---|
| [R409](Where-we-stand-R409.md) | [**Can random visits catch a hidden event?**](Draft-R409/README.md)<br>Finite random visits can miss a brief reset and return. With access to the joint launch state, the worst return failure is at most three times the uniform average. | [Replay](R409-replay.txt) |
| [R410](Where-we-stand-R410.md) | [**Can four journeys answer a question that random visits miss?**](Draft-R410/README.md)<br>Pair two starts with two endings in all four ways. Under a bound on what persists between them, these comparisons constrain even deliberately matched returns. | [Replay](R410-replay.txt) |
| [R411](Where-we-stand-R411.md) | [**How many travellers does the law really need?**](Draft-R411/README.md)<br>Given a positive integer total N, the exchange law follows from testing all mixtures at one order, half of N rounded up plus one. For 100 the sharp cutoff is 51. | [Replay](R411-replay.txt) |
