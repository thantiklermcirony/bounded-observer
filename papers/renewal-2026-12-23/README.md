# What must a reader give back?

**The Bounded Observer · Daniel John Murray · R23–R36 · 23 December 2026 · Research in progress**

[From the first law](../../README.md) · [Through R22](../memory-2026-12-23/README.md) · [Browse 12 demonstrations](https://thantiklermcirony.github.io/bounded-observer/records.html#renewal) · [Lean index](../../proofs/renewal.md)

An observer inside the experiment needs a clock, somewhere to write, and a way of leaving the clock usable. With the same eight-tick source, revisiting the apparatus gives **5/16** success, reading two fresh pairs separately gives **57/128**, and an optimal joint reading gives **71/128**. Each task asks for the entire hidden offset. See [R35](Inside-Renewal/README.md) for what counts as fresh and what has to be restored.

## The experiment to start with

[Change the reader](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Meter/index.html) · [11-page paper](Inside-Meter/Inside-meter.pdf) · [Exact arithmetic](Inside-Meter/allocation.txt) · [Proof limits](Inside-Meter/Checks.md)

In R36 the offset is uniform. Two preparations share that offset and have independent, uniformly unknown time origins. The operation conserves energy and restores the joint clock state separately for each offset after the answer is discarded. The eight-slot pointer and extra bit have degenerate energies.

| How the answer register starts | Clock A (7, 6, 4) | Clock B (9, 6, 4) |
|---|---:|---:|
| One known slot | 71/128 | **73/128** |
| Two equally likely slots | **93/256** | 92/256 |
| Two slots and a reusable bit with odds 2 to 1 | 54/128 | **55/128** |

The returned bit must be independent of the clocks. It can still carry correlations with the answer. Demand a product with the joint clocks and pointer before readout, and the middle line applies again. The operation can mix any states of equal energy. Whether an apparatus with restricted interactions can do that is a separate physical question.

## Read and reproduce in order

Click the title for the short explanation, files and references. R23 and R35 are complete in Markdown. All other studies have a PDF and an interactive comparison.

### Repeated contact and intervention

**R23 · [One cell, two contacts, a hidden third correlation](After-R22-Two-Contacts/README.md)**

Two uses of one cell can look fresh. Changing the third test exposes the correlation. [Lean](After-R22-Two-Contacts/TwoContacts.lean) · [Test](After-R22-Two-Contacts/test.py) · [Results](After-R22-Two-Contacts/results.txt)

**R24 · [What three waits can tell an observer](From-Three-Waits/README.md)**

Compare waiting times and ask when the assumed random contact can be built. [PDF](From-Three-Waits/Three-waits.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/From-Three-Waits/index.html) · [Proofs and replay](From-Three-Waits/Checks.md)

**R25 · [What one interruption reveals](From-Within/README.md)**

Interrupt identical records to distinguish two hidden interactions. [PDF](From-Within/From-within.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/From-Within/index.html) · [Proofs and replay](From-Within/Checks.md)

**R26 · [What can a meter learn and return?](Inside-Answer/README.md)**

Ask what a meter can report while returning the system. [PDF](Inside-Answer/Inside-answer.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Answer/index.html) · [Proofs and replay](Inside-Answer/Checks.md)

### Providing and retaining a record

**R27 · [Where does a blank record come from?](Inside-Supply/README.md)**

Identify the order needed to write into a scrambled memory. [PDF](Inside-Supply/Inside-supply.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Supply/index.html) · [Proofs and replay](Inside-Supply/Checks.md)

**R28 · [How long can one bit remember?](Inside-Hold/README.md)**

Compare a transient answer with one that remains available. [PDF](Inside-Hold/Inside-hold.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Hold/index.html) · [Proofs and replay](Inside-Hold/Checks.md)

**R29 · [Can one question reveal a memory?](Inside-Echo/README.md)**

Insert a reading, throw its answer away and test the resulting history. [PDF](Inside-Echo/Inside-echo.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Echo/index.html) · [Proofs and replay](Inside-Echo/Checks.md)

### Recovering time without an outside clock

**R30 · [Can two clocks discover their own law?](Inside-Engine/README.md)**

Compare two clocks with no access to their common time origin. [PDF](Inside-Engine/Inside-engine.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Engine/index.html) · [Proofs and replay](Inside-Engine/Checks.md)

**R31 · [Can an observer leave the clock intact?](Inside-Again/README.md)**

Require the reader to restore the clock state for a second observer. [PDF](Inside-Again/Inside-again.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Again/index.html) · [Proofs and replay](Inside-Again/Checks.md)

**R32 · [When good clocks mislead together](Inside-Resonance/README.md)**

Connect sharp bounds for successive filters to the limits of a two-clock comparison. [PDF](Inside-Resonance/Inside-resonance.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Resonance/index.html) · [Proofs and replay](Inside-Resonance/Checks.md)

### Which record and which laboratory?

**R33 · [Can a shared record define time?](Inside-TimeLaw/README.md)**

Classify the correlated records protected under a uniform test across copy counts. [PDF](Inside-TimeLaw/Inside-time-law.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-TimeLaw/index.html) · [Proofs and replay](Inside-TimeLaw/Checks.md)

**R34 · [One history, many laboratories](Inside-Places/README.md)**

Recover a laboratory split when changing pairs connect the sites. See a six-site failure. [PDF](Inside-Places/Inside-places.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Places/index.html) · [Proofs and replay](Inside-Places/Checks.md)

### What the next observer inherits

**R35 · [When a second clock reveals a missing bit](Inside-Renewal/README.md)**

Separate repeat visits, a message, two separate readings and a joint measurement. [Proofs and replay](Inside-Renewal/Checks.md)

**R36 · [Which clock wins when the reader has to come back?](Inside-Meter/README.md)**

Change the preparation of the reader. The same two clock designs exchange places twice. [PDF](Inside-Meter/Inside-meter.pdf) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Meter/index.html) · [Proofs and replay](Inside-Meter/Checks.md)


## What has been checked

The [proof directory](../../proofs/renewal.md) adds **562 distinct named statements in 103 sources**. Identical copies needed by standalone studies are counted once. Each study identifies its formal results. R33's full quantum classification and R36's reduction from physical measurements to finite tables are written arguments. These papers contain calculations and proposed trials. They report no new laboratory data and do not select a universal interaction or a particle spectrum. Some original files describe their status at drafting as local. This collection is their public research edition.

From the repository root, use Python 3.11 or later with assertions enabled.

~~~sh
python -B papers/renewal-2026-12-23/verify.py --portable
python -B papers/renewal-2026-12-23/verify.py
python -B papers/renewal-2026-12-23/verify.py --lean
~~~

The first command checks the collection inventory and saved evidence. The second also runs the calculations with NumPy and SciPy. R23 uses the adjacent R22 apparatus. The third also rebuilds Lean in the documented Mathlib environment. Read each study's replay notes for prerequisites. The compiler checks the specified statements under their hypotheses. [Source and result digests](SHA256SUMS.txt)

The next questions are whether available interactions can implement the operations and how the bounds change when the returned clock has a small measured error. [R33 trial](Inside-TimeLaw/Trial.md) · [R34 blinded comparison](Inside-Places/Trial.md) · [R36 proposed readout](Inside-Meter/Inside-meter.pdf)
