# What can two observers know for certain?

**Daniel John Murray · Bounded Observer R523 · Local research edition · 31 December 2026**

[Try the clocks](R523-pairs.html) · [Mathematics and assumptions](Draft-R523/README.md) · [Proof inventory](Draft-R523/Kernels.md) · [Replay receipt](R523-replay.txt)

Imagine two clocks whose hands are hidden. Each has three possible settings. One advances by a ninth of a turn per step, one by four ninths, the other by seven ninths. After three steps all three have advanced a third of a turn, once you ignore whole revolutions.

In a particular quantum model, with only the coarser controls available, **no finite test can tell you with certainty which setting either clock has. But a joint test can tell you exactly how their settings are related.**

For example, the second clock could land in one step where the first would land in four. This relationship is true of three different pairs. Change both settings together in the [interactive example](R523-pairs.html). The probability of each individual reading changes, yet the shared answer stays fixed.

Many trials can give very high confidence in an individual name. The stronger claim here concerns certainty after a finite observation. It depends on exactly which preparations, measurements and reference states the observer can physically use.

## Why we found this while studying time

R522 started by giving the observer a finer clock button. R523 asked what it would take to build one. Three calculations gave the same number.

Suppose we divide the old tick into nine steps and our original equipment can supply a third-turn phase but lacks the ninth-turn phase. In the model this leaves nine possible fine phases.

| Question | Answer for this example |
|---|---|
| Can the ordinary four-level device perform the exact subdivision? | No. Each half would need a multiple of nine levels. It has two. |
| What if someone brings a separately prepared reference for the shortest step? | A nine-level programme suffices and is necessary for a deterministic processor with the original controls. |
| How many relationships can be distinguished using two of these phase registers? | Nine, out of 81 possible ordered pairs. |
| Does the apparatus have to know either individual setting to write a particular relationship? | No. The construction can prepare a pair with a chosen relationship while each half is maximally mixed. |

The common number counts the remaining phase choices in the algebra. It is a consequence of shared assumptions. It is not independent evidence from three experiments. The [clock proof](Draft-R523/Clock.md), [programme cost](Draft-R523/Seed.md) and [reader construction](Draft-R523/Shared.md) explain each use.

## What happens on the way to a second observer?

Return to the three-setting example. Encode three messages as different relationships. If a receiver loses the ordering of the two carriers, two of those messages can be mistaken for each other. By preparing the sum and difference of the two quantum states, all three messages can survive the loss of order. If the receiver also loses the entire shared basis, the best code in the same family retains two messages. If both carriers are independently rotated in unknown ways, only one remains, so no message can be sent reliably in that model. [Transport calculation](Draft-R523/Transfer.md)

## What a finite experiment can and cannot settle

The same fixed menu of elementary controls that cannot make even the first **exact** subdivision in four levels can approximate a smooth clock to any prescribed positive tolerance. More accurate steps take more operations. The two statements coexist because a finite test has limited precision.

One shortcut failed in a particularly useful way. For a clock divided into 81 steps, a word of just three pulses passed checks at the first and final steps. It was already wrong on step three. Testing the whole trajectory in this restricted pulse model requires at least 34 pulses per step, or 2,754 calls for the replay. A [different control library](Draft-R523/Optimal.md) permits more efficient scaling. [Exact pulse minimum](Draft-R523/Word.md)

The [prospective experiment](Draft-R523/Readout.md) checks the path as well as the endpoint without asking for a pre-existing finer clock. It uses four carriers, a coarse standard, stable storage and collective readout. At an exact endpoint a wrong first branch gives at least 41.3% rejection at the first departure. The practical version has a gap between the good and bad devices it certifies. Its probability guarantees require an independently justified limit on whole-trial error. No physical experiment has been performed.

## The next physical constraint

A slower simulation can look very smooth. Does the observer's own memory last long enough to finish it?

A [separate calculation](R523-storage.md), motivated by the parallel work on moving through a solid by borrowing a vacancy, puts intended progress and destructive changes under one control. Under its rate assumptions we can solve for the fastest reliable schedule, including strategies that change the settings while waiting. In one simple parameter regime doubling the number of protected steps eventually costs about four times as much elapsed time at the same reliability. If cooling slows intended changes and destructive changes by the same factor, it gives no reliability advantage at all.

This is a candidate constraint on physically maintaining records. The assumed rates, protection of the stored carriers, controller and preparation still need a common microscopic explanation.

## Where this leaves the programme

The question that motivated the work was how observers with incomplete records could nevertheless agree on a stable world. We now have an explicit example where they can produce a precise relationship, read it and pass it on without first identifying either of its components with certainty. We also know which losses of shared control can destroy that ability.

This is a conditional result within finite quantum mechanics. It does not derive that theory from boundedness alone, establish the dynamics of our universe or identify subjective experience. Its value is that we can specify a physical task, prove what is possible, calculate what it costs and state where the explanation breaks.
