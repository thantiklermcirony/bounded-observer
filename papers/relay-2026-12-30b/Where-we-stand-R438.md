# What does it mean to keep a warning?

**Daniel John Murray · Bounded Observer through R438 · 30 December 2026 · Local research**

[All results and proofs](Draft-R438/README.md) · [Check the numbers](Draft-R438/clock.txt) · [Previous overview](Where-we-stand-R437.md)

Imagine a warning light in a sealed device. It starts off. On the first tick it turns red. Nobody replaces its batteries, clears its memory or writes a backup outside the device. What would it take to keep the warning available?

## Three different jobs

**Someone will look once.** A model with 512 internal quantum dimensions can show red with more than 96% probability at any chosen tick from one to 65,535. Give it one extra tick and it returns exactly to its starting state. [The calculation](Draft-R438/Looks.md) checks every allowed tick using integer bounds.

**Someone will check every tick.** On that same device, the chance of an uninterrupted sequence of red readings is below 0.8%. For a 95% chance of success throughout, any device in the stated class requires at least 62,260 dimensions. Reading a record changes the state on which the next reading acts.

**Someone might ask a different question.** Imagine two simulators that agree on every probability of waiting for a warning. What happens if the next user takes the state left behind and performs another experiment? In [one example](Draft-R438/Process.md), a 10,100-dimensional device reproduces the waiting probabilities for 100 ticks. The exact minimum for the full experiment with an accessible port and a pure private memory has 203 decimal digits. This is a difference between about 14 and 672 qubits in terms of Hilbert-space capacity. The enormous number counts mathematical dimensions. It is not a count of particles, observers or directions in space.

## What connects those results?

In a reversible system, a warning that appeared yesterday and a new warning today can look the same from the outside. If the device is required to keep them perfectly readable, it must have enough internal states to distinguish their ages. [The exact proof](Draft-R438/Flag.lean) formalizes this for a stationary device. [A second proof](Draft-R438/Energy.lean) accounts for errors when a warning is monitored continuously at the specified ticks.

This is also a question about computing. Two saved states are interchangeable only relative to a specified set of later questions. Reproducing a total may be cheap. Preserving the means to answer a new question from the original information may cost much more.

## What is still outside the device?

The tick, the readout, the distinction between private and accessible states, and the external inspectors are supplied. The second model also allows a tester to store every output and replace the port. Deriving these capabilities inside one world, with every discarded state accounted for, remains open. The results constrain a candidate physical account of observation. They leave open which dynamics our universe selects and what an observer experiences.
