# How fast must a source move where we can touch it?

**Bounded Observer · Daniel John Murray · R454 · 30 December 2026 · Local research for review**

[Main theorem](Draft-R454/Main.md) · [All arguments and calculations](Draft-R454/README.md) · [Checks](R454-replay.txt) · [Previous result](Where-we-stand-R453.md)

Imagine a sealed box that supplies apparently fresh disturbances to a small instrument. You can prepare the instrument, vary a calibrated setting and ask one question at the end. Did it leave its ready state?

There might be very fast processes elsewhere in the box. Can they cover for a slow connection to your instrument? **In this model a source using the most economical order of coupling cannot do that.** Make the range of settings ten times larger. The necessary scale of motion at the connection grows tenfold. The result assumes the same source, connection and preparation across the scan. It gives growth rates, without predicting a specific device's performance at two settings.

## Why this matters for bounded observers

R452 put records into a finite source. R453 connected the memory cost to the rate at which the observed law can move an initially pure state away from its starting point. R454 asks where the physical cost has to appear. A single detector at the boundary can constrain access to the reservoir even when most of that reservoir is inaccessible.

The decisive move is to let the experimenter change a setting. One reading can be misleading. In the [simulated scan](Draft-R454/contact.txt), a narrow resonance gave 99.999% departure at one point and about 1% twenty offset units away. The [scan inequality](Draft-R454/Contact.md) uses a band. It can be tested with real settings on a finite grid if calibration and uncertainty are controlled.

| Question | What the analysis needs |
|---|---|
| How fast can the laboratory move a probability here? | A port measurement with an auxiliary reference. Unrelated motion drops out of the instantaneous bound. |
| How fast must the source move at the connection? | One local yes-or-no detector used over many settings. Its size is fixed once the law and tolerance are fixed. |
| How much private memory is needed? | More access. The proof compares distributed records at the end. With reports of event times it uses finer time bins as the instrument improves. |
| Does a physical implementation cost more than the occupied states suggest? | Yes for the first design. A different encoding lowers that extra cost. |

## An assumption we could remove

The first line of neighbouring sites had a bandwidth cost growing quadratically with resolution. That cost survives all local modifications preserving the original encoding. We changed how the records were stored. Splitting the frequencies into unequal digits gives an exact representation of the same finite dynamics with an upper exponent of 4/3 for two digits and 8/7 for three. More internal states at each site are allowed as the design changes. [Proof and tradeoffs](Draft-R454/Digits.md)

At resolution 64 one slot with one label has the following full free spectral widths in units of π. The encoded width is 126 throughout.

| Encoding | Sites before grouping | Full free width |
|---|---:|---:|
| Original chain | 253 | 8,001 |
| Equal digits 8 and 8 | 551 | 13,092 |
| Unequal digits 16 and 4 | 423 | 7,496 |

These are [model calculations](Draft-R454/digits.txt). A lower bandwidth can require more sites. At resolution 125 the unequal design uses about 35.5% less full free bandwidth than the original. The duration and energy cost of preparing and decoding the records remain outside the comparison.

## What is still missing

The model starts with quantum mechanics, a specified effective noise law and a way of intervening. The next question is whether one shared finite system can supply the law, its timing and the accessible records within a common resource budget. A useful failure would identify which observed feature cannot be maintained under that restriction. We have no derivation of unique dynamics, geometry, particle content or subjective experience from this result.

Twelve selected statements have Lean reports. Six scripts test finite examples. The full argument is on paper for review. There is no experimental confirmation or claim of priority.
