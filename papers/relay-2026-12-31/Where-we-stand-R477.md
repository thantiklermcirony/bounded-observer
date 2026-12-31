# What if no one knows when to look?

**Daniel John Murray · Bounded Observer · R477 · 31 December 2026 · Local research draft**

[Try the comparison](Draft-R477/When.html) · [Read the paper](Draft-R477/Main.md) · [Reproduce it](Draft-R477/README.md) · [All 26 studies](R452-R477.md)

The last design could do the work of comparing two signs, but we gave it a timetable. We have now found a much smaller design that can do the comparison under one fixed rule.

Imagine two places joined by two paths. Each path has a sign. Both signs start positive. A moving quantum system can travel by either path, flipping the sign on the one it crosses. It also responds to a label at each end. One label is our reference. The other is hidden.

We let it run without touching it. If the labels agree, we want two positive signs. If they differ, we want two negative signs. The labels themselves stay intact.

## What happens

* **Three ticks.** The first difference in the distribution of answers appears. It is tiny.
* **844 ticks.** With the specified starting spin both signs are right more than 90% of the time for either input. With the opposite spin, both are right less than 22% of the time.
* **1,298,463 ticks.** A different choice of spin gives over 99.3% for either input. Even requiring the moving system to be back in exactly its launch state leaves over 99.1% for either input. Move just one tick in either direction and both visible success rates fall below 90%.

Those are [checked readings](Draft-R477/Finite.md). We found the settings by searching. A separate [mathematical argument](Draft-R477/Angles.md) shows there are common times at which the error can be made arbitrarily small.

## Now take the time away

Someone picks a tick uniformly from a million consecutive possibilities. You do not know which one. Suppose the two hidden labels are equally likely. Even if you can make the best possible joint measurement of both displays, your chance of guessing the hidden label is **at most 50.022%**. As the range grows, the two possible display states become identical on average.

The source is still there. The displays can still agree with one another. What you have lost is the ability to use those displays to tell which source was present. [The proof](Draft-R477/Time.md) uses the symmetries of the motion.

## Where this moves the programme

We have separated the motion that writes an answer from the timing information that makes it useful to a reader. [The previous device](Where-we-stand-R476.md) supplied the order of operations. Here the order is gone. The states, paths and interaction rule are still supplied. The outstanding question is whether the system can leave a reliable indication of **when** its own answer is ready.

This is a model of access to a physical record. No hardware test, unique law of the universe or theory of subjective experience is established here.
