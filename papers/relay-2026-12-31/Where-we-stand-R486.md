# What an observer can learn by throwing away a reading

**Daniel John Murray · Bounded Observer R486 · 31 December 2026 · Local research draft**

[Try the experiment](Draft-R486/Clock.html) · [Main argument](Draft-R486/Main.md) · [Check the proofs](Draft-R486/Kernels.md) · [Full study](Draft-R486/README.md)

Imagine three sealed devices. One advances a counter and changes how it treats passing signals. The second contains a rotating quantum bit. The third has four internal levels. Each can change a special relationship between two signals, called a singlet.

Send one signal through, wait, then send its partner. Check whether they have lost that relationship. **Every possible waiting time measured in ticks gives exactly the same probability in all three devices.** This particular measurement can never tell them apart.

Now try two changes to the experiment. Here are the exact model predictions when four ticks give certain loss.

| What the observer measures | Classical counter | Two levels | Four levels |
|---|---:|---:|---:|
| One pair loses its starting relationship across one tick | 14.64% | 14.64% | 14.64% |
| Two pairs spanning that same tick give different answers | 25% | 0% | 0% |
| One pair loses its relationship across eight ticks | 0% | 0% | 0% |
| The same eight ticks with one spare signal sent halfway and discarded | 0% | 0% | 66.67% |

The last test works because an interaction can change what happens later even when nobody keeps the answer. [How the extra visit works](Draft-R486/Echo.md)

## A deduction about the inside

Assume an initially completely mixed finite register, an identical reversible visit every time, one reversible tick on the register, and reliable storage and comparison of the signals. We do not supply the number of hidden levels. With these premises, four exact probabilities force a rotating two-level part in the hidden tick. The remaining part may carry other motion. The way the device reads out that rotation can remain ambiguous.

This is a [mathematical result for the specified device](Draft-R486/Main.md). A finite data set cannot establish exact zeros. The [1,600-trial design](Draft-R486/Test.md) instead tests whether an entire class of passive controllers can explain the readings. It assumes a private choice of schedule and ideal comparisons. The design has not been run in a laboratory.

## Why the result matters to the wider question

An observer can sometimes work out what a world must contain without reconstructing everything in it. The same distinction holds for the resources used by the observer. [Counting missed visits](Draft-R486/Single.md) puts a lower limit on memory. [An energy calculation](Draft-R486/Energy.md) can limit how long a change stays hidden without counting all the hidden states. [A calibration test](Draft-R486/Rank.md) bounds future errors under a separate assumption about how much of the past can matter.

A fresh review of the [earlier exchange argument](Draft-R486/Paths.md) also led to a Lean proof of how to test a projection made from many paths. [Twenty formal statements](Draft-R486/Kernels.md) were checked separately against their solutions. The project still needs to establish which physical interactions provide these resources and whether the requirements of observation select a unique dynamics.

[Replay record](R486-replay.txt) · [Thirty-five studies](R452-R486.md)
