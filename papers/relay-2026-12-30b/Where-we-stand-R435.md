# How much order does an observer need to discover a mistake?

**Daniel John Murray · Bounded Observer through R435 · 30 December 2026**

[The theorem](Draft-R435/Window.md) · [How to build the model](Draft-R435/Label.md) · [All checks](Draft-R435/README.md) · [Try a detector](Draft-R434/index.html)

Imagine checking a warehouse full of packages. You want to know whether anything changed. You could photograph every shelf. You could also keep a single total, but if one package arrives and another leaves, the total is useless.

Give each shelf a different random weight. Keep a check digit made from the weighted contents. A pair of changes can still cancel, but now you can calculate the chance of missing them. You have traded away the ability to tell which package moved.

**R435 asks what it costs to make this decision inside a physical system.** We put the weighting rule and the initial condition into the instrument itself. It can be checked once at an unknown time in a specified interval. The proposed law has to pass perfectly if it is exactly right. If it makes a prediction wrong by more than a chosen tolerance, the instrument must detect that mistake at least 95% of the time at every allowed visit.

## The answer comes from both directions

* [A lower bound](Draft-R435/Sharpen.md) applies even to uneven initial preparations, arbitrary finite dimensions and hidden frequencies. A closed instrument has to start with enough order to make its reliable change possible.
* [A construction](Draft-R435/Label.md) reaches the same limiting cost by preparing a single correlation across many otherwise random parts. The detector can discard the local details and report just one yes or no.
* As the allowed interval grows, the two calculations meet at **4.321928 bits of initial order** for a 5% miss ceiling. The general formula is the base-two logarithm of the reciprocal of the allowed miss probability. Halving the miss ceiling adds exactly one bit to this limiting cost.

For a window from 1 to 65,535 time units, the infimum lies between 4.31688 and 4.32193 bits. One construction uses 4.321957 bits of order and **10,570,920 replicas** of a one-spin system. It assumes extraordinary control. Order measures how far the initial state is from complete randomness. It does not count physical parts, wiring, preparation work, calibration, the cost of reading them all, or memory needed for a reusable laboratory.

## How this connects the programme

[R431](Draft-R431/README.md) asked which measurement could distinguish two proposed laws. [R432](Draft-R432/README.md) asked whether finite observations could check a prediction even with hidden interactions. [R433](Draft-R433/Record.md) reduced what had to be remembered. [R434](Draft-R434/Selector.md) supplied a detector that does without a recorded inspection time. R435 charges for the order present when that detector starts.

The computing branch asks a related question with a known answer to test against. Two programs can keep very different amounts of history and make the same decision. The important test is to find the first pair of histories where that decision should differ. This is how a software test can improve our questions about physics. A passing software test supplies evidence about that program.

This work takes the physical observer seriously enough to count one of its resources. It assumes quantum dynamics, distinct physical parts and access to them. It leaves open why those parts and interactions exist, how the initial correlation could form and be renewed in one continuing world, which dynamics describes that world and what makes an experience felt. A decisive next test is to remove the supply of independent replicas. A result that depends on millions of copies may say very little about one observer with one history.
