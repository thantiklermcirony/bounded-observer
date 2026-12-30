# Can the summary keep itself up to date?

Suppose a device must report a number now. Then it receives either “advance” or “reset” and reports a number again. The stage is visible. The device can keep only one code between operations. It must discard the incoming command after updating that code.

| Starting history | Now | After advance | After reset |
|---|---:|---:|---:|
| A | 0 | 7 | 0 |
| B | 0 | 13 | 0 |
| C | 20 | 20 | 0 |

Give the device **two codes** and allow an absolute error of four units. Is that enough?

* **If it can consult the original history at each stage, yes.** Initially group A with B and give C its own code. This even lets the initial decoder answer a hypothetical advance with 10 for A or B. At the last stage group 0 with 7 and 13 with 20. Read out 3.5 and 16.5. The largest error is 3.5.
* **If it has to update from its own code, no.** A and B must share a code to leave one for C. After the same advance they still share a code. It must cover both 7 and 13. To stay within four it cannot also cover either 0 or 20. The other code cannot cover both extremes.
* **Three codes suffice.** At the end use 0, 10 and 20 as the readings. There is still only one advance operation. Nothing was gained by waiting longer or increasing the accuracy of arithmetic.

[Run the exhaustive check](carry.py) with `python -B carry.py`. For two codes, the smallest achievable worst error rises from **3.5 to 6.5** when updates must use only the old code and the command. Every fixed group of target values has optimal decoder at the midpoint of its extremes. This lets the script test all assignments exactly without searching real numbers. If the command remains visible to the final reader, it can use a different decoder and the obstruction can disappear.

This is a small example of the programme's wider question. A record that answers each comparison in isolation can fail when the same observer has to carry it through the comparison. A physical implementation must also supply the reference and the clock. See [a test of retained memory in physics](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/measure-2026-12-24/R42/README.md) and [the full programme](../Where-we-stand-R415.md). A software calculation tests the stated information constraint only.

[Expected output](carry.txt) · [Earlier example](../Computing-R412/README.md)
