# A message that helps without giving away the answer

**Bounded Observer · R596 · 2 January 2027 UTC**

[Try it interactively](R596-message.html) · [Research guide](Draft-R596/README.md) · [Finite proof](Draft-R596/Readout.md) · [Four-bit protocol](Draft-R596/Message.md) · [Replay](R596-replay.txt)

Imagine six possible patterns of motion in a sealed room. At the start they have the same energy and pressure. You want to tell them apart using a clock made of the very matter that helps determine how the room expands.

[R595](Where-we-stand-R595.md) found a way to write those patterns into a clock. It replaced the clock's fluctuating pressure with its average. R596 asks the harder question. **Can the clock still read the room when its own fluctuations help move the room?**

Within a model that retains the overall shape of the room and twelve groups of gas streams, yes. The surprise is what the clock needs to hear from its neighbors.

## A four-bit experiment

Picture a line of cameras on a flexible platform. When the cameras move, they shake the platform. One camera's image can be blurred even though the lens works perfectly. The others send a number describing how the platform moved. That number tells you nothing about the subject of the photo. It helps you correct the image you already have.

Here the distortion is a shift of a quantum phase. Other cells report a rounded sum of their internal levels. They can send one of sixteen messages. Every message has exactly the same probability distribution whichever gas was present. Even so, a retained cell and the message together beat every possible way of reading that cell alone.

At one million cells, the results for the hardest of the six cases are as follows.

| Information available | Bound on the chance of a wrong answer |
|---|---:|
| One cell with the original measurement | Above 0.25% |
| One cell with **any** measurement confined to it | Above 0.0289% |
| One cell plus four bits | Below 0.0232% |
| One cell plus the exact sum | Below 0.0093% |

These are upper and lower bounds. We did not simulate a million-cell universe or collect laboratory counts. The proof controls the difference between an analytically solvable approximation and a specified nonlinear quantum evolution. The [independent response calculation](Draft-R596/Proper.md) also exposed a choice that flips the result's sign. Fixing the initial expansion by changing the clock's mass describes a different clock.

## The change from R595

One Hamiltonian now governs the gas, the shape of the room and the reader. The gas choice only changes the initial motion. The same equations determine what the clock records, what the reading disturbs and how much of the disturbance can be undone. The model also handles superposed gas preparations. In the large-system limit one small reader sees a mixture of their records, different from the record of an average gas physically prepared at the start.

A second finding is a [sharp uncertainty limit](Draft-R596/Cost.md). For a specified effort to restore the original quantum waveform, even the best common preparation in the stated family and an arbitrary common correction of its phases leave a calculable error. The leading term is about $0.01251/N$, with $N$ the cell count. This is a different question from deciding which of six labels to report.

## What the message costs

The four bits are the final report. Gathering the other measurements and transmitting it requires physical resources. Measuring those cells spends their own phase records. The experiment assumes ideal control. A separate theorem allows only two bits with exact spectral weights in the limit of very large systems. It gives no finite crossover.

## The question this leaves us

An individual cell may disturb its immediate surroundings in a way the distant cells never see. If that local disturbance can identify its internal level, the sum might fail to undo it. For the next test, hold the matter density fixed, let the room grow and measure how much error remains near one observer. That is the difference between a shared disturbance that can be corrected and one that permanently carries information away.

This work assumes Einstein dynamics, a particular material, a homogeneous reduction and a quantization rule. It gives a way for a reader to function within those laws. It leaves open why those laws hold, whether nature provides the material, and how to implement the entire measurement and communication process within the same dynamics.
