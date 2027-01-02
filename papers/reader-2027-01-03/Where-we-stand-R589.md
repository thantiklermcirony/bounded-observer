# Can a reader discover the rule that moves it?

**Bounded Observer · R589 · 2 January 2027 · Local research edition**  
[Explore three experiments](R589-reader.html) · [Proofs, code and limitations](Draft-R589/README.md) · [Replay](R589-replay.txt) · [Previous edition](Where-we-stand-R588.md)

Imagine two sealed clocks. You can see a light flashing on each one. In our example you could write down those lights forever, choose your next reading based on everything you had seen, and still have no way to tell whether the mechanisms turn the same way.

[R588](Draft-R588/Experiment.md) found a joint measurement that tells them apart. It assumed a perfect reader at the right place and time. R589 asks what happens when **the reader has to live inside the experiment**.

## One traveller can bring back the answer

We built a finite mathematical model of both mechanisms and a travelling reader. The two mechanisms keep turning as it moves. All the couplings are fixed. The same machine faces both possible answers. A two-state traveller makes three contacts with one mechanism, crosses to the other and makes another three. In the ideal version the first three contacts leave a phase. The second three turn the relative phase into an ordinary yes or no.

For a path with **256 edges**, the worst chance of a correct answer lies between **99.098158% and 99.098162%**. The calculation includes missed arrivals and allows every initial state of the two mechanisms. [Path design](Draft-R589/Travel.md) · [Integer check](Draft-R589/certify.txt)

A shorter version with just 12 edges performs worse than guessing on some inputs. The extra performance costs stronger couplings at the same travel time. These are exact or simulated properties of the specified machines. No laboratory has demonstrated this accuracy here.

## When does the observer really need a memory?

The traveller writes the answer into a stationary two-state register on its way past. Give the machine one decision before it can inspect the hidden mechanisms again. Suppose it needs to be right at least 90% of the time to qualify for continued operation.

| Condition | What the model guarantees |
|---|---|
| Read the stored answer within the specified time window | At least **98.04%** correct |
| Process that register so it no longer distinguishes the two possibilities | At most **78%** correct, even with the best use of the whole remaining machine |

This second result assumes equally likely alternatives, fully mixed starting mechanisms, an isolated answer key and no new observation of the source. It covers a whole class of erasures. Simply breaking a register and seeing the machine fail would be weaker evidence. [Why the record is necessary](Draft-R589/Record.md)

This is a way to make the question of what an observer must remember mathematically precise. We supplied the criterion for continuation. Why a natural system develops such a dependency remains a question about its dynamics and environment.

## The observer can also check the clock

A separate calculation asks what observers can learn by racing signals around closed routes. Send a red signal out and a blue one back. Reverse the arrangement. Then try triangles and repeat the races while travelling in independent directions.

Under stated assumptions, if all those races tie, one shared speed boundary with Lorentz geometry follows. The assumptions include an affine description of motion and regular limiting signal fronts. If all the trials run east, the speeds can still differ north. A [thermal ring test](Draft-R589/Rings.md) gives a sufficient microscopic condition with extra requirements on the moving equipment. Even a fully equilibrated device can fail it. [The geometry proof and counterexamples](Draft-R589/Common.md)

Inside that geometry, five stations moving from a common event can use seven arrival coincidences to calibrate two echo routes. A clock can be distorted so it agrees with one echo forever. The second catches the distortion. With complete emission and return records, their order fixes a uniform time scale along one trajectory up to the choice of unit. With finitely many pairs we get brackets. The [echo calculation](Draft-R589/Echo.md) also explains why the familiar Euclidean picture works for small relative velocities.

## Where this leaves the larger programme

The record result is a single example in which motion, measurement, transport, storage and a decision fit into one finite calculation. The geometry result is conditional on the behaviour of moving assemblies. **We have not yet shown that copies of the first machine can move, exchange reliable records and satisfy the second result under one shared physical law.**

The next decisive test is to construct the stations out of the same local dynamics as the signals, allow their clocks and memories to move, and charge every relay for time and loss. If a fully functional observer can do all this with incompatible signal cones, the claimed selection of one cone needs another premise.

[Exact local reader](Draft-R589/Pointer.md) · [Energy costs](Draft-R589/Reference.md) · [Calibrating the reader itself](Draft-R589/Interior.md) · [Evidence and assumptions](Draft-R589/README.md)
