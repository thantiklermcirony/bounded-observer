# What the clock leaves in the record

**Daniel John Murray · 31 December 2026 · Bounded Observer · R479**

[Try the three-sign experiment](Draft-R479/Three.html) · [Read the proof](Draft-R479/Main.md) · [Review the evidence](Draft-R479/README.md) · [Browse the 28 studies](R452-R479.md)

Imagine finding a box of records with the timestamps missing. You want to know what the instruments measured. You also need to know which of them were running together. Can the records tell you both?

[The previous study](Where-we-stand-R478.md) could reconstruct time relations using a known input and carefully timed delays. In this finite quantum model **both requirements can be removed**. The instruments must still be prepared consistently, see one stable source and follow the same known rule. They need labels so we know which group each sign came from.

## Which clock relationships are visible?

Suppose one group runs for twice an unknown count and another for three times that count. The first equality available is three copies of the first duration against two copies of the second. With fewer than five readers at once the long-run records cannot distinguish those clocks from independent ones. With exactly that allocation they can.

The [general rule](Draft-R479/Circuits.md) covers any finite number of groups. A timing relationship is accessible if each whole-number coefficient fits the number of readers in its group. The proof also shows how to tell which side of an equality each group belongs on. Absolute durations remain hidden. Doubling all rates gives exactly the same limiting records.

## What did they measure?

Two readers at the same unknown age can tell us about the source even when we have just one group and no second clock to compare. Readers in different groups can also recover the source when their times obey an accessible equality. Without either opportunity the source disappears from every limiting display measurement.

With repeated runs the [same data](Draft-R479/Main.md) can even give the proportion of runs with a positive input, if that input is chosen independently of the times. This is a statement about the distribution of the records. A single noisy observation need not reveal anything dependable.

## Try to break it

[The interactive example](Draft-R479/Three.html) uses three signs. Either one elapsed time is the sum of the other two or all three are independent. No pair can settle the question in the long run. Repeated triples correctly identified the sum and the unknown fixed source in all six simulated sum cases. The two independent cases produced the same classification, leaving the source undetermined.

One decision uses 18 million individual signs. The [finite proof](Draft-R479/Seven.md) bounds the error below one in 50,000 with at least 524,288 possible consecutive values for each independent count. [A different test](Draft-R479/Triple.md) assumes a known source and an exact sum. It needs just 16,128 signs, spread across more devices at once. A timing error of fourteen ticks makes its average ranking point the wrong way.

The [replay](R479-replay.txt) contains six calculation logs and checks 71 selected Lean statements. These are theoretical and simulated results. A physical observer must still obtain the common source and the matched steps. The next question is whether comparisons survive when the act of reading changes what later readers encounter.
