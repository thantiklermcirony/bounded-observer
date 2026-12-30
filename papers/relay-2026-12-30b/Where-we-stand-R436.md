# What if we only have one world to test?

**Daniel John Murray · Bounded Observer through R436 · 30 December 2026 · Local research**

[Move the controls](Draft-R436/index.html) · [Read the argument](Draft-R436/One.md) · [Calculations and formal checks](Draft-R436/README.md) · [Previous result](Where-we-stand-R435.md)

The last result priced the initial order an observer needs to notice a wrong prediction. Its construction could call on millions of copies. Here we remove those independent copies of the unknown dynamics and ask what it would take to trust repeated visits to one physical system.

Imagine an invisible switch. In one position the system behaves exactly as your proposed law says. In the other, a spin flips. You cannot see the switch directly. Half the starting states are in each position.

If the switch is drawn afresh every time, the chance of missing the flip eight times running is **one in 256**. If the switch never moves, the chance of missing it on all eight visits is **one in two**. You can reset your equipment perfectly in either case.

## The result in between

We derived a rule for the best worst-case error at a fixed known visit duration. It asks how much of a difference the hidden state can carry from one visit to the next. There is a quantum test that attains the guarantee. A hidden switch also shows why no more ingenious test with the same access can improve it.

In one [worked calculation](Draft-R436/reuse.txt), a 5% miss ceiling requires 1,197 visits with a fresh hidden state, 11,973 if the retention bound is 90%, and 119,729 if it is 99%. With unrestricted retention no number suffices for that target. These are calculated thresholds for a prediction tolerance of 0.1 in the stated norm. They are not trial counts for a specific laboratory.

## What this changes

We can replace the need for independent copies of the law with a condition on how the hidden part changes. We still need the ability to return, to set the duration, to bring fresh active systems into contact with the hidden one and to read the result. A [second construction](Draft-R436/Label.md) allows repeated equal durations whose lengths are unknown. It gives a sufficient count and requires additional control. The exact optimal count is for the known-duration question.

A software test has a similar choice. Replaying the same saved state can reproduce a bug. It can also miss every bug that depends on a different state. What matters for discovery is which alternatives the next observation can actually reach.

[An exact counterexample](Draft-R436/Prefix.md) gives two systems with identical outcome probabilities for every possible experiment lasting up to 64 visits in this model. At 128 visits one reveals the mistake with certainty while the other still misses half the time. If a limit on hidden memory is supplied, a sufficiently long record of exact probabilities can determine all future probabilities of the same repeated test.

**The open problem is now physical.** What observations can justify a bound on hidden retention without assuming that all the relevant memory was already visible? An undisturbed closed system can preserve distinctions forever. To apply the new rule to a real observer, we must identify the degrees of freedom that carry them away or show why a weaker condition suffices. The model does not explain why nature supplies that access, or identify a unique law of nature.
