# Can an observer tell where a wave has travelled?

**Daniel John Murray · The Bounded Observer · R465 · 30 December 2026 · Local research study**

[Read in order](Draft-R465/README.md) · [Main argument](Draft-R465/Main.md) · [What Lean covers](Draft-R465/Formal.md) · [Replay](R465-replay.txt)

Imagine a room where leaving by one wall brings you back through the opposite wall. A step that returns to its starting point could have gone nowhere or travelled all the way round. Watching the endpoints cannot tell you which. A very weak link that circles the room many times can make a large difference to long-wave speeds.

[The previous study](Draft-R464/README.md) specified seven kinds of short link. Here we let the links reach arbitrarily far. The new question is how much work a finite observer must do to decide whether waves share one geometry.

## What it takes

Give the observer a register that responds when a wave actually crosses a boundary. Also bound how much the distant links can contribute. With the coherent controls in the model, we can reconstruct the whole matrix that determines long-wave speeds. We can also prove a matching lower power for how many wave calls it takes.

A link's contribution to squared speed grows with the square of its length in the chosen labels, multiplied by its stiffness. Bounding that total alone still permits an important contribution from a link too weak to detect within **any proposed fixed budget**. Stronger bounds change the answer.

| Bound on total stiffness weighted by | Predicted scaling when the target error is halved |
|---|---|
| Squared length only | No uniform finite budget |
| Cubed length | About 2.83 times the calls |
| Fourth power of length or higher | Twice the calls |

These factors describe the mathematical powers in the best worst-case cost, with other parameters fixed. They do not specify absolute laboratory times.

![Two tests of hidden paths](Draft-R465/Winding.svg)

## A more immediate test

In [a specified pair of model worlds](Draft-R465/Echo.md), the candidate link circles the room 64 times. Waiting alone gives at most a 9.21% chance of finding a wave in that link. Reversing the ordinary waves between ticks raises the model probability above 99.99% after 3,216 ticks. The world without that link gives zero in the ideal experiment. This test assumes we know which link to examine and can control the ordinary waves. A [separate five-site experiment](Draft-R465/Small.md) tests many possible paths by comparing energies.

This closes a conditional question of measurement cost. It also identifies a limit on the broader programme. The observer must have a way to learn the crossings and a reason to trust the bound on distant couplings. Neither requirement is implied by being finite. The examples are simulations, and the general conclusions are written proofs awaiting independent review.
