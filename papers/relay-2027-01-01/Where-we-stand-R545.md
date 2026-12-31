# When do two observers have to agree about tomorrow?

**Daniel John Murray · Bounded Observer · R545 · 1 January 2027**

[Try a device](R545-future.html) · [Eight research notes](Draft-R545/README.md) · [Verification record](R545-replay.txt)

Give two people a device. Ask them to try the same operation before and after a wait, and check whether the order makes a difference. They can repeat the test with longer waits by counting steps. They have no view inside the device.

What would make their account of tomorrow reliable? For this model the answer depends on exactly what they write down.

## Two notebooks

The first notebook contains the disagreement rate at each count. Even if the rates are exact, **any finite list of later rates is still possible** without further restrictions. A large enough reversible device can carry its place in the sequence and reproduce the whole list.

The second notebook adds comparisons between histories of different lengths. Those cost extra control of timing and phase. Now there is a precise test. Can the latest path in each of the two orders be rebuilt from the earlier paths of that order? The comparisons themselves give the answer. If both can, all later rates are fixed. Otherwise some later rate remains undecided. One can work out which.

[The proof](Draft-R545/Paths.md) gives an example with records through count two. Every compatible device must give **50% disagreement at count three**. At count four, anything from **0% to 100%** works. The boundary of shared knowledge can lie at a particular question.

## Predict first, then look

One [calculated example](Draft-R545/interval.txt) used comparisons through count four. The interval calculation uses only the earlier table. The predicted next rate was **70.601% to 71.555%**, to displayed precision. The withheld model value was **70.933%**. The calculation also builds devices reaching the endpoints. These are simulated checks.

For a physical trial, exact comparisons are too much to ask. A [prospective test](Draft-R545/Validation.md) uses three earlier comparisons at counts up to 20. With the specified sampling and an absolute calibration allowance of 0.002, at most one negative in 200 trials would give evidence against a failure rate of 25% or more at count 30. Then run 200 fresh trials at count 30. If 66 or more fail, flag a conflict. Under the stated assumptions the chance of a false conflict is at most 2.248%. The experiment has yet to be run.

## Where that leaves the programme

A shared description can become exact for a question while the world behind it stays underdetermined. [Two circuits](Draft-R545/Test.md) even give identical visible behavior for every uninterrupted run. Interrupt them once, replace the visible bit and the difference becomes accessible. That turns a question about what exists inside a device into a question about which observations can distinguish it.

The model assumes a reliable source, fixed reversible steps and available comparisons. It does not explain why nature supplies them. It gives an exact mathematical target for that larger question. Which records can real observers build, exchange and check using the same physical resources that carry the process they are trying to describe?

Lean checks 22 specified implications. The full extension proofs remain written arguments. The programme's physical interpretation remains open.
