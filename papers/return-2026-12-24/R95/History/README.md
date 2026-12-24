# A reader for 38 earlier editions

[Open the offline reader](index.html) · [R95 overview](../README.md) · [Original R94 archive](R94.zip) · [Verification](check.py) · [Results](results.txt)

**How much of an event survives in the record available to a particular observer?** The earliest edition here puts the observer in free fall. The last one gives the observer a complete photon spectrum and an expansion history. Both leave a distinction that a different comparison can reveal.

The archive runs from **R57 to R94**. It begins partway through the programme. Individual editions retain their original scope, assumptions, errors and follow-ups. Read the later tests alongside the earlier proposals.

## Four routes through the archive

| Start with a question | Read in this order |
|---|---|
| What can gravity reveal? | [R57](index.html#R57) hides a sign in separated waves. [R61](index.html#R61) tests what a falling station can distinguish later. [R68](index.html#R68) compares one stream pair with three balanced pairs. [R70](index.html#R70) uses a clock at a wave node. |
| Does adding the instrument change the prediction? | [R66](index.html#R66) compares two rules that fit the same record. [R67](index.html#R67) adds physical transfer and recoil. [R75](index.html#R75) lets the apparatus change the geometry. Read [R76](index.html#R76) together with the failed change of resolution in [R77](index.html#R77). |
| Can an internal observer keep and check an answer? | [R78](index.html#R78) studies paths and phases. [R82](index.html#R82) distinguishes exchange rules. [R84](index.html#R84) writes a spin label. [R87](index.html#R87) separates prediction from self-location. [R89](index.html#R89) and [R90](index.html#R90) test what a clock record can conceal. |
| Why do the photon pairs matter to R95? | [R91](index.html#R91) separates calibration order from energy cost. [R92](index.html#R92) tests whether a changing clock can see expansion. [R93](index.html#R93) adds candidate material clocks and light. In [R94's six-photon example](index.html#R94/Witness/README.md) the common spectrum loses the pairing. The [archived optical data](index.html#R94/Camera/README.md) illustrate the information loss in a different physical experiment. |

## Find a document without extracting the archive

Open **index.html** in a current browser with JavaScript and gzip stream support. **Editions** lists the 38 guides with short editorial introductions. **Texts** includes all 415 Markdown documents, including test notes and proof inventories. **Lean** displays 228 source files. **All files** gives names and exact ZIP locations for all 1,715 entries, including 346 Python and 42 HTML files. Search is confined to the selected list. Full-text search covers Markdown and Lean only.

Select **Raw text** for the original Markdown, including formulas, full link targets and code. The reading view simplifies formatting. Other source files, data and interactive experiments remain in the ZIP. The reader runs no archived code.

The short names are aliases. For example, **R94/Witness/README.md** points to the original file inside the archive. Each earlier edition down to R67 adds one Baseline directory. The R67 charge-transfer follow-up sits beside Inside-Recoil. R66 through R57 continue under the latter. The deepest original member name is 381 characters long. The reader and the following Python commands use the ZIP directly.

~~~text
python -B check.py
python -B check.py --show R67
python -B check.py --show R94/Witness/README.md
python -B check.py --show R94/Witness/Witness.lean
~~~

The Python standard library is sufficient. The archive SHA-256 is **482b8eb92c644a90b57674e7d81e1608a1e9b7675802c7faaeaa1c40fa483c6a**. The check also verifies the original manifest and compares the embedded catalogue and texts with the source. This validates preservation. It does not rerun the historical calculations or certify their physical assumptions.
