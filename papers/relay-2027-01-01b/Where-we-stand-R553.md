# Why does a rejected signal measure a difference?

**Daniel John Murray · The Bounded Observer · R553 · 1 January 2027**

[Argument](Draft-R553/Flags.md) · [Lean proof](Draft-R553/Archive.lean) · [Reader guide](Draft-R553/README.md) · [Verification](R553-replay.txt)

Imagine two circles and two diamonds, divided equally between two labels. Now place the circles under one label and the diamonds under the other. A detector that has genuinely discarded the labels should give the same accepted reading. If the total visible when we read the labels changes, where does the difference go?

R553 makes one precise proposal. Let the detector either report which label was present or report a pass or rejection, preserving the same total. When both labels carry identical lists, require the test to pass every time. The rejected score must then equal half the quadratic score of the difference between the lists. A negative prediction would make that proposed device impossible.

## What changed

The Lean proof connects that rule all the way to a single finite complex matrix description of the journey records. It constructs the copies needed to compare an arbitrary collection of records. With stable idles and reversal, testing one or two loops against their own duplicate becomes sufficient to extend the reversal identity to every background. The instrument rule itself turns out to be equivalent to positivity on signed lists. It gives that assumption a concrete operational meaning.

We still supply the ability to compose labels, to echo them, to exchange endpoints, to treat scores quadratically and to compare at every finite order. A person cannot test arbitrarily many arrangements in a single laboratory. Establishing which of these operations real observers can build is the next physical task.

## How far can weaker rules go?

In a second, written argument, a single destructive comparison with exact duplicate calibration can replace the ideal flag when the amplification from joining two lists has a common finite ceiling. The rules force the best ceiling to be two. We now know a boundary for weakening the assumption. Along some unbounded series of sizes, growth slower than the square root of the number of slots suffices. [Growth proportional to that square root can fail](Draft-R553/Rate.md). [Almost exact duplication can fail too](Draft-R553/Obstructions.md).

The physical question is whether a signal that becomes invisible on its own can still affect a later reading. [A compact interface](Draft-R553/Port.md) explains one way of closing that gap, provided every silent input is genuinely equivalent to a blank and the control stays visible. These are hypotheses a laboratory would have to justify.
